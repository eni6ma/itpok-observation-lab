import { readFileSync } from "node:fs";

const wasmPath = process.argv[2];
const mode = process.argv[3];
const bytes = readFileSync(wasmPath);
const mod = new WebAssembly.Module(bytes);
const instance = new WebAssembly.Instance(mod, {});
const exp = instance.exports;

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

const count = Number(mode);
const rc = exp.run(count);
if (rc !== 0) {
  process.stderr.write("wasm run returned " + rc + "\n");
  process.exit(rc);
}
process.stdout.write(text("sample_ptr", "sample_len"));
process.stdout.write("\n");
process.stdout.write(text("summary_ptr", "summary_len"));
