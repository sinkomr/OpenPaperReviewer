# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; sources re-read from the copies downloaded earlier in this run)

## 1. Sources

No source had an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). All five records match (C-004 carries an affiliation-only correction). Supporting passages were found in the downloaded text of each; Figs. 2 and 3 of Okamura et al. were looked at again for the values behind D-04 and E-01. `used_for` of C-001 and C-002 was brought into line with the scrutiny blocks. The core-card benchmarks of the checklist are not cited by id and were not checked.

## 2. Numbers

Own code, separate from the review's: numerical diagonalization of Eq. 1 and Gauss-Legendre quadrature in spherical momentum coordinates, three pairs.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, D-01: ceiling, Q = 0.4 Å−1 | 738.8 / 739.9 | 739.7 / 739.9 | µ → 0 Kubo; 3e²Q/(2πh) | yes |
| D-01: σxy dc, 43 meV, 5 K, g = 1 | 502 | 502 (477 at 50 K) | Kubo | yes |
| C-03: Fig. 4 needs g = 2 | 1000 plotted | 1004 | 2 × 502 | yes |
| C-02: σxx 0.25 THz, 5 / 100 K | 6146 / 4816 | 6146 / 4816 | g = 2, µ(T) | yes |
| C-05: fixed µ, 5 / 50 / 100 K | 6155 / 6604 / 6776 | same | g = 2 | yes |
| C-05, I-4: drop "comes from µ(T)" | — | µ(T) at 5 K scattering: 6146 → 6840 | both effects needed | no |
| C-02: "with g = 1 every value halves" | half | at µ0 = 43 meV yes; µ0 = 48.8 meV restores 5 K σxx | retune of µ | qualified |
| F-02: θF, g = 1, ns 1.6 / 3.07 | 112–160 / 95–134 | 112–160 / 95–132 | Eq. 7, 0.25 and 2 THz, 5 and 100 K | upper end of second range corrected |
| D-04: Re σxy at 86, 100, 150 meV | 1920, 830, −310 | 1924, 834, −308 | g = 2, 5 K | yes |
| D-05: b degeneracy | within 2% | within 1% | µ = 40.2, 41.3, 44.4 meV | yes |
| C-06: exponent 30–43 meV | 3.6 | 3.61 | 12 K | yes |
| B-07: µ at 50, 100 K | 40.8, 36.8 | 40.7, 36.8 | carrier conservation | yes |
| E-02: at 5 K, 2 THz | 241 and 165 mrad | 242 and 165 | Eq. 8 | yes |
| E-04: model θF at 0.25 THz | 133 to 172 | 132 to 167 | Eq. 7 | corrected |
| A-02: θF with ns 3.07 | 132 to 119 | 132 to 120 | Eq. 7 | yes |
| A-02: σxx scale | 1.57 | 1.565 | 4.07/2.6 | yes |

## 3. Quotations

All 41 claim texts were compared mechanically with the paper's text: 40 exact. E-04 crosses the page break from p. 4 to p. 5 and was checked by hand against both pages: verbatim.

## 4. Consistency

No differences found between blocks, synthesis table and `claims.json` after the changes below (`claims.json` is built from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | ns = 1.6 may enter only the model | yes | none | — |
| A-03, E-01, F-01 | zero-field remanence data follow the cited formula | yes (the cited work also antisymmetrized) | none | — |
| B-01 | the formula is not used in any calculation | no | severity lowered | Sec. III B, p. 4, and Appendix A: σxy is integrated numerically from Eq. 5, so no result rests on the sentence |
| C-01 | spectra agree below 1.5 THz | yes | none | — |
| C-02 | only qualitative agreement is claimed, and µ can absorb the factor in σxx | no | severity lowered | Sec. III A, p. 3 ("qualitative"); Fig. 6(a), p. 5: σxx is steep in µ, confirmed by retune; the shortfall in θF stays under F-02 |
| C-03, D-01 | g in Eq. 5 was meant to be 2 | yes (half-metal) | none | — |
| C-05 | scattering is needed for the drop; the paper also includes µ(T) | no | verdict raised to Partially Supported, severity lowered | Conclusions, p. 5 (µ(T) also accounted for); Sec. IV, pp. 4–5 (interplay of doping and scattering) |
| D-04, F-05 | qualitative features are shared | yes | none | — |
| D-05 | θF also constrains b | partly | answered with evidence | — |
| F-02, F-03 | µ can be retuned | no | answered with evidence (θF falls further) | — |
| F-04 | Fig. 6(a) shows data would pin µ | no | answered in the block; Critical kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 100 K drop was attributed to µ(T) alone | Both µ(T) and scattering are needed; old issue I-4 removed, I-5 renumbered I-4 | group_C, 06 | C-05 | yes: Contradicted/Major to Partially Supported/Minor |
| 2 | Introductory formula rated Major | Minor | group_B, 06 | B-01 | severity only |
| 3 | σxx shortfall with g = 1 stated without noting that µ can absorb it | Retune stated; Minor | group_C, group_F, 06 | C-02, F-02, F-04 | severity of C-02 only |
| 4 | θF range 95–134; temperature range labelled 5 K; model θF 133 to 172 | 95–132; 5–100 K; 132 to 167 | group_E, group_F, 06 | E-04, F-02 | no |
| 5 | D-05 did not say θF depends on b | Added | group_D, 06 | D-05 | no |
| 6 | Tc attributed to films | "this compound" | group_A, group_E | A-01, E-04 | no |
| 7 | Citation verification "partial" with every listed source confirmed | "all" | 06, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Supplementary information of Ref. 22 was not opened; Refs. 3 and 14 and the sapphire source were read as preprints.
