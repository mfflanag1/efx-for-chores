# EFX for Five Agents with Bi-Valued Chores

[Standalone paper](output/pdf/efx-five-agents.pdf) · [LaTeX](manuscript.tex) · [Allocator and proof guide](supplement/five_unrestricted/README.md)

Research draft by Maxwell Flanagan, 12 December 2026. The twelve-page paper at the root of this package is the current manuscript. The earlier eight-page manuscript inside the supplement is retained for the historical SHA-256 bindings. Its review reports apply to that version. No specialist review, formal certification, priority decision or submission is implied.

## Results and limits

Theorem 1 establishes complete EFX for five additive agents, arbitrary chore counts and any common positive pair. Theorem 2 treats the residual inventory after setting aside chores cheap to four or more agents. If all pairs of agents disagree on at least two residual chores, the proof gives a core of at most sixteen chores and disjoint batches. The same assignment works for every subcollection of the batches retained alongside the core and every vector of independent low costs in [0,1/2], with high costs normalized to one. Restoring the set-aside chores may require price-dependent reassignment. No Pareto guarantee is made.

New arguments relative to the historical supplement include the exact characterization of protection, both extremal cases of the size bounds, the count of maximal seeds and the subcollection guarantee. The checked tables, original review bindings, witness generators, verifier implementations, constructor and reference logs in the supplement are unchanged.

## Verify and rebuild

Keep the folder structure intact. In a writable extraction at this README, run

    shasum -a 256 -c SHA256SUMS
    python3 -B check_revision.py
    python3 -B supplement/five_unrestricted/replay.py --all --regenerate
    sh build.sh

Use sha256sum instead of shasum if available, omitting the "-a 256" option. The root SHA256SUMS accompanies the packaged ZIP. The local extracted supplement retains a second manifest. The full proof replay uses Python 3.10+, C++17 and a Unix-like environment with symbolic links. Allow about 1.2 GB of free space. Rebuilding the manuscript uses pdfLaTeX with New TX, microtype, TikZ and the standard packages listed in its source. The reference PDF uses TeX Live 2026. The proof checks need no TeX installation.

- [Revision checks](REVISION.log) compare the tree and strict Hall descriptions with both complete length-eight domains. They also check the direct record, the two transition lengths and the five-item obstruction at ratio three.
- [Clean replay](CLEAN_REPLAY.log) compares results of the full regeneration with the historical checks. The proof rests on the finite lemmas and analytic arguments, independent of stress-test coverage.
- [Separated tables](supplement/five_unrestricted/review/verified.log) and [repeated-row classes](supplement/five_agent_2111/review/verified.log) document the two computational lemmas. [Independent code for separated rows](supplement/five_unrestricted/review/audit.cpp) and [independent code for repeated rows](supplement/five_agent_2111/review/support.cpp) are included.
- [Construction tests](supplement/five_unrestricted/challenge/ALLOCATOR.md) cover the labelled allocator. The allocator returns the five bundles. The residual decomposition is used internally.

The supplement is the unchanged extraction of the earlier proof archive with SHA-256 1ff33237e05da4e37b310e2d192774eb55f1367e68b700f187975989655a6b7d. Read the current paper for the revised theorem statements, section numbers and proof. All reproduction commands run locally.
