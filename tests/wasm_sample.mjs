import { readFileSync } from "node:fs";

const wasmPath = process.argv[2];
const mode = process.argv[3];
const bytes = readFileSync(wasmPath);
const mod = new WebAssembly.Module(bytes);
const instance = new WebAssembly.Instance(mod, {});
const exp = instance.exports;

function fail(message) {
  process.stderr.write(message + "\n");
  process.exit(1);
}

function text(ptrName, lenName) {
  const mem = new Uint8Array(exp.memory.buffer);
  const ptr = exp[ptrName]();
  const len = exp[lenName]();
  return new TextDecoder().decode(mem.subarray(ptr, ptr + len));
}

if (mode === "self-test") {
  if (exp.self_test() !== 0) {
    process.stderr.write("wasm self-test failed\n");
    process.exit(4);
  }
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
const rc = exp.run(count);
if (rc !== 0) {
  fail("wasm run returned " + rc);
}
if (exp.line_count() !== count) {
  fail("line_count " + exp.line_count() + " != " + count);
}

const mem = new Uint8Array(exp.memory.buffer);
const logPtr = exp.log_ptr();
const logLen = exp.log_len();
const logBytes = mem.subarray(logPtr, logPtr + logLen);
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

const sample = text("sample_ptr", "sample_len");
if (sample !== lines[0] || sample.includes("\n")) {
  fail("sample is not the first one-line tuple");
}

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
  if (!obj || typeof obj !== "object" || Array.isArray(obj)) {
    fail("line is not a JSON object");
  }
  const validation = obj.validation;
  const challenge = obj.challenge;
  const response = obj.response;
  if (!validation || validation.bit !== 1 || validation.binds !== "challenge.nonce") {
    fail("validation is not bound to challenge.nonce");
  }
  if (!challenge || typeof challenge.nonce !== "string" || !/^[0-9a-f]{16}$/.test(challenge.nonce)) {
    fail("nonce is not 16 hex characters");
  }
  if (line.split(challenge.nonce).length - 1 !== 1) {
    fail("nonce does not occur once");
  }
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

process.stdout.write("PASS line_count " + count + "\n");
process.stdout.write("PASS one-line-json\n");
process.stdout.write("PASS nonce-binding\n");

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
