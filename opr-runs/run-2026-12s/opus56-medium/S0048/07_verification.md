# Verification log

Done in a fresh context: yes
Web access: yes (pubs.rsc.org and PubMed not reachable)

## 1. Sources

No source had the result error or could not open. All 12 records match at arXiv or Crossref.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-012 (12 sources). C-001 to C-007 were checked in the full text of the arXiv versions, including the values attached to them: the b minimum at 140 K, "primarily of structural origin", the 184.5 cm-1 line, the structured band negligible above 150 K, spacings of 32, 35 and 37.2 meV, Ea = 0.166 eV and the Cr L3 peak at 576.2 eV. C-008 to C-012 were checked in their abstracts, which were fetched again or read from the saved record. Statements that rest on them are limited to what the abstracts say.

## 2. Numbers

Figure values were read again from new 300 dpi renders of pp. 7, 10, 11, 13, 14, 21 and 23, and from the vector paths of Fig. S5.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, 90 cm-1 mode, 10 to 110 K | mean +0.05 cm-1, chi-square 9.7 for 8 | +0.04, 10.6 | heterostructure minus isolated at 8 shared temperatures, errors in quadrature | yes, within reading error; 06 now says "about 10" |
| F-02, 104 cm-1 mode, 10 to 110 K | +0.04 cm-1, 4.0 for 8 | +0.04, 3.7 | same | yes |
| F-02, full-range fits | 21 and 13 for 15 degrees of freedom | 20.5 and 13.3 | weighted fit of constant plus 1+2/(exp(ħω/2kT)-1) | yes |
| F-02, fits at 110 K and above | 104 cm-1: 2.9 σ isolated, 0.8 σ heterostructure; 90 cm-1: -2.5 and 4.4 σ | 2.9, 0.8; -2.4, 4.4 | mean pull of the points below 110 K | yes |
| F-02, fit range of the drawn curve | above about 110 K | 1.21 cm-1 at 0 K and 6.06 at 300 K for 90 cm-1; drawn 1.22 and 6.05 | weighted fit at 110 K and above. For 104 cm-1: 0.99 and 2.63 against 0.87 and 2.76 drawn | yes, but it is an inference; now said so |
| D-05, component spacings | about 29 meV at 120 K; 86 meV at 300 K | 28.8, 29.2, 25, 26; 85 | 1239.84/λ at 913.3, 933.1, 954.1, 973, 993.4 nm; at 915.2 and 976.2 nm | yes, ± 2 meV |
| D-04, 40 K spacing | 32 meV, 258 cm-1 | 32.6, 34.6, 29.5; mean 32.2 meV | centres at 912.2, 934.6, 959.6, 982 nm; × 8.0655 | yes |
| E-05, growth of ΔQ | 1.9 | 1.89 | sqrt(0.82/0.23) | yes |
| B-03, curve shape, drawn / Eq. 1 | B1 0.01/0.33, B3 0.04/0.29, B2 0.07/0.32 | 0.01/0.34, 0.04/0.29, 0.08/0.32 | [ω(0)-ω(120)]/[ω(0)-ω(300)]. Also A2 0.28/0.28, A3 0.27/0.28, B6 0.19/0.21, A9 0.11/0.11, A4 0.15/0.26, B5 0.16/0.23 | yes; A4 and B5 added |
| B-03, common residuals | correlation 0.6 | 0.60 | mean pair correlation of 9 modes at 120 K and above | yes |
| B-04, deviations near 60 K | A4, B5, A10 about -0.15; B4 -0.18 cm-1 | -0.14, -0.16, -0.12; -0.18 | data minus curve | yes |
| B-07, minimum λ | "most" do not follow | B1 0.135, B3 0.28, A3 1.79, B4 0.08, A6 0.36, A8 0.29, A9 0.32, A11 0.97 | amplitude at 4 K / 2.25 | no: four of eight fail clearly, two by about 10%, two are compatible; corrected |
| C-01, rise from 272 to 175 K | about 3-fold against 50-fold | 2.96; 50.7 | 7.7/2.6; exp[1926 × (1/175 - 1/272)] | yes |
| C-05, energy offset | 9.5 eV | 9.5 eV | 585.7 - 576.2 | yes |
| A-03 (extra) | 0.93 μB | 0.93 μB | sqrt(8 × 232/4.55×10^5 × 211.2) | yes |

Fig. S6 was read again: the fitted curves end at zero at 100 K for six modes and near 50 K for A8 and A9.

## 3. Quotations

All 39 claim texts were matched against the paper: 37 exact. D-05 and E-03 were checked by hand. In D-05 a formula fragment and in E-03 the word "Temperature-dependent", split at a line end, break the match. Both are verbatim (pp. 10 and 1). Quotations inside the blocks and the source quotations in `citations.json` were also matched; none was altered or mislocated.

## 4. Consistency

Verdict, severity and confidence agree between the blocks, the tables of the synthesis and `claims.json`, which was built from the blocks. Each Critical or Major claim is in one issue heading.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 | The fit must use only temperatures above the anomaly, so the ranges differ by design | in part | answered with evidence: the isolated sample treated that way deviates too, and the measured widths agree | — |
| F-05 | A mechanical route could reach the whole film | yes; it needs no magnetism and has no control | none | — |
| F-03 | The downturn exceeds the error bars and is absent in isolated In2Se3 | yes; verdict is already Partially Supported | wording corrected: the offsets were inferred on another spectrometer | — |
| F-04 | The TN part stands alone | yes; two modes, 0.1 cm-1, one flake | none | — |
| D-05 | S has several stable values on each side of the step | no | answered: the 300 K fit is not a replica pair, and the fits at 140 and 170 K are not shown | — |
| D-06 | The paper mentions the pathways of [31] (p. 2) and the 4T2 band (p. 10) | no; the review said it did not discuss them | wording corrected. The paper does not weigh them, so the verdict stands | — |
| D-04 | The energy match is exact at 120 K | yes | none | — |
| E-04 | The abstract says "indicate", and magnetostriction is known | yes; plausible, but no causal test | none | — |
| E-05 | S depends on ΔQ, and a distortion alters ΔQ | yes; sign and size not derived | none | — |
| B-05 | b follows the Cr-Cr distance, so its minimum shows a change of the octahedra (p. 14) | no | answered: ordinary expansion changes that distance too | — |
| C-04 | Hopping depends on Cr-S-Cr geometry in general | yes; no geometry or estimate given | none | — |
| C-05 | The paper itself calls the change subtle (p. 15) | yes; it still concludes a changed ligand field (pp. 15, 22) | none | — |
| B-03 | Onset is visible in B1, B3 and A3 without any curve | yes; credited | none | — |
| B-04 | The claim is about "strong" changes only | no | answered: B4, named as a CrS6 mode, deviates no more than A4 and B5, and the caption of Fig. S5 reports anomalies at T* for those modes | — |
| B-07 | A3 remains the largest whatever the constants | yes, under B-08; the constants themselves still fail | count corrected | — |
| E-03 | A structural origin of the shifts is what the paper proposes | no | answered: [29] uses the average lattice; a magnetic cause of the lattice change is not shown | — |
| E-02, E-06 | Broad crossovers need not coincide exactly | yes | none | — |
| C-01, C-02 | A plateau and a drop are visible | yes; credited as the narrower form | none | — |

Severities were rated again on the rubric's tests. None changed: no passage of the paper answers a Critical or Major finding.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The step in S was said to fall where the fit model changes, but the fits at 140 and 170 K are not shown | Says what the 120 and 300 K fits show and that the others are not shown | group_D, 05, 06 | D-05, D-06 | no |
| 2 | The paper was said not to discuss the explanation in [31] | It mentions it on p. 2 and does not weigh it | group_A, group_D, 06 | D-06, A-06 | no |
| 3 | Fit range of the heterostructure curves was stated as fact | Marked as inferred, with the fit that reproduces the curve | group_F, 05, 06 | F-02 | no |
| 4 | "Most" coupling constants were said not to follow; A6 was listed as failing | Four of eight fail; A6 is compatible | group_B, 05, 06 | B-07 | no |
| 5 | Axis offsets from the CrPS4 spectrometer were applied to In2Se3 data from another one | Difference of instrument stated | group_F, 06 | F-03 | no |
| 6 | "Unequivocally" was said to refer to the neutron result | The paper applies it to the Raman observations | group_E | E-01 | no |
| 7 | [43] was said to have been read as an abstract, with no record of it | "was not opened" | group_B | B-01 | no |
| 8 | "Jump upward together" did not say relative to what | Relative to the drawn curves, 0.05 to 0.09 cm-1 | group_B | B-03 | no |
| 9 | Replies found in the defence pass were missing | Added, with answers | group_B, group_E, group_F | B-04, B-05, E-03, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the corrected statements. No source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. D-07 stays Cannot Evaluate because only the abstract of [30] was reached.
