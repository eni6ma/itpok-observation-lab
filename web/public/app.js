const ALLOWED = new Set([10000, 100000, 200000]);

function readText(exp, ptrName, lenName) {
  const mem = new Uint8Array(exp.memory.buffer);
  const ptr = exp[ptrName]();
  const len = exp[lenName]();
  return new TextDecoder().decode(mem.subarray(ptr, ptr + len));
}

async function boot() {
  const status = document.getElementById("status");
  const out = document.getElementById("out");
  const countInput = document.getElementById("count");
  let exp = null;
  try {
    const response = await fetch("observe.wasm");
    if (!response.ok) {
      status.textContent = "The recorder module did not load. HTTP status " + response.status + ".";
      return;
    }
    const bytes = await response.arrayBuffer();
    const compiled = await WebAssembly.instantiate(bytes, {});
    exp = compiled.instance.exports;
  } catch (err) {
    status.textContent = "The recorder module did not instantiate.";
    return;
  }

  async function runCount(count) {
    if (!ALLOWED.has(count)) {
      status.textContent = "The page accepts 10000, 100000, or 200000 transactions.";
      out.textContent = "";
      return;
    }
    status.textContent = "Running the recorder for " + count + " transactions.";
    out.textContent = "";
    await new Promise((resolve) => setTimeout(resolve, 30));
    const rc = exp.run(count);
    if (rc !== 0) {
      status.textContent = "The recorder returned status " + rc + ".";
      return;
    }
    const summary = readText(exp, "summary_ptr", "summary_len");
    const sample = readText(exp, "sample_ptr", "sample_len");
    let pretty = sample;
    try {
      pretty = JSON.stringify(JSON.parse(sample), null, 2);
    } catch (err) {
      pretty = sample;
    }
    status.textContent = "Line count " + exp.line_count() + ".";
    out.textContent = summary + "\nsample tuple\n" + pretty;
  }

  document.getElementById("run").addEventListener("click", () => {
    runCount(Number(countInput.value));
  });
  for (const button of document.querySelectorAll("button[data-count]")) {
    button.addEventListener("click", () => {
      const count = Number(button.getAttribute("data-count"));
      countInput.value = String(count);
      runCount(count);
    });
  }
}

boot();
