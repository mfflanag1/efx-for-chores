# Reproducing the results

[Research map](research/README.md) · [Release files](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12) · [Archive checksums](RELEASE_SHA256SUMS)

## From a checkout

Use Python 3.10 or later with assertions enabled. Many certificate checks compile C++17 with `c++`. PDF rebuilds need TeX Live. The thirteen-chore note also uses Pandoc. Run the checksums first, since some scripts create files alongside their inputs.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B research/fourteen/reserve/test.py
python3 -B research/thirteen/check.py
python3 -B research/sevenplus/test_flow.py
python3 -B research/fourteen/next15.py
~~~

The last command checks two examples. It does not enumerate all fifteen-chore instances. On Linux, `sha256sum -c SHA256SUMS` is equivalent to the first command.

For the original two-type paper, follow [its build and check instructions](TWO_TYPES.md). For the additional papers, run `sh build.sh` in the relevant paper directory or `python3 -B build.py` in [thirteen](research/thirteen/). The matching and residue notes are in [repair](research/repair/) and [sevenplus](research/sevenplus/).

### Run the five-agent constructor

The first replay generates the binary tables, checks their hashes and verifies assignments. Use a writable checkout.

~~~sh
cd research/five_paper
python3 -B check_revision.py
python3 -B supplement/five_unrestricted/replay.py
cd supplement/five_unrestricted
python3 -B - <<'PY'
from five import allocate
masks = list(range(32)) * 3
bundles = allocate('17/5', masks)
assert sorted(item for bundle in bundles for item in bundle) == list(range(len(masks)))
print(bundles)
PY
~~~

Each mask is a five-bit integer. Bit $i$ is set when agent $i$ sees that chore as cheap. The five lists contain zero-based item indices. See the [paper package](research/five_paper/README.md) for the longer regeneration command and the [supplement](research/five_paper/supplement/five_unrestricted/README.md) for the separate personalized construction and its hypotheses.

## Download proof data by result

The Git tree includes the manuscripts, selected code, review notes and small data files. Use a fresh directory for each ZIP. The three-type constructors, large finite checks and nested replays expect the tables and paths in their own archives. If you download all nine files, run `shasum -a 256 -c SHA256SUMS` in the download directory using the [release manifest](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/SHA256SUMS). It is identical to `RELEASE_SHA256SUMS` in Git. The checkout has its own separate `SHA256SUMS`.

| Archive | Contents |
|---|---|
| [efx-fourteen.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/efx-fourteen.zip) | Six-agent result through fourteen residual chores, including nested thirteen-chore, residue, matching and finite-test packages. |
| [efx-five-agents-paper.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/efx-five-agents-paper.zip) | Standalone five-agent manuscript, constructor, revision checks and proof supplement. |
| [efx-finite-test.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/efx-finite-test.zip) | Witness bounds, price compression and six-agent mask counts. |
| [efx-reserves.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/efx-reserves.zip) | Ordered reserves and decidability at fixed population. |
| [efx-extensions.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/efx-extensions.zip) | Earlier proof notes, compatibility tests, three-type constructors with their tables, zero costs and historical four-agent materials. Use the [four-agent repository](https://github.com/mfflanag1/four-agent-efx) for the standalone paper. |
| [five-agent-results.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/five-agent-results.zip) | Earlier five-agent cases, including repeated rows and sparse inventories. |
| [six-four-rows.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/six-four-rows.zip) | Six agents with at most four distinct rows and reductions to these cases. |
| [six-hall.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/six-hall.zip) | Cheap-neighbor deficiency checks and tables, including `six_agents/struct/k2/w`. |
| [six-reserves.zip](https://github.com/mfflanag1/efx-for-chores/releases/download/research-2026-12-12/six-reserves.zip) | Six-agent sufficient inventories and ordered constructions. |

### Replay the fourteen-chore result

In a writable download directory, run

~~~sh
unzip -q efx-fourteen.zip
cd efx-fourteen
python3 -B fourteen/replay.py --pdf
~~~

This checks the payload, recorded reports and computations for this step. It also checks the integrity of the earlier ZIP. To run earlier computations, extract that ZIP separately from the current directory.

~~~sh
unzip -q thirteen/output/efx-thirteen.zip
cd efx-thirteen
python3 -B thirteen/replay.py --pdf -j 4
~~~

The short replay checks selected earlier calculations. See the extracted `thirteen/README.md` for `--full`. Earlier layers have separate instructions. Omit `--pdf` to skip typesetting. Byte-identical PDFs can depend on the TeX installation.

## Provenance

These files preserve stages of a research project. Older notes and intermediate checks may describe questions resolved in subsequent papers. Use the [research map](research/README.md) to locate the current statements. In the distributed finite-test log, a machine-specific data directory was replaced by a relative path. The corresponding archive checksums and nested verification references were updated. The manuscripts and mathematical inputs are unchanged. The Git copy of the six-agent deficiency guide links its largest table to the release.
