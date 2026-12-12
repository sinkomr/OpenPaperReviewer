# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent. To make up for this, the sources were re-checked by script, the numbers recomputed by script, and the quotations compared by program against a fresh text extraction of the PDF, not against the agent's working notes.
Web access: yes (arXiv, Crossref, OpenAlex, Semantic Scholar, APS abstract pages; APS/Elsevier/IOP/ACS full texts returned HTTP 403; figshare, repo.uni-hannover.de, degruyterbrill.com and one aggregator site were not reachable from this session)

## 1. Sources

All 13 sources were run through `scripts/verify_citations.py` (13 record matches). C-012's record lists no authors (title, venue, volume and pages confirmed); the author name given in the review is not confirmed by the record, as noted in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Hild et al., Surf. Sci. 512, 117 (2002) | metadata | could not open | | kept as unverified; no verdict rests on it (C-12 is judged on the paper's own Fig. 2c) |
| C-010 | Fink et al., Surf. Sci. 718, 122010 (2022) | metadata | could not open | | kept as unverified; C-15, C-16 note it was not read; no negative verdict rests on it |
| C-011 | Pedri, Toppozini, Gallagher, Surf. Sci. 601, 924 (2007) | metadata | could not open | | kept as unverified; triage only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-012, C-013 (10 sources). C-006 is valid for what this review attaches to it (the source studies surplus Au/H on Si(553)-Au). The specific 0.03 ML figure the paper cites it for is not in the abstract, and the review records that as "Could not access" in `04_references/ref_46.md`.

A search-engine summary of Hild et al. (C-009) was seen during Phase 4. It was not used as evidence and is not quoted anywhere in the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| group C header; C-06 | (775) 8.47°, (332) 10.02°, (553) 12.26°, (331) 22.0° | 8.47, 10.02, 12.27, 22.00° | cos θ = (2h+k)/(√(2h²+k²)·√3) | yes |
| group C header | terrace widths 21.0, 17.7, 14.4, 7.8 Å | 21.06, 17.73, 14.41, 7.76 Å | 3.135 Å / tan θ | yes |
| B-01 | 15.6 and 22.7 %SBZ | 15.63, 22.65 % | 3.33 Å / 21.3 Å; 3.33 / 14.7 | yes |
| C-06 | f(332) = 0.845 | 0.844 | f = tan α / (sin θ − tan α cos θ + tan α), α = 8.47° | yes |
| C-09 | f(553) = 0.690; 0.641 ML | 0.689; 0.641 ML | as above; 0.690·0.48 + 0.310·1.0 | yes |
| C-09 | 0.58–0.61 ML with 0.8–0.9 ML on (111) | 0.579, 0.610 | 0.690·0.48 + 0.310·{0.8, 0.9} | yes |
| C-10 | 0.38 ML double chain on (332); 0.46–0.47 ML average | 0.381; 0.468 | 0.32·21.3/17.9; 0.37·0.845 + 0.155 | yes |
| C-10 | triple chain leaves ~0.10 ML locally on (111) | 0.098 ML | (0.48 − 0.55·0.845)/0.155 | yes (corrected, see §6) |
| E-02 | (111) ≈ 61 % at 0.96 ML with (331) | f(331) = 0.386, (111) = 61.4 % | as above with θ = 22.0° | yes |
| D-09 | ratio ≈ 1.4 | 615/435 ≈ 1.41 | values read from Fig. 4 at 0.12 Å⁻¹ | yes (read from figure) |
| D-02 | HWHM/E ≈ 0.25–0.4 | 60/150 = 0.40; 150/600 = 0.25 | values read from Fig. 5(b) | yes (read from figure) |
| C-03, C-05, C-07, C-12 | peak positions (%SBZ) | digitized from a 600-dpi rendering | axis calibrated on the red dashed markers (0, 22.6 %SBZ); grey markers then read −31.2 and −15.8 (expected −31.4, −15.7) | yes, ±1–2 %SBZ |
| C-05 | mixed-terrace mean ~18 Å → ~18.5 %SBZ | (21.3 + 14.7)/2 = 18.0 Å; 3.33/18.0 = 18.5 % | equal mixture | yes |

## 3. Quotations

All 48 claim texts were compared by program with a fresh `pdftotext` extraction of the PDF after normalizing punctuation and symbols. 42 matched directly. The six that did not (B-06, C-10, D-05, D-10, D-11, E-04) were checked by hand. Each one fails only at a page or column break, or at the symbol θ, which the extraction drops. All are verbatim. Locations were checked against the page images. Quotations from sources were compared with the opened text (C-003, C-004 full text; others against the abstracts as fetched).

## 4. Consistency

Verdict, severity and confidence were compared across the group files, the synthesis Appendix A and `claims.json` (which is generated from the group files by script). One inconsistency was found: C-18, a headline claim judged Partially Supported, had severity Minor. The rubric rule makes a headline claim that stands only in narrower form Major. See §6. After correction, all three agree for all 48 claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-05 (332) | The first-order spot sits at 19 %SBZ, exactly the (332) value. Fig. S2(b) shows a regular step-train row, and the 0.48 ML plasmon differs from both (775) and (553), so it is not a simple mixture. | Partly. The review notes the distinct plasmon (E-01). But a random two-width mixture also gives an intermediate first-order position, and the higher orders do not follow 19 %SBZ multiples (Fig. 2c). The paper itself defers the structure to microscopy (Sec. IV). | none; verdict kept Partially Supported (Major) |
| C-13 (111) above 0.40 ML | Geometry requires flat areas as soon as any facet steeper than (775) forms, so coexistence above 0.40 ML follows. | Yes. The review accepts coexistence where steeper facets are shown, but the abstract says "evident from" √3×√3, which appears only from 0.56 ML, and the text itself says (111) areas are invisible at 0.48 ML. | none |
| C-14 sequence | The text hedges (331) ("compatible with") and calls for microscopy of (332). | Yes. The abstract states the sequence without hedges; the review judges the abstract wording. | none |
| C-15 quasi-1D cause | The double-chain motif is preserved on (553) facets (×2 streaks, plasmon match), and Ref. [30] gives the energetics of surplus Au. | Partly. [30] could not be opened (C-010) and is not used against the claim. The review credits the preserved motif and keeps Partially Supported, not Unsupported. | none |
| C-18 2D mixing | The (111)-√3×√3 areas are 2D and anisotropic in their incommensurate stacking-fault network (Fig. 2b), so "anisotropic 2D properties" refers to structure. | Yes. The review's strongest reading accepts the structural sense. The conclusion speaks of "2D properties" while the electronic response stays 1D. | severity corrected to Major per rubric (see §6) |
| E-01 fingerprints | The 0.48 ML dispersion is unlike any other, so it identifies a distinct facet. | Yes. The review credits it as showing a distinct state, but not which facet. | none |
| E-02 insulating | The abstract says "suggests"; the text says "insulating or has very low conductance". | Yes. The verdict (Partially Supported) adopts that narrower form. The review's remaining point is that the paper's discriminating argument does not discriminate, and that the cited-literature context (metallic α-√3 pockets, C-003, full text) is missing. | none |
| E-04 HWHM → 0 | The guide line in Fig. 5(b) passes near the origin within the error bars shown. | Yes. Accepted for 0.32–0.64 ML. "For all θAu" is not shown for 0.40/0.96 ML, and there are no intercept uncertainties. | none |
| E-05 e-h dominant | The conclusion already says "fully compatible". | Yes. That is the review's strongest reading; the abstract's "dominant" is what is not established. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-18 is a headline claim judged Partially Supported but had severity Minor. The rubric makes such a claim Major (a headline whose narrower form stands). This was an error in applying the rubric, and it was found by the validator. The change follows the rubric's own definition, not convenience: the abstract sentence's electronic sense does not hold, and that is a substantial conclusion. | Severity Minor → Major; added finding 3.2(f) to the synthesis and removed C-18 from the minor list | 03_scrutiny/group_C.md; 06_synthesis.md; claims.json | C-18 | no (verdict unchanged; severity changed) |
| 2 | C-10 check said the triple chain leaves "~0.08 ML locally"; recomputed value is 0.098 ML | Text corrected to ~0.10 ML (agrees with the paper's "about 0.1 ML") | 03_scrutiny/group_C.md | C-10 | no |
| 3 | `claims.json` basis entries lacked the "paper:" prefix for several locations | Prefixed | claims.json (generator script) | many | no |
| 4 | Registry F-03 listed E-01 under Depends on, although F-03 rests on the LEED–EELS coincidence and not on facet identification | Depends on changed to C-07, D-05, D-06, D-07 | 02_claims_registry.md | F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error). The three unverified sources (C-009, C-010, C-011) are cited only as "not read" or "not opened".

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 (Hild et al. 2002, paper's [5]): the paper's attribution of earlier (331) facets. The review makes no statement that depends on its content.
- C-010 (Fink et al. 2022, paper's [30]): the paper's DFT basis for surplus-Au accommodation (C-15, C-16, D-10). The review says only that it could not be read.
- C-011 (Pedri, Toppozini, Gallagher 2007, paper's [7]): triage only.
No Contradicted verdict and no Critical severity appear in the review.
