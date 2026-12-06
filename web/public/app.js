const ALLOWED = new Set([10000, 100000, 200000]);

const SUMMARY_KEYS = [
  "lines",
  "max_position_chi_square",
  "mean_position_chi_square",
  "position_chi_square_threshold",
  "chi_square_expectation",
  "max_lag1_abs_r",
  "max_pair_abs_r",
  "pearson_threshold",
  "extractor_whole_word_hits",
  "extractor_mean_position_match",
  "null_match_rate",
  "inside_null",
  "detection_scale",
];

function readBytes(exp, ptrName, lenName) {
  const mem = new Uint8Array(exp.memory.buffer);
  const ptr = exp[ptrName]();
  const len = exp[lenName]();
  return mem.subarray(ptr, ptr + len);
}

function readText(exp, ptrName, lenName) {
  return new TextDecoder().decode(readBytes(exp, ptrName, lenName));
}

function parseSummary(text) {
  const map = {};
  for (const line of text.split("\n")) {
    if (!line) {
      continue;
    }
    const sp = line.indexOf(" ");
    if (sp <= 0) {
      continue;
    }
    map[line.slice(0, sp)] = line.slice(sp + 1);
  }
  return map;
}

function previewText(exp) {
  const mem = new Uint8Array(exp.memory.buffer);
  const start = exp.log_ptr();
  const end = start + exp.log_len();
  let seen = 0;
  let stop = start;
  for (let i = start; i < end; i++) {
    if (mem[i] === 10) {
      seen += 1;
      stop = i;
      if (seen === 200) {
        break;
      }
    }
  }
  const text = new TextDecoder().decode(mem.subarray(start, stop));
  const lines = text.length ? text.split("\n") : [];
  return lines.map((line, index) => index + " " + line).join("\n");
}

function setText(id, value) {
  const node = document.getElementById(id);
  if (node) {
    node.textContent = value;
  }
}

function fillRun(summary) {
  setText("f-max", summary.max_position_chi_square);
  setText("f-band", summary.position_chi_square_threshold);
  setText("f-mean", summary.mean_position_chi_square);
  setText("f-expect", summary.chi_square_expectation);
  setText("f-match", summary.extractor_mean_position_match);
  setText("f-null", summary.null_match_rate);
  setText("f-whole", summary.extractor_whole_word_hits);
  setText("c-lag", summary.max_lag1_abs_r);
  setText("c-lag-ref", summary.pearson_threshold);
  setText("c-pair", summary.max_pair_abs_r);
  setText("c-pair-ref", summary.pearson_threshold);
  setText("u-max", summary.max_position_chi_square);
  setText("u-mean", summary.mean_position_chi_square);
  setText("u-match", summary.extractor_mean_position_match);
  setText("u-whole", summary.extractor_whole_word_hits);
  setText("u-lag", summary.max_lag1_abs_r);
  setText("u-pair", summary.max_pair_abs_r);
  setText(
    "scale-value",
    "For this run, N = " + summary.lines + " and sqrt(70/N) = " + summary.detection_scale + "."
  );
  setText(
    "results-head",
    "Line count " + summary.lines + ". Inside null band: " + summary.inside_null + "."
  );
  document.getElementById("results-pending").hidden = true;
  document.getElementById("results-head").hidden = false;
  document.getElementById("result-cards").hidden = false;
  document.getElementById("unicity-pending").hidden = true;
  document.getElementById("unicity-table").hidden = false;
}

function downloadBuffer(exp, count) {
  const mem = new Uint8Array(exp.memory.buffer);
  const ptr = exp.log_ptr();
  const len = exp.log_len();
  const bytes = mem.slice(ptr, ptr + len);
  const blob = new Blob([bytes], { type: "application/x-ndjson" });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = "proof-" + count + ".ndjson";
  document.body.appendChild(anchor);
  anchor.click();
  anchor.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1500);
}

async function boot() {
  const status = document.getElementById("status");
  const pane = document.getElementById("transcript-pane");
  const countInput = document.getElementById("count");
  const download = document.getElementById("download");
  let exp = null;
  let lastCount = 0;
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
  if (typeof exp.log_ptr !== "function" || typeof exp.log_len !== "function") {
    status.textContent = "The recorder module did not export the transcript buffer.";
    return;
  }

  async function runCount(count) {
    if (!ALLOWED.has(count)) {
      status.textContent = "The page accepts 10000, 100000, or 200000 transactions.";
      pane.textContent = "";
      download.disabled = true;
      lastCount = 0;
      return;
    }
    status.textContent = "Running the recorder for " + count + " transactions.";
    pane.textContent = "";
    download.disabled = true;
    await new Promise((resolve) => setTimeout(resolve, 30));
    let rc;
    try {
      rc = exp.run(count);
    } catch (err) {
      status.textContent = "The recorder stopped before writing the transcript.";
      return;
    }
    if (rc !== 0) {
      status.textContent = "The recorder returned status " + rc + ".";
      return;
    }
    const summaryText = readText(exp, "summary_ptr", "summary_len");
    const summary = parseSummary(summaryText);
    for (const key of SUMMARY_KEYS) {
      if (!(key in summary)) {
        status.textContent = "The recorder summary did not include " + key + ".";
        return;
      }
    }
    pane.textContent = previewText(exp);
    fillRun(summary);
    lastCount = count;
    download.disabled = false;
    status.textContent = "Line count " + exp.line_count() + ". The pane shows the first 200 lines. The download contains the full buffer.";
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
  download.addEventListener("click", () => {
    if (!lastCount) {
      return;
    }
    downloadBuffer(exp, lastCount);
  });
}

boot();
