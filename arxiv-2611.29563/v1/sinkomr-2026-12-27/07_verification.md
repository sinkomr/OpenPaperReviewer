# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the network policy; no route around them was tried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Susi, Meyer, Kotakoski 2019 | full_text (preprint) | error: the title given was not the work's title | misattributed | title replaced with the Crossref title; status corrected; the argument is unaffected |
| C-008 | Shi et al. 2025 | full_text (preprint) | could not confirm: ~4% not in the preprint; published version not opened | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-009 (7 sources). All nine records were looked up with `verify_citations.py` (9 match on first author and year). Quotations of C-002, C-004, C-005, C-006 and C-007 were matched against the copies downloaded in this run; C-001, C-003 and C-009 against abstracts fetched again from Europe PMC. C-001, C-003, C-004 and C-009 remain abstract-only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3, B-06, D-06, A-03 | maxima separate only above 0.849 w; 32-33 pm | 31.7, 33.4 pm | two equal Gaussians are bimodal for d > 2σ = 2w/2.355 | yes |
| B-06 | histogram has no widths low enough (25-31 pm) | first two bins of Fig. 2g (about 21-31 pm) hold about 27 of 125 counts | read from the figure image | no: corrected |
| I-4, E-02 | recoil 845 eV; 0.11-2.4 displacements per 12 s | 845 eV; 0.11, 0.48, 2.4 (20, 5, 1 eV) | 2E(E+2mc²)/Mc²; McKinley-Feshbach, Z = 1; flux 8.8×10^4 e Å^-2 s^-1 | yes |
| I-3, B-06 | zero-point 12 pm rms, 29 pm FWHM at 140 meV | 12.2, 28.7 pm | σ² = ħ²/(2mħω) | yes |
| Methods, Topic 3 | 20-38 pm for 80-200 meV | 24-38 pm | as above | no: corrected |
| B-01 | +1.4%, -1.0% | +1.4%, -1.0% | 3.72/3.67; 4.14/4.18 from Fig. 2b | yes |
| E-06 | Px 36 → 64 µC cm^-2 | 36.5 → 64.2; Py -8.7 → -26.4 | ΣZδ/V with S12 values, two Oe, V = 385×389×385 pm³ | yes |
| A-05 | 62 pm | 61.7 pm | 0.66 λ^(3/4) Cs^(1/4) | yes |
| B-05 | about 3 times | 3.19 | 23.6/7.4 | yes |
| F-01 | 23 and 59 | 23.4, 59.5 | Table 1 | yes |
| F-03 | probe 42 pm | 41.9 pm | 0.51 × 1.97 pm / 24 mrad | yes |

**Simulated H width (84-104 pm).** The review called it the paper's lens-inclusive simulation. The paper does not show that. Fig. 3a and p. 8 cite Fig. S3, run at Cs = df = 0. Fig. S9d (84-104 pm) is taken from the "best-fit simulated image" S9b, whose forward model the caption does not state; S9b looks nearly the same as S6f, captioned as the combined wave and particle image, and the registry lists S9 as evidence for D-07. The wording was corrected everywhere. What remains: no simulation in the paper is shown to give narrow H in an image formed through the lens.

**Spacings against the DFT H-H bond.** The review said measured projected spacings (33 pm, "polymers") conflict with a 75 pm bond. A projected separation can be anything up to the bond length, so this does not follow. The argument was removed (I-3, I-9, D-03, D-05); the verdicts rest on other grounds.

## 3. Quotations

All 43 claim texts were matched against the paper text: 34 exact, 5 as words only (A-05, C-02, C-04, D-08, E-06), 4 not found by the program (D-04, D-06, E-05, F-01). The last four were compared by hand and match; the failures come from line and page breaks. Other quotations in the scrutiny blocks were not checked one by one.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | the paper's own microscope gives dYF 70 pm against about 55 pm | no | verdict lowered (Unsupported to Cannot Evaluate); severity lowered (Major to Minor) | Fig. 1c, p. 5: the two numbers differ on this instrument. The general direction rests on refs. 19, 20, not read in full. No conclusion rests on the literature statement; resolution claims are judged under A-03, A-04, B-07 |
| A-03 | S1 profiles at 30-44 pm, some columns narrow | yes | none | — |
| A-04, B-07, B-08 | diffractograms show only periodic spacings; H samples reach further | yes (wording "only answer" corrected) | none | — |
| B-03, B-04 | EELS uptake; more inter-row intensity than in Ti; H markers in ABF, DPC, ptychography | no | answered with evidence | — |
| B-05 | 23.6% is still about 3 times 7.4%; supplement of ref. 25 might differ | partly | confidence lowered to Medium; severity kept (the advantage drawn from unlike quantities must be withdrawn) | — |
| B-06 | some widths are narrow enough | no (stated wrongly) | answered with evidence | — |
| C-02 | wave behaviour is accepted for heavy atoms; particle character claimed only for light ones | no | answered; verdict lowered (Contradicted to Unsupported); severity stays Critical | pp. 9-10, 16: heavy-lattice diffraction does not contradict the sentence; the λ/d criterion still cannot select light atoms |
| C-03 | particles are not subject to the CTF | yes (lens in Fig. 3h) | basis narrowed; S9d removed | — |
| C-05 | sin² is the ballistic term, only sin is interference | no | answered with evidence | — |
| C-06 | a ratio is implied by the three widths | no | answered in block | — |
| C-07, D-08 | in-specimen maps and hybrid series show the limits | yes | none | — |
| D-01 | SIMS on crystals, gating described | yes | none | — |
| D-02 | offsets measured; DFT model polar | yes | none | — |
| D-03 | Methods state the polar structure is well reproduced; H-H comparison was invalid | partly | answered; invalid argument removed | — |
| D-05 | bond can project to short spacings | no | invalid argument removed | — |
| D-06, F-04 | Fig. 4d inset shows maxima 14 pm apart | no | answered with evidence | — |
| D-07 | heavy lattice reproduced; H amount is a fit parameter | yes | basis corrected | — |
| E-01 | single frames are 0.6 s against 5-8 s STEM frames | partly | severity lowered (Major to Minor) | p. 19 (0.6 s), p. 21 (8.39 and 5.24 s): the claim of faster frames stands; sparse sampling is carried by E-02 and E-03 |
| E-02, E-03, E-07 | species are called "probable"; changes are visible | yes | none | — |
| E-04 | assigned only "roughly" | yes; the assignment feeds the conversion scheme of Fig. 5g | none | — |
| E-05, E-08 | distributions and distances differ between frames | yes | none | — |
| E-06 | Oe x-offset unchanged, so not a simple tilt | no | answered in block | — |
| F-02 | the conclusion also rests on the authors' own ptychography | no | severity lowered (Major to Minor); confidence lowered to Medium | p. 15: own ptychography gives RH/Ti about 3%, so correcting the ref. 25 numbers leaves the comparison's conclusion as judged in F-03 |
| F-03, F-05 | faster, higher SNR; narrow in-specimen widths | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | simulated H widths called lens-inclusive | forward model stated as far as the paper gives it | group_B, C, D, 05, 06 | B-03, C-03, D-07 | no |
| 2 | projected spacings set against the 3D H-H bond | argument removed | group_D, 06 | D-03, D-05 | no |
| 3 | histogram said to lack narrow widths | lower tail acknowledged | group_B | B-06 | no |
| 4 | zero-point range | 24-38 pm | 05 | — | no |
| 5 | C-006 title | replaced | citations.json, 06 | E-02 | no |
| 6 | defence pass | see section 5 | group_A, C, E, F, 04/ref_19, 06, claims.json | A-02, C-02, E-01, F-02, B-05 | A-02, C-02 |
| 7 | "only reply" to the resolution objection | "direct reply"; I-6 heading softened to match what was read | group_B, 06 | B-07, B-05 | no |

Final sweep: C-006 is used with its corrected title; no source marked as an error is otherwise in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the note in section 6 of the synthesis that the preprint of ref. 13 does not contain the ~4% value). No verdict rests on it.
