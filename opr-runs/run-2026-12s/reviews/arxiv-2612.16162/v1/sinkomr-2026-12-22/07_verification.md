# Verification log

Done in a fresh context: yes (an agent with the phase files, the paper and the downloaded sources, without the reasoning that produced the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mashita et al., corrigendum, Polymer 341, 129357 | metadata | could not open (record only) | none | added to the table as unverified; statement marked |
| C-009 | Hiraishi et al., erratum, J. Appl. Phys. | metadata | could not open (record only) | none | added to the table as unverified; statement marked |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). Records of all eight entries match (`verify_citations.py`). Abstracts of C-003, C-004, C-006, C-007 were re-fetched from OpenAlex and contain the recorded quotations. C-001: energies 2.84 and 2.55 kcal/mol, prefactors about 3×10¹² s⁻¹ and Ap0 ≈ 0.15 confirmed in the saved full text. C-002 was reopened: its supplement applies the relations to Lorentzian parameters of one dataset, which the review had missed (correction 3).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, Topic 3 | upper rows reproduce Fig. 3b | yes | Eqs. 8, 9, ν in μs⁻¹; 1.9k at 150 K 0.29, 32.5k at 125 K 0.63 | yes |
| E-02, I-3 | m = 0 term below 0.001 MHz, 90–300 K | at most 5×10⁻⁵ MHz | Eqs. 6, 7, 10 with Table III, νm0 = 10¹² s⁻¹ | yes |
| Topic 3 table | νeff totals at 100/150/175/200 K | same | as above | yes |
| Topic 3 table, dashed curves | 2k at 175 and 200 K: 0.75, 1.15 | 0.89, 1.11; 3.3M at 200 K 0.27, not 0.29 | pixel reading of the 400 dpi crop | no (corrected) |
| Topic 3 | Fig. 5 ν0 lacks the Ed term | yes | 10¹² exp(−0.065/kT) at 143 K = 5×10⁹ s⁻¹; with Ed 2.5×10¹⁰ | yes |
| Topic 3, E-05 | χ² at fixed ΦE | same table | reran the Eq. 8 refit on the digitized points | yes |
| C-04, I-1 | geminal proton 0.30 μs⁻¹ (0.29–0.32) | 0.301 (0.291–0.317) | (μ0/4π)γμγpħ/(√2 r³) | yes |
| C-02, C-03 | 0.83; 0.81 with quadrature; 1.75 | 0.825; 0.805; 1.749 | direct | yes |
| C-06, Topic 4, I-5 | β = 0.070±0.017 | 0.070±0.016 | weighted refit of Eq. 18 | yes |
| C-06, Topic 4, I-5 | β = 0.02±0.05 without 3.3M | 0.005±0.05 | refit with ln c free; the earlier fit stopped at a bound on c | no (corrected) |
| C-07 | θ ≈ 3.7 Å³ | 3.7 Å³ | KΔα/(2ρN_A) | yes |
| A-05 | loss up to about 60 % | 61 % (0.45k, 175 K) | (0.042−0.013)/(0.087−0.013) | yes |
| A-01, A-02 | 34 %, 66 % | 33.9 %, 66 % | direct | yes |
| D-03, D-04 | 162, 174, 178, 178 K; 157, 118, 107, 106 K | same | Eqs. 15, 17 | yes |

## 3. Quotations

All 33 claim texts were matched by `build_claims.py`: 19 exact, 11 as words only (symbols and numbers checked by hand), 3 not found (A-04, C-03, D-03: line breaks and sub/superscripts; checked by hand, verbatim). Quoted strings in the phase files were also searched in the paper text; the only unmatched ones are quotations from sources or internal labels.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the corrections below; `claims.json` was rebuilt from the blocks. The Appendix C and section 6 list of unread references agrees with the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Λ is larger in short chains and is a dipolar second moment | yes (33k value; no structural data) | none | — |
| D-05 | A higher T* implies a higher barrier; ĒJG is 0.196 eV for 0.45k | partly: that needs a common prefactor, and Table III prefactors span over three decades; densification is not shown (C-02) | none | — |
| E-04 | "Predominantly" means strength: the peaks are prominent in short chains and diminish at 33k | no | verdict Contradicted to Partially Supported, severity Critical to Major, confidence High to Medium | Sec. V p.5 ("characterized by prominent peaks (m = 1, 2)" … "the peak structure diminishes in PBL-33k") with Table III (Λp = 1.42 for 2k): the stronger higher-energy response in short chains survives; the count of modes (two in 3.3M) and cooperativity do not |
| E-02 | A typing slip in the table | yes | none | — |
| E-01 | The broad signal is visible in all samples | yes (Partially Supported) | none | — |
| E-03 | ΦJG is 0.96 and above | yes (E-05 refit) | none | — |
| E-05 | Table III gives the weights | yes (refit) | none | — |
| E-07 | E0 and Ed agree across samples | yes (rests on E-02 parameters) | none | — |
| B-02 | The model was validated in ref. [9] | partly | answered with evidence (Lorentzian application found; multi-mode still untested) | — |
| B-03 | The paper says "we presumed" | yes: the conclusions then state E and JG as findings | none | — |
| A-05 | Lost signal is in Af | yes (not tested) | none | — |
| C-01, C-06 | Endpoints differ clearly; β > 0 | yes (one sample carries it) | none | — |
| C-03 | An order-of-magnitude estimate | yes (paper says "demonstrates") | none | — |
| C-04 | The measured width still exceeds any intra-chain value | yes (no calculation shown) | none | — |
| F-01 | Mn dependence is seen | yes (Partially Supported) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | β without 3.3M came from a bounded fit | 0.005±0.05 | 05, group_C, 06 | C-01, C-06 | no |
| 2 | Dashed-curve readings for 2k (175, 200 K) and 3.3M (200 K) | 0.89, 1.11, 0.27 | 05 | E-02 | no |
| 3 | Said ref. [9] treats only the Gaussian case | its supplement also applies the relations to one Lorentzian dataset | group_B, ref_9, 06 | B-02 | no |
| 4 | E-04 contradicted on a mode count, without the paper's prominence reading | see defence pass | group_E, 06 | E-04 (and F-01, which cites it: unchanged) | yes |
| 5 | TF field listed as an inconsistency | Sec. IV states 20–30 Oe; item removed | 05, 06 | none | no |
| 6 | "No plateau is measured" contradicted C-05 | 0.45k has a measured plateau | group_C | C-01 | no |
| 7 | 0.45k νeff given as 0.6–0.7; a rate window written in s | about 0.72; s⁻¹ | group_E | E-03, E-01 | no |
| 8 | Two notices cited without table entries; supplement of ref. [6] not listed as unread | C-008, C-009 added as unverified; limit added | citations.json, 06 | none | no |

Final sweep: after corrections, no source is marked as an error, and a search of the phase files found no remaining use of the corrected values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 and C-009, only the statement in section 6 that refs. [14] and [21] carry a corrigendum and an erratum. No verdict or severity rests on them.
