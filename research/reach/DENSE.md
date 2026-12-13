# When no group is saturated

A pair of masks meeting in one observer now suffices without further conditions. Suppose all meet in at least two. No triple mask can occur four times by the twelve-miss argument of Section 10. Thus each owner misses at least five, ruling out every triple mask by the fifteen-miss argument. All masks have size at least four.

At six owners there are at most $2L\le26$ misses in total, short of thirty. At seven owners consider any four-mask $D$ occurring at least five times. Its members must miss at least twenty items in total. Every other item misses at most two of them, so equality forces $L=15$, exactly five copies and five misses per member. Each member then misses the five copies of some other four-mask by the witness condition. At least three distinct repeated masks are needed, since two disjoint four-sets cannot fit. This uses all fifteen items. Every owner sees some item by surplus, hence belongs to a repeated mask and sees ten items by the same equality argument. This would require seventy incidences, but there are sixty.

## Counting on five owners

Thus each owner misses at least six items. Some owner misses exactly six since there are at most $3L\le45$ misses. Her witness must be a five-set $Z$ confining six items. Write $I$ for the common intersection of the six masks.

Every other item meets $Z$ in at least two observers. If it meets $Z$ in just two, both must belong to $I$, because its mask meets each of the six masks at least twice. Hence at least six of the other items meet $Z$ in at least three. If $I$ is empty this holds for all $L-6\ge7$ others. Otherwise take six items missed by a fixed member of $I$.

The owners of $Z$ together miss at most
$$
              6 + 3(L-6)-6\le27
$$
items, counting multiplicity across owners. The six confined items each contribute at most one miss. This contradicts the required thirty and proves AQ.
