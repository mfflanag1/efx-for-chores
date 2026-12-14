# Reproducing the results

[Research map](research/README.md) · [Latest release (`research-2026-12-13-r2`)](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13-r2) · [Release `research-2026-12-13`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13) · [Release `research-2026-12-12`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12) · [Release checksums](RELEASE_SHA256SUMS)

## Standalone preprints (recommended entry points)

Each standalone preprint has its own repository, deterministic PDF build, SHA-256 manifest, and self-contained verification supplement:

| Preprint | Repository & release | Quick verification command |
|---|---|---|
| Four agents (personalized) | [`mfflanag1/four-agent-efx`](https://github.com/mfflanag1/four-agent-efx) ([`v1.0`](https://github.com/mfflanag1/four-agent-efx/releases/tag/v1.0)) | `python3 -B supplement/replay.py --regenerate` |
| Five agents (common pair, arbitrary $m$) | [`mfflanag1/five-agent-efx`](https://github.com/mfflanag1/five-agent-efx) ([`v1.0`](https://github.com/mfflanag1/five-agent-efx/releases/tag/v1.0)) | `python3 -B check_revision.py && python3 -B supplement/five_unrestricted/replay.py --all --regenerate` |
| Arbitrary $n \ge 4$, $m \le 2n + 4$ (Theorem P & Prop. Q) | [`mfflanag1/efx-four-extra-chores`](https://github.com/mfflanag1/efx-four-extra-chores) ([`v1.0`](https://github.com/mfflanag1/efx-four-extra-chores/releases/tag/v1.0)) | `python3 -B supplement/replay.py --all` |
| Arbitrary $n$, $\lambda \ge s - 1$, all visible counts (Theorem AH, pure hand proof) | [`mfflanag1/efx-parity-surplus`](https://github.com/mfflanag1/efx-parity-surplus) ([`v1.0`](https://github.com/mfflanag1/efx-parity-surplus/releases/tag/v1.0)) | `python3 -B supplement/replay.py --all` |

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

## Repaired supporting archives in release `research-2026-12-13-r2`

Use a fresh writable directory for each ZIP. Verify downloads against [`SHA256SUMS`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13-r2/SHA256SUMS) (identical to `RELEASE_SHA256SUMS` in Git):

| Archive | Contents | Clean replay command |
|---|---|---|
| [`efx-canopy.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13-r2/efx-canopy.zip) | Repaired **Theorem AG** ($\lambda \ge s - 1$, $0 \le j \le s - 2$, pure hand proof; three-case $j=1, \lambda \ge s$ repair verified across all 229,814 3- and 4-agent multisets). | `unzip -q efx-canopy.zip && cd efx-canopy/canopy && python3 -B replay.py` |
| [`efx-parity.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13-r2/efx-parity.zip) | Repaired **Theorem AH** ($\lambda \ge s - 1$, all visible counts, pure hand proof; fixed-triple visibility & AG §15 repairs). See also standalone [`mfflanag1/efx-parity-surplus`](https://github.com/mfflanag1/efx-parity-surplus). | `unzip -q efx-parity.zip && cd efx-parity/parity && python3 -B replay.py` |
| [`efx-orbit.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13-r2/efx-orbit.zip) | Repaired **Theorem AI** ($\lambda \ge s - 2$, $j \ge s$; local-index repair in `two()` verified across all 15 labellings $\times$ 17 prices). | `unzip -q efx-orbit.zip && cd efx-orbit/orbit && python3 -B replay.py` |
| [`efx-arc.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13-r2/efx-arc.zip) | Repaired **Theorems AJ & AK** ($j = s - 1, \lambda \ge s - 2$; 5-agent 16-item return; six-agent corollary). | `unzip -q efx-arc.zip && cd efx-arc/arc && python3 -B replay.py` |
| [`efx-hinge.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13-r2/efx-hinge.zip) | Repaired **Theorems AL, AM, & AN** ($j = s - 2, \lambda \ge s - 2$; validated `template=` support in `wide.py`; $n=6, m=19, L=14, \lambda \ge 5$). | `unzip -q efx-hinge.zip && cd efx-hinge/hinge && python3 -B replay.py` |
| [`efx-bend.zip`](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-13-r2/efx-bend.zip) | Repaired **Theorems AO & AP** (six agents at all visible counts for $(17, \lambda \ge 3)$ and $(18, \lambda \ge 4)$, plus hand-proof AP; repaired `TWO.md:13`, `SECOND.md:10`, and inherited `ai.py`/`ag.py`/`ah.py`). | `unzip -q efx-bend.zip && cd efx-bend/bend && python3 -B replay.py` |

## Preserved earlier releases

- **[`research-2026-12-13`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-13):** `efx-lines.zip` (Theorem AC), `efx-reach.zip` (Theorem AQ + AP), `efx-sixteen.zip` (historical Theorem K & L), and `SHA256SUMS`.
- **[`research-2026-12-12`](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12):** All nine original archives (`efx-fourteen.zip`, `efx-five-agents-paper.zip`, `efx-finite-test.zip`, `efx-reserves.zip`, `efx-extensions.zip`, `five-agent-results.zip`, `six-four-rows.zip`, `six-hall.zip`, `six-reserves.zip`, and `SHA256SUMS`).

## Provenance

This repository preserves every prior release tag intact alongside repaired successors. In the Git copies under `research/`, references to large data files or bundled predecessor PDFs omitted from Git point directly to the unmodified release ZIPs. All release ZIPs retain their exact verified archive bytes.
