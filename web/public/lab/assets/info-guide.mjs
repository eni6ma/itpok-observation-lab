/* Interactive Theory & Lab Explanation Guide (native <dialog> modals) */

export const INFO_TOPICS = {
  'lab-tour': {
    category: 'Lab Orientation',
    title: 'How to Use the ITPoK Observation Laboratory',
    what: 'This interactive lab lets you execute real zero-import WebAssembly proofs locally in your browser, audit all 231 registered statistical gates, and see how Shannon unicity distance behaves across any observation horizon.',
    how: '1) Press "⚡ Run 10K Proof Test" on the left side of the test console. 2) Watch the right-side verdict card turn green (BLOCKED) after 231 checks complete. 3) Click "View Unicity Distance at Actual N" or use the Evidence Stepper to inspect transcripts, histograms, correlations, and synthetic attack controls.',
    good: 'All 231 registered public checks pass inside bounds, the right-side banner shows BLOCKED, and Full Reset wipes local state cleanly for instant re-runs.',
    watch: 'Click "↺ Full Reset & Blow Out Data" whenever you want to clear loaded transcripts and local browser demo nonce reservations before a fresh run.',
    jump: { id: 'test-console', label: 'Jump to Test Console' }
  },
  'test-controls': {
    category: 'Automated Proof Console',
    title: 'Single-Button Proof Runners & Full Reset',
    what: 'Each button triggers a complete, self-contained local proof generation and statistical verification run using the zero-import WebAssembly circuit (observe.wasm, 239 KB).',
    how: 'Pressing 10K, 100K, or 200K automatically wipes any previous demo nonce reservation in IndexedDB, initializes the WASM binary, mints fresh monotonic-nonce proofs, and hands every raw JSON line to an independent second-pass analyzer.',
    good: '10,000 proofs finish in under a second on modern hardware and qualify for the registered statistical gate (BLOCKED).',
    watch: 'If you import a custom archive file (under 10,000 rows), "Analyze Currently Loaded" returns INCONCLUSIVE because registered statistical gates only apply at 10K, 100K, or 200K.',
    jump: { id: 'observe', label: 'Manage / Import Archives' }
  },
  'test-verdict': {
    category: 'Registered Statistical Gate',
    title: 'Understanding the BLOCKED Verdict & Evidence Metrics',
    what: 'The verdict card summarizes all 231 independent checks run across the 64-column mod-70 public transcript: schema validity, nonce uniqueness, accumulator parity, 64 chi-square uniformity gates, 64 lag-1 temporal correlations, and 32 SplitMix64 cross-column pair correlations.',
    how: 'Every single row is reparsed from scratch in an independent JavaScript accumulator and verified for byte-for-byte parity before the registered thresholds (chi-square <= 160 and Pearson |r| <= 8/sqrt(N)) are evaluated.',
    good: 'Green BLOCKED means every registered public band passed across 10K, 100K, or 200K proofs with zero detected uniformity or linear correlation departure.',
    watch: 'Red OUT OF BAND flags a statistical anomaly (such as a broken mask or linear-shift bug). Amber INCONCLUSIVE simply means N is below the 10,000-proof registered gate.',
    jump: { id: 'unlimited', label: 'Inspect Unicity Distance at Actual N' }
  },
  'test-progress': {
    category: 'Independent Audit Parity',
    title: 'Execution Activity & Check-by-Check Audit Table',
    what: 'Real-time progress counters and the full 231-row verification table showing every individual check performed on your proof transcript.',
    how: 'Progress bars advance only on genuine worker messages as rows are parsed and columns are tested (no fake timers). After completion, you can download the full machine-readable JSON audit report.',
    good: 'Checks completed reaches 231 / 231 with Independent accumulator parity = pass and all Frequency and Pearson checks marked pass.',
    watch: 'Any "fail" row in the table pinpoints the exact column or column pair that broke uniformity or correlation bounds.',
    jump: { id: 'reproduce', label: 'Reproduce Locally with Python' }
  },
  'unlimited-horizon': {
    category: 'Shannon Information Theory',
    title: 'Unlimited Observation Horizon & Unicity Distance',
    what: 'Interactive comparison between Shannon\'s strongly ideal secrecy model (D = 0, zero credential leakage per observation) and any hypothetical leaking channel (D > 0 bits/record).',
    how: 'Adjust the observation count N from 1 to 10^15 or N -> infinity (or apply your actual test N automatically). Compare how conditional uncertainty H(X | L_N) behaves under the canonical 999.1093-bit credential prior (50,050^64).',
    good: 'Under root-independent public observations (I(X; L_N) = 0), the blue curve stays permanently flat at 100% (999.1093 bits retained) with no finite unicity crossing.',
    watch: 'Even a tiny hypothetical leak (such as 10^-6 bits/record) eventually drives the orange comparison curve down to 0 bits at its finite unicity distance U = H(K)/D.',
    jump: { id: 'academy', label: 'Study Shannon Math Basics' }
  },
  'equivocation-chart': {
    category: 'Equivocation Curve',
    title: 'Credential Equivocation H(X | L_N)',
    what: 'Plots remaining uncertainty about the hidden credential as the observer records more public transactions on a logarithmic scale.',
    how: 'Equivocation equals initial prior entropy minus cumulative leaked information. In the independent model, every observation adds 0 bits of information, leaving equivocation conserved at 100%.',
    good: 'Flat blue horizontal line at 100% across all horizons, regardless of how much compute or AI training data the observer brings.',
    watch: 'Any downward slope on the orange comparison line illustrates what happens in classical or leaking protocols once enough transcripts accumulate.',
    jump: { id: 'academy', label: 'Explore Conditional Entropy Toy Grid' }
  },
  'sensitivity-chart': {
    category: 'Statistical Resolution',
    title: 'Why Larger Sample Sizes Tighten Detection Bands',
    what: 'Shows how the registered Pearson band (8/sqrt(N)) and nominal frequency scale (sqrt(q/N)) shrink automatically as you record more proofs.',
    how: 'At N = 10,000, the Pearson ceiling is 0.0800. At N = 100,000, it tightens to 0.0253. At N = 200,000, it reaches 0.0179, making subtle implementation defects dramatically easier to detect.',
    good: 'Measured correlations stay well inside the shrinking band as you step from 10K to 100K to 200K.',
    watch: 'Small samples (like 19 or 200 records) have wide random noise; always run at least 10,000 proofs before drawing statistical conclusions.',
    jump: { id: 'correlation', label: 'Inspect Measured Correlations' }
  },
  'unicity-calc': {
    category: 'Shannon Formula',
    title: 'Unicity Distance Calculator (U ≈ H(K) / D)',
    what: 'Computes the approximate number of intercepted records required before a leaking cipher uniquely determines the secret key.',
    how: 'Divides the selected credential entropy H(K) (default 999.1093 bits) by the hypothetical leakage rate D. As D approaches 0, U diverges to infinity (no finite crossing).',
    good: 'D = 0 yields U = infinity: no finite number of passive wire captures isolates the secret.',
    watch: 'Do not confuse finite-sample histogram noise (plug-in entropy deficit D_0) with secret leakage D. Marginal uniformity is necessary to verify, not a direct formula for secret bits.',
    jump: { id: 'falsification', label: 'See Leakage Counterexamples' }
  },
  'observe-recorder': {
    category: 'Public Observation Workspace',
    title: 'Public Transcript Input & Zero-Import WASM Recorder',
    what: 'Displays the exact public records entering the evaluator, either generated live by observe.wasm or imported from an external NDJSON transcript file.',
    how: 'Only public fields (challenge nonce, microsecond timestamp tau, challenge offsets, masked witnesses, and reported pass bit) enter the analyzer. Private keys, seeds, and pad masks never exist in the observer.',
    good: 'Inspect WASM exports shows 0 host imports and exact SHA-256 verification. Full Reset clears all records and local demo nonce reservations cleanly.',
    watch: 'Duplicate nonces or malformed JSON lines are immediately rejected by the strict public interpreter.',
    jump: { id: 'frequency', label: 'Inspect Column Frequencies' }
  },
  'observe-charts': {
    category: 'Checkpoint Telemetry',
    title: 'Observed Marginal Entropy & Registered Correlation History',
    what: 'Tracks how summed marginal entropy (across all 64 witness columns) and maximum Pearson correlations evolve across recorded checkpoints.',
    how: 'Each batch appends a real checkpoint snapshot. Summed marginal entropy approaches 64 * log2(70) = 392.2741 bits as N grows and finite-sample Miller-Madow bias vanishes.',
    good: 'Entropy climbs smoothly to >392.2 bits at 100K while both lag-1 and pair correlation curves drop neatly beneath the dashed 8/sqrt(N) ceiling.',
    watch: 'A flat low entropy plateau or correlation lines rising above the dashed band indicates non-uniform masking or cross-column leakage.',
    jump: { id: 'frequency', label: 'Inspect Per-Column Chi-Square' }
  },
  'observe-stream': {
    category: 'Wire Anatomy',
    title: 'Public Message Stream & Transaction Inspector',
    what: 'Lets you browse, jump to, filter by hexadecimal nonce, and inspect individual raw NDJSON proof records exactly as transmitted on the public wire.',
    how: 'Click any line in the dark terminal log to unpack its three public components: Challenge (nonce, tau, 64 offsets), Response (64 mod-70 witnesses), and Reported Validation (bit = 1 bound to challenge.nonce).',
    good: 'Every record has a unique strictly monotonic timestamp tau, matching hex nonce, 64 integer offsets in [0..69], and 64 masked witnesses in [0..69].',
    watch: 'Notice what is absent: no enrolled credential, no private fiber permutation, and no fresh pad mask ever appears on the tape.',
    jump: { id: 'reproduce', label: 'Export NDJSON & Verify Offline' }
  },
  'freq-histogram': {
    category: 'Marginal Uniformity',
    title: 'Selected Column Residue Histogram',
    what: 'Visualizes how often each of the 70 possible residue symbols (0 through 69) appears in any chosen witness or challenge column.',
    how: 'Switch between raw counts, probabilities (expected 1/70 = 1.43%), and standardized residuals ((observed - expected) / sqrt(expected)) against the orange dashed uniform line.',
    good: 'Bars fluctuate randomly around the orange uniform reference line with almost all standardized residuals inside +/-3.',
    watch: 'Systematic spikes, missing bins, or sawtooth slopes (for example residues 0..5 occurring twice as often) indicate modulo bias or broken masking.',
    jump: { id: 'falsification', label: 'Simulate Frequency Bias' }
  },
  'freq-chi': {
    category: 'Chi-Square Gate (D₀)',
    title: 'Position Chi-Square Across All 64 Columns',
    what: 'Computes Pearson\'s chi-square uniformity statistic for every single witness column simultaneously and compares every column against the registered ceiling of 160.',
    how: 'For q = 70 equally likely residues (df = 69), a truly uniform stream has exact theoretical mean E[chi^2] = 69.0. The registered gate rejects any column exceeding 160.',
    good: 'Mean chi-square hovers right near 69.0 and the tallest bar stays comfortably beneath the orange 160 reference line.',
    watch: 'If any single column pierces 160, the registered test switches from BLOCKED to OUT OF BAND immediately.',
    jump: { id: 'correlation', label: 'Check Temporal & Pair Correlations' }
  },
  'freq-holdout': {
    category: 'Predictive Audit',
    title: '64x70 Residual Heatmap & Public Holdout Predictor',
    what: 'Combines a full-grid residual heatmap (click any cell to jump to that column) with an empirical modal predictor trained on the first 1,000 proofs and evaluated on all remaining proofs.',
    how: 'The holdout predictor memorizes the most frequent symbol in each column from rows 0..999 and attempts to predict later rows. Under uniformity, per-position accuracy should match 1/70 (1.4286%) with 0 whole-word hits.',
    good: 'Heatmap shows balanced pale blue/orange static with no stripes; holdout position rate sits near 1.43% with 0 whole-word matches.',
    watch: 'Vertical or horizontal color bands in the heatmap or elevated holdout accuracy reveal predictable bias in the output stream.',
    jump: { id: 'falsification', label: 'Test Predictor Against Biased Stream' }
  },
  'corr-charts': {
    category: 'Dependence Gate (D₁)',
    title: 'Lag-1 Temporal & Registered Pair Correlations',
    what: 'Tests whether consecutive proofs repeat patterns (lag-1 across all 64 columns) or whether distinct columns move together (32 deterministic SplitMix64 column pairs).',
    how: 'Calculates signed Pearson r for every column lag and pair, checking that |r| stays strictly inside the orange dashed +/-8/sqrt(N) registered band.',
    good: 'All 64 lag-1 bars and 32 pair bars hover randomly near zero, well inside the dashed +/-8/sqrt(N) limits.',
    watch: 'This exact panel caught an early prototype Horner linear-shift bug (-0.34 correlation). Any bar crossing the orange band triggers OUT OF BAND.',
    jump: { id: 'falsification', label: 'Trigger Synthetic Correlation Failure' }
  },
  'corr-detail': {
    category: 'Nonlinear Diagnostics',
    title: 'Relationship Inspector & Joint Residue Contingency Table',
    what: 'Examines the full 2D joint frequency table, scatter plot, and categorical mutual information between any two public variables (witness-witness, lag, or offset-witness).',
    how: 'Because linear Pearson r can miss symmetric nonlinear patterns, the joint heatmap displays raw 2D bin counts across all 70 x 70 residue pairs.',
    good: 'Evenly speckled 2D heatmap and scatter plot with low categorical mutual information consistent with finite-sample sparsity.',
    watch: 'Diagonal stripes, clusters, or empty bands in the 2D heatmap expose joint algebraic relationships invisible to 1D histograms.',
    jump: { id: 'falsification', label: 'Run Joint-Leakage Counterexample' }
  },
  'falsification-controls': {
    category: 'Positive Controls',
    title: 'Synthetic Falsification Controls (Proving the Harness Catches Bugs)',
    what: 'Generates isolated toy streams with deliberate flaws (bias, temporal copy, cross-column copy, nonlinear dependence, duplicate nonces, or joint challenge leakage) without touching the real proof archive.',
    how: 'Select "Uniform-looking joint challenge leakage" at 100% strength and click Run: both C and Z look uniform individually, yet Z - C recovers 100% of synthetic labels and triggers a red HACKED banner.',
    good: 'Proves the evaluation harness is sharp and honest: broken generators fail loudly while the real circuit passes cleanly.',
    watch: 'Notice why 1D histograms alone are never enough: joint-leakage mode stays flat on individual margins while failing label-aware recovery completely.',
    jump: { id: 'academy', label: 'Understand Mutual Information' }
  },
  'academy-theory': {
    category: 'Foundations of Secrecy',
    title: 'Shannon Information Theory & the Withheld Pad Condition',
    what: 'Interactive mini-simulators illustrating the four mathematical pillars behind ITPoK: Prior Entropy H(X), Conditional Entropy H(X | L_N), Mutual Information I(X; L_N), and Guessing Probability 2^-H.',
    how: 'Slide the binary prior, toggle the 64-candidate posterior grid between Independent and Revealing laws, and compare single-guess odds across AES-128, AES-256, the 392.27-bit witness space, and the 999.11-bit canonical credential.',
    good: 'Under an independent observation law, every candidate keeps its exact prior weight and I(X; L_N) = 0 regardless of compute power.',
    watch: 'Keep the distinction clear: passive observation confidentiality (I(X; L_N) = 0) and active forgery soundness (70^-64 blind guess bound) are separate security properties that work together.',
    jump: { id: 'reproduce', label: 'Inspect Verification Profiles' }
  },
  'reproduce-scope': {
    category: 'Scientific Auditability',
    title: 'Independent Reproduction & Verification Scope',
    what: 'Documents the exact registered profile parameters (64 x 70, 50,050 UTF-8 catalog, chi-square <= 160, 32 SplitMix64 pairs, checkpoints at 10K/100K/200K) and links to external peer-review archives.',
    how: 'Download the NDJSON transcript and JSON report from any run in this browser and independently re-verify every number offline using Python (analyze.py and grade.py) or the standalone 2.01 MB Verification Kit.',
    good: 'Browser JS stats and offline Python stats match identically to floating-point precision.',
    watch: 'Remember the epistemic boundary: statistical tests verify empirical uniformity and catch implementation bugs, while mathematical proofs establish the formal withheld-pad theorem.',
    jump: { id: 'test-console', label: 'Back to Automated Test Console' }
  }
};

function createInfoButton(topicKey, labelOverride) {
  const topic = INFO_TOPICS[topicKey];
  if (!topic) return null;
  const btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'info-btn';
  btn.dataset.infoTopic = topicKey;
  btn.textContent = 'i';
  btn.setAttribute('aria-label', labelOverride || `Learn about ${topic.title}`);
  btn.title = `Info: ${topic.title}`;
  return btn;
}

function attachInfoIcons() {
  const targets = [
    ['#its-controls-card .itm-eyebrow', 'test-controls'],
    ['#its-verdict-eyebrow', 'test-verdict'],
    ['.its-progress .itm-eyebrow', 'test-progress'],
    ['#unlimited .section-head h2', 'unlimited-horizon'],
    ['#equiv-chart', 'equivocation-chart', 'prevHeading'],
    ['#sensitivity-chart', 'sensitivity-chart', 'prevHeading'],
    ['#u-compare', 'unicity-calc', 'cardHeading'],
    ['#observe .section-head h2', 'observe-recorder'],
    ['#history-h', 'observe-charts', 'prevHeading'],
    ['#transcript', 'observe-stream', 'cardHeading'],
    ['#histogram', 'freq-histogram', 'cardHeading'],
    ['#chi-chart', 'freq-chi', 'prevHeading'],
    ['#freq-heat', 'freq-holdout', 'cardHeading'],
    ['#lag-chart', 'corr-charts', 'prevHeading'],
    ['#detail-metrics', 'corr-detail', 'cardHeading'],
    ['#falsification .section-head h2', 'falsification-controls'],
    ['#academy .section-head h2', 'academy-theory'],
    ['#reproduce .section-head h2', 'reproduce-scope']
  ];

  for (const [selector, key, mode] of targets) {
    const el = document.querySelector(selector);
    if (!el) continue;
    let host = el;
    if (mode === 'prevHeading') {
      host = el.closest('.card')?.querySelector('h3');
    } else if (mode === 'cardHeading') {
      host = el.closest('.card')?.querySelector('h3');
    }
    if (!host || host.querySelector(`[data-info-topic="${key}"]`)) continue;
    const btn = createInfoButton(key);
    if (btn) host.append(btn);
  }

  // Also add a clear "How This Lab Works" guide button in the Evidence Navigator bar
  const viewbar = document.querySelector('.its-viewbar');
  if (viewbar && !viewbar.querySelector('[data-info-topic="lab-tour"]')) {
    const toggle = viewbar.querySelector('.its-toggle');
    const tourBtn = document.createElement('button');
    tourBtn.type = 'button';
    tourBtn.className = 'info-guide-trigger';
    tourBtn.dataset.infoTopic = 'lab-tour';
    tourBtn.innerHTML = '<span aria-hidden="true">ⓘ</span> How This Lab Works';
    if (toggle) toggle.before(tourBtn);
    else viewbar.append(tourBtn);
  }
}

export function mountInfoGuide() {
  if (document.getElementById('lab-info-dialog')) {
    attachInfoIcons();
    return;
  }

  // Native <dialog> modal following Modern Web Guidance (closedby="any" + Safari fallback)
  const dialog = document.createElement('dialog');
  dialog.id = 'lab-info-dialog';
  dialog.className = 'info-dialog';
  dialog.setAttribute('closedby', 'any');
  dialog.setAttribute('aria-labelledby', 'info-dialog-title');
  dialog.innerHTML = `
    <div class="info-dialog-head">
      <div>
        <span class="info-dialog-cat" id="info-dialog-cat">Lab Guide</span>
        <h1 id="info-dialog-title">Information</h1>
      </div>
      <form method="dialog">
        <button type="submit" class="info-dialog-close" aria-label="Close explanation" autofocus>✕</button>
      </form>
    </div>
    <div class="info-dialog-body">
      <div class="info-block">
        <h2>What this panel shows</h2>
        <p id="info-dialog-what"></p>
      </div>
      <div class="info-block">
        <h2>How it works</h2>
        <p id="info-dialog-how"></p>
      </div>
      <div class="info-watch-grid">
        <div class="info-block info-watch-good">
          <h2>Healthy / Expected</h2>
          <p id="info-dialog-good"></p>
        </div>
        <div class="info-block info-watch-warn">
          <h2>What to watch for</h2>
          <p id="info-dialog-watch"></p>
        </div>
      </div>
    </div>
    <div class="info-dialog-foot">
      <button type="button" class="button" id="info-dialog-jump" hidden>Jump to panel →</button>
      <form method="dialog">
        <button type="submit" class="primary">Got it</button>
      </form>
    </div>
  `;
  document.body.append(dialog);

  // Fallback click-outside dismissal for browsers without closedby="any" (e.g. Safari)
  if (!('closedBy' in HTMLDialogElement.prototype)) {
    const outside = (e) => {
      const r = dialog.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    let pressedOutside = false;
    dialog.addEventListener('pointerdown', (e) => { pressedOutside = outside(e); });
    dialog.addEventListener('pointerup', (e) => { if (pressedOutside && outside(e)) dialog.close(); });
  }

  let currentJumpId = null;
  const jumpBtn = dialog.querySelector('#info-dialog-jump');
  jumpBtn.addEventListener('click', () => {
    const targetId = currentJumpId;
    dialog.close();
    if (!targetId) return;
    if (targetId === 'test-console') {
      document.getElementById('test-console')?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    } else {
      window.dispatchEvent(new CustomEvent('itpok:navigate-section', { detail: { id: targetId, scroll: true } }));
    }
  });

  function openTopic(key) {
    const topic = INFO_TOPICS[key];
    if (!topic) return;
    dialog.querySelector('#info-dialog-cat').textContent = topic.category;
    dialog.querySelector('#info-dialog-title').textContent = topic.title;
    dialog.querySelector('#info-dialog-what').textContent = topic.what;
    dialog.querySelector('#info-dialog-how').textContent = topic.how;
    dialog.querySelector('#info-dialog-good').textContent = topic.good;
    dialog.querySelector('#info-dialog-watch').textContent = topic.watch;
    if (topic.jump) {
      currentJumpId = topic.jump.id;
      jumpBtn.textContent = topic.jump.label + ' →';
      jumpBtn.hidden = false;
    } else {
      currentJumpId = null;
      jumpBtn.hidden = true;
    }
    if (typeof dialog.showModal === 'function') {
      if (!dialog.open) dialog.showModal();
    } else {
      dialog.setAttribute('open', '');
    }
  }

  document.addEventListener('click', (e) => {
    const trigger = e.target.closest('[data-info-topic]');
    if (!trigger) return;
    e.preventDefault();
    openTopic(trigger.dataset.infoTopic);
  });

  attachInfoIcons();
  // Re-attach once suite.mjs finishes dynamically mounting #test-console
  const consoleRoot = document.querySelector('[data-itpok-suite]');
  if (consoleRoot) {
    const mo = new MutationObserver(() => attachInfoIcons());
    mo.observe(consoleRoot, { childList: true, subtree: true });
    setTimeout(() => attachInfoIcons(), 250);
  }
}

if (typeof document !== 'undefined') {
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mountInfoGuide, { once: true });
  else mountInfoGuide();
}
