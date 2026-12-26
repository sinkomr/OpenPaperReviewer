# Group D: Process comparison and benchmarks

### D-01: Threefold improvement from AZ300T

**Claim (verbatim).** "switching to AZ300T photoresist stripper from 1165 solution, has shown a factor of three improvement in the Qi, LP" (Conclusion; Fig. 4d,e)

**Internal evidence.** Means 1.26 and 0.40 (ratio 3.2; medians 1.22 and 0.38). One AZ300T resonator (0.32) sits inside the 1165 range. At high power four of five AZ300T resonators (0.33-3.6 million) lie within or below the 1165 range (about 2.6-4.3).

**Literature.** Olszewski et al. found with XPS that AZ300T removes chlorine residue that 1165 leaves after a BCl3/Cl2 etch, for Nb on Si [C-002]. That makes the attribution plausible; it is another metal and substrate.

**Alternatives.** Chip-to-chip variation in growth, etch, packaging, wire bonding, ageing time or cooldown. None is excluded (P-5).

**Standard practice.** A process-comparison claim normally replicates chips.

**Strongest reading.** The AZ300T chip had about three times the mean low-power Qi of the 1165 chip, in line with a published Nb result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e; C-002
- **Would settle it:** Several chips per stripper from one wafer, processed and cooled alike, or one chip measured before and after.
- **Summary:** The two chips differ threefold in mean Qi,LP, but with one chip per stripper the cause is not isolated.

### D-02: Standard deviation four times lower

**Claim (verbatim).** "the standard deviation is a factor of 4 lower in the case of the ‘1165 chip’" (p. 5)

**Internal evidence.** 0.45/0.10 = 4.5. From the plotted values: 0.71/0.094 = 7.5.

**Literature.** Not applicable.

**Alternatives.** The parenthetical values may be fit errors rather than spreads.

**Standard practice.** P-3, P-9.

**Strongest reading.** The 1165 chip's spread is several times smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e
- **Would settle it:** Quote the sample standard deviations.
- **Summary:** The plotted data give a ratio near 7.5; 4.5 follows only from the undefined parenthetical values.

### D-03: Prior Nb result

**Check.** Olszewski et al. (read as arXiv:2503.13285v2) show AZ300T without acid performing as well as 1165 with a final HF dip, and removing chlorine residue [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The preprint of [13] reports it, with chlorine removal seen by XPS.

### D-04: Among the highest on sapphire at 3 µm

**Claim (verbatim).** "The Qi, LP reported in this work is among the highest values reported in the literature of CPW resonators on sapphire" (p. 5; Fig. 5a)

**Internal evidence.** Fig. 5a has a handful of sapphire points between about 0.5 and 0.85 million; the star reads 1.11. Neither the chip mean (1.26) nor the median (1.22) is 1.11.

**Literature.** The benchmark sources were not all opened; the set is called 'representative'.

**Alternatives.** Selection of comparison works; mixing best, mean and median values.

**Standard practice.** P-9.

**Strongest reading.** The AZ300T chip mean is comparable to or above the sapphire values the paper selected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Fig. 4d
- **Would settle it:** A benchmark with stated selection rule, comparing like statistics, with error bars.
- **Summary:** It holds within the selected points and for one chip; the plotted value (1.11) is not the printed 1.26 and no selection rule is given.

### D-05: Close to nitride state of the art

**Claim (verbatim).** "results from this work are close to the state-of-the-art values" (p. 5; Fig. 5b)

**Internal evidence.** Qi/g in millions per µm: this work 0.37-0.42; Vissers 0.5; Gao 0.5 as plotted, 0.33 for its 2.0 mean [C-001]; Foshat 0.42.

**Literature.** Gao et al. report an average of 2.0(0.73) and best 3.3 million at 6 µm after BOE [C-001]; Fig. 5b plots 3.0, so it does not plot their average. Vissers used 2 µm gaps [C-004].

**Alternatives.** 'Close' is loose.

**Standard practice.** Like statistics should be compared (P-9).

**Strongest reading.** The result is in the range of good nitride resonators, the AZ300T chip only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-001; C-004
- **Summary:** On a per-gap scale the chip mean is within a factor of about 1.5 of the best plotted values.

### D-06: Caption scaling direction

**Claim (verbatim).** "The gray dashed lines in (b) correspond to δLP ∝ g." (Fig. 5 caption)

**Internal evidence.** On the second line Qi is about 1 at g = 2 µm and 3 at g = 6 µm, so Qi ∝ g and δ ∝ 1/g.

**Literature.** Surface participation is generally understood to fall as the gap widens (recall, not verified; the reading rests on the figure).

**Alternatives.** None.

**Standard practice.** P-9.

**Strongest reading.** The lines represent δLP ∝ 1/g.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Change to δLP ∝ 1/g (Qi ∝ g).
- **Summary:** The drawn lines have Qi rising with g, so δ falls as 1/g.

### D-07: Performance will translate to qubits

**Claim (verbatim).** "suggesting that our resonator performance will translate to performance of base layers for superconducting qubits [29]" (p. 5-6)

**Internal evidence.** No TiN data after junction processing.

**Literature.** The preprint of [29] (v1) describes AZ300T stripping, reports higher loss without BOE than with it, and makes transmons; no comparison of strip-only with full-process resonators was found by text search [C-003].

**Alternatives.** Junction lithography, descum and lift-off can change TiN surfaces.

**Standard practice.** P-6.

**Strongest reading.** Untested for TiN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Qubits or full-process witness resonators made from this TiN, or the exact passage in the source.
- **Summary:** The cited preprint was not found to contain the statement, and it concerns Ta on Si.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
