# EFX for five agents with bi-valued chores

[Eight-page working draft](output/pdf/efx-five-agents.pdf) · [Source](manuscript.tex) · 12 December 2026

**Theorem 1.** For five additive agents, any finite inventory and any common positive cost pair, a complete EFX allocation exists. All five cost rows may differ. The result is computer-assisted. The labelled construction uses linear arithmetic time in the number of explicitly listed chores with the finite tables fixed.

**Theorem 2.** Remove the chores cheap for at least four agents. If every pair of agents disagrees on at least two of the remaining chores, the reduced instance has one allocation valid simultaneously for all independent low prices in [0, 1/2] after normalizing each high price to one. Every removal counts, including a free chore. Restoring the removed items can require prices. The unrestricted personalized problem lies outside the theorem.

The main proof uses neither the previous bounded census nor a claim about how well a random search performs. Sections 6–7 incorporate the repeated-row proof. The data folder five_agent_2111 supplies its unchanged tables, independent verifier and labelled constructor. Earlier status statements in those historical review files apply to the earlier task only.

## Reproduce

Extract the archive with both sibling folders intact. From five_unrestricted run

    python3 -B replay.py
    python3 -B replay.py --all --regenerate
    sh build.sh

The first command generates missing binary tables, checks their SHA-256 digests, reconstructs the finite domains, verifies the assignments and checks both proofs of close-row coverage. The second also regenerates the domains and terminal witnesses, exercises rejection paths and runs labelled stress tests. Regeneration compares temporary files before installing missing tables and will not silently replace a changed file. Both commands need Python 3.10+ and a C++17 compiler (c++ or CXX). Use an ASCII-compatible Unix environment with symbolic links for the full negative controls. Allow 1.2 GB of free space. The initial binary tables use 465,344,400 bytes. A second full regeneration alongside existing tables uses an additional temporary copy. The PDF build uses pdfLaTeX, New TX fonts, amsmath, amsthm, microtype, booktabs, fancyhdr, geometry, xcolor and hyperref. The local reference build used TeX Live 2026.

If the binary files already exist and you want to check them without invoking the search, run

    c++ -O3 -std=c++17 review/audit.cpp -o audit
    ./audit .
    python3 -B ../five_agent_2111/verify.py
    c++ -O3 -std=c++17 ../five_agent_2111/review/support.cpp -o support
    ./support ../five_agent_2111/projected.txt ../five_agent_2111/direct.txt

The search is a witness finder. No conclusion relies on an unsuccessful search.

## Construct an allocation

After the first replay, run the following inside five_unrestricted.

    from five import allocate, personalized
    from fractions import Fraction
    z = allocate('17/5', list(range(32))*3)
    w = personalized([0, Fraction(1,3), 0, Fraction(1,2), Fraction(1,5)],
                     [1]*12 + [6,10,18])

Each input entry is a five-bit integer from 0 through 31. Bit i is one exactly when agent i sees that item as cheap. The five returned lists contain zero-based item labels in agent order 0 through 4. Use integers, fractions or rational strings for exact prices. The main constructor accepts any rational common ratio at least one. The personalized function raises ValueError outside the sufficient conditions. The constructor checks inventory conservation and every actual deletion before returning.

## Data and proof map

A word encodes a multiset by the ASCII characters with codes 65 plus the five-bit masks. Repeated characters denote separate occurrences. The empty line at the start of remains is intentional.

| Data | Interpretation |
|---|---|
| seed | 370 representatives of inclusion-minimal inventories preserving ten distance lower bounds |
| remains | 98,445 labelled multisets from which no batch can be removed |
| batches.in | 114,595 five-item multisets admitting a matching to cheap items for all active agents |
| lost, lost2 | 183 and 7 representatives referred to by markers |
| terminal.txt | 190 ordinary assignments with endpoints and protection bits |
| level0.bin | Ordered product of seed and remains |
| level1.bin | Ordered product of lost and batches.in |
| level2.bin | Ordered product of lost2 and batches.in |

The first factor is the outer loop. Skip any pair with more than four empty-mask items in total. A binary record is a little-endian unsigned 64-bit integer. In the concatenation of the two words, item j has owner in bits 3j through 3j+2, starting at j=0. Unused bits are zero. The all-ones word is a marker. At the first two levels a marker refers to the orbit of the combined inventory in the next list. At the last level a marker is allowed only for four specified families and a batch of five B items. The proof reorders batches within a single fixed labelling. See Section 5.

Every ordinary line of terminal.txt contains the word, a protection bit mask, two numerator-denominator pairs (2 1 and 1 0) and the owner digits. The endpoints correspond to high-price-one low prices of 1/2 and 0. In the separate four-row tables of the companion folder the format instead uses hexadecimal digits for masks and records one word per pile. See Sections 6–7.

## Evidence and scope

* [Independent finite-domain audit](review/REPORT.md), [verifier](review/audit.cpp), [report](review/verified.log) and [ten rejection controls](review/controls.log).
* [Adversarial mathematical review](challenge/REPORT.md) and [terminal checks](challenge/check.log), including the separated-row extension.
* [Constructor review](challenge/ALLOCATOR.md), [26,530 independent tests](challenge/allocator.log) and [5,522 additional tests](stress.json).
* [Manuscript review](review/MANUSCRIPT.md) and [current replay](REPLAY.log).
* [Close-row evidence](../five_agent_2111/review/REPORT.md) and [review of the one-disagreement step](../five_agent_2111/review/NOTE.md).

The independent checks were performed by separate built-in Codex sessions. They are distinct from human peer review and theorem-prover formalization. No human specialist endorsement, priority determination, submission or distribution is implied.
