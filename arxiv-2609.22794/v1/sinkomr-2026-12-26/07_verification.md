# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network policy)

Model: Claude Sonnet 5.6 (claude-sonnet-5-6), a separate agent that did not see the reasoning behind the draft.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Clogston and Jaccarino 1961 | abstract | error | unsupported | patched: no longer cited for orbital/spin separation; cited only as a V precedent |
| C-014 | Wenzel et al. 2022 | full_text (arXiv:2112.07501v2) | error | unsupported | the draft said it does not address van Hove positions; it does. F-04 redone |

Valid: C-001 to C-011, C-013, C-015, C-016 (14 sources). Records: `verify_citations.py` matched all 16 identifiers and reported no notice. Quotations of the twelve sources with local full text were matched mechanically; C-009, C-012 and C-013 against the OpenAlex abstract.

Abstract only: C-006 (preprint also searched), C-009, C-012, C-013. The institutional copy of C-013 was refused by the network policy. The publisher abstract of C-005's published version could not be fetched, so E-08 rests on the preprint.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, Topic 3: phase drift | 0.35 rad; 0.4π | 0.346 rad; 0.40π | 2π·0.005·11; 2π·0.5·0.005·80 | yes |
| Topic 3: recipe vs Fig. 5e, 5b | 0.36 | 0.37, 0.36 (0.36 with the draft's calibration) | own code and digitisation at 600 dpi | yes |
| Topic 3: independent phases vs 5e, 5b | 0.06, 0.13 | 0.07, 0.13 to 0.16 | as above; the range is calibration | yes |
| D-07: "stated wave vectors do not give independent phases" | locked | independent in a large lattice (difference 0.01) | Monte Carlo over 4000×4000×2000 cells | **no** |
| D-02, Topic 3: Gaussian rms | 0.045 (K), 0.017 (Rb) | 0.045, 0.017 | least squares | yes |
| Topic 3: stated triple-Q rms | 0.042 (K), 0.036 (Rb) | draft script reproduces; own: 0.036 to 0.053 (K), 0.041 (Rb); K 0.030 with centre free | as above | yes for Rb; K depends on calibration |
| Topic 3: free single, double, triple | K 0.034, 0.025, 0.017; Rb 0.023, 0.020, 0.012 | K 0.026, 0.015, 0.010; Rb 0.024, 0.021, 0.013 | own fits | same order; K lower |
| D-03: free ratios | 2.6:1.4:1; 1.2:1:1.4 | 3.3:1.4:1; 1:1.3:1.3 | own fits | fit-dependent; text now gives ranges |
| D-05: published histogram rms (K) | 0.046 | 0.046 | draft script | yes |
| F-05: slopes, α | 6.2, 8.3, 5.2; 1.4, 2.6 | 6.2, 8.4, 5.2; 1.5, 2.7 | fit of points read from Fig. 6d; α = (slope/5.12)² | yes |
| F-03: rise of calculated shift | 13, 20, 40% | 14, 21, 40% | endpoints of Fig. 6c | yes |
| B-02: RbV3Sb5 fall | about 20% | 21% | (4.38 − 3.45)/4.38 | yes |

## 3. Quotations

All 46 claim texts were matched against the plain text. B-02 had dropped "(Pc1)" and was corrected. A-05 was extended to the end of its sentence and F-04 to begin at "Prior DFT calculations suggest". A-05, E-05 and E-10 fail the mechanical match only through line-break hyphenation; C-06 and F-01 only through math symbols. All five were checked by hand and are verbatim.

## 4. Consistency

`build_claims.py` found no difference between blocks, registry and `claims.json` before or after the changes. The synthesis table was updated for D-02, D-07, D-08, F-03 and F-04.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | the second regime is not the 2×2 pattern, which harmonic DFT does not predict | yes: instabilities at M and L do not fix which pattern or how ordered | none | — |
| E-10, F-06 (Critical) | a new regime exists; Cs differs from K and Rb in K(T) and T1 | yes: neither carries a correlated origin or a CDW link | none | — |
| D-01 (Major) | only "possible" is claimed and XRD is called for (Sec. II.C) | yes: Abstract (B-07 sentence) and Sec. III drop the hedge | none | — |
| D-02 (Major) | free triple-Q fits best of the multiple-Q forms; the K fine structure matches theory | partly | answered in the block; confidence High to Medium | — |
| D-03 (Major) | ratios are stated as approximate | yes | none | — |
| D-04 (Major) | widths the fits need are unphysical | yes: K line without a density wave is about 30 kHz wide | answered with evidence | Fig. S2(m) |
| D-05 (Major) | the stated model captures the K width and shoulders | partly: it does beat a Gaussian with a small shift | stated in the block; severity kept, "excellently" and "optimal" still lack a figure of merit | — |
| D-07 (Major) | the published shapes are correct for the stated wave vectors in a large system | no; the draft said the opposite | severity lowered to Minor; reasoning corrected | App. A.6 wave vectors and Fig. 5b,e: the histograms equal the large-lattice limit, so correcting the lattice leaves every conclusion as it is |
| D-08 (Major) | the central feature repeats across temperatures in Figs. S2(f),(g) | no; the draft could not read 0.77 GPa | verdict raised to Supported | Fig. S2(f),(g): readable at 600 dpi, cusp and shoulders at 0.69 GPa, weaker at 0.77 GPa |
| B-03 (Major) | KV3Sb5 has one dome in the measured window | partly | stated in the block; kept, since RbV3Sb5 is contradicted by ref [23] | — |
| B-05 (Major) | "the" double dome means the CsV3Sb5 kind | yes: ref [23] calls the Rb curve a shallow double dome in the same window | none (headline claim, narrowed) | — |
| B-07 (Major) | the plateau is measured | yes | none | — |
| E-03 (Major) | minima at M and L are plotted | yes: supercell unstated | none | — |
| E-04, E-06 (Major) | TiSe2 precedent; E-06 is worded as a proposal | yes: Sec. III and the abstract build on it | none | — |
| F-03 (Major) | Fig. 6c reproduces the trend qualitatively | yes, but the verdict did not reflect it | verdict lowered in strictness: Unsupported to Partially Supported | Sec. II.E and Fig. 6c: stronger temperature dependence with the vHS nearer EF; only the quantitative reproduction fails |
| F-04 (Major) | the sentence reports what DFT suggests and adds that ARPES has not resolved it | no | verdict raised to Supported, severity none | Sec. II.E, "Prior DFT calculations suggest" and "Although recent ... (ARPES) results have struggled"; refs [84], [91] and the DFT of [70] bear it out |
| F-07 (Major) | DFT agrees that Cs is nearer | yes: the claim is that these NMR results reveal the migration | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 reasoning said the stated wave vectors lock the phases; they do not once all components are scaled by 1−δ | rewritten: the stated lattice is too small; severity Minor, confidence High | group_D, 05, 06, ref_97 | D-07, D-01 | severity Major to Minor |
| 2 | D-08 judged 0.77 GPa unreadable | Supported | group_D, 06 | D-08 | yes |
| 3 | F-04 omitted the claim's "Prior DFT calculations suggest" and said [84] does not address it | Supported | 02, group_F, ref_70, 06 | F-04, F-07 | yes |
| 4 | F-03 verdict contradicted its own strongest reading | Partially Supported, Medium | group_F, 06 | F-03 | yes |
| 5 | C-012 cited for more than its abstract says | narrowed | 01, 05, group_F, citations | F-03 | no |
| 6 | D-02, D-03, D-04, D-05, B-03 left out points in the authors' favour or gave one fit's numbers as fixed | added | group_B, group_D, 05 | those claims | D-02 confidence only |
| 7 | B-02 quote not verbatim | corrected | 02, group_B | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Four sources were read as abstracts only (C-006, C-009, C-012, C-013), and several as preprints; the full text behind the theory curves of Fig. 5a,d (C-009) was not seen.
