# EFX for six agents and sixteen chores

[Research note](output/pdf/efx-sixteen.pdf) · [Proof inputs](MAIN.md) · [Verification scope](CHECKS.md) · [Research record](PLAN.md)

For additive costs from a common pair of positive values, six agents admit a complete EFX allocation whenever at most sixteen occurrences remain after deferring those cheap to at least five agents. This includes every instance with at most sixteen chores. The arbitrary-population theorem assumes $n\ge4$, $2n+4$ chores, at most $n+5$ cheap to anyone, and strictly more cheap neighbors than members in every nonempty agent set.

* [Thirteen nonempty occurrences](THIRTEEN.md) uses a hand proof on the reduced class. The [numerical check](audit.py) recovers the two exceptional component configurations.
* [Eleven or twelve](PROJECT.md) uses a separation lemma for any population and a five-domain certificate for the six-agent application.
* [The arbitrary-population result](SPARSE.md) uses the new six-agent result only for $n=6$. For $n\ge7$ the proof is by matching and counting alone.

These statements are local research results pending independent review. The proofs concern EFX, without a Pareto guarantee. No submission or public release accompanies this package.

## Replay

Keep all sibling directories in the extraction. In `degree2` run

~~~sh
python3 -B replay.py
~~~

Python 3.10 or later with the standard library including lzma, and a C++17 compiler named `c++` or selected with `CXX` suffice. The script validates SHA256 digests, compiles the separate verifier, tests seven damaged streams, verifies the complete certificate, runs the component and restoration tests and rechecks all digests.

~~~sh
python3 -B replay.py --generate --pdf
~~~

The optional flags rerun the proposal search and rebuild the typeset note. The search compares the decompressed witness and full trace byte for byte. The PDF requires Pandoc and pdfLaTeX with newtx, microtype and needspace. The recorded toolchain is CPython 3.13.5, Apple Clang and TeX Live 2026. Different typesetting tools may produce a different PDF digest. Run on a writable copy.

The package contains selected preceding proofs to make dependencies visible. Replaying it checks the new work only. See also the [earlier project release](https://github.com/mfflanag1/efx-for-chores/releases/tag/research-2026-12-12). The source text of the new note is in the five Markdown files used by `build.py`.

## Witness format

`words.xz` expands to lines giving a positive decimal run length and an owner word over zero-based agent digits, or Q. Runs never cross a domain boundary. The order is $(3,7),(4,8),(4,9),(5,9),(5,10)$, then lexicographic order of the retained mask lists of Section 3. Empty masks follow the positive masks. Each position of the word gives one occurrence's owner. Q requires two qualifying agents in the proper-subset test of Section 3 and the extra label check at four agents. The checker prints the twelve Q profiles. The restoration tests read these from the verification transcript.

A word reused from the previous profile is subject to all the same checks. The verifier uses a lexicographic successor and direct subset counting. The proposal search uses recursion and bitsets. All arithmetic and verdict checks are active with compiler optimizations enabled.
