# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced the review)
Web access: yes, partial (arxiv.org, api.crossref.org, api.semanticscholar.org and www.nature.com were reachable; publisher sites were not)

## 1. Sources

Thirteen outside sources are cited in phases 1 to 6; a search of the phase files for citation ids, DOIs, arXiv numbers and URLs found no source without an entry in `citations.json`. The record lookup (`verify_citations.py`) returned 13 matches. Ten sources were opened again in this phase, fetched independently, and every quotation and figure the review attributes to them was searched for in the fetched text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Zeiger et al., Phys. Rev. B 45, 768 (1992) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-011 | Stevens, Kuhl & Merlin, Phys. Rev. B 65, 144304 (2002) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-012 | Zhong et al., Nano Lett. 18, 1483 (2018) | metadata | could not open | — | stays unverified; its gap is quoted second-hand from C-001 and C-003, and said to be so |

Valid: C-001, C-002, C-003, C-004, C-007 (full text, arXiv PDFs); C-005, C-006 (abstracts in the Crossref records); C-008, C-013 (abstracts on the arXiv listings); C-009 (abstract on the article page) (10 sources).

What was confirmed in the sources behind Critical and Major findings:

- C-001: the recorded quotation; "about 1.1 eV" and "about 1.6 eV"; the band edges at Γ and T2; masses of 1.26 and 0.61 m0; "the three lowest frequency optical phonons are cluster twisting modes"; the 2.6 THz coupling frequency.
- C-002: the saturation densities; "quasi-flat electronic bands"; "almost twice that of electrons in intrinsic Si" (mean squared displacement at 1.1 ns); fluences of 0.7 to 2.8 μJ/cm².
- C-004: the recorded quotation; "is often impossible"; "must be considered"; 560 occupations; 1.74 mJ/cm² and 5.41 × 10²⁰ cm⁻³; the Kramers–Kronig step; a pump of about 50 fs; the 10-degree geometry.
- C-006: the cubic density dependence of the Auger rate in Re6Se8Cl2 (abstract).
- C-007: the recorded quotation; "−0.05(2)π rad" and "−0.04(5)π rad"; "All the excited electrons are thus likely to cause a weakening of the intra-chain bonds". The words "hole-mediated" do not occur in it; its summary speaks of coupling of "the photo-excited holes and electrons" to the phonon. The review's statement that it does not attribute the displacive force to holes stands.
- C-009: the recorded quotation and "blue shift" (abstract); the material is ZnO.
- C-005: the recorded quotation (abstract); no frequency is given in the abstract, as the review says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01; synthesis I-1 | amplitude factor 0.055 and lag 87° at 3.6 THz; 0.11 and 84° at 1.8 THz | 0.0552, 86.8°; 0.110, 83.7° | ωτ = 2π × 3.6 × 0.8 = 18.10 and 2π × 1.8 × 0.8 = 9.05; factor 1/√(1 + ω²τ²); lag arctan(ωτ). The formula was derived again from Q″ + ω²Q = F₀(1 − e^(−t/τ)) with Q(0) = Q′(0) = 0, and checked by numerical integration (0.057 and 0.113) | yes |
| E-01; synthesis I-4 | fit period 0.56 ± 0.02 ps, 1.78 THz | 0.562 ps; 1.78 THz. Independent re-reading of the figure: 0.557 ps | (1.73 − 0.045)/3. Re-reading: the dashed curve's maxima in the embedded image at x = 206, 330, 455, 580 px, with 0 ps at 196 px and 224 px per ps, give 0.045, 0.60, 1.16, 1.71 ps | yes |
| E-01 | a 270 fs sine completes 6.9 cycles in 1.87 ps; the drawn curve 3.3 | 6.93; 3.33 | 1.87/0.27; 1.87/0.562 | yes |
| E-01 | 1/(270 fs) = 3.70 THz; resolution about 0.5 THz | 3.70; 0.53 | 1/0.27; 1/1.9 | yes |
| E-01 | Fourier maxima at 1.53, 3.52, 5.06, 6.06 THz; heights 0.63, 0.78, 0.86 of the tallest | 1.54, 3.51, 5.07, 6.07 THz; 0.63, 0.79, 0.86 | vertex pixels re-read in Fig. 4b (82.75 px per THz; heights 126, 158, 172 against 201 px) | yes |
| E-03 | first maximum 29° from cosine; 70 fs is 45° of 0.56 ps and 93° of 270 fs; quarter period 67.5 fs | 28.8°; 44.9°; 93.3°; 67.5 fs | 0.045/0.562 × 360; 0.07/0.562 × 360; 70/270 × 360; 270/4 | yes |
| E-05 | swing 2.8 ×10⁻⁴, 1.6 times the pre-zero spread of 1.7 ×10⁻⁴ | 2.8; 1.65 | the drawn fit runs from 6.65 to 9.45 ×10⁻⁴ (re-read); 2.8/1.7 | yes, but the block gave the data range (6.4 to 10, a span of 3.6) beside a swing of 2.8 without saying the swing is the fit's; wording corrected (correction 3) |
| C-04 | electron feature falls to 0.54; model ratio 0.63 | 0.54; 0.63 (0.67 on re-reading) | 1.4/2.6; 1.7/2.7. Re-reading of Fig. S5b: −2.67 and −1.80, ratio 0.67, within the stated reading uncertainty | yes |
| C-04 (added in this phase) | electron minimum at 59.4 eV in both lineouts; model minimum at 59.1 eV for Ee = 2.5 eV | 59.40 eV at 0.07 and 2.3 ps; 59.11 eV | lowest pixel of each solid lineout in Fig. 3b (86.75 px per eV); minimum of the Ee = 2.5 eV curve in Fig. S5b (74 px per eV) | — |
| D-02 | summed Se hole signal 2.35 early, 2.0 late (×10⁻⁴) | 2.35; 2.0 | 2.1 + 0.25; 1.0 + 1.0, with the values re-read from Fig. 3d (2.1, 0.25; 1.0, 1.05) | yes |
| B-05, D-01, D-05 | 0.8 eV and 1.9 eV above the CBM; cutoffs 1.1 eV apart | 0.8; 1.9; 1.1 | 2.0 − 1.2; 3.1 − 1.2; 3.1 − 2.0 | yes |
| B-07 | peak ratio 0.84–0.85 at both delays; negative lobe falls by about a third | 0.836 and 0.853; 0.36 | 9.2/11.0; 5.8/6.8; (2.5 − 1.6)/2.5 | yes |
| Methods Topic 2; A-04 | about 1.2 pairs per formula unit | 1.22 | 4.1 × 10²¹ cm⁻³ × (6.67 Å)³ = 4.1 × 10²¹ × 2.967 × 10⁻²² | yes |
| Methods Topic 2 | temperature rise about 900 K, or 560 K; depth 44 nm | 913 K; 559 K; 44.2 nm | 4.1 × 10²¹ × 3.1 × 1.602 × 10⁻¹⁹ = 2036 J/cm³; 48 k_B / 2.97 × 10⁻²² cm³ = 2.23 J cm⁻³ K⁻¹; 2036/2.23; × 1.9/3.1; 9 × 10⁻³ J/cm² / (3.1 eV × 4.1 × 10²¹ cm⁻³) | yes |
| F-03 | 2,300 to 9,100 times the saturation density | 2,278; 9,111 | 4.1 × 10²¹/1.8 × 10¹⁸; 4.1 × 10²¹/0.45 × 10¹⁸ | yes |
| B-06 | fit near 5.0 ×10⁻⁴ one time constant after the peak | 5.02 | 2.7 + (9.0 − 2.7)/e | yes |
| A-01 | PBE gap 0.4 eV (about 25%) below the measured gap | 0.4; 25% | 1.6 − 1.2; 0.4/1.6 | yes |

Figure values read again from the embedded images (extracted with `pdfimages`): Fig. 4a (fit maxima, data extremes, pre-zero points), Fig. 4b, Fig. 3b, Fig. 3d, Fig. S5b and S5c, Fig. 2a (the negative band is darker near 0.38 and 0.92 ps, as E-04 says), Fig. 2c and S4b (the Re-edge electron spectra differ strongly between Ee = 2.0 and 3.1 eV, as B-05 says), Fig. 2d, Fig. S2a and S2b. Every reading agreed with the review's within its stated uncertainty.

## 3. Quotations

Claim texts: all 41 were matched exactly against the paper's text by `build_claims.py`. The locations of the 16 Critical and Major claims were checked by hand against the page breaks of the PDF text and are right.

Other quotations: all 199 quoted strings in `03_scrutiny/`, `04_references/`, `01_checklist_and_references.md`, `05_methods.md` and `06_synthesis.md` were matched mechanically against the paper's text and the fetched sources. Eighteen were not found by the match:

- Two were not verbatim and are corrected (corrections 4 and 5): "no decrease in amplitude" in the B-02 summary, and "Minimal electron thermalisation" in the heading of issue I-2.
- Three are verbatim but broken in the extracted text by a page number or by the remains of an equation, checked by hand: the quotation on p. 10 in F-01 ("photoexcited holes transporting … mediate coherent phonon oscillations"), and the definition of the signal quoted in `05_methods.md` and `ref_S3.md`.
- Two are labels printed in figures, checked against the images: "Hole thermalization and diffusion" (Fig. 4c) and "Normalized Intensity (a.u.)" (Fig. S3).
- Four are the review's own phrases set in quotation marks, not quotations from the paper: "electrons do not relax" and "electrons relaxed before the first lineout" (B-05), "cooling before the first lineout" (synthesis I-2) and "Established in part" (synthesis section 9). Left as they are.
- Seven are text lying between two separate quotations on one line, an artefact of the match.

## 4. Consistency

`build_claims.py` reported no problem and no warning before and after the repairs. After the repairs, the verdict, severity, confidence and tier of all 41 claims are the same in the scrutiny blocks, in Appendix A of the synthesis and in `claims.json` (compared by program: 0 differences). The counts in the synthesis and in the Group C summary were changed with C-04. Each of the 16 Critical or Major claims appears in exactly one issue heading of section 3.

Sources: `used_for` in `citations.json` lacked the label `synthesis` for the twelve sources the synthesis cites in its text, and lacked A-05 and B-05 for C-004; added (correction 6).

## 5. Defence pass

Each severity was rated again on the rubric's tests before reading the rating given. One verdict was lowered; no severity changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Unsupported, Critical) | The oscillation appears in the hole-assigned positive signal (p. 10), so holes couple to the mode; the photoexcited holes act from time zero, and "drives" is meant loosely. | Yes, in the block: a force present from time zero is set up by the excitation, not by a 0.8 ps transfer, and the body text says the transfer itself "displacively excites" the phonon (p. 11); E-04 answers the first part. | none. Re-rated: the causal statement has no supporting measurement and no narrower causal form stands; a headline claim that does not stand is Critical. Its basis is in the paper (abstract; p. 10; Fig. 2d; Fig. 4a, 4c). | — |
| E-01 (Contradicted, Major) | The 270 fs comes from the Fourier transform, whose tallest point is marked 3.6 THz (Fig. 4b); the dashed curve is a guide. | Yes: the claim says the "fit curve" displays 270 fs, the curve drawn has a period of 0.56 ps (re-read here: 0.557 ps), and the Fourier maximum is one 0.5 THz step with neighbours at 63–86%. | none. Re-rated Major: the frequency carries the mode assignment and must be given evidence it lacks. The paper's stated range of 1.69–5.25 THz would hold either value, so the phonon reading survives in changed form. | — |
| C-04 (was Contradicted, Major) | The 59.3 eV feature keeps its energy and shape between 0.07 and 2.3 ps and is matched by the same Ee; in the model, cooling would move it. Its amplitude falls, which is loss of signal, not thermalisation; the caption's word is loose. | No. The block read the fall as the size the model gives for a lower cutoff, and did not weigh that the feature does not move. Its own Alternatives named population loss. | verdict lowered to Unsupported; severity stays Major (the flat-band inference still lacks this leg); confidence Medium. | Fig. 3b, p. 7: the electron-assigned minimum is at 59.4 eV in both lineouts. Fig. S5b, p. 20: lowering Ee to 2.5 eV moves the model minimum to about 59.1 eV. Page 9: the text calls the trace "a decrease in electron signal". The data are therefore not inconsistent with the claim; they do not establish it either, because cooling and loss of population are not separated, and the caption still calls the decay thermalization (C-06). |
| B-05 (Partially Supported, Major) | The cutoffs are "phenomenological" and "do not imply" carrier energies (p. 6; SI p. 19); the Se edge probes "higher energy electrons" (SI p. 19; Fig. S5 caption), so different cutoffs at the two edges are expected. | Yes: the Re-edge calculation changes strongly between Ee = 2.0 and 3.1 eV (Fig. 2c, S4b; confirmed on the images), so the Re edge is sensitive to those states; and the paper itself reads smaller cutoffs as thermalisation (p. 6). | none. Re-rated Major: a narrower form of a headline claim stands. The paper states the limit for the Se edge only (p. 9), and its conclusions go on to ignore it. | — |
| D-01 (Partially Supported, Major) | "Infer" is a weak word; the calculated bands are flat (Fig. 1c) and the spectra agree with that. | Yes: that agreement is the narrower form the block gives; the Introduction says "confirm". | none. Major: narrower form stands. One sentence of the block was reworded to follow C-04 (correction 2). | — |
| D-05 (Partially Supported, Major) | Hole features change shape and the electron feature does not, which is a real contrast. | Yes: no observable responds to dispersion or spatial extent; the electron amplitude falls at the hole features' rate. | none. Major. | — |
| C-07 (Unsupported, Major) | The model needs a 0.6 eV deeper hole cutoff at Re; the Re signal is also the larger. | Yes: one step of a four-point grid chosen by eye; the model "does not account for carrier density" (SI p. 19), so no population share follows. | none. Major: the starting condition of a headline claim lacks evidence. | — |
| D-02 (Partially Supported, Major) | Page 9 defines the transfer: thermalisation towards Γ, where Se weight rises, "is equivalent to" transfer; the 57.5 eV feature grows. | Yes: the block quotes that sentence and treats the claim as a re-description; the summed Se hole signal does not rise (2.35 to 2.0, re-read). | none. Major: narrower form stands. | — |
| B-07 (Unsupported, Major) | Component 1 has the two-peak shape of the hole-only calculation (Fig. 2c, top); three components rebuild the map. | Yes: a single component has a fixed shape (ratio 0.84–0.85 at both delays, re-read) and carries the negative lobe; components 2 and 3 are shown only as an unspecified average. | none. Major: the decomposition named in the abstract rests on it. | — |
| B-08 (Unsupported, Major) | Fig. S2b shows a derivative-like feature at 46.5 eV that decays; reference [35] gives the mechanism. | Yes: no edge shift is measured; the source reports blue shifts in ZnO (confirmed in its abstract). | none. Major: one of the four contributions named in a headline claim. | — |
| F-02 (Partially Supported, Major) | Both edges are measured; electrons and holes are separated at both. | Yes: that is the narrower form given; band-gap and phonon terms are shown at Re only. | none. Major. | — |
| E-02 (Unsupported, Major) | Reference [18] identifies the twisting mode, and the stated range holds the frequency. | Yes: the range holds both 1.8 and 3.6 THz and has no source; reference [18] could not be read beyond its abstract, which the block says. | none. Major. The verdict rests on the paper (unsettled frequency, unsourced range), not on the unread source. | — |
| E-03 (Unsupported, Major) | The drawn fit starts at a maximum at time zero. | Yes: no fitted phase or time-zero uncertainty; one 70 fs step is 45° or 93° of phase. | none. Major. | — |
| E-04 (Unsupported, Major) | Fig. 2a shows the modulation in the positive lobe. | Yes: Fig. 2a also shows the negative band darker at 0.38 and 0.92 ps (confirmed on the image); the cited study does not attribute the force to holes (confirmed in its text). | none. Major. | — |
| E-05 (Partially Supported, Major) | Coherent phonons are known in this compound; the modulation is plain in Fig. 4a. | Yes: the block accepts a modulation and a plausible phonon origin. | none. Major: narrower form of a headline claim stands. Wording of the swing corrected (correction 3). | — |
| F-07 (Unsupported, Major) | As for F-01. | Yes, as for F-01; the energy-transfer step has no evidence. | none. Major. | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 was judged Contradicted on an amplitude fall that the paper's own lineouts and model do not tie to cooling | Block rewritten; verdict Unsupported, severity Major, confidence Medium; Group C counts; synthesis I-2 first bullet, Appendix A row and counts (12 Unsupported, 1 Contradicted) | `03_scrutiny/group_C.md`, `06_synthesis.md`, `claims.json` | C-04 | yes: Contradicted to Unsupported |
| 2 | D-01 said the model "reproduces" the fall with a lower cutoff | Reworded: the feature keeps its energy, so cooling and loss of population are not separated | `03_scrutiny/group_D.md` | D-01 | no |
| 3 | E-05 gave a data range of 6.4 to 10 beside a "peak-to-peak swing" of 2.8 without saying the swing is the fit's | Fit range (6.65 to 9.45) stated; "1.6 times the pre-zero scatter" reworded as the swing against the spread of the pre-zero points | `03_scrutiny/group_E.md`, `05_methods.md`, `06_synthesis.md`, `claims.json` | E-05 | no |
| 4 | B-02 summary put a paraphrase in quotation marks | Replaced with the paper's words, "experience a decrease in amplitude" | `03_scrutiny/group_B.md`, `claims.json` | B-02 | no |
| 5 | Heading of issue I-2 put a respelt phrase in quotation marks | Quotation marks removed | `06_synthesis.md` | — | no |
| 6 | `used_for` incomplete in the citations table | `synthesis` added for C-001 to C-012; A-05 and B-05 added for C-004; a note added to each entry on what was opened in this phase | `citations.json` | — | no |
| 7 | The synthesis did not say how it was verified | One item added to Appendix C | `06_synthesis.md` | — | no |

Final sweep: no source was marked as an error, so none had to be removed. After the corrections, a search of every phase file found no remaining statement that C-04 is contradicted, and no use of a source beyond the access level recorded for it.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-010 and C-011 (references [37] and [38]): no statement rests on them. The review says that it did not judge whether phase alone separates displacive from impulsive Raman generation (E-03; checklist items P-30 and P-31; Appendix C).
- C-012 (reference [5]): the measured gap of about 1.6 eV in A-01 is taken second-hand from C-001 and C-003, both read in full; the inputs to the carrier density in A-04 could not be checked.

No Contradicted verdict and no Critical severity rests on an unverified source: E-01 and F-01 rest on locations in the paper.
