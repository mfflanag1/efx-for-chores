# Independent review of the eight-agent verification

12 December 2026. I compared [check8.cpp](check8.cpp) with [the earlier grid checker](couple/check_grid.cpp) and checked the mathematical reduction in [THREE_TYPES.md](THREE_TYPES.md). I rebuilt the eight-agent checker from source and ran both tables. Both runs exited successfully and their complete outputs matched the recorded grid logs byte for byte. I found no uncovered inventory, invalid inequality, or issue in the four-level adaptation.

## Fresh replay

| Split | Records | Inventory and force keys | Ratio intervals after subdivision | Labelled classes | Uncovered |
|---|---:|---:|---:|---:|---:|
| 4+2+2 | 1,453,878 | 1,375,813 | 22 | 8,589,934,592 | 0 |
| 2+3+3 | 1,343,049 | 1,305,412 | 19 | 8,589,934,592 | 0 |

Both tables have a largest base multiplicity of 25. Each split has 2,097,152 labelled residue vectors and 3,432 small cases that need no allocation record. The record, key, residue and small-case counts also agree with the corresponding primary verifier logs. I reran the grid checker for this review. The primary verifier logs were comparison inputs. Combining these counts with the previous six- and seven-agent grid checks gives 3,398,944 records, 3,267,889 keys, 5,297,783 labelled residues and 17,984,305,375 labelled classes across the four splits, matching the theorem table.

## Review of the adaptation

The older grid used three states per coordinate. In the eight-agent tables a count of 25 has quotient three on division by eight. The new checker allows base counts 0 through 31 for masks 1 through 6, and 0 through 7 for mask 0. Its inventory key uses radix 32 and fits in the unsigned 64-bit key. The six nonzero-mask quotients are encoded in radix four, with mask 1 the least significant digit in both table construction and lookup. This accounts for 4^6 = 4,096 bits per residue. The labelled count 8^7 × 4^6 = 2^33 is formed in 64-bit arithmetic.

Each target digit represents 0, 1, 2, or the whole tail starting at 3. The checker excludes a record whose base quotient exceeds the target digit. In any coordinate with a larger target or with target digit 3, it also requires the mask's cheap bits to be a subset of the forced rows. In particular, equality with a base quotient of 3 alone cannot certify a tail. This stricter check is sound for every unbounded inventory. Mask 0 needs no quotient digit, since its base quotient is zero and its additions are expensive to everyone.

For both splits only the identity and exchange of the last two groups preserve the population. The code relabels the counts and force bits consistently, with the corresponding owner blocks relabelled by symmetry. For each record it checks every single removal and the forced unit bound for every affected owner. Each fixed comparison is affine in the common ratio. Finite endpoint prices and the infinite endpoint slope therefore suffice. For each closed elementary ratio interval the checker unions the covered quotient states, then intersects across intervals. Only the all-zero quotient state gets the direct proof when the residue sum is below eight. That count is binomial(14,7) = 3,432 per split.

The mathematical restoration in THREE_TYPES.md is valid. Rounds shift every pile equally in each observer's view. The unit bound handles new cheap items, and expensive additions preserve all earlier comparisons. A cycle through cheapest piles handles each common-cheap item after all rounds. The small-ratio argument also accounts for the initial picks and empty rounds. Together with the separately checked singleton cases, the two new splits exhaust the eight-agent populations with at most three rows. This review concerns the proof and certificates, without an additional audit of the labelled allocator.

## Reproduction

Run from the directory containing this review in a shell supporting pipefail.

```sh
set -o pipefail
mkdir -p scratch
clang++ -std=c++17 -O3 -Wall -Wextra check8.cpp -o scratch/review8_independent
scratch/review8_independent 4 2 2 422/all.txt | diff -u 422/grid.log -
scratch/review8_independent 2 3 3 233/all.txt | diff -u 233/grid.log -
```

SHA-256 digests of the reviewed checker sources, tables and matching replay logs follow.

```text
8f5465264277e5352d62b6a3cea6caafa3ca0baa60fb58ea1907023d8d78fe20  check8.cpp
bdc8809d59820441598806ce0e7e8f394fa6d4deba463ab91456f89d19b7b6c2  couple/check_grid.cpp
c8c513797d414e89b185328c68803e6677e6552bbbc8547bb6132f3fb827e765  422/all.txt
c06ea545f06d95be0abccc473e8d59cdc1ee53a10248a82a8af2434be1eaef5e  233/all.txt
088df0ad7993b1ed86d59c9aa1646f80b7bdb11e295c0ff032910b1c1fa3c9e1  422/grid.log
ef98a8bfdc61844360f8f761f031d5a5911c0ee9534e3f0022b2d64260a4cedb  233/grid.log
```

The **pre-review version** of `THREE_TYPES.md` had SHA-256 `2496e915998c5a98435ad713df21415fd9aef2f321ca97003bc3331d48f7edec`. That digest predates the review-status sentence linking to this report.
