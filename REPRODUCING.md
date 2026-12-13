# Reproducing the results

[Research map](research/README.md) · [Release `research-2026-12-13`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13) · [Release `research-2026-12-12`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12) · [Release checksums](RELEASE_SHA256SUMS)

## Standalone preprints (recommended entry points)

Each major standalone preprint has its own repository, deterministic PDF build, SHA-256 manifest, and self-contained verification supplement:

| Preprint | Repository & release | Quick verification command |
|---|---|---|
| Four agents (personalized) | [`mfflanag1/four-agent-efx`](https://github.com/mfflanag1/four-agent-efx) ([`v1.0`](https://github.com/mfflanag1/four-agent-efx/releases/tag/v1.0)) | `python3 -B supplement/replay.py --regenerate` |
| Five agents (common pair, arbitrary $m$) | [`mfflanag1/five-agent-efx`](https://github.com/mfflanag1/five-agent-efx) ([`v1.0`](https://github.com/mfflanag1/five-agent-efx/releases/tag/v1.0)) | `python3 -B check_revision.py && python3 -B supplement/five_unrestricted/replay.py --all --regenerate` |
| Arbitrary $n \ge 4$, $m \le 2n + 4$ (Theorem P & Prop. Q) | [`mfflanag1/efx-four-extra-chores`](https://github.com/mfflanag1/efx-four-extra-chores) ([`v1.0`](https://github.com/mfflanag1/efx-four-extra-chores/releases/tag/v1.0)) | `python3 -B supplement/replay.py --all` |

## Quick checks from a checkout of this repository

Use Python 3.10 or later with assertions enabled. Run checksums first, since some scripts write auxiliary files alongside their inputs:

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B research/fourteen/reserve/test.py
python3 -B research/reach/boundary.py
python3 -B research/thirteen/check.py
python3 -B research/sevenplus/test_flow.py
python3 -B research/fourteen/next15.py
~~~

On Linux, `sha256sum -c SHA256SUMS` is equivalent to the first command. For the original two-type paper at the repository root, follow [TWO_TYPES.md](TWO_TYPES.md).

## Supporting archives in release `research-2026-12-13`

Use a fresh writable directory for each ZIP. Verify downloads against [`SHA256SUMS`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/SHA256SUMS) (identical to `RELEASE_SHA256SUMS` in Git):

| Archive | Contents | Clean replay command |
|---|---|---|
| [`efx-lines.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-lines.zip) | **Theorem AC** (pure hand proof, audited SOUND): $m = 2n+s$, $1\le s\le n$, $\lambda \ge s$, all visible counts, polynomial-time constructor, 9,446 sampled profiles. | `unzip -q efx-lines.zip && cd efx-lines/lines && python3 -B replay.py` |
| [`efx-reach.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-reach.zip) | **Theorem AQ** + hand-proof **Theorem AP** (both audited SOUND): $n \ge 6$, $5\le s\le n$, $\lambda \ge s-3$, $j \le 2$, scalable overload projection, transfer census, 5,443 sampled profiles. Note: `efx-bend.pdf` is bundled inside this archive strictly for Sections 14–16 (Theorem AP); Sections 1–13 (Theorem AO) are held back pending repair. | `unzip -q efx-reach.zip && cd efx-reach/reach && python3 -B replay.py` |
| [`efx-sixteen.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13/efx-sixteen.zip) | Historical six-agent **Theorem K** (16 remaining chores; 15,835,786 certified records in `words.xz` and C++17 verifier) and **Theorem L**, with nested earlier six-agent dependencies. Superseded at $n = 6, m \le 16$ by standalone Theorem P in `mfflanag1/efx-four-extra-chores`. | `unzip -q efx-sixteen.zip && cd efx-sixteen/degree2 && python3 -B replay.py` |

## Preserved archives in release `research-2026-12-12`

All nine original archives from [`research-2026-12-12`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12) remain intact and untouched at their original tag and URLs:

- `efx-fourteen.zip` — Six-agent proof sequence through fourteen residual chores (with nested `thirteen`, `sevenplus`, `repair`, and `frequent` archives).
- `efx-five-agents-paper.zip` — Historical 12 December twelve-page five-agent package (superseded by Preprint 1 `v1.0` in [`mfflanag1/five-agent-efx`](https://github.com/mfflanag1/five-agent-efx)).
- `efx-finite-test.zip`, `efx-reserves.zip` — Arbitrary-population witness bounds, price compression, and ordered reserves.
- `efx-extensions.zip`, `five-agent-results.zip`, `six-four-rows.zip`, `six-hall.zip`, `six-reserves.zip` — Historical intermediate studies, three-type constructors, zero-cost extensions, and six-agent structural tables.

## Provenance

This repository preserves historical research stages alongside updated links to standalone preprints. In the Git copies of `research/reach/README.md` and `research/degree2/*.md`, references to files omitted from Git (`efx-bend.pdf`, `words.xz`, and nested sibling notes inside `efx-sixteen.zip`) point directly to the corresponding unmodified release ZIPs. All release ZIPs retain their exact verified archive bytes.
