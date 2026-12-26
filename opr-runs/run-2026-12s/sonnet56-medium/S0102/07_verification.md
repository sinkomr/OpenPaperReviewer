# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or unreachable.

Valid: C-001 to C-009 (9 sources). Records of all nine matched the registry lookup (verify_citations.py). The quotations of C-001, C-002, C-003, C-005, C-007 and C-009 were matched mechanically against the fetched texts; those of C-004, C-006 and C-008 against abstracts fetched from OpenAlex in this phase. C-006 is confirmed only for what its abstract says. The quote of C-008 was lengthened to say what was measured.

Ref. 36 and background references of the paper are named in the review only as not opened or as record checks; no finding rests on them, so they are not outside sources the review relies on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1: λ(0) from Table I | 691, 362, 108, 57, 47 per µs | same | 2(0.08516 H)² τc | yes |
| D-03: Fig. 7 plateaus | 0.61, 0.84, 0.39, 0.31, 0.28 per µs | same, read at 300 dpi | curve at low field | yes |
| D-03: ratio | 170 to 1100 | 1130, 431, 277, 182, 167 | table / curve | yes (rounded) |
| D-03, D-05: half-height fields | 900, 1070, 2450, 2400, 1880 G | 917, 1070, 2450, 2400, 1860 G | Lorentzian through plateau and 3000 G end of each curve | yes |
| D-03: field and time implied by the curves | 57, 73, 75, 66, 55 G; 13 to 5 ns | same | τ = 1/(γ H½); H = √(λ0 H½ / 2γ) | yes |
| D-03: γHlocτc | 2.7, 1.5 | 2.72, 1.50 | product | yes |
| C-04, I-2: Gaussian width | 1.6 G | 1.59 G | 0.135 / 0.08516 | yes |
| C-04: ratio to calculated fields | about 2000 | 2050 to 3200 | 3248/1.59, 5095/1.59 | corrected to 2000 to 3000 |
| C-04: remaining signal | 30 % | 30 % | 5.05/16.9 (Fig. 3c) | yes |
| D-08: powder LF formula | as written | same | numerical average over field directions agrees to 1e-8; limits 1/3 and 1 | yes |
| D-08: held polarization | 0.61 to 0.69 for 1448 to 1678 G | 0.61 to 0.69; 0.90 at 777 G | formula at 2000 G | formula yes; the comparison with the data was missing (correction 1) |
| D-10, I-5: λ2 | 0.96, 0.97 (Fig. 8c); 0.61, 0.09 (Fig. 7b) | same | figure reading | yes |
| B-06: scaled field at 30 K | 300 to 350 G | 304 to 352 G | 1448 and 1678 x 1.042/4.952 (Ref. 18 Table-1) | yes; estimate only |
| B-03, B-06: total asymmetry | 4.4, 20.6, 21.8 % | same | Fig. 3a | yes |

## 3. Quotations

All 42 claim texts were compared with the pdftotext extraction by build_claims.py. Those not matched exactly were checked further: A-01, B-06, D-09 and E-06 match letter for letter once page numbers are removed; B-05 is split across pages 3 and 4 by a figure caption and was checked on the page. The others differ only in symbols or subscripts. No claim text was found to be wrong or mislocated. The text's references to Figs. 5, 6 and 7 for what are Figs. 6, 7 and 8 are already noted in the review.

## 4. Consistency

The draft synthesis table agreed with the scrutiny blocks. claims.json was built from the blocks after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | Table I uses another convention, or the plot is of a different fit | yes, D-03 Alternatives: Eq. (4) is given explicitly, and no constant factor links all five rows to the curves (ratios 170 to 1100) | none | — |
| C-04 | The narrow width is a spread about a large mean field, or "narrow" is relative | no | answered with evidence: Eq. (3) has no oscillating term, so such a signal is not in the fit | — |
| D-06 | λ1 and λ2 differ, so two timescales exist | yes: two sites give two rates (paper, Sec. III, muon sites); Table I fits one time to λ2 only | blocked-by removed, since it fails on its own | — |
| B-02 | Neutron work shows coexisting phases | yes: only below 10 K, the claim is for the whole range | none | — |
| B-06 | The 46 K scale is the neutron transition, and rates jump there | yes: one point, no asymmetry loss | none | — |
| B-07 | Coexistence is known from neutrons | yes: the claim is that the amplitude ratio confirms it | none | — |
| C-05 | The claim says only "comparatively" homogeneous | yes: nothing measured distinguishes the two compounds in homogeneity | none | — |
| C-06 | 1:2 is the powder split of a static signal | no | answered with evidence | — |
| D-04 | Ref. 18 independently infers short-range correlations | yes, D-04 Literature: that is other evidence, not this fit | blocked-by removed, since it fails on its own | — |
| D-05 | The overall trend still falls with temperature | yes: Strongest reading keeps shorter times at high temperature | none | — |
| D-08 | Relaxation under 2000 G, and recovery far below what static fields of the calculated size allow, show the state is not simply static | no | verdict lowered to Partially Supported; severity stays Major | Fig. 8a,b and Sec. III ("remaining strong relaxation at short times"): 'not purely static' stands; homogeneity is still not tested |
| D-10 | The claim is only about maxima, which are visible | yes: the claim is Partially Supported; the disagreement affects the 2000 G rates as a whole | none | — |
| D-11 | The rates, not the amplitudes, carry the conclusions | yes: amplitudes are used in B-07, C-06 and as spectral weight transfer | none | — |
| E-03 | The fields explain the lost asymmetry | yes: the claim is agreement with the Gaussian | none | — |
| E-05 | Order of magnitude matches | yes: the matched number does not follow from Fig. 7 | none | — |
| E-06 | A spread of fields is expected from two sites and two structures | yes: Strongest reading | strengthened with the 2000 G comparison | — |
| F-01 | Coexistence and dynamics are both established | yes: Strongest reading keeps both | none | — |
| F-02 | The two compounds clearly differ | yes: that part is kept | none | — |
| F-03 | Ref. 18 also invokes competing exchange | yes: there it is a proposal too | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 said a uniform static kG field predicts the same incomplete recovery. The data recover far less (about 30 % at 2 K, against 61 to 90 % predicted), and persistent relaxation does support 'not purely static' | Block rewritten; I-5, Methods Topic 2 and E-06 updated | group_D, group_E, 05, 06 | D-08, E-06 | D-08: Unsupported to Partially Supported (Major unchanged) |
| 2 | E-02 judged the Ho sentence partly on the Gd moment, quoted from another sentence, and omitted that Ref. 18 calls the 8.1 K Ho moment nearly saturated | Split into E-02 (Ho) and E-07 (Gd) | 02, group_E, 04, 05, 06, citations.json | E-02, E-07, E-03 (depends on) | E-02: Contradicted to Partially Supported (Minor); E-07 new, Contradicted (Minor) |
| 3 | D-04 and D-06 were listed as blocked by D-03 although each also fails independently | blocked-by removed; depends-on kept | group_D | D-04, D-06 | no |
| 4 | D-07 said the 30 to 60 K spectra had not recovered; their initial asymmetry is complete | Wording fixed | group_D | D-07 | no |
| 5 | Gd width ratio "about 2000" | "2000 to 3000"; reply about a spread around a mean field answered; summary narrowed to what is contradicted | group_C | C-04 | no |
| 6 | C-06 did not answer the powder 2:1 reply | Added | group_C | C-06 | no |
| 7 | F-04 text said prior coexistence reports were overlooked; the paper cites them | Reworded | 06 | F-04 | no |
| 8 | D-10 did not mention that the 2000 G mismatch recurs at 30 to 60 K | Added | group_D | D-10 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The fit-validity condition γHlocτc < 1 is recalled theory, stated as such in the limits; no verdict depends on it.
