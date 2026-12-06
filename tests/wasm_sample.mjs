import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

const wasmPath = process.argv[2];
const mode = process.argv[3];
const bytes = readFileSync(wasmPath);
const mod = new WebAssembly.Module(bytes);
const instance = new WebAssembly.Instance(mod, {});
const exp = instance.exports;

const EXPORTS = [
  "add",
  "line_count",
  "log_len",
  "log_ptr",
  "memory",
  "reset",
  "summary_len",
  "summary_ptr",
];

function fail(message) {
  process.stderr.write(message + "\n");
  process.exit(1);
}

function exportNames() {
  return WebAssembly.Module.exports(mod)
    .map((item) => item.name)
    .sort();
}

function assertExports() {
  const names = exportNames();
  if (names.join(",") !== EXPORTS.join(",")) {
    fail("exports " + names.join(","));
  }
  if (WebAssembly.Module.imports(mod).length !== 0) {
    fail("module imports a host function");
  }
}

function text(ptrName, lenName) {
  const mem = new Uint8Array(exp.memory.buffer);
  const ptr = exp[ptrName]();
  const len = exp[lenName]();
  return new TextDecoder().decode(mem.subarray(ptr, ptr + len));
}

function readLog() {
  const mem = new Uint8Array(exp.memory.buffer);
  const logPtr = exp.log_ptr();
  const logLen = exp.log_len();
  return Buffer.from(mem.subarray(logPtr, logPtr + logLen));
}

function checkLines(logBytes, count) {
  let newlines = 0;
  for (let i = 0; i < logBytes.length; i++) {
    if (logBytes[i] === 10) {
      newlines += 1;
    }
  }
  if (newlines !== count) {
    fail("newline count " + newlines + " != " + count);
  }
  const log = new TextDecoder().decode(logBytes);
  const lines = log.split("\n").filter((line) => line.length > 0);
  if (lines.length !== count) {
    fail("parsed line count " + lines.length + " != " + count);
  }
  const seen = new Set();
  let previous = null;
  for (const line of lines) {
    if (/\s/.test(line) || !line.startsWith("{") || !line.endsWith("}")) {
      fail("line is not one compact JSON object");
    }
    let obj;
    try {
      obj = JSON.parse(line);
    } catch (err) {
      fail("line did not parse as JSON");
    }
    const keys = Object.keys(obj);
    if (keys.join(",") !== "challenge,response,validation") {
      fail("top-level keys");
    }
    const challenge = obj.challenge;
    const response = obj.response;
    const validation = obj.validation;
    if (Object.keys(challenge).join(",") !== "nonce,tau,offsets") {
      fail("challenge keys");
    }
    if (Object.keys(response).join(",") !== "witnesses") {
      fail("response keys");
    }
    if (Object.keys(validation).join(",") !== "bit,binds") {
      fail("validation keys");
    }
    if (!validation || validation.bit !== 1 || validation.binds !== "challenge.nonce") {
      fail("validation is not bound to challenge.nonce");
    }
    if (!challenge || typeof challenge.nonce !== "string" || !/^[0-9a-f]{16}$/.test(challenge.nonce)) {
      fail("nonce is not 16 hex characters");
    }
    if (!Number.isSafeInteger(challenge.tau) || challenge.tau <= 0) {
      fail("tau is not a positive safe integer");
    }
    const expected = challenge.tau.toString(16).padStart(16, "0");
    if (challenge.nonce !== expected) {
      fail("nonce is not the hexadecimal form of tau");
    }
    if (line.split(challenge.nonce).length - 1 !== 1) {
      fail("nonce does not occur once");
    }
    if (line.indexOf(challenge.nonce) !== 23) {
      fail("nonce offset");
    }
    if (seen.has(challenge.nonce)) {
      fail("repeated nonce");
    }
    seen.add(challenge.nonce);
    if (previous !== null && challenge.tau !== previous + 1) {
      fail("tau is not the next microsecond");
    }
    previous = challenge.tau;
    if (!Array.isArray(challenge.offsets) || challenge.offsets.length !== 64) {
      fail("offsets length");
    }
    if (!response || !Array.isArray(response.witnesses) || response.witnesses.length !== 64) {
      fail("witnesses length");
    }
    for (const value of challenge.offsets.concat(response.witnesses)) {
      if (!Number.isInteger(value) || value < 0 || value >= 70) {
        fail("residue out of range");
      }
    }
  }
  return lines;
}

assertExports();

if (mode === "self-test") {
  if (exp.reset() !== 0 || exp.add(4) !== 0 || exp.line_count() !== 4) {
    fail("wasm self-test failed");
  }
  checkLines(readLog(), 4);
  process.stdout.write("wasm self-test ok\n");
  process.exit(0);
}

if (typeof exp.log_ptr !== "function" || typeof exp.log_len !== "function") {
  fail("missing log_ptr or log_len");
}

const count = Number(mode);
if (!Number.isInteger(count) || count < 1) {
  fail("count must be a positive integer");
}
if (exp.reset() !== 0) {
  fail("reset failed");
}
const rc = exp.add(count);
if (rc !== 0) {
  fail("wasm add returned " + rc);
}
if (exp.line_count() !== count) {
  fail("line_count " + exp.line_count() + " != " + count);
}

const logBytes = readLog();
const lines = checkLines(logBytes, count);
const digest = createHash("sha256").update(logBytes).digest("hex");

process.stdout.write("PASS line_count " + count + "\n");
process.stdout.write("PASS one-line-json\n");
process.stdout.write("PASS nonce-binding\n");
process.stdout.write("sha256 " + digest + "\n");

if (count >= 200) {
  const shown = lines.slice(0, 200);
  if (shown.length !== 200) {
    fail("preview shorter than 200");
  }
  const preview = shown.map((line, index) => index + " " + line);
  if (preview.length !== 200) {
    fail("preview line count");
  }
  for (let i = 0; i < 200; i++) {
    const prefix = i + " ";
    if (!preview[i].startsWith(prefix) || preview[i].slice(prefix.length) !== shown[i]) {
      fail("preview index " + i);
    }
    JSON.parse(shown[i]);
  }
  process.stdout.write("PASS preview 200\n");
}
