# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the session's network settings)

## 1. Sources

Record lookup (`verify_citations.py`): 10 of 12 match; C-005 and C-006 have no DOI or arXiv identifier. C-012's title is not in the reference text returned by the lookup by exact match; compared by hand, it is the same work.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | NIST attenuation table, chromium | none | could not open (pml.nist.gov refused) | — | set to unverified; it had been marked confirmed from a web-search excerpt. A-04 (Minor) keeps the estimate, marked |
| C-009 | Dolique et al. (2009) | abstract | abstract does not address the point (Phase 4) | — | stays unverified |
| C-011 | Nash (1986) | metadata | could not open | — | stays unverified |
| C-012 | Takeuchi & Inoue (2005) | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-010 (8 sources). C-001 (Europe PMC XML) and C-002 (OSTI abstract) were reopened; the quotations of C-003, C-004, C-005, C-007 and C-008 were matched in the copies on disk; C-010 rests on a catalogue abstract seen by web search.

A transition temperature for α-Sc to β-Sc (1337 °C), taken from a search excerpt with no entry in the citations table, was removed from C-03 and the synthesis.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | ratios 1 : 1.155 : 1.63 | 1 : 1.154 : 1.632 | 2.63/2.28, 3.72/2.28 | yes |
| C-03 | 2.275, 2.627, 3.716 Å⁻¹ for a = 4.78 Å | 2.277, 2.629, 3.718 | 2π√(h²+k²+l²)/a, sums 3, 4, 8 | yes |
| D-02, I-1 (old) | "values near 200 nm, q ≈ 0.003 Å⁻¹, below the 0.004 limit" | not a value | the triangles in Fig. 3c are clipped markers for values above the colour-bar range (they also appear at both plot limits in Fig. 3b) | no, removed |
| D-05 | Cu (200) 3.476 Å⁻¹ | 3.476 | 4π/3.615 | yes |
| A-03 | Ni:Cr 0.50 | 0.499 | 3.52/7.05 µmol/cm² | yes |
| A-04, I-1 | 70, 50, 130 nm at 0.20°, 0.19°, 0.25° | 71, 53, 134 nm | λ/(4π Im√(α² − αc² + 2iβ)), αc = 0.177°, µ/ρ = 32 cm²/g | yes (inputs unverified, C-006) |
| F-02 | steps 0.5 eV over 2.5 eV | 0.5 eV over about 2.6 eV | Fig. 7b, 6009.1 to 6011.8 eV | yes |
| E-12 | dark regions 40–90 nm | about 35–110 nm, typical 40–90 | Fig. 6c against the 200 nm bar, 300 dpi | yes |
| E-11 | Mn peak ≈ 0.35 near 1010 nm | same | Fig. 6g | yes |

## 3. Quotations

All 39 claim texts were compared with the paper's text. The script matched 33; the other six (A-01, B-03, C-02, E-05, F-01, G-03) match exactly once the page-number lines are removed. None is mislocated among those checked for Major findings.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for C-02, D-02, D-05, D-06, E-04 and G-02. The Group C and D summaries were recounted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | One gradient film measured in situ covers (t, T) in about 2 h, far faster than separate anneals | no | answered in the block and I-7; verdict and Major kept (the gain from autonomy is still untested) | — |
| C-03 | The ICDD card used is labelled β-Sc; a metastable fcc Sc is possible in films | yes, block | none; Major kept | — |
| D-02 | The abstract claims only a transition above 700 °C, not a size; Figs. 2d, 3c and 7c all show one | no | verdict raised to Supported | Fig. 2d regime III above 755 °C; Fig. 3c; Fig. 7c GISAXS boundary above 700 °C. The differing sizes are not part of the claim and remain under D-03 |
| D-03 | The measured points of Fig. 3c are themselves higher at later times | partly | answered with evidence; Major kept (onset at 2000 s and reproducibility open) | — |
| D-05 | The Cu-rich phase is shown by its (111) reflection and Ni loss by EDS, whatever overlaps the (200) | no | Unsupported → Partially Supported; Major → Minor | Fig. S2 (reflection near 3.0 Å⁻¹ above 700 °C); Sec. 3.2, p. 22; Fig. 6h. The paper also says elemental mapping is required (Sec. 3.4, p. 27), and it was done, so the parent-layer conclusion stands |
| D-06 | The sentence compares the phase changes with the pronounced rise above 700 °C, which they precede | no | Contradicted → Partially Supported; Major kept (the processing window still needs narrowing) | Sec. 3.4, p. 27, the sentence before the claim |
| E-04 | The claim says only "consistent with"; [32] says Cr content lengthens the Ni neighbour distance; EDS shows Cr entering | partly; the point from [32] was missing | answered with evidence; Major → Minor | Fig. 6h and Sec. 3.6, p. 32 (Cr diffuses into the parent layer); C-001. The Sec. 3.8 conclusion stands on EDS; only "indicate" needs a caveat |
| E-09 | The paper says higher-resolution EDS is needed | yes | none; the caveat is not carried into the abstract, so Major kept | — |
| E-10 | Sc2O3 and MnO show oxygen reaction; no Mn-Sc compound is seen | yes | none; Major kept | — |
| E-11 | The Mn peak is at the substrate edge, not at a V-Mn/Sc interface, and no compound forms | partly | wording of the peak's position corrected; Major kept (no passage explains the peak) | — |
| E-12 | 10 nm is the GISAXS length, and p. 23 says it need not be a domain size | yes | none; the conclusion attaches it to the V-rich domains | — |
| F-01 | The third task enters the multi-task posterior by construction, so XANES takes part in selection | partly (no log shows an effect) | none; Major kept | — |
| F-02 | Six films give a monotonic boundary falling about 130 °C, as oxidation kinetics would | yes | none; Major kept | — |
| G-02 | "Onset" means the start of the pronounced step in the time-temperature maps | no | answered in the block; Major kept; confidence High → Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Clipped out-of-range markers in Fig. 3c read as values near 200 nm, and used to argue the values break the linecut limit | Argument removed | group_D, synthesis | D-02, D-03 | with #2 |
| 2 | D-02 judged on size, which the claim does not state; the agreement of three data sets on the temperature was not credited | Block rewritten; I-1 now covers D-03 only | group_D, synthesis, methods | D-02 | Partially Supported (Major) → Supported |
| 3 | C-02 finding was a limitation the paper states in its next sentences | Block rewritten | group_C, synthesis, methods | C-02 | Partially Supported (Minor) → Supported |
| 4 | D-05 ignored the (111) reflection and EDS | Rewritten; old issue I-3 removed, issues renumbered | group_D, synthesis | D-05 | Unsupported (Major) → Partially Supported (Minor) |
| 5 | D-06 judged without the sentence that says what is preceded | Rewritten | group_D, synthesis | D-06 | Contradicted → Partially Supported (Major) |
| 6 | E-04 omitted that the cited source links Cr content to Ni neighbour distance | Added | group_E, synthesis, ref_32 | E-04 | severity Major → Minor |
| 7 | G-02 reply not addressed | Added | group_G, synthesis | G-02 | confidence High → Medium |
| 8 | C-006 marked confirmed without being opened | Unverified | citations, group_A, methods, synthesis | A-04 | no |
| 9 | Unlisted source for 1337 °C | Removed | group_C, synthesis | C-03 | no |
| 10 | Mn peak described as below the lower Sc layer | "Substrate-side edge of" the layer | group_E, synthesis | E-11 | no |
| 11 | Defences not stated for B-04 and E-09 | Added | group_B, group_E, synthesis | B-04, E-09 | no |

Final sweep: no source is marked as an error. A search of the phase files found no remaining use of the 200 nm argument or the 1337 °C value; each remaining use of C-006 is marked unverified or is listed in the citations table as such.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (probe-depth estimate in A-04, I-1, methods Topic 3 and checklist P-18); C-009 (reference [30], lattice contraction as Ni incorporation); C-011 (reference [29], Ni-Cr solid solution); C-012 (reference [27], mixing enthalpies, which G-01 and G-05 quote from the paper). No Critical finding exists and no Contradicted verdict rests on an unverified source.

Final counts: 17 Supported, 15 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate. Severity: 0 Critical, 11 Major, 11 Minor.
