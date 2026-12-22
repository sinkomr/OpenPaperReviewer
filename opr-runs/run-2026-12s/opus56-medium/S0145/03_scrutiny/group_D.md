# Group D: First-principles calculations

### D-01: Model cell and its ordering

**Claim (verbatim).** "we consider a nominal Al2 CoFe configuration derived from inverse-Heusler ordering" (p. 4; also p. 2)

**Internal evidence.** The derivation is as stated: the supplement (S3) starts from inverse Co2FeAl and replaces the Co at (1/4,1/4,1/4) with Al. The question is what results, since Table I and Fig. 5 call it "inverse-Heusler-like". Fig. S2(c) shows Al on all eight interior sites, with Co and Fe alternating on the corner, edge and face sites. In Fig. 5(b) the primitive cell has Al at (0,0,0) and (1/2,1/2,1/2), and Co and Fe at the quarter positions. The two Al atoms are separated by (1/2,1/2,1/2). The bond lengths agree: Co–Al = Fe–Al = 2.47 Å and Co–Fe = 2.86 Å (supplement). Each Co and Fe has eight Al nearest neighbours.

**Literature.** For X2YZ, X on (1/4,1/4,1/4) and (3/4,3/4,3/4) is L2_1; X on (0,0,0) and (1/4,1/4,1/4) is inverse, XA [C-007]. With X = Al the cell is L2_1 (up to a shift of origin). It could equally be called an ordered (Co,Fe)Al B2 derivative.

**Alternatives.** None.

**Standard practice.** Name the space group and Wyckoff positions. The cell also has Co:Fe = 1:1, while the film has 1.57:1 (Fig. S5).

**Strongest reading.** The calculation treats Al2CoFe with a regular Heusler arrangement in which Co and Fe have only Al nearest neighbours. It gives no information on an inverse-Heusler environment, in which Co–Fe and Co–Co nearest neighbours exist.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2(c); paper: Fig. 5(b); C-007
- **Would settle it:** The structure file (space group, sites) of the Al2CoFe cell.
- **Summary:** The starting cell was inverse Heusler, but replacing Co with Al puts Al on both equivalent sites, which is the regular L2_1 arrangement.

### D-02: Results do not depend on U

**Claim (verbatim).** "any change in the U parameters around these values does not impact the results significantly" (p. 2)

**Internal evidence.** Neither the text nor the supplement gives a moment, energy or sign of the Co moment at any other U. The range tried is not stated.

**Literature.** Refs. [38]–[40] are cited for the chosen values, not for this insensitivity.

**Alternatives.** Not applicable.

**Standard practice.** Total and Co moments at U = 0 and at two or three other values. This matters because the paper calls Al2CoFe "close to magnetic instability" (p. 6).

**Strongest reading.** The paper reports that U was varied.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** A table of the moments at −1, 0 and +1% for several U values.
- **Summary:** No calculation at another U is shown in the paper or the supplement.

### D-03: Model structure is stable

**Claim (verbatim).** "The structure is both dynamically and thermodynamically stable" (p. 4; Fig. S3)

**Internal evidence.** Fig. S3 shows no imaginary modes. The text says the formation energy is negative "(see Fig. S3)", but that figure has only phonons, and no value appears anywhere.

**Literature.** Not needed.

**Alternatives.** Decomposition into binary compounds such as CoAl and FeAl of the same total composition.

**Standard practice.** Energy relative to the convex hull. Optional here, since the film is said to be amorphous.

**Strongest reading.** The unstrained cell is dynamically stable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; paper: Fig. S3
- **Would settle it:** The formation energy and its distance from the hull.
- **Summary:** Phonons support dynamical stability; a negative formation energy, whose value is not given, does not show stability against CoAl plus FeAl.

### D-04: Co2FeAl moment follows Slater-Pauling

**Check.** 29 valence electrons minus 24 gives 5 µB. Fig. 5(a) shows 5.000, and an independent calculation gives 5.0 µB [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a); C-003
- **Summary:** 5.000 µB per formula unit matches the rule and an independent calculation.

### D-05: Zero-strain moments of Al2CoFe

**Claim (verbatim).** "antiparallel Co-Fe coupling, with Co carrying a negative moment (∼ - 0.708 µB ) and Fe a positive moment (∼ 1.887 µB )" (p. 4; Table I)

**Internal evidence.** Comparing Table I with Fig. 5(b), in µB (total ± 0.02):

| Strain | Co + Fe | Total | Total − sum |
|---|---|---|---|
| −3% | 3.60 | 3.14 | −0.46 |
| −1% | 3.64 | 3.14 | −0.50 |
| 0 | 1.18 | 1.98 | +0.80 |
| +1% | 1.59 | 1.48 | −0.11 |
| +2% | 1.89 | 1.41 | −0.48 |
| +5% | 1.41 | 1.39 | −0.02 |

The remainder belongs to Al and interstitial regions. It is zero or negative everywhere except at 0%, where it jumps to +0.80. The Fe moment at 0% (1.89) also stands apart from both neighbours (2.73 and 2.49).

**Literature.** None cited.

**Alternatives.** The two entries at 0% may come from different calculations or magnetic solutions, or one may be a typing error. With +0.708 in place of −0.708 the remainder would be −0.61, in line with the other strains; the coupling at 0% would then be parallel.

**Standard practice.** One converged ground state, with energies of the parallel and antiparallel solutions at each strain (P-27).

**Strongest reading.** Antiparallel Co and Fe is found consistently in tension. At zero strain, the state on which "becomes negative near zero strain" rests, the table and the figure are hard to reconcile. The calculated inversion survives, because it is fixed by the values at −1% and +1% (Table I; Fig. 5(b)): the total is 3.14 against 1.48 µB and the Co moment has opposite signs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 4; paper: Fig. 5(b), p. 5
- **Would settle it:** Total, site and interstitial moments with total energies for both magnetic solutions between −1% and +1%.
- **Summary:** The zero-strain site moments sum to 1.18 µB, but the plotted total is 1.98; at every other strain the sum exceeds the total.

### D-06: Calculated inversion in Al2CoFe

**Check.** Fig. 5(b): 3.14 µB at −1% and 1.48 at +1%, on either side of 1.98 at 0. The sign holds even if the zero-strain point is corrected within that range. The change is a step between two plateaus, not a gradual response. Dependence on U and on the starting state is untested (D-02, D-05), hence medium confidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), p. 5
- **Summary:** Within this model the total is about 3.14 µB in compression and 1.4–1.5 in tension, whatever the exact zero-strain value.

### D-07: Calculation agrees with experiment

**Claim (verbatim).** "havior is consistent with the experiment [Fig. 4 (a)]" (p. 4)

**Internal evidence.** (The word broken across the page is "behavior".) Absolute values: 1.98 µB per 46.06 Å^3 (a = 5.69 Å) is 3.99 × 10^5 A/m, against 10.2 × 10^5 measured, 2.6 times less. Even the high-moment state, 3.14 µB, is 6.3 × 10^5, below every measured value.

Strain: the smallest calculated step is 1%, four times the largest applied strain. Between 0 and −1% the total jumps by 59% and then stays flat, while the measured change is +14% at −0.25% after a small dip. Nothing is calculated inside the experimental window.

**Literature.** None cited.

**Alternatives.** Any cause that raises Ms on convex-grown films gives the same sign (C-01). Agreement in sign alone is weak evidence.

**Standard practice.** Calculation inside ±0.25%, with the film's Co:Fe ratio and disorder, and comparison in the same units (P-28).

**Strongest reading.** The model and the data have the same sign of dM/dε. Their magnitude, strain scale and form do not match.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Figs. 4(a), 5(b)
- **Would settle it:** Calculated Ms at ±0.1, ±0.25 and ±0.5% for an amorphous or disordered cell at the measured composition.
- **Summary:** Only the sign agrees: the model's magnetization is 2.6 times too small, its strains start at four times the experimental maximum, and it changes by a jump.

### D-08: Co moment reverses in compression

**Check.** As a result of this model, Table I shows it: +0.86 to +0.91 µB for −5 to −1%, negative at 0 and in tension. The sign at 0% itself is uncertain (D-05). The strain at which it happens lies somewhere in the unsampled interval from −1% to 0. Relative energies of the two states are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 4
- **Summary:** Table I gives positive Co moments at all compressive strains and negative ones from 0 to +5%.

### D-09: DOS sharpens in tension

**Claim (verbatim).** "tensile strain sharpens the DOS near EF , enhancing the relative influence of crystalfield effects over exchange and promoting moment suppression" (p. 4; Fig. S9)

**Internal evidence.** In Fig. S9 the minority peak of Al2CoFe is at −0.1 eV with height ≈ 9.5 states/eV at 0% (panel e). At +3% (panel f) it is at −0.5 eV with height ≈ 5.5, and the DOS at EF is low. At −3% (panel d) it is at +0.4 eV with height ≈ 4.5 (energies ± 0.1 eV, heights ± 0.5). So both signs of strain broaden the peak and move it off EF, in opposite directions. The statement about compression agrees with the figure; the one about tension does not.

Crystal-field and exchange splittings are not extracted from any calculation.

**Literature.** None cited.

**Alternatives.** A simple reading fits the figure: a mainly Fe-derived minority peak is empty in compression (larger moment) and filled in tension (smaller moment). That is band filling across EF, not crystal field against exchange.

**Standard practice.** Splittings measured from orbital-resolved DOS at each strain.

**Strongest reading.** The minority-spin peak crosses EF with strain in this cell, a plausible route to a moment change in the model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9(e, f); paper: p. 4
- **Would settle it:** Orbital-resolved DOS and N(EF) at −1, 0 and +1%, with the two splittings tabulated.
- **Summary:** Fig. S9 shows the sharp peak at EF in the unstrained cell; at +3% it is about half as high and has moved 0.5 eV below EF.

### D-10: Co2FeAl is insensitive to strain

**Check.** Table I: Co 1.158 to 1.188, Fe 2.930 to 2.996 µB. The same direction is found in [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; C-003
- **Summary:** Co and Fe moments change by under 3% over ±5% strain, in line with an independent calculation.

### D-11: Ordered model captures the film

**Claim (verbatim).** "they capture the dominant local chemical rearrangements induced by Al enrichment" (p. 4)

**Internal evidence.** The paper states the limitation: the models "do not represent the exact amorphous structure" (p. 4). Its conclusions then attribute the film's response to this environment without that caveat (abstract; p. 6). Two available tests fail: the magnetization is 2.6 times too low (D-07) and Co:Fe is 1:1 against 1.57:1.

**Literature.** No reference supports using an ordered cell for amorphous Co-Fe-Al.

**Alternatives.** In an amorphous film Co and Fe have a spread of neighbours, including other Co and Fe, so a uniform eight-Al shell is unlikely.

**Standard practice.** An amorphous cell from ab initio molecular dynamics, or a disordered special quasirandom structure.

**Strongest reading.** An all-Al nearest-neighbour shell is one limiting case of Al enrichment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-04
- **Basis:** paper: p. 4; paper: Fig. S5; paper: Figs. 4(a), 5(b)
- **Would settle it:** The same strain series for an amorphous or disordered cell at the film composition.
- **Summary:** No measured local structure exists to compare with, and the model misses the film's magnetization and Co:Fe ratio.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05, D-07, D-08, D-09, D-11
- Registry changes made in this phase: none
