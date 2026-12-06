# Install and deploy the interactive laboratory

## Scope

This is a source overlay, not a replacement Git repository or a Wasmer server image. Extract it into a temporary directory. The payload contains a replacement root research entry page, a replacement `/lab/` interface, public analysis scripts, tests and a replacement repository `README.md`. It intentionally omits the private source, mint, root, mask, credentials, native binary and WASM binary. The existing static host configuration is not changed. No deploy or Git push has been performed.

## 1. Preserve the current release

From a clean checkout, inspect `git status`, create a branch and retain the original argument and README. Example (adjust paths for the actual checkout):

```bash
git switch -c interactive-lab-passplus
mkdir -p web/public/previous
cp web/public/index.html web/public/previous/index.html
cp README.md docs/README-before-interactive-lab.md
# Preserve other historical pages or relative assets as needed.
# Verify the existing recorder binary is present:
ls -l wasm/observe.wasm web/public/observe.wasm
cmp wasm/observe.wasm web/public/observe.wasm
```

If the previous page has relative asset links, archive the complete original static tree outside the overlay or retain the original file at the same directory level under a different filename. The new landing page is a concise research entry point rather than a verbatim reproduction of the old essay. Its research links remain intact.

## 2. Apply the overlay

The ZIP paths start at the repository root. After extracting to a temporary directory, copy the files into the checkout without deleting unrelated files:

```bash
# Example; set OVERLAY to the directory containing this README.
OVERLAY=/absolute/path/to/extracted/itpok-passplus-dropin
cp "$OVERLAY/README.md" README.md
cp "$OVERLAY/cli.mjs" cli.mjs
mkdir -p web/public/lab tools docs tests
cp "$OVERLAY/web/public/index.html" web/public/index.html
cp -R "$OVERLAY/web/public/lab/." web/public/lab/
cp "$OVERLAY/tools/analyze_public.py" tools/
cp "$OVERLAY/docs/"*.md docs/
cp "$OVERLAY/tests/public-observer.test.mjs" tests/
cp "$OVERLAY/tests/browser_smoke.py" tests/
chmod +x cli.mjs tools/analyze_public.py
```

Do not replace `wasm/observe.wasm`, `web/public/observe.wasm`, existing Wasmer manifests, native binaries, original analyzer/grader, notebook or historical logs with an unrelated version. No npm bundling is needed. The lab's relative asset URLs are resolved under `/lab/`; the recorder is fetched from `../observe.wasm`, which is `/observe.wasm` on the intended deployment.

## 3. Run locally

```bash
python3 -m http.server 8000 --directory web/public
```

Visit `http://localhost:8000/lab/`. Verify that the 19-row sample is loaded as an archive, not a live run. Test the model slider, custom large integer and infinity limit, use actual N, export, histogram selectors, matrix and synthetic experiments. Import the shipped production-format archive after selecting the correct profile. Check the result independently with `tools/analyze_public.py`.

Select the current 30/30/12 profile, click Inspect WASM exports and confirm the module exposes `memory`, `reset`, `add`, `line_count`, `log_ptr`, `log_len`. Start the recorder, then add a small batch only if its documented fixed range has not been reserved. Inspect the first/last tau and reported verdict. The existing fixed-start module cannot issue globally fresh timestamps across all browsers. The UI intentionally refuses to restart an overlapping local reserved range. Do not clear the ledger to evade the constraint. A true fresh-range circuit adapter belongs in the separate private build effort.

## 4. Verify statistics and source

```bash
node --test tests/public-observer.test.mjs
python3 tools/analyze_public.py web/public/lab/data/supplied-excerpt.ndjson --profile legacy
node --check web/public/lab/app.js
node --check web/public/lab/worker.mjs
node --check cli.mjs
```

The reference UI uses a local, centralized stylesheet. The Pass+ public page was inspected through its published text and visible ID3 panel; the canonical stylesheet and exact font files could not be retrieved in the build environment. This implementation therefore reproduces the visible card, typography, color, border and control conventions, not a claimed pixel-identical CSS extraction. Edit `:root` in `web/public/lab/assets/theme.css` to align with the canonical brand tokens if you have those in your source repository. No font redistribution is necessary.

## 5. Deploy with the existing Wasmer workflow

Use the established project command and authentication (for example the existing CI or `wasmer deploy` if that is the documented workflow for this checkout). No manifest or server assumption is introduced by this ZIP. If the service does not map `/lab/` to its index, retain the existing routing rule or configure that route. Serve `.js` and `.mjs` with a JavaScript MIME type, `.wasm` as `application/wasm`, and the sample NDJSON as text or `application/x-ndjson`. The static page uses ES modules, a dedicated module Worker, SVG and IndexedDB. For a restrictive content security policy, allow same-origin scripts, styles, workers and fetches. Inline style attributes currently support small layout overrides; if your CSP disallows them, convert those attributes to classes before deployment rather than weakening an existing policy indiscriminately. Do not expose private source directories or enrollment files in the public asset tree.

## 6. Production smoke test

```bash
curl -I https://itpok-observation-lab.wasmer.app/
curl -I https://itpok-observation-lab.wasmer.app/lab/
curl -I https://itpok-observation-lab.wasmer.app/lab/app.js
curl -I https://itpok-observation-lab.wasmer.app/lab/core.mjs
curl -I https://itpok-observation-lab.wasmer.app/lab/worker.mjs
curl -I https://itpok-observation-lab.wasmer.app/observe.wasm
```

In a normal browser, check that the actual worker is instantiated, inspect its console, and verify a sample archive import, a successful export, the missing-WASM failure path in a staging copy, the actual recorder ABI, non-overlapping local reservations and a rejected replay after refresh. Use the registered 10,000/100,000/200,000 checkpoints only when sufficient new timestamps and compatible recorder capacity are available. Verify the deployed report against the independent Python analyzer. An out-of-band correlation must appear as a departure, not a false passing security claim.

## 7. Review and publish

```bash
git status --short
git diff --stat
git diff -- README.md web/public/index.html web/public/lab/index.html
# Review newly added files and verify no private or generated circuit material was staged.
git add README.md cli.mjs web/public/index.html web/public/lab tools/analyze_public.py docs tests/public-observer.test.mjs tests/browser_smoke.py
git diff --cached --stat
git commit -m "Add interactive Shannon observation laboratory and public evaluator"
# Push your reviewed branch using your normal repository process.
```

Do not run an unconditional `git push main` or deployment from this ZIP. The user controls review, release and rollback. Restore the original static tree or previous deployment version to roll back; nonce reservations are not rolled back with a UI release.
