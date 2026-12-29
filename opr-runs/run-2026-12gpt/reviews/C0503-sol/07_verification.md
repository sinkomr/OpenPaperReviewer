# Verification log

Done in a fresh context: yes. Phase 7 used a separate session with the phase files and no prior reasoning. The verifier did the work directly.
Web access: yes.

## 1. Sources

The sweep covered the checklist, registry, six scrutiny files, reference files, methods and synthesis. C-001 through C-044 follow the paper, C-045 and C-046 are method comparisons, C-047 is the scoped erratum and C-048 through C-053 are the other linked notices. The DOI batch returned 52 records. C-036 was checked against the journal scan, including title, author, volume 30, issue 5, p. 944 and May 1970. The scan lists submission in 1969. For C-021, C-022, C-023 and C-033 I compared the formula rendered as MathML with the printed compound. For C-021 the Materials record matches. The discarded Phase 1 candidate supplied no evidence. For the notices I checked the titles and dates against the links on the parent records.

I reopened the copies cited for the serious findings and the three Contradicted claims, including the original versions stored with the review. The relevant passages include C-024 on the side spectrum under strain, C-038 on the cavity calibration, C-039 on full widths, C-040 on band bending, C-043 on the lost phase, C-044 Sec. III.B and the clean SNS limit, and C-045 following Eqs. 2 and 3. C-046 supplies historical context only. The field-to-area check follows from the paper and flux quantization. The APS abstracts and the institutional erratum summary support the limited statements assigned to them. For the other reading-list items I checked the quotations against their specific uses. The repository versions and their published counterparts are distinguished in the source notes.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002, C-004, C-006–007, C-009–010, C-012–018, C-020–021, C-027–033, C-035, C-041–042 | 25 background references | metadata | could not open beyond the record in this review | — | Retain for bibliography and triage only. The content of these papers remains unverified. |
| C-048–053 | Six notices on refs. 12, 15, 27 and 28 | metadata | record only | — | Retain the link to each parent. Only the existence of the notice was used. |

Valid: C-001, C-003, C-005, C-008, C-011, C-019, C-022, C-023, C-024, C-025, C-026, C-034, C-036, C-037, C-038, C-039, C-040, C-043, C-044, C-045, C-046, C-047 (22 sources). Of these, 19 were read in full. Confirmation for C-037, C-046 and C-047 extends only to their abstracts. C-037 supports rapid decay. Its numerical coefficient remains open. C-038 supplies the independent scale comparison. Access routes and search attempts are in [citations.json](citations.json).

## 2. Numbers

Reading tolerances here describe what can be resolved in the plotted panels. For a ratio I combined independent fractional tolerances in quadrature. These estimates cannot account for common calibration errors. I rechecked the relevant axes in Figs. 2–5. I used the supplied paper and the existing crops. The five additional checks were drawn with seed 683 from B-01, B-05, B-07, B-10, C-03, D-01, D-11, E-04, E-05 and E-08.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-13, B-16, Methods 2–3 | 5.3 T, 70 meV, step map −31 meV, 6 nm | ~5.3 T, 70 ±14 meV, 6 ±2 nm | The near-b symbols in Fig. 2d lie just above 5 T. In 2f, 10−(−60) = 70, √(10²+10²) = 14 meV. The 2g caption sets the bias. 1.2 ±0.4 scale bars × 5 nm gives 6 ±2 nm. | yes |
| Methods 2, B-16/C-06 | 1.61×10¹⁶ m⁻², 1.27×10⁸ m⁻¹ | 1.610×10¹⁶, 1.269×10⁸ | For an elliptical orbit πkₐk꜀ = 2πeF/ℏ. Substitute 2(1.60218×10⁻¹⁹)(5.3)/(1.05457×10⁻³⁴) and take the square root. 0.5/5.3 ≈9.4% becomes 4.7%. | yes |
| C-05, Fig. 3d | 93, 88, 126 mK | 93.2, 88.0, 125.7 mK | T₀ = ΔT/ln(I₁/I₂). Dev 1 at 100–250 mK gives 150/ln(30/6). Dev 2 at 50–200 gives 150/ln(11/2). Dev 3 interpolated at 250–450 gives 200/ln(108/22). Its endpoints are estimates between temperature symbols. | yes |
| C-05, F-01 | ±21, ±18, ±19 mK | ±21, ±17, ±18 mK | For R = ln(I₁/I₂), σT₀ = T₀√[(σΔT/ΔT)² + ((σ₁/I₁)² + (σ₂/I₂)²)/R²]. Inputs (10/150,2/30,2/6), (10/150,1/11,0.6/2), (0,6/108,5/22) give 20.64, 17.21, 18.48 mK. | rounded consistently in final files |
| C-05, F-01, Methods 4 | 0.21 ±0.03 meV, 67 µeV | 0.214 ±0.031 meV, 68 µeV | δE = 2π² × 0.0861733 meV/K × 0.12570 K. Divide by π for ℏv/L. Using the displayed 210 µeV gives 66.8 µeV. | yes, precision of input |
| C-07, I-4 | a ≈14.5 K⁻¹ᐟ², 47 vs 49 nA | 14.4758, 47.50 vs 48.74 nA | [ln(108/22)+1.5 ln(0.45/0.25)]/(√0.45−√0.25). At 350 mK use 108(0.35/0.25)^(3/2) exp[−a(√0.35−0.5)] and √(108×22). The difference is 1.24 nA. | comparison holds, digits clarified |
| C-07 | agreement inside visual tolerance | differences of 1.41, 1.34, 0.89, 0.36 nA | Subtract the preceding diffusive expression at T from 108 exp[−(T−0.25)/0.12570] for T = 0.30, 0.34, 0.38, 0.42 K. Both shapes run through the chosen endpoints. | yes, shape comparison only |
| C-07, Methods 4 | 2.6 µeV, 1.7, 22 and 39 µeV | 2.58 µeV, 1.72, 21.54, 38.78 µeV | 2π×86.1733/14.4758² and 86.1733 × (0.020, 0.250, 0.450). The diffusive asymptote uses a fitted scale well below the selected thermal energies. | yes |
| F-01 | ~1.04×10¹¹ s⁻¹, 10⁵ m/s, 0.008 | (1.03 ±0.15)×10¹¹ s⁻¹, 1.03×10⁵ m/s, 0.0080 | 2π×86.1733×0.12570/(6.58212×10⁻¹⁰) in µeV and seconds. Multiply by 10⁻⁶ m for the assumed length. 1.72/214 = 0.0080. | yes at stated accuracy, used unrounded T₀ |
| D-03, D-09, I-3 | 0.72, 0.95, 0.71 mT | ~0.72, 0.95, 0.71 mT | In Fig. 4a roughly 16 spacings occupy 11.5 mT, in 4b six occupy 5.7 mT. Fig. 5b has about 14 in 10 mT. Central period counts agree to the reading tolerances. | yes |
| D-03 | 2.87 ±0.12, 2.18 ±0.11, 2.91 ±0.16 µm² | 2.872, 2.177, 2.912 µm² | h/(2e) = 2.06783 mT µm² divided by 0.72, 0.95, 0.71 mT. Multiply each area by 0.03/0.72, 0.05/0.95 and 0.04/0.71 for errors of 0.120, 0.115, 0.164 µm². | yes, conditional |
| D-05, Fig. 4d,e | 0.70 and 0.33 µm half widths | ~0.70 ±0.10 and 0.40 ±0.06 µm | Fig. 4d has 117–118 pixels per 5 µm, giving 33/(2×23.5) ≈0.70 µm. Fig. 4e has 105 pixels per 2 µm. Its left dashed peak is near pixel 834 in the detail and its outer half-height crossing near 813. Thus 21/52.5 = 0.40 µm with about three pixels tolerance. Doubling gives 1.40 and 0.80 µm. | revised second reading, still below the stated half-width range |
| D-08, D-09 | 5.3, 0.92 µm, lengths 0.54, 2.4 µm, factor 4.4 | 5.30, 0.92 µm, 0.542, 2.37 µm, factor 4.37 | Fig. 4d,e peak spacings are about 125/23.5 and 48/52.5 µm. The two Al areas divided by 5.3 and 0.92 give relative errors √[(0.03/0.72)²+(0.30/5.3)²] and √[(0.05/0.95)²+(0.14/0.92)²], hence about 0.04 and 0.38 µm. | yes |
| Methods 6 | 0.32, 0.11 µm | 0.318, 0.109 µm | The first zero of sin(qmax x)/(πx) gives Φ₀/(2Bmax Leff). Evaluate 2.06783/(12×0.542) and 2.06783/(8×2.37). | yes |
| D-13, F-04, I-1 | cosine and sinc, several hundred in field scale | same functions and scale ratio ~535 | With q = 2πBL/Φ₀, half the sum of exp(±iqd/2) is cos(qd/2). Averaging exp(iqx) from −t/2 to t/2 gives sin(qt/2)/(qt/2). Take magnitudes. 380/0.71 = 535. This compares a side maximum to a period. | yes, qualitative example |
| D-13, F-04, Methods 5 | 0.107 ±0.013° | 0.1071 ±0.0128° | arcsin(0.71/380) × 180/π. Relative tolerance √[(0.04/0.71)²+(40/380)²] = 0.119. | yes |
| D-08 and F-04 | loss of position and band label | invariant maximum | A shift by x₀ multiplies the sine-model transform by exp(iqx₀), leaving its magnitude fixed. In the two-strip model any two origins with identical local phase law and support have the same integrated current before the phase maximum. | yes |
| E-01 | 0.38 | 0.3768 | At φ = π/2 the derivative of cos(φ/2)atanh(sin(φ/2)) relative to its zero-phase derivative equals 1−atanh(1/√2)/√2. The long-contact maximum in C-045 is displaced by 0.27×90° = 24.3°. | yes |
| E-06 | ~0.18 rad | 0.177 rad | 2π×0.02/0.71 for illustrative field blur in mT. Ramp coefficients follow by integrating φ sin(nφ) by parts, giving 2(−1)^(n+1)/n. | yes |
| E-09 | 0.19 | 0.193 | At q = 2π/w the box transform is zero. With σ² = w²/12, exp(−q²σ²/2) = exp(−π²/6). The inequality holds for any nonzero finite Gaussian width. | yes |
| F-02 | ~117–250 | 116.7–250 | 0.7 and 1.5 µm give 700/6 and 1500/6 in nanometres using the printed convention. The visual half widths instead give 400/6 to 700/6 ≈67–117. Either comparison leaves the specimen mismatch. | yes |
| F-05 | ~20 µeV | 20.54 µeV | ℏIc/(2e) = 1.05457×10⁻³⁴ × 10⁻⁸/(2×1.60218×10⁻¹⁹) J. Divide by 1.60218×10⁻²⁵ J/µeV. At 20 mK the ratio to kBT is 11.9. | yes |
| F-06 | ~150, ℏv/abs(m) | 145, length dimension | 31 meV/0.214 meV ≈145. A zero-energy Dirac mass gives a decay rate of abs(m)/(ℏv), with dimensions of inverse length. | yes |
| F-09 | Δ√(1−τ) | same | Substitution of φ = π into Δ√(1−τ sin²(φ/2)) leaves Δ√(1−τ). | yes in the illustrative short-link model |
| B-01, random | ~138 K | 138 K | 0.46×300 K. | yes |
| B-05, random | 2.7 cycles, 2 T | 2.65, 2 T | 0.5 T⁻¹ × 5.3 T and 1/(0.5 T⁻¹). | yes |
| C-03, random | 35 µeV or 20 thermal units | 34.92 µeV, 20.26 | Scale the F-05 result by 17/10, then divide by 1.723. | yes |
| D-11, random | 0.42 ±0.08, 0.0054 µm² | 0.423 ±0.084, 0.00544 µm² | 55/130 with relative error √[(10/55)²+(10/130)²]. Area 2.06783/380. | yes |
| E-08, random | Central peak about twice its neighbour | 2.36 ±0.47 | Fig. 5c gives 130/55. The tolerance is 2.36√[(10/130)²+(10/55)²]. The W = 0.2–0.3 panels are qualitative comparisons. | yes |

## 3. Quotations

The claim builder matched all 68 claim texts exactly. A separate page-indexed check against the supplied extraction compared the registry, the 68 scrutiny quotations, all 22 quotations in the extraction (seven sample or process excerpts and 15 headlines), and the review title. It normalized PDF whitespace, ligatures and subscript typography. Each excerpt occurred in the cited page or span. The half-width phrase D-05 falls on p7 after the sentence starts on p6. The hinge phrase E-10 is on p8 in the paragraph starting on p7. A-03 and D-03 quote the abstract on p1 and also refer to related arguments in the body. No unmatched or mislocated paper quotations remain.

## 4. Consistency

The registry and scrutiny blocks generated 68 entries. The synthesis rows agree with all 68 verdicts, severities and confidence levels. All summaries agree with their block text. All 15 headline assessments agree with the detailed rows. There were no discrepancies to reconcile. The distribution is 31 Supported, 24 Partially Supported, 5 Unsupported, 3 Contradicted and 5 Cannot Evaluate. There are 20 Major findings, 1 Critical and 16 Minor. No claim has a severity while Supported.

## 5. Defence pass

Each action records the independent rating after considering the reply. The authors' stated caveats on resolution, fitting interval and hinge identification were credited. The ratings here concern the inferences that continue beyond those caveats.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | The opening argument assumes the ideal weak-insulator geometry in Fig. 1d. Only two allowed surfaces connect the banks. | Yes, I-3 | Keep Major. The direct spatial inference needs the missing current weights. | p2 and Fig. 2b–d. Selection of allowed bands permits the schematic while a mobile pocket and unknown injection leave dominance conditional. |
| B-13 | The continuous bright line traverses the map inside a terrace gap and resembles earlier step spectra. | Yes, I-2 | Keep Major. Step conduction is used to establish the material phase. | p5 and Fig. 2g. A fixed-energy map measures local spectral weight. A continuous set of bound states can have negligible group velocity. |
| B-16 | Angular transport, the terrace depression and the bright step all fit stacked quantum spin Hall layers. | Yes, I-2 | Keep Major. The WTI assignment survives as a sample-dependent candidate. | pp3–5 and fabrication p9. The evidence does not identify the boundary spectrum on the contacted flakes. C-024 tests strain and side dispersion on other crystals. |
| C-05 | Fig. 3d confines the fits to high temperature, so the low-temperature plateau is expected. | Yes, C-05 and I-4 | Keep Major for the diagnostic use. | pp6–7. All three fitted falls survive that qualification. The text still uses the exponential as a discriminator without reporting slope stability. |
| C-06 | Supplementary Note 2 supplies the length argument and the text explicitly restricts it to bulk transport. | Yes, I-4 | Keep Major and Cannot Evaluate. | p6 and Table S1 citation. Without the directional inputs and lengths the essential comparison cannot be reproduced. No inference of a long surface path follows from a short bulk path alone. |
| C-07 | Three comparable falls, a short bulk path and the pointed lobes work together. | Yes, I-4 | Keep Major and Contradicted for the temperature exclusion. | p7 specifies Fig. 3d as the thermal discriminator. C-045 after Eq. 3 and the endpoint calculation show that diffusion can generate this shape. The joint ballistic interpretation remains plausible. |
| C-08 | The estimated bulk path is short and protected side modes naturally reduce scattering. | Yes, I-2 and I-4 | Keep Major. | p6 argues from clean motion to a band assignment. A diffusive bulk proximity contribution or clean accumulation layers can coexist with the side spectrum. The surface fraction is open. |
| D-03 | Periodic minima and the quantitative analysis in Note 5 could establish flux calibration. | Yes, I-3 | Keep Major and Cannot Evaluate. | p6 cites an unavailable analysis. Field periods survive. Inferring effective area from those periods and using it to verify one quantum is circular. |
| D-08 | The authors allow broadening and claim robust position only, with two visible peaks in each inversion. | Yes, I-3 | Keep Major. | pp6–7 and Fig. 4. Translation leaves the modulus invariant. Geometry could bound the shift, but the missing phase and window tests matter specifically to position, which the authors still assert. |
| D-09 | The two Al profiles agree with the expected side positions and the independent rotation in Dev 3 probes thickness. | Yes, I-3 | Keep Major. | pp6–8. The Al maps integrate along the field. Dev 3 supplies a different specimen. The authors give no joint facet weight distinguishing an edge strip from side sheets. |
| D-13 | Edge disorder would have to recur across three devices, explain both directions and produce a fast thermal fall. | Yes, I-1 and I-4 | Keep Major. | p7 explicitly considers band bending. A common surface potential can recur. Ordinary strips give the two projections, and C-045 supplies a conventional thermal alternative. |
| E-01 | The sine law is a practical limiting comparator for a long, thermally smoothed or resistive link. | Yes, I-5 | Answered with an additional long-link comparison. Keep Major. | p7 and Fig. 5e use the comparator generally. C-044 Eq. 11 gives a transparent diffusive example. C-045 after Eq. 2 gives skew even in the long diffusive case at low temperature. The sample regime remains unknown. |
| E-06 | The peaks in Fig. 5b,c visibly resemble the ramp column more than the sine column. | Yes, I-5 | Keep Major. | pp7–8. The relative preference survives. A finite set of rounded harmonics can mimic a ramp over a limited field resolution and the experiment measures an envelope. |
| F-01 | The discussion calls the measurements consistent with ballistic transmission and presents four signatures together. | Yes, I-4 and I-5 | Keep Major. | Discussion p8 and abstract pp1–2. Consistency survives. The title and p7 make the stronger regime assignment despite an unconstrained flight scale and ambiguous harmonics. |
| F-02 | The authors explicitly acknowledge the hinge ambiguity and claim a self-consistent boundary picture. | Yes, I-1 and I-2 | Keep Major. | p8 preserves a plausible common mechanism. Ordinary paths are also boundary-localized, and protection and transport are measured on different specimens or left unresolved. |
| F-04 | The combined evidence and the agreement with crystal symmetry may allow a readout even if hinges and sheets cannot be distinguished. | Yes, I-1 | Keep Critical. | pp8–9 claim direct readout. Any ordinary and protected paths with equal spatial weights and phase laws give identical maxima. Even a perfectly known density cannot resolve the bulk index. Geometric sensitivity is a separate result. |
| F-05 | Coupling on two axes and the rotation response already provide a platform for further work. | Yes, I-6 | Keep Major. | Abstract p2 and closing sentence p9. An experimental candidate survives. Addressing an assigned face requires an independently resolved facet current. |
| F-06 | The introduction proposes exploration and p8 explicitly reserves hinge identification. | Yes, I-6 | Keep Major. | p2 distinguishes the prospective model from the broader platform claim in the abstract. Induced pairing supplies a prerequisite. The relevant adjoining boundary gaps and relative signs are unknown. |
| F-07 | The precise conjunction of WTI, facet selectivity and ballistic motion could be unprecedented. | Yes, I-6 | Keep Major. | p2 asserts first realization. Even perfect historical coverage could establish priority for that mechanism only after its demonstration. No earlier complete match was assumed. |
| F-08 | Field and temperature are controlled separately, so the two observations are complementary. | Yes, I-4 and I-5 | Keep Major. | p3 says each independently reveals the regime. Thermal damping also changes harmonics. Complementary observations survive while each permits ordinary models. |
| F-09 | Large modulation, sharp lobes and a WTI interpretation jointly favor transparent protected channels. | Yes, I-5 | Keep Major. | Abstract p2 and Fig. 5. A skewed relation motivates high transmission but fixes neither the eigenvalues nor a protected band. Both properties require further evidence. |

The two additional Minor contradictions were also tested. For D-05 a different Gaussian convention could explain the text on p7. A width definition and a conversion fix the numerical comparison without changing the presence of two peaks. For E-09 a qualitative likeness could be intended in the caption on p8. The first-zero test concerns exact equality for the same field coordinate in the sine model. The idealized comparisons remain informative. Both stay Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The registry of sources needed to include the separate notices. The review also contained a draft marker. | Added C-048–053 for the six attached records and reconciled the access table and limits. | citations.json, 06_synthesis.md | Context only | No |
| 2 | Copied references included running page numbers and a joined word. Some entries omitted venue or locator. | Removed page debris, restored the separator in C-037 and completed venue and locator fields for C-045–046. Stronger excerpts in C-019, 023, 034, 038, 039 and 045 now point to the scientific comparison being used. | citations.json, 04_references, 06_synthesis.md | B-02, B-13, C-04, C-07, D-05 | No |
| 3 | C-037 had one status for an unread coefficient and one for a checked qualitative claim. | Confirmed only the rapid decrease reported by the abstract. Kept the coefficient explicitly unverified and identified C-038 for the energy comparison. | 03_scrutiny/group_C.md, citations.json, 06_synthesis.md | C-04 | No |
| 4 | The Fig. 4e half-height estimate was slightly low. | Recalibrated against the long tick interval. The width distinction survives the change to 0.40 µm. | 03_scrutiny/group_D.md, 05_methods.md, 06_synthesis.md | D-05, D-08 | No |
| 5 | Interpolation, propagation and intermediate rounding were implicit. | Specified the Al windows, recomputed tolerances and compared both thermal models at four more temperatures. Used the same scale in the velocity calculation. | 03_scrutiny/groups C and F, 06_synthesis.md | C-05, C-07, F-01 | No |
| 6 | The diffusive phase example left the low-temperature limit implicit. | Made the limit explicit and added the long diffusive phase maximum after Eq. 2 of C-045. | 03_scrutiny/group_E.md, 04_references/ref_45.md, 06_synthesis.md, claims.json, citations.json | E-01, F-08 | No |
| 7 | The synthesis and run record still described Phase 7 as future work. | Recorded the independent pass, model, finish date, source access and counts. | 06_synthesis.md, run.json | All | No |

Final sweep: all scientific citations retained in the phase files resolve to the source inventory. No source marked as erroneous or removed supplies evidence for a finding. The corrections above change no verdict, severity or confidence.

## 7. Outcome

Citation verification: partial.

The 25 metadata-only papers and six notices in section 1 remain unverified for content. A-01 has other support for the historical proposal. B-02 and B-06 flag the unchecked crossover and carrier comparisons in refs. 33 and 35. The background records do not settle priority. Notice links establish record relationships only. C-037 does not verify the thermal coefficient, and C-046 covers the tunnel projection only. C-047 covers the correction to ref. 11 through the institutional abstract. Every Critical or Contradicted judgement has a checkable basis in the paper or opened scientific text.

The missing supplement prevents independent checks of Hall corroboration (B-03), the bulk path length (C-06) and flux calibration (D-03). The bounded comparison cannot settle either priority question (A-03, A-04). The raw data and processing files needed for fit residuals and reconstruction sensitivity were unavailable.
