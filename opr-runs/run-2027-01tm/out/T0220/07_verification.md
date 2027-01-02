# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them)
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): the eight entries present all matched. Notice on record: an erratum to C-001 (doi:10.1038/nphys1779), not opened. C-009 was added (paper ref. 27, whose year the review corrects); it was entered from the Phase 1 record lookup. The copies saved from Phase 4 were searched for each recorded quotation or statement.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Wang et al., PRL 109, 127401 (arXiv:1208.4782v1) | full_text | error | unsupported | surface-population rise is under 1 ps, not "over picoseconds"; patched in B-11, I-5, ref_46 |
| C-005 | Glinka et al., arXiv:1504.05621v1 | full_text | error | unsupported | source proposes photo-induced DC fields, not "interface fields"; patched in A-01, B-06, B-11, C-02, P-18, I-3 |
| C-008 | Jiang et al., Chin. Opt. Lett. 21, 043801 | metadata | could not open (content not read) | — | stays unverified; no verdict rests on it |
| C-009 | Neufeld et al., Phys. Rev. X 13, 031011 | metadata | could not open (content not read) | — | unverified; used only for a year |

Valid: C-001, C-003, C-004 (abstract; recorded quotation accepted, not reopened), C-006, C-007 (5 sources).

## 2. Numbers

Values read from Figs. 3, 4, 5b, 5c, S6b (images viewed) and from Eqs. (2), (4a).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, §2 | 25× summed even yield | 25 | 1.00 / 0.04 | yes |
| B-02 | 34–90 by order | 40, 34, 90 | 1.0e-2/2.5e-4; 3.4e-3/1e-4; 1.8e-2/2e-4 | yes |
| B-03 | H5 about 20× H6 (ΓK) | 19 | 0.35 / 0.018 | yes |
| I-4, B-04 | even orders 3% at 6 nm | 3.2% | 0.0100 / 0.31 | yes |
| I-4, B-04 | H5 about 80–90% of summed peaks | 79%, 92% | 0.45/0.574; 0.35/0.382 | yes, approximately |
| B-10 | 5.5× rise, 4% transmission change, 1.2× for fifth power | 5.6, 3.7%, 1.20 | 0.0100/0.0018; 0.836/0.806; 1.037^5 | yes |
| I-1, C-05 | H6 contrast 0.4, ratio 2.3 at −1.5 ps | 0.40, 2.3 | (1.0−0.43)/1.43; 1.0/0.43 | yes; the inference drawn from it was too strong (section 6) |
| I-2, D-05 | anomalous current ~100× below total at H4, above at H8 | as stated | Fig. S6b, log scale | yes |
| D-08 | prefactor 1/2, paper prints 1/4 | 1/2 | ⟨u+\|∂u−⟩ = (e^{-iφ}/2)(∂θ − i ∂φ sin θ); p. 12 image shows 1/4 | yes |
| §4 wording | τ = 3475 a.u. is a half-width, not the FWHM | τ is the FWHM of the cos² field envelope | cos²(πt/2τ) = 1/2 at t = ±τ/2; intensity FWHM 0.728τ = 61 fs | no: finding removed |

## 3. Quotations

All 42 claim texts were matched by `build_claims.py` against the paper's text: 39 exactly, 1 as words only (E-01, split by a page number), 2 not found (D-01, D-08: line break and symbols). D-08 was compared with the page image and D-01 and E-01 with the text by hand; all three are verbatim. Short quotations in the synthesis ("dominated by the surface states", "nearly two orders of magnitude") match.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks. No verdict, severity or confidence differs between blocks, synthesis tables and `claims.json`. Counts: 14 Supported, 14 Partially Supported, 8 Unsupported, 1 Contradicted, 5 Cannot Evaluate; 6 Major, 21 Minor, 1 Cosmetic, no Critical.

## 5. Defence pass

Severity was re-rated on the rubric's tests for each Major finding; none changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Buffer layer reduces twinning (p. 11); even yield changes monotonically over 6, 7, 8 nm, so film scatter is not the cause | partly: monotonicity was not addressed | answered with evidence (a systematic thickness-dependent property would also be smooth); stays Major | — |
| B-04 | The sentence concerns even and commensurate orders; the H5 exception is stated on p. 8 | yes | answered: the conclusion on p. 7 still says surface states dominate at 6 nm, so the caveat is not carried through | — |
| B-06 | Even orders are dipole-forbidden in the bulk; SI §1 rules out interference and layer parity; 6 nm is above the gap onset | yes, block and I-1 (interfaces, twins, hybridization) | none | — |
| B-11 | Offered as an attribution, with phonon or defect mediation (SI §1) and prior work | yes; the conclusion states it without a test | none | — |
| C-05 | Nulls at 50 nm and in H5 show the separation works | yes: it flags a polar part but does not identify its source or quantify shares | none | — |
| D-05 | Switching R off removes even orders (Fig. S5); Ω enters the perpendicular current (Fig. S6b) | yes, I-2 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Claimed the paper mislabels τ = 3475 a.u. as FWHM; the paper is correct | statement removed | 06 | — (wording list) | no |
| 2 | C-005 described as attributing the SHG trend to interface fields; range misstated | reworded to photo-induced DC fields, 10 vs 40 nm | group_A, group_B, group_C, 01, 06, citations | A-01, B-06, B-11, C-02 | no |
| 3 | C-002 transfer said to build up over picoseconds | under 1 ps, about 8× the pulse | group_B, ref_46, 06, citations | B-11 | no |
| 4 | −1.5 ps contrast called hard to reconcile with the THz field; sign agreement with the field omitted | recast as an undiscussed open point | group_C, 06 | C-05 | no |
| 5 | Replies from the paper not addressed | monotonic trend (A-01) and p. 7 conclusion (B-04) added | group_A, group_B, 06 | A-01, B-04 | no |
| 6 | Ref. 27 record used without a citation entry | C-009 added | 01, 06, citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (record only: that a further theory paper on separating surface and bulk harmonics exists; E-01), C-009 (record only: the year of ref. 27). No Critical or Major finding and no Contradicted verdict rests on either. Refs 44–46 were read as preprints and ref. 47 as an abstract.
