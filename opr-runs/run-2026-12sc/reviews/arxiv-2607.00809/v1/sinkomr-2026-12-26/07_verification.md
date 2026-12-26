# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. One could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Pan and Yu 2022 (ref. 72) | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012 (11 sources). Records of all 12 entries match (verify_citations.py).

C-001 to C-004, C-009, C-011 and C-012 quotations or passages were checked against downloaded copies; C-005, C-006, C-008 and C-010 against OpenAlex abstracts. C-012 (ref. 35) was missing from the citations table although the C-03 block named it; it was added and opened as arXiv:2004.02908v1. Refs. [40]–[43] were named in the E-02 block without having been opened; the mention was removed, as nothing rested on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 non-TLS share | 93 %, 94 % | 93 %, 95 % | 2.03/2.193; 2.74/2.899 | no for Nb/V; corrected |
| D-01 removed loss | 0.8–1.3e-6 | 0.80, 1.27e-6 | 2.74−1.94; 2.03−0.76 | yes |
| D-05 ratio to α-Ta | 3–60 times | about 3–30 times | 1.44/0.537 = 2.7; 6.2/0.209 = 30 | no; corrected |
| D-04 loss increments | 0.26, 0.15, 0.18, 0.13e-6 | same | 1/Q(1) − 1/Q(1e5) from Fig. 8(a) values | yes |
| D-08 averaged fit error | 0.0196e-6, 2.5 % | 0.0191e-6, 2.5 % | sqrt(Σσ²)/4; /0.769 | value corrected |
| D-09 V error | 0.136e-6 | 0.136e-6 | sqrt(0.543² + 0.025² + 0.010² + 0.013²)/4 | yes |
| B-01 shortfall of Tc | 3–6 % | 2.6–6.5 % | 5.26/5.4; 5.05/5.4 | no; corrected to 3–6.5 % |
| C-02 oxygen depth | few at.% by 50 nm | 1.5–5 at.% at 50 nm, near 0 deeper | 600 dpi render of Fig. 5 | yes; the deeper level had been missed |
| C-02 lamella oxide | about 2 at.% | 2.3 at.% | 2 × 2 × 40/70 | arithmetic yes; not seen in the deep film |
| C-03 gas-to-V flux | about 6 % | 5.8 % | 1.08e17 / 1.87e18 | arithmetic yes; dropped as an explanation |
| A-03 2θ of V 002 | 61.1 deg | 61.1 deg | 2 asin(1.5406/3.03) | yes |
| D-11 kinetic estimate | about −0.5 % | about −0.5 % | Δλ from ρ and Tc; half of 0.004/0.42 | yes |

## 3. Quotations

All 34 claim texts were matched against the paper text: 30 exact, 3 ignoring symbols (C-05, D-04, D-05), 1 not found (C-03, split by a page break; checked by hand, verbatim). The D-03 text had "from 100 to 106", an extraction artefact for 10⁰ to 10⁶; corrected in the registry, block and claims.json. The quotations behind the Major findings and Contradicted verdicts (abstract, Sec. II.C, Sec. III, Conclusion, Fig. 3(a)) are verbatim. The C-001 quotation did not bear on the statements it was recorded for; replaced by a row of Table S3.

## 4. Consistency

No difference between blocks, synthesis table and claims.json before the changes. claims.json was rebuilt with build_claims.py --write; C-02 severity is Minor in all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | The Ta cap, deposited without breaking vacuum, changes only the top surface, so the non-TLS loss it removes is surface loss | partly | answered in block and synthesis; verdict and severity kept, Medium confidence. Judgement call: the reply does not cover H or O entering through an exposed surface and acting in the film, which Sec. III leaves open | — |
| C-02 (was Major) | The profile decays from the surface to near zero, which a lamella, background or growth-uptake artefact would not give | no; the review had offered uniform artefacts | severity lowered to Minor | Fig. 5 profiles: about 10 at.% at 20–30 nm under the cap, decaying; the conclusion that oxygen lies below the surface stands with a caveat on depth |
| C-03 (Major) | The wording is "likely", and Nb films show oxygen along grain boundaries [35] | partly | answered with evidence: ref. 35 saw boundary oxide only in one HiPIMS film with gaps; residual-gas alternative removed; kept Unsupported, Major (E-05 and the conclusion's boundary oxides must be narrowed) | — |
| E-05 (Major) | The abstract says "might be relevant" and "suggested"; Sec. III asks for more work | yes, after this pass | kept: the hedge covers the link to loss, not what the two techniques suggest about grain boundaries; a headline claim that is not Supported is at least Major | — |

Contradicted verdicts: B-04 was checked on the figure (main-panel axis repeats 4.8–5.4 K) and stands, Cosmetic. E-03 was checked against Sec. III and the Conclusion and stands, Cosmetic; a reader would take it as a dropped "not".

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 and synthesis offered uniform sources (specimen oxidation, growth uptake) against a profile that decays to near zero | alternatives rewritten; severity Major to Minor; moved to minor points | group_C, 05_methods, 06_synthesis, claims.json | C-02 | severity only |
| 2 | C-03 offered uniform growth uptake as an explanation | removed | group_C, 06_synthesis | C-03 | no |
| 3 | Ref. 35 not opened, no citation entry | opened; C-012 and ref_35.md added | group_C, group_E, 04_references, 01_checklist, citations.json, 06_synthesis | C-03, E-05 | no |
| 4 | Nb BOE result bearing on the hydride hypothesis omitted | added [C-002] | group_D, group_E, ref_22, 06_synthesis, citations.json | D-01, E-06 | no |
| 5 | "3–60 times" | about 3–30 times | group_D | D-05 | no |
| 6 | 94 %, 0.0196, "3–6 %" | 95 %, 0.0191, "3–6.5 %" | group_D, group_B, 06_synthesis, claims.json | D-01, D-08, B-01 | no |
| 7 | "100 to 106" in claim text | 10⁰ to 10⁶ | 02_claims_registry, group_D, claims.json | D-03 | no |
| 8 | C-001 and C-011 quotations did not bear on their use; access levels of C-002, C-011 | quotations and access updated | citations.json, 06_synthesis | D-05, D-10 | no |
| 9 | E-02 named refs. not opened; D-03 referred to "the same group" | removed | group_E, group_D | E-02, D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 72), cited by the paper for metallic V hydrides; the review states only that it could not be read. Published versions behind preprint readings (C-001 to C-004, C-009, C-011, C-012) were not opened.
