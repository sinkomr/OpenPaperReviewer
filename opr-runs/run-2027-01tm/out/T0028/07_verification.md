# Verification log

Done in a fresh context: yes
Web access: yes (record lookups with `verify_citations.py`; source texts were those downloaded in this run)

## 1. Sources

No source was found in error. The records of all nine entries match. The recorded quotations of C-001 to C-006 were found in the downloaded texts, and the passages of C-003 and C-004 on which I-1 rests were read in context. Both state that in-plane strain is absent or restricted until sound crosses the pump footprint (C-004 for thin films, C-003 for its films and a footprint of about 100 µm).

One use of C-003 was not a wrong citation but left out its context: the "~0.1%" expansion is the lattice-heating-only figure in a sentence that estimates several percent of strain in those films. It was removed as a support for C-08 (correction 1).

Valid: C-001 to C-006 (6 sources, read as preprints), and the records of C-007 to C-009 (not opened).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | ac mean 6.073 Å, spread 0.67 pm | 6.0732 Å, 0.671 pm | Eq. 1 at the six Tc arrows | yes |
| C-04 | 0.45 pm | 0.449 pm | 0.0042 / 0.9363 | yes |
| C-04 | half-difference 0.0042 Å⁻¹ | 0.0042 | (3.8 + 4.6)/2 ×10⁻³ | yes |
| C-03 | midpoint −4×10⁻⁴ Å⁻¹ | −4.0×10⁻⁴ | (3.8 − 4.6)/2 ×10⁻³ | yes |
| C-04 | 0.45 pm moves X̄ by 5×10⁻⁴ Å⁻¹ | 5.4×10⁻⁴ | 0.7333 × 0.45/605.85 | yes |
| C-05 | 0.35 pm | 0.347 pm | 605.85 × 0.42×10⁻³/0.7337 | yes |
| C-03 | deflection 0.02° | 0.018-0.022° | Ek = 10.8 − 4.5 − 0.1 eV; dθ = dk/(0.512 √Ek cos θ) | yes |
| C-03 | sound crossing "20-30 ns" | 17-33 ns | 50 or 100 µm at 3 km/s | corrected |
| C-04 | 11 meV | 10.8 meV | 0.004 Å⁻¹ × 2.7 eV·Å (velocity is the review's estimate, not rechecked) | yes, given the velocity |
| C-02 | largest residual 0.0039 Å⁻¹, 0.42 pm; rms 0.0016 | 0.0039, 0.42 pm, 0.0016 | printed fit against the Fig. S3a points; x = 0.30, 200 K point seen on Fig. S3b at 300 dpi | yes |
| C-08 | ∆T 112-157, 84-117, 34-47, 17-23 K | 112-157, 84-117, 34-47, 17-23 K | F(1−R)/(C d), C = 1.49 J/cm³K (Dulong-Petit) | yes |
| C-08 | 1.45 pm, 130 K | 1.45 pm, 130 K | 6.073 − 6.0585; 250 − 120 | yes |
| C-08 | "about 0.1 pm" from ref. 28 | arithmetic right, inference not | 0.1% × 606 pm / 6; it is several times below the review's own heating table | removed |
| C-09 | 35-55% | 37% and 52% | 1.4/3.8, 2.4/4.6 (Fig. S5h at 300 dpi) | yes |
| D-02 | δ ≈ 0.01-0.05 (block), 0.035-0.085 (synthesis) | 0.008-0.058; 0.078 at d = 15 nm | 0.5 mJ/cm², R 0.3-0.5, 1.04 eV, cell 5.56×10⁻²³ cm³ | the two disagreed; corrected |
| D-02 | Fig. 5c values | sign pattern confirmed; x = 0.11: −3 to −4×10⁻⁵; x = 0.335: −0.8 to −2.5×10⁻⁴ at δ 0.035-0.085, minimum −4.2×10⁻⁴; map minimum −5.6×10⁻⁴ | 450 dpi crop sampled against the colour bar | mostly; range for x = 0.11 corrected |

## 3. Quotations

All 27 claim texts were matched against the paper text: 26 exactly, and B-01 as words only because a page number splits the sentence (checked by hand, verbatim). The quotations in ref_26 to ref_28 and in the review-sources file were compared with the downloaded texts and agree apart from hyphenation at line breaks.

## 4. Consistency

Verdict, severity and confidence agreed between blocks, synthesis table and `claims.json`. The plausible excitation density differed between the D-02 block and issue I-3 (fixed). Counts: 12 Supported, 4 Partially Supported, 6 Unsupported, 5 Contradicted; 5 Critical, 7 Major, 3 Minor. Each of the 12 Critical or Major claims appears under exactly one issue heading.

## 5. Defence pass

No verdict or severity was lowered.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | The spot size is not given, and the contraction is electronic, not thermal, so slow thermal strain arguments do not apply (pp. 8-9) | partly | answered with evidence: any optical spot needs hundreds of ps or more, and a uniform stress of any origin gives no net in-plane force away from its edges. Resolution argument reworded, since a centroid can be finer than the resolution and Fig. S3d points dip below zero | — |
| C-04 | The abstract does not say in-plane; a surface layer can move out-of-plane within 1 ps | partly | answered: p. 9 reads the number as in-plane; out-of-plane is not measured | — |
| C-05 | The two estimates use different conversions (calibration vs zone geometry), so agreement is a real check | no | answered: a check within the structural assumption only; Major kept | — |
| C-07 | Absence of expansion shows competition (p. 8) | yes | none | — |
| C-08 | Heating alone would move toward ac, so a contraction is needed | partly | answered: heating estimate kept, ref. 28 scaling removed; verdict rests on the absent estimate and on C-04 | — |
| C-10 | The model predicts the two branch shifts, which are not inputs | no | answered: predicted shifts are about half the measured; summary reworded | — |
| D-02 | "For moderate excitation densities"; NI values at low δ are tiny | no | answered: the qualifier is on the TCI half; NI contraction near x = 0.14 is comparable to that just across the line | — |
| D-03 | The dashed line only guides the eye; the crossover and n-type doping are stated (p. 10, Methods p. 14); the calculation is qualitative | no | answered in the block; crossover no longer counted against the authors in I-3; confidence High to Medium, because the DFT's own inversion composition is not given and the verdict relies on the paper's labelling | — |
| D-04 | In-plane contraction is consistent with the ARPES picture (p. 9) | yes (C-03) | none | — |
| D-05 | Offered as a general implication to be tested | yes | none; it is stated as a finding in the abstract | — |
| A-04 | The paper says "key", not "sole" | no | answered: p. 5 says the phase diagram can be parameterized in terms of a alone | — |
| C-02 | The collapse holds in the data of Fig. 4b | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 28's 0.1% scaled to 0.1 pm, without its context and against the review's own heating table | Removed; context recorded | group_C, 06, ref_28 | C-08 | no |
| 2 | Plausible δ differed between D-02 and I-3 and did not follow from the estimate | δ 0.01-0.08, contraction 0.01-0.14 pm; added map maximum 0.25 pm, which also answers the doping remark | group_D, 06 | D-02, D-03 | no |
| 3 | Fig. 5c range at x = 0.11 slightly overstated | −3 to −4×10⁻⁵; values at x = 0.14 added | group_D | D-02 | no |
| 4 | I-3 counted the high-δ expansion against the authors although the paper states it | Said so | 06 | D-02 | no |
| 5 | D-03 argued that the pump excites states far from the gap, although the calculation concerns relaxed carriers | Sentence removed | group_D | D-03 | confidence High to Medium (defence pass) |
| 6 | Midpoint shift dismissed as below resolution | Reworded | group_C, 06 | C-03 | no |
| 7 | Sound crossing time range | 17-33 ns; spot-size and stress-origin points added | group_C, 06 | C-03 | no |
| 8 | C-10 called circular without noting the one model output | Reworded | group_C | C-10 | no |
| 9 | Replies not answered (C-04, C-05, A-04, D-02) | Answers added | group_A, group_C, group_D, 06 | as listed | no |
| 10 | Methods attributed non-equilibrium band motion to C-001; unopened benchmarks cited without saying so | Reworded and labelled | 05 | none | no |

`claims.json` was rebuilt with `build_claims.py --write`.

Final sweep: no source is marked as an error, and no remaining use of the removed 0.1 pm figure was found.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (JCGM 100:2008), C-008 (ARRIVE 2.0) and C-009 (FAIR principles) are named as reporting benchmarks in `05_methods.md` and the checklist. No verdict or severity rests on them.
