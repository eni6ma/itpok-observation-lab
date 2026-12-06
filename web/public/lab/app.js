const CAP = 200000;
const MATCH_BAND = 0.005;
const NONCE_AT = 23;
const NONCE_LEN = 16;
const PREVIEW = 200;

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

const TABS = ["transcript", "frequency", "correlation", "unicity"];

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

function setText(id, value) {
  const node = document.getElementById(id);
  if (node) {
    node.textContent = value;
  }
}

function setChip(id, on) {
  const node = document.getElementById(id);
  if (node) {
    node.hidden = !on;
  }
}

function finite(value) {
  const number = Number(value);
  return Number.isFinite(number) ? number : NaN;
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
  const maxChi = finite(summary.max_position_chi_square);
  const band = finite(summary.position_chi_square_threshold);
  const match = finite(summary.extractor_mean_position_match);
  const nullRate = finite(summary.null_match_rate);
  const whole = finite(summary.extractor_whole_word_hits);
  const lag = finite(summary.max_lag1_abs_r);
  const pair = finite(summary.max_pair_abs_r);
  const pearson = finite(summary.pearson_threshold);
  const maxInside = maxChi <= band;
  const matchInside = Math.abs(match - nullRate) <= MATCH_BAND;
  const wholeInside = whole === 0;
  const lagInside = lag <= pearson;
  const pairInside = pair <= pearson;
  setChip("f-max-chip", maxInside);
  setChip("u-max-chip", maxInside);
  setChip("f-match-chip", matchInside);
  setChip("u-match-chip", matchInside);
  setChip("f-whole-chip", wholeInside);
  setChip("u-whole-chip", wholeInside);
  setChip("c-lag-chip", lagInside);
  setChip("u-lag-chip", lagInside);
  setChip("c-pair-chip", pairInside);
  setChip("u-pair-chip", pairInside);
  setText(
    "scale-value",
    "For this run, N = " + summary.lines + " and sqrt(70/N) = " + summary.detection_scale + "."
  );
  document.getElementById("frequency-pending").hidden = true;
  document.getElementById("frequency-card").hidden = false;
  document.getElementById("correlation-pending").hidden = true;
  document.getElementById("correlation-card").hidden = false;
  document.getElementById("unicity-pending").hidden = true;
  document.getElementById("unicity-table").hidden = false;
  const rule = document.getElementById("unicity-rule");
  if (rule) {
    const left = !maxInside || !matchInside || !wholeInside || !lagInside || !pairInside;
    if (left) {
      rule.innerHTML = "<span class=\"eq\"><var>U</var> ≈ <var>H</var>(<var>K</var>)/(<var>D</var><sub>0</sub>+<var>D</var><sub>1</sub>)</span>";
    } else {
      rule.textContent = "This transcript supplies no positive denominator.";
    }
  }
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

function selectTab(name) {
  for (const id of TABS) {
    const on = id === name;
    const tab = document.getElementById("tab-" + id);
    const panel = document.getElementById("panel-" + id);
    tab.setAttribute("aria-selected", on ? "true" : "false");
    tab.tabIndex = on ? 0 : -1;
    panel.hidden = !on;
  }
}

function buildRanges(exp) {
  const mem = new Uint8Array(exp.memory.buffer);
  const start = exp.log_ptr();
  const end = start + exp.log_len();
  const ranges = [];
  let lineStart = start;
  for (let i = start; i < end; i++) {
    if (mem[i] === 10) {
      ranges.push([lineStart, i]);
      lineStart = i + 1;
    }
  }
  if (lineStart < end) {
    ranges.push([lineStart, end]);
  }
  return ranges;
}

function windowFrom(ranges, start) {
  const out = [];
  const end = Math.min(ranges.length, start + PREVIEW);
  for (let i = Math.max(0, start); i < end; i++) {
    out.push(i);
  }
  return out;
}

function latestWindow(ranges) {
  const start = Math.max(0, ranges.length - PREVIEW);
  return windowFrom(ranges, start);
}

function nonceHit(mem, lineStart, needle) {
  const n = needle.length;
  if (n === 0 || n > NONCE_LEN) {
    return false;
  }
  const start = lineStart + NONCE_AT;
  const last = start + NONCE_LEN - n;
  for (let s = start; s <= last; s++) {
    let ok = true;
    for (let j = 0; j < n; j++) {
      if (mem[s + j] !== needle[j]) {
        ok = false;
        break;
      }
    }
    if (ok) {
      return true;
    }
  }
  return false;
}

async function boot() {
  const status = document.getElementById("status");
  const pane = document.getElementById("transcript-pane");
  const download = document.getElementById("download");
  const lineJump = document.getElementById("line-jump");
  const nonceFilter = document.getElementById("nonce-filter");
  let exp = null;
  let lastCount = 0;
  let lineRanges = [];
  let displayed = [];
  let matchedCount = 0;

  const tablist = document.querySelector(".tablist");
  tablist.addEventListener("click", (event) => {
    const tab = event.target.closest("[role=tab]");
    if (!tab || !tablist.contains(tab)) {
      return;
    }
    selectTab(tab.id.slice(4));
    tab.focus();
  });
  tablist.addEventListener("keydown", (event) => {
    const current = event.target.closest("[role=tab]");
    if (!current) {
      return;
    }
    const index = TABS.indexOf(current.id.slice(4));
    let next = index;
    if (event.key === "ArrowRight") {
      next = (index + 1) % TABS.length;
    } else if (event.key === "ArrowLeft") {
      next = (index - 1 + TABS.length) % TABS.length;
    } else if (event.key === "Home") {
      next = 0;
    } else if (event.key === "End") {
      next = TABS.length - 1;
    } else {
      return;
    }
    event.preventDefault();
    selectTab(TABS[next]);
    document.getElementById("tab-" + TABS[next]).focus();
  });

  function renderIndexes(indexes, mark) {
    const mem = new Uint8Array(exp.memory.buffer);
    const decoder = new TextDecoder();
    const frag = document.createDocumentFragment();
    for (const index of indexes) {
      const span = lineRanges[index];
      const row = document.createElement("div");
      row.className = index === mark ? "tuple mark" : "tuple";
      row.id = "ln-" + index;
      row.textContent = index + " " + decoder.decode(mem.subarray(span[0], span[1]));
      frag.appendChild(row);
    }
    pane.replaceChildren(frag);
    displayed = indexes.slice();
  }

  function scrollToIndex(index) {
    const node = document.getElementById("ln-" + index);
    if (!node) {
      return;
    }
    const paneTop = pane.getBoundingClientRect().top;
    const lineTop = node.getBoundingClientRect().top;
    pane.scrollTop += lineTop - paneTop;
  }

  function applyFilter() {
    if (!lineRanges.length) {
      return;
    }
    const raw = nonceFilter.value.trim().toLowerCase();
    if (!raw) {
      matchedCount = lineRanges.length;
      renderIndexes(latestWindow(lineRanges));
      status.textContent = "Line count " + exp.line_count() + ". The pane shows the latest 200 lines. The download contains the full buffer.";
      return;
    }
    const needle = [];
    for (let i = 0; i < raw.length; i++) {
      needle.push(raw.charCodeAt(i));
    }
    const mem = new Uint8Array(exp.memory.buffer);
    const matched = [];
    for (let i = 0; i < lineRanges.length; i++) {
      if (nonceHit(mem, lineRanges[i][0], needle)) {
        matched.push(i);
      }
    }
    matchedCount = matched.length;
    renderIndexes(matched.slice(0, PREVIEW));
    if (matchedCount === 0) {
      status.textContent = "The nonce filter matched no lines.";
    } else if (matchedCount === 1) {
      status.textContent = "The nonce filter matched 1 line.";
    } else if (matchedCount <= PREVIEW) {
      status.textContent = "The nonce filter matched " + matchedCount + " lines.";
    } else {
      status.textContent = "The nonce filter matched " + matchedCount + " lines. The pane lists the first " + PREVIEW + " matches.";
    }
  }

  function jumpTo(index) {
    if (!lineRanges.length) {
      status.textContent = "The line index is available after a run.";
      return;
    }
    if (!Number.isInteger(index) || index < 0 || index >= lineRanges.length) {
      status.textContent = "The buffer indexes run from 0 through " + (lineRanges.length - 1) + ".";
      return;
    }
    if (displayed.indexOf(index) === -1) {
      renderIndexes(windowFrom(lineRanges, index), index);
    } else {
      for (const row of pane.children) {
        row.classList.toggle("mark", row.id === "ln-" + index);
      }
    }
    scrollToIndex(index);
    status.textContent = "The pane shows index " + index + ".";
  }

  try {
    const response = await fetch("/observe.wasm");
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
  if (typeof exp.reset !== "function" || typeof exp.add !== "function" || typeof exp.log_ptr !== "function" || typeof exp.log_len !== "function") {
    status.textContent = "The recorder module did not export the transcript buffer.";
    return;
  }
  if (exp.reset() !== 0) {
    status.textContent = "The recorder did not reset.";
    return;
  }

  async function addProofs(step) {
    const before = exp.line_count();
    const room = CAP - before;
    if (room <= 0) {
      status.textContent = "The buffer holds " + CAP + " lines.";
      return;
    }
    const count = Math.min(step, room);
    status.textContent = "Adding " + count + " proofs.";
    download.disabled = true;
    await new Promise((resolve) => setTimeout(resolve, 30));
    let rc;
    try {
      rc = exp.add(count);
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
    lineRanges = buildRanges(exp);
    nonceFilter.value = "";
    renderIndexes(latestWindow(lineRanges));
    fillRun(summary);
    document.getElementById("mechanisms").open = false;
    document.getElementById("definitions").open = false;
    lastCount = exp.line_count();
    download.disabled = false;
    status.textContent = "Line count " + lastCount + ". The pane shows the latest 200 lines. The download contains the full buffer. The transcript is the observer's view. The fold is not shown.";
  }

  for (const button of document.querySelectorAll("button[data-add]")) {
    button.addEventListener("click", () => {
      addProofs(Number(button.getAttribute("data-add")));
    });
  }
  download.addEventListener("click", () => {
    if (!lastCount) {
      return;
    }
    downloadBuffer(exp, lastCount);
  });
  document.getElementById("jump").addEventListener("click", () => {
    jumpTo(Number(lineJump.value));
  });
  lineJump.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
      event.preventDefault();
      jumpTo(Number(lineJump.value));
    }
  });
  nonceFilter.addEventListener("input", () => {
    applyFilter();
  });
}

boot();
