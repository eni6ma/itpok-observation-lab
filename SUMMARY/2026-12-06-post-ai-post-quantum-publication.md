# Post-AI / Post-Quantum Authentication white paper publication

Date: 2026-12-06

The same PDF bytes are public on both hosts. MD5 `457417ce7845ddfe2a9155434c99cdcf`. Size 82966 bytes. SHA-256 `0251f66d886440700101a57745d249f34a3b3693f61bd0f87443855a13dd88fc`. Source path: `/Users/rosario/work/itpok-observation-lab/ENI6MA_Rosario_Wang_Public_White_Paper.pdf`. Narrative source: `/Users/rosario/work/itpok-observation-lab/ENI6MA_Rosario_Wang_Post_AI_Post_Quantum_Authentication.md`. The PDF was not stamped.

## Authors (ITPOK six)

1. Rosario, Frank Dylan — ORCID `0009-0008-2740-6840` — affiliation `ENI6MA and Rosario Cybernetics` (Zenodo)
2. Wang, Lin Grant — same affiliation
3. Sulea, Octavia — same affiliation
4. Perez, Francisco — same affiliation
5. Elgamal, Taher — same affiliation
6. Root, Lucas — same affiliation

Figshare byline uses given-name-first form (`Frank Dylan Rosario`, …). Zenodo uses family-name-first creators with affiliation on every creator.

## Figshare

- Article id: `35235634`
- Public license: CC BY 4.0 (license id 1)
- Concept DOI: `10.6084/m9.figshare.35235634`
- Version DOI: `10.6084/m9.figshare.35235634.v1`
- Public URL: https://figshare.com/articles/preprint/Beyond_Computational_Hardness_Why_Artificial_Intelligence_Cannot_Discover_Information_That_Does_Not_Exist_in_the_Channel/35235634
- Public record (v3 items): preprint, six authors, ORCID `0009-0008-2740-6840` on Frank Dylan Rosario only, file checksum equal to the source MD5
- Job slug: `preprint-20261206-post-ai-post-quantum-auth`
- Status: `/Users/rosario/work/FIGSHARE-HARNESS/jobs/preprint-20261206-post-ai-post-quantum-auth/STATUS.md`

`./figshare.sh draft --allow-write` stopped before creating a v2 article. The exact error was:

`POST https://api.figshare.com/v2/account/articles returned HTTP 400: {"message": " is missing", "code": "BadRequest"}`

The private item was then created with `POST https://api.figshare.com/v3/account/items`. The original PDF was uploaded on that item. The account-owner auto-author was removed so the public author list is the ITPOK six. Publication used `POST https://api.figshare.com/v2/account/articles/35235634/publish`. The public v3 item shows license name CC BY 4.0.

## Zenodo

- Deposition and record id: `24906268`
- Concept DOI: `10.5281/zenodo.24906267`
- Record DOI: `10.5281/zenodo.24906268`
- Public license: `cc-by-nc-4.0`
- Public URL: https://zenodo.org/records/24906268
- API: https://zenodo.org/api/records/24906268
- `metadata.doi` was not set to the Figshare DOI. Zenodo reserved and registered `10.5281/zenodo.24906268`.
- `related_identifiers` includes `isIdenticalTo` / `doi` / `10.6084/m9.figshare.35235634.v1`, `cites` for ITPOK `10.5281/zenodo.24693000` and Shannon `10.1002/j.1538-7305.1949.tb00928.x`, and `isSupplementedBy` for https://github.com/eni6ma/itpok-observation-proof and https://itpok-observation-lab.wasmer.app.
- One file, checksum `md5:457417ce7845ddfe2a9155434c99cdcf`, six creators with affiliation `ENI6MA and Rosario Cybernetics`, ORCID only on Rosario, Frank Dylan.

Deposit and publish ran through `tools/zenodo.sh` with `--production --allow-write`. Publish used `--id 24906268 --confirm-publish 24906268`.

## Paths

- Figshare answers: `/Users/rosario/work/FIGSHARE-HARNESS/jobs/preprint-20261206-post-ai-post-quantum-auth/answers.yaml`
- Figshare status: `/Users/rosario/work/FIGSHARE-HARNESS/jobs/preprint-20261206-post-ai-post-quantum-auth/STATUS.md`
- Zenodo payload: `/Users/rosario/work/BOOK-PUBLISH/_ZENODO-WHITE-PAPERS-2026-11-05/papers/post-ai-post-quantum-auth-20261206/metadata/zenodo-deposit.json`
- Zenodo draft record: `/Users/rosario/work/BOOK-PUBLISH/_ZENODO-WHITE-PAPERS-2026-11-05/tools/zenodo/out/deposit-24906268.json`
- Zenodo publish record: `/Users/rosario/work/BOOK-PUBLISH/_ZENODO-WHITE-PAPERS-2026-11-05/tools/zenodo/out/publish-production-24906268.json`
- Workspace SUMMARY copy: `/Users/rosario/work/SUMMARY/2026-12-06-post-ai-post-quantum-publication.md`

## Re-run notes

1. Confirm PDF MD5 `457417ce7845ddfe2a9155434c99cdcf`.
2. Figshare: follow `FIGSHARE-HARNESS/START.md` with slug `preprint-20261206-post-ai-post-quantum-auth`. If v2 create returns HTTP 400 (` is missing`), use v3 `POST /account/items` + upload + `POST /v2/account/articles/<id>/publish`.
3. Zenodo: deposit from `papers/post-ai-post-quantum-auth-20261206/metadata/zenodo-deposit.json` with `--file` pointing at the same PDF, then `--confirm-publish <id>` after Figshare version DOI exists for `isIdenticalTo`.
