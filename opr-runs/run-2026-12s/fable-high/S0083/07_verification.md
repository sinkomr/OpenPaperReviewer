# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files, the paper and the saved copies of the sources, and not the reasoning that produced the review. Same model and effort as the other phases. Scratch files (scripts, fetched records) are outside the repository.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | no source gave an error or could not be opened | n/a | n/a | n/a | n/a |

Valid: C-001 to C-028 (28 sources).

How each was checked in this phase:

- Records: `verify_citations.py` on the table, 28 of 28 match (first author, year, title). C-020 carries a correction notice that does not bear on its use (page range only). C-004, C-005 and C-006 have titles with markup in Crossref; compared by hand, they agree.
- Full text (C-001 to C-008, C-011, C-016): every quotation in the table and every quoted phrase attributed to these sources in phases 1 to 6 was found in the saved full text by a match that ignores spacing and punctuation. Values the review takes from them without quotation marks were looked up by hand: C-005 Table II (LA 29.1 at K and 29.2 at M; TO 48.6, LO 48.9, A1 50.9 meV at Γ); C-006 (lifetimes 16.84, 5.50, 38.36, 5.72 ps; gap of around 50 cm-1); C-001 (3 to 5 ps and 80 to 110 ps; barrier of 100 to 300 meV; 8 µJ/cm²; 200 to 300 GHz; "small internal quantum efficiency"); C-003 (resolution of about 1 ps; 210 µJ/cm²; ΔT of about 150 K; 400 µm; offset; zero-bias response at both contacts; laser changes the contact morphology); C-004 (410 cm²/Vs); C-005 (130 cm²/Vs); C-016 (95 and 1.1 cm²/s, on a 50 nm gold film). Neither C-004 nor C-005 contains the string "MoSe".
- Abstract level (C-009, C-010, C-012 to C-015, C-017 to C-028): quotations found in the saved abstracts or publisher pages, or in abstracts fetched again in this phase from OpenAlex (C-010, C-015, C-020, C-022, C-023, C-026, C-028) and arXiv (C-021). Page ranges fetched again from OpenAlex: C-020 630 to 643, C-021 170 to 175, C-022 3097 to 3106, C-023 1195 to 1200, C-013 Nature Physics 16, 171 to 176.
- Non-existence of the paper's [14], [21] and [28] as cited: bibliographic searches repeated on Crossref and title searches on OpenAlex. No record with any of the three titles; the nearest Crossref hit for [14] is C-023. This is a registry finding, not a source, and the synthesis says so.
- Two sources had been opened in Phase 1 for record checks and cited without an entry: the paper's [22] (title differs from the record) and [17] (single author). Entries C-027 and C-028 were added, both read at abstract level.

## 2. Numbers

All figures a Critical or Major finding or a Contradicted verdict rests on, and six others (last six rows).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, Topic 3, I-5 | 3.28 and 11.2 GHz at 0.707 | 3.28, 11.21 GHz | 1/(2π × 48.5 ps), 1/(2π × 14.2 ps) | yes |
| B-05 | 5.68 and 19.4 GHz at 0.5 | 5.68, 19.41 GHz | √3/(2πτ) | yes |
| B-05, I-5 | ratios 3.42 and 1.70 | 3.42, 1.70 | 48.5/14.2; 7.5/4.4 | yes |
| B-05 | 7.5 GHz corresponds to 21 or 37 ps | 21.2, 36.8 ps | 1/(2π × 7.5 GHz); √3/(2π × 7.5 GHz) | yes |
| B-05 | 14.2 ps exponential is at 0.83 at 7.5 GHz; quoted value 1.5 to 2.6 times low | 0.83; 1.49, 2.59 | 1/√(1 + (2π × 7.5 GHz × 14.2 ps)²); 11.21/7.5, 19.41/7.5 | yes |
| B-04 | 165 ps gives 6.1 GHz; 0.73 GHz gives 1.4 ns; ratio about 30 | 6.06 GHz; 1.37 ns; 30 | 1/165 ps; 1/0.73 GHz; 0.12 × 12,500/(1 × 50) | yes |
| B-04, Fig. 1c (re-read) | half amplitude at 4.4 and 7.5 GHz; axis "Current (a.u.)"; MoS2 minimum near 7.5 GHz | same | 400 dpi crop viewed: dashed line at 0.5, crossings labelled, first minimum of the MoS2 curve at 7 to 8 GHz | yes |
| B-02 | 72 to 79 ps without constant; 54 ± 5 ps with constant 0.117 | 71 ps; 50 ps | from the block's own readings 0.77 at 20 ps and 0.25 at 100 ps: 80/ln(0.77/0.25); 80/ln(0.653/0.133). Two-point check, not a fit | yes, within the stated ±5 |
| B-02, B-03, Fig. 1b (re-read) | MoS2/Au at 1/e 65 ps after peak; MoSe2/Ag at 1/e after 14 ps, 0.17, 0.14, 0.10 at 30, 50, 65 ps | same within ±0.02 | 400 dpi crop viewed | yes |
| B-07, I-4 | 0.11 µm | 0.112 µm | √(2.6 cm²/s × 48.5 ps) | yes |
| C-05 | mean 44.0, SD 3.2, range 38 to 50 ps, ±14% | 44.0, 3.2, 38 to 50, ±13.6% | eleven inset values, re-read from the 400 dpi crop | yes |
| C-04, C-05, I-6 | sixfold difference at +4 µm; amplitude varies twentyfold | 6.6; 18.8 | 82/12.5; 235/12.5 | yes |
| C-06, Topic 4, Fig. 2d (re-read) | 200, 180, 68, 98 pA at -1 to -4 µm; width 4.9 µm | same; 4.91 µm | half maximum 117.5 pA crossed at -2.56 and +2.35 µm by linear interpolation | yes |
| C-06, Topic 4 | 0.7 µm diffraction-limited | 0.69 µm | 0.51 × 0.68 µm/0.5 | yes |
| C-06, Topic 4, I-1 | heat spreads less than 0.2 µm in 10 ps | 0.14 + 0.03 µm with √(Dt) and a 2 ps fast phase; 0.44 + 0.05 µm with √(4Dt) and a 5 ps fast phase | √(95 × 2 × 10⁻¹²) cm; √(1.1 × 10⁻¹¹) cm; 2√(95 × 5 × 10⁻¹²) cm; 2√(1.1 × 5 × 10⁻¹²) cm | no: the bound depends on convention; corrected to "less than 0.5 µm" (correction 1) |
| C-07, Topic 5 | F = 150, s = 62 pA | 149.5, 62.5 pA | (212 + 87)/2; (212 - 87)/2 | yes |
| C-09 | step of 9 pA, five to six standard errors; ±6% | 9.3 pA; 5.9; +7.0% and -4.5% | 164.1 - 154.8; 9.3/(3.5 × √(2/10)); (168 - 157)/157, (157 - 150)/157 | yes |
| C-09, Fig. 3a and 3c (new reading) | not in the review | fast component decays with 46 ps at +0.3 V and 25 ps at -0.3 V | orange curve traced by pixel colour in the 400 dpi crops, axes from the frame: 141.9 and 92.0 pA at 30 and 50 ps, 20/ln(141.9/92.0); 88.1 and 39.3 pA, 20/ln(88.1/39.3). Peaks 161 and 128 pA, as the review has them | added (correction 2) |
| D-01 | 2 kV/cm; 10 to 30 kV/cm | 2; 10 and 30 kV/cm | 1 V/5 µm; 0.1 V/100 nm; 0.3 V/100 nm | yes |
| E-03, I-2 | half the optical energy 24.3 to 25.5 meV; 2 × 29.2 = 58.4 meV; 1 THz is 4 meV | 24.3, 25.45; 58.4; 4.14 meV | 48.6/2, 50.9/2; h × 1 THz | yes |
| E-02 | 50 cm-1 is 1.5 THz | 1.50 THz | 50 × 29.98 GHz | yes |
| E-06, E-07, Topic 6, Fig. 4a (re-read) | 5 nm curve slowest, 30 nm fastest; 0.53, 0.37, 0.28 and 0.13, 0.05, 0.03 at 50, 100, 148 ps | same within ±0.01 | 400 dpi crop viewed against the legend colours | yes |
| E-06, Topic 6 | tail time constants 152, 93, 58 ps | 154, 101, 52 to 67 ps | two-point: 98/ln(0.53/0.28); 98/ln(0.37/0.14); 98/ln(0.13/0.03) and 50/ln(0.13/0.05) | yes, within digitizing error |
| E-06, E-07, Topic 6 | 32 ps fits the 5 nm curve only as the faster component (with about 219 ps); 65 ps fits the 30 nm curve only as the slower (with about 12.5 ps) | consistent | 5 nm: 0.55 e^(-t/219) + 0.50 e^(-t/32) gives 0.54 at 50 ps (read 0.53) and 0.28 at 148 ps. 30 nm: 0.29 e^(-t/65) + 0.49 e^(-t/12.5) gives 0.14 at 50 ps (read 0.13) and 0.03 at 148 ps. A 32 ps tail on the 5 nm curve would give 0.02 at 148 ps, read 0.28 | yes |
| E-07, Fig. 4c (re-read) | 29, 45, 70 against 32, 45, 65 ps; differences 3, 0, 5 ps | same | 400 dpi crop viewed | yes |
| E-09 | mass ratios 3.0 and 1.2 | 2.99, 1.22 | 95.95/32.06; 95.95/78.97 | yes |
| E-10, I-3 | factors 2.4 and 3.4 | 2.41, 3.42 | 70/29; 48.5/14.2 | yes |
| B-06 (other) | D = 2.6 cm²/s; 1.9 ns for 1 µm; 0.3 to 0.5 µm in hundreds of ps; 0.5 ns at 410 | 2.58; 1.93 ns; 0.39 to 0.51 µm; 0.47 ns | 100 × 0.02585; L²/(2D); √(2Dt) for 300 and 500 ps | yes |
| C-01 (other) | roughly 2.5 ns | 2.3 ns | (297.5 - 60) ps/ln(0.93/0.84) | yes, as "roughly" |
| Topic 3 (other) | 48.5 ps exponential is at 0.74 at 3 GHz | 0.74 | 1/√(1 + (2π × 3 GHz × 48.5 ps)²) | yes |
| Topic 8 (other) | 12.5 pJ; 0.83 µm; 0.6 mJ/cm² | 12.5 pJ; 0.83 µm; 0.58 mJ/cm² | 1 mW/80 MHz; 0.61 × 0.68/0.5; 12.5 pJ/(π × (0.83 µm)²) | yes |
| Topic 8 (other) | 1/e² radius 4.2 µm; 0.05 mJ/cm² | 4.16 µm; 0.046 mJ/cm² | 4.9/√(2 ln 2); 2 × 12.5 pJ/(π × (4.16 µm)²) | yes |
| A-05 (other) | 50 kΩ and 1 fF for about 48.5 ps | 50 ps | 50 × 10³ Ω × 10⁻¹⁵ F | yes, as an illustration |

## 3. Quotations

Compared: all of them.

- Claim texts: `build_claims.py` finds 39 of 41 exactly. The two it does not find, B-06 and E-04, were checked by hand against `paper_layout.txt`: both are verbatim. The plain text drops the hyphen where the PDF breaks a line inside "cold-carrier" (line 123 of the layout file) and "super-diffusion" (line 214).
- Locations: the page of every Critical, Major and Contradicted claim text was checked against the page breaks of the text file; all agree with the registry.
- Other quotations: every string in quotation marks of four words or more in the files of phases 1 to 6 was matched against the paper's text and the saved sources, ignoring spacing and punctuation. All quotations from the paper and from sources were found, those from four sources only after the abstract was fetched again (C-010, C-015, C-021, C-026), because no copy of these abstracts had been saved.
- Not verbatim: one. `01_checklist_and_references.md`, row [15], put a paraphrase in quotation marks ("optical techniques cannot probe electrical extraction"). Replaced by the paper's wording (correction 8). The phrase in F-03, "no earlier work attributed such a signal to super-diffusion", is the reviewer's own wording for a possible reading and is not presented as a quotation from the paper.
- Figure labels quoted by the review ("PTE Current (pA)", "τPTE", "Current (a.u.)", the caption of Fig. 3e, the titles of Figs. 3 and 4) were checked on the page crops and in the text: correct.

## 4. Consistency

Verdict, severity and confidence were compared for all 41 claims between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (rebuilt from the registry and the blocks after the last edit): no differences. Each of the 22 Critical or Major claims appears in exactly one issue heading of section 3 (I-1: 5, I-2: 5, I-3: 3, I-4: 3, I-5: 4, I-6: 2), and none of the others does. The counts in section 9 of the synthesis agree with `claims.json`. The `used_for` lists of twelve citation entries omitted files in which the source is cited; they were rebuilt from the files (correction 6).

## 5. Defence pass

Severity was re-rated on the rubric's tests. For the twelve headline claims the rubric fixes the severity from the verdict (Partially Supported is Major; Unsupported is Critical), so for those the question was whether the verdict should move.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | Three independent observations (pp. 5-6) leave hot-carrier diffusion as the only candidate, and a current driven by an electron-temperature gradient is what the figures call PTE (Abstract). | yes: D-02 (a thermoelectric current is not super-diffusion; no spreading, diffusivity or temperature measured; three alternatives), with C-03, C-06, D-01 | none | — |
| E-07 (Critical) | Fig. 4c reports fitted values that agree within the τPTE error bars at all three thicknesses, and the fits are drawn in Fig. 4a; in a bi-exponential the phonon component need not be the faster one at every thickness. | in part: traces not shown, no optical error bars and the changing rule were covered; the crossing reply was not | answered with evidence: the Methods (p. 12) give only "a bi-exponential relaxation function" and no criterion for which component is τph-ph; re-read in Phase 7, the 5 nm curve is at 0.53 and 0.28 at 50 and 148 ps, so 32 ps can only be its faster part, and 65 ps can only be the slower part of the 30 nm curve (section 2). Sentence added to E-06 | — |
| E-08 (Critical) | Agreement over thickness, the MoSe2 trend and the hot-phonon literature [24, 27] make the bottleneck the natural reading; a calculated 38 ps optical-phonon lifetime [C-006] is in the right range. | yes: E-08 (no variable acting on phonon decay is varied; common carrier-lifetime origin not excluded), E-03 (tens of picoseconds conceivable, not shown) | none | — |
| F-05 (Critical) | "Viable paradigm" is a prospect, and two trends (thickness, material) point the same way (p. 10). | yes: F-05 (the Abstract and p. 10 say "establish", the Discussion "deterministically tailored"; no phonon property is measured or varied) | none | — |
| A-04 (Major) | The Methods (p. 11) describe slow deposition "to establish intimate metal-semiconductor interfaces and tune the pinning barrier, yielding low-resistance Ohmic contacts", and Fig. 3f is linear through zero. | yes: A-04 (Fig. 3f shows symmetric conduction under illumination, not the absence of a barrier). The Methods sentence is an assertion and itself names a pinning barrier | none | — |
| A-05 (Major) | On-chip sampling removes external RC delays by construction; the switch lifetime is below 2 ps (pp. 4, 11). | yes: A-05 grants that external read-out delays are avoided; "intrinsic" needs the response function, which is absent | none | — |
| B-02 (Major) | The reviewer's own fit with a constant, 54 ± 5 ps, agrees with 48.5 ps; the inset value is a separate fit. | yes: B-02 states the value is reproduced within about 10% and gives the narrower form | none. Supported was considered and not adopted: the paper gives 48.5 ps and 38 ps for the same trace and no uncertainty. The finding amounts to a missing uncertainty; the severity is Major because the rubric fixes it for a headline claim judged Partially Supported | — |
| B-03 (Major) | The 1/e time read by the reviewer is 14 ± 1 ps, as labelled. | yes: B-03 (a tail of about 15% and a 6 to 7 ps rise), B-05 (the paper's own 7.5 GHz for this device corresponds to 21 to 37 ps) | none | — |
| B-04 (Major) | Half current is the 3-dB point in optical power; zero-padding is standard and does not alter the spectrum of a pulse; background subtraction is stated (p. 4). | in part: the padding reply was met by the ripple argument; the optical-power convention was not mentioned | answered with evidence: the paper states no convention (block and Topic 3 now say so); Fig. 1c, re-read, has the MoS2 curve cross 0.5 at 4.4 GHz where a 48.5 ps exponential gives 5.68 GHz, with the first ripple minimum at 7 to 8 GHz, so truncation shapes the value | — |
| B-05 (Major, Contradicted) | "Translating to" is loose wording; the bandwidths come from the FFT (p. 4). | yes: B-05, Alternatives. The paper repeats the link on p. 9 ("compressed to 14.2 ps, correspondingly expanding the intrinsic 3-dB bandwidth to 7.5 GHz") | none | — |
| B-07 (Major) | Fig. 2d has 162 pA with the spot 2 µm into the channel and the same time of peak, so carriers cross microns within the rise. | yes: C-06 (the profile is as wide on the opaque electrode as on the channel, so it maps where light reaches the junction), B-07 | none | — |
| C-03 (Major) | The contrast between the two traces in Fig. 2b is large, and the contact type follows from the choice of metal and semiconductor. | yes: C-03 (material and contact change together; no transport data for either; both rise equally fast) | none | — |
| C-05 (Major) | Eleven fitted lifetimes lie within 38 to 50 ps while the amplitude changes about twentyfold, and fits are drawn in Fig. 2c. | yes: C-05 takes exactly this as the strongest reading; what remains is the absence of uncertainties and the mismatch between inset and traces | none. A rough reading of the 0 µm trace in Phase 7 (235 pA at the peak, about 65 pA at 100 ps, on a level of 20 to 25 pA) gives about 55 ps, in line with the block and not with the inset's 38 ps | — |
| C-06 (Major) | The spot is focused by an NA 0.5 objective (p. 12); signal on the gold side is a thermal response of the electrode, as in [9]; a constant lifetime still excludes transit. | yes, with one number corrected: heat spreads less than 0.5 µm in 10 ps, not "less than 0.2 µm" (section 2); 1 to 4 µm are needed, so the argument holds | answered with evidence (number corrected) | — |
| C-09 (Major) | Fig. 3a and 3c show the fitted fast component at both polarities; the caption of Fig. 3e is a labelling slip. | no | answered with evidence: the fast components drawn at +0.3 V and -0.3 V decay with about 46 ps and 25 ps and peak at 161 and 128 pA (section 2), so the two panels do not show an unchanged lifetime. Added to C-09, Topic 5 and I-6 | — |
| D-01 (Major) | The Schottky comparison (p. 5) was made to test drift in residual band bending, and a junction field would respond to ±1 V. | yes: D-01 (Fig. 3f indicates the bias drops along the channel), C-03 | none | — |
| D-04 (Major) | "Prior to energy relaxation" means before relaxation is complete; the rise is set by the instrument. | no: the block argued that a 48.5 ps duration conflicts with extraction before relaxation | none on verdict or severity; that argument is withdrawn (correction 3). The claim stays Unsupported because no carrier temperature or gradient is measured, and Major because the Abstract names the electron-temperature gradient as the driver | p. 2 ("extracted prior to complete energy dissipation") and p. 9 (duration "governed by the timescale over which carriers remain in an energetic, non-equilibrium state") answer the duration objection only |
| E-03 (Major) | The text says "severely impedes", not "closes"; a 38 ps lifetime for one mode [C-006] is what an impeded decay looks like. | yes: E-03 (by the energies in the paper's [6] the two-phonon channel is open; lifetimes of 5.5 to 38 ps are finite; a reduced phase space would need a calculation, and the paper has none) | none | — |
| E-04 (Major) | Re-absorption of hot phonons is established physics [24, 27], and [25] reports hot phonons in MoS2. | yes: E-04 grants the picture is coherent and says it is not measured here | none | — |
| E-06 (Major) | Each curve is fitted (Fig. 4a) and τph-ph is the component that belongs to phonons. | in part | answered with evidence, as for E-07 | — |
| E-09 (Major) | The mass argument is elementary (ratios 3.0 and 1.2), and the smaller gap of MoSe2 is common knowledge. | yes: E-09 grants the arithmetic; [5] and [6] do not contain MoSe2 (full texts searched again) and [28] is in neither registry (searched again) | none. Minor was considered, as for a citation defect; kept at Major because these statements are the only physical ground given for the cross-material conclusion (pp. 9-10) and, unlike D-03 and D-05, the review found no source that supports them | — |
| E-10 (Major) | The MoSe2 device is faster, as the framework predicts. | yes: E-10 (thickness unstated, different metal, one device, no pump-probe on MoSe2; thickness alone gives a factor of 2.4) | none | — |

No verdict and no severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Heat spread in the gold electrode given as "less than 0.2 µm"; true only for √(Dt) and a 2 ps fast phase | "less than 0.5 µm", with both calculations shown and the 50 nm film of the source named | `03_scrutiny/group_C.md`, `05_methods.md` (Topic 4), `06_synthesis.md` (I-1), `citations.json` (note on C-016) | C-06 | no |
| 2 | The review said the fast lifetime against bias was "not shown at all" and did not examine the two fits that are drawn | Reading of the drawn fast components added (46 ps and 25 ps); summary line and strongest reading of C-09 updated | `03_scrutiny/group_C.md`, `05_methods.md` (Topic 5), `06_synthesis.md` (I-6) | C-09 | no |
| 3 | D-04 argued that a 48.5 ps duration conflicts with extraction "prior to energy relaxation"; the paper answers this on pp. 2 and 9 | Argument withdrawn; the rise-time point kept as a choice between a slower instrument and a slow build-up; summary line rewritten | `03_scrutiny/group_D.md`, `06_synthesis.md` (I-1) | D-04 | no |
| 4 | B-04 did not mention that half current is a 3-dB point in optical power, and said the bandwidths were below "the frequency resolution" without saying why padding does not cure that | Both added, the convention marked as the reviewer's recollection with no source opened, and listed in Appendix C | `03_scrutiny/group_B.md`, `05_methods.md` (Topic 3), `06_synthesis.md` (I-5, Appendix C) | B-04 | no |
| 5 | E-06 did not answer the reply that the two fitted components may cross with thickness | One sentence added | `03_scrutiny/group_E.md` | E-06, E-07 | no |
| 6 | Two sources opened and cited without an entry ([22], [17]); twelve `used_for` lists incomplete | C-027 and C-028 added; `used_for` rebuilt from the files; notes added to C-013, C-016, C-021 | `citations.json`, `01_checklist_and_references.md`, `06_synthesis.md` (sections 4 and 6, Appendix B, Appendix C) | none | no |
| 7 | Confidence High for D-05 and F-02, whose verdicts rest partly or wholly on abstracts; the rubric makes that Medium | Confidence set to Medium | `03_scrutiny/group_D.md`, `03_scrutiny/group_F.md`, `06_synthesis.md` (Appendix A), `claims.json` | D-05, F-02 | no |
| 8 | A paraphrase of the paper in quotation marks | Replaced by the paper's wording | `01_checklist_and_references.md` | none | no |
| 9 | Appendix C counted 16 of 26 sources at abstract level and listed [17] and [22] as records only | 18 of 28; [17] and [22] described as read at abstract level | `06_synthesis.md` | none | no |
| 10 | Run record to be completed | `review.finished` read from the clock (2026-12-20); `citation_verification` all; `verification_context` separate | `run.json` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error. A search for "0.2 µm", "sits uneasily", "in tension" and "not shown at all" found no remaining use of the corrected statements.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Eighteen of the 28 sources were read at abstract level only (C-009, C-010, C-012 to C-015, C-017 to C-028); the statements that rest on them say so, and no Contradicted verdict or Critical severity rests on an abstract alone. The statement that the paper's references [14], [21] and [28] do not exist as cited rests on Crossref and OpenAlex searches, repeated in this phase; a record missing from both registries cannot be excluded with certainty.

Final counts: 8 Supported, 18 Partially Supported, 13 Unsupported, 2 Contradicted, 0 Cannot Evaluate; 4 Critical, 18 Major, 11 Minor, 0 Cosmetic, 8 without severity. No verdict or severity changed in this phase; two confidence values changed (D-05, F-02).
