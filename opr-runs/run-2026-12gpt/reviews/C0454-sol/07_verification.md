# Verification log

Done in a fresh context: yes. Phase 7 used the supplied outputs and a separate context from phases 0–6. One reviewer performed the checks without subagents.  
Web access: yes. The source copies, deposit pages and extracted archive members opened during the review were available locally.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-028 | Kurilovich et al., high-frequency readout | full text, v2 | error | misattributed | Corrected the title of the version read and the corrupted spelling of Bøttcher. The 2025 citation and the 2026 revision share an identifier. Page 1 supports the asymptotic statement. The comparison in A-06 survives. |

Valid: C-016, C-018, C-024, C-026, C-029, C-030, C-031, C-032, C-033, C-034, C-045, C-054 (12 sources). C-028 is valid as corrected. The final citation table contains 13 records.

I searched the checklist, registry, scrutiny, reference files, methods and synthesis for source IDs, numbered references, author names, links and identifiers. The 13 external works used as evidence agree with the Phase 4 list. The other 58 entries in the Phase 1 inventory describe what the paper cites. They supplied no external premise for an adverse verdict. The version listing and PDF identify the paper under review.

The batch lookup returned 12 matches. I compared the registry titles, author records, venues and dates with the cited versions. C-028 and C-029 required title comparisons across versions. The same identifiers, author lists and abstracts identify the manuscripts. The article index missed C-054. Zenodo’s own record confirms the title, five creators, year and DOI. I opened the ZIP directory, the inspected source extracts and acquisition 1317. The spectroscopy member's 12,289,076 bytes give CRC32 2775434588, matching the directory. The direct-data finding concerns that acquisition only.

I checked the supporting extracts against the opened texts and their specific uses. For the transition findings I rechecked the mechanisms in C-016 p. 1, the symmetry caveat in C-029 p. 1, and the single and repeated passages in C-045 pp. 8–9, Eq. 7 and Fig. 2. For B-14 and the outlook I checked the generator expansion in C-030, the double well and leakage in C-031 pp. 1–3, and the potential, parameters and lifetime in C-032 pp. 7–8. The latter explicitly puts the short lifetime at the root. C-034 p. 3 retains a linear shunt at freezing. The coefficient test uses the paper's C12. The open manuscripts establish the comparisons within the versions in citations.json.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-14, Table II | 9.7%, up to 13.1% | 9.677%, upper limit 13.115% | 100(34/31−1) and 100(34.5/30.5−1) with nearest nA rounding. Even the upper endpoint rounds below 14%. | yes |
| B-14, C12 | 8.11 MHz versus 17 MHz | 8.11086 MHz | At the first J0 root 2.4048255577, sum (J₂ₖ/k)² for k=1…10 = .187461535. First two Bessel values .431755 and .064747. Multiply by 103(5.22/8.054)² MHz. Twice this coefficient is 16.222 MHz. | yes |
| B-14, F-16, I-5 | 8.115 MHz gap and ratios .079, .165 | 8.11530 MHz, .07875, .16505 | At zero offset, diagonalize the product of 512 midpoint propagators over one cycle in charges −12…12. The excited pair gives 424.23225−416.11695 MHz. At 1024 steps and cutoff 16 it gives 8.11561 MHz. The two matrix elements each have magnitude EJ2/2. Divide 8.11086 and 17 by 103. | yes |
| D-12, Appendix F | positive from definition, negative on p. 4 | opposite signs | If f12=f01−δ with δ positive, (ω01−ω12)/2π=+δ. The stated −EC/h is −103 MHz. Fig. 18 shows the lower secondary branch. | yes |
| D-07, D-16, F-12, I-1 | 412, 206, 0 MHz and 206 MHz mean | same | At zero leading cosine subtract 4EC g² from 4EC(1−g)². Divide by h for 412(1−2g) MHz at g=0, .25, .5. Twice its integral from 0 to .5 gives 206 MHz. The slope magnitude is 824 MHz per unit offset. | yes |
| F-07, C-08, Methods 3 | charge-dependent residual gaps | 408.021, 206.008, .00658 MHz | At the same root with 33 charges and 1024 midpoint steps, use 4EC(N−g)² and hopping −EJ cos(θ sin ωt)/2. Divide the low eigenphase differences by 2π, multiply by 8054 MHz and order the low branches at g=0, .25, .5. | yes |
| D-16, E-13 | .0217, about 12,300 photons | .0216933, 12,289 | C19 gives the phase product as √(8×.000122/√(8×.103×5.22)). Divide the first J0 zero by that product and square. With .0216 the result is 12,395.37. | yes after rounding repair |
| D-07, Methods 4–5 | .53 mW near 12,200 photons | 12,221 | Fig. 17c near .53 mW gives about .95. Use .53×.95×10⁶/41.2. At .5 MHz detuning E2 gives 1/(1+(.5/1.55)²)=.90575. At fixed root, d ln n = −2 d ln pφ. | yes |
| D-07, C-054 | six excluded powers, 100 MHz floor | six, 100 MHz | Convert A volts to 1000 A²/(2×50) mW. Of 125 rows, six fall between .49 and .61, from .503994 to .603543. The 2045 bins cover 100…2144 MHz inclusively. | yes |
| D-07, I-1, Methods 5 | 202, 281, 1238 MHz at .544 mW | 1062, 1287, 1285 MHz there | In acquisition 1317 take atan2 of Q and I, subtract the power mean at each frequency and each row’s mean in each of eight frequency blocks. Minimize centered 1, 3, 5 bin means. The quoted triple belongs to the next row at .563724 mW. Both are masked. | corrected |
| I-1, ridge controls | .75, .86 and 1.19 GHz | 742–757, 856–858 and 1189–1191 MHz | Repeat the previous calculation with means and medians at .40445, .80264 and 1.30039 mW. At 1.57912 mW the mean procedure gives 366, 1207 and 1205 MHz. | yes |
| C-08, C-17, F-07 | return near .4 and loss near .6 | about .4 and .6 | Fig. 19d at 15,000 photons is close to the .4 tick. Loss ≈1−.4. Maximal independent binomial error √(.25/N) gives .00250 and .00316 at 40,000 and 25,000 shots. | yes |
| C-08, C-17, Methods 7 | 3.95×10⁻⁵ and 2.22×10⁻⁷ | 3.948×10⁻⁵ and 2.221×10⁻⁷ | Fig. 11 insets and p. 16 give 200 and 15 kHz. Convert .01 GHz/ns to 10¹⁶ Hz/s. In cyclic units evaluate π²Δ²/v for each, giving .000987 for a 1 MHz comparison. These gaps illustrate the traversal regime. | yes |
| C-08, F-07 | 8160 vs 50.7, about 7.5 | 8160 vs 50.68, 7.52 | C-032 p. 8 gives 81.6/.010 versus 5.22/.103 in GHz. At a constant .1 μs lifetime, 752/100=7.52 mean events. A varying rate requires integrating over the pulse. | yes |
| C-13 | low-state direct absorption excluded | 3.944 GHz upper scale for two steps | 2×1.972=3.944 GHz before softening, below 8.054 GHz. In Fig. 19 the five CD1 and three CD2 labels count features. The 4+ bin and intermediate decays limit attribution. | yes |
| D-19, E-13 | positive readout prefactor, restored energy above 1 GHz | J1≈.519 at the zero, 1.45 GHz at 20,000 | θ=.0216√20000=3.055, below the first positive J1 zero 3.8317. J0≈−.27804, giving 5.22×.27804 GHz. Translation by π preserves the charging term and changes the sign of the cosine. | yes |
| E-13–15, Methods 6 | common rotation, 29 charge samples | same | Re(iZG*/abs(G))=−Im(ZG*)/abs(G). The code rotates both preparations using the same angle. Taking every second amplitude and alternate maxima spaces spline knots four indices apart. The simulation averages 30−1 charge trajectories. | yes |
| E-14 | opposite moments ±.2 | ±.2 | The integral of cos² over the circle is π. Orthogonality removes the constant and second harmonic. The minimum numerator is bounded below by 1−.4−abs(b), positive for abs(b)<.6. Distinct second harmonics disprove the converse of C15. | yes |
| E-15 | 1.07 GHz plasma scale | 1.074 GHz | √(8×.103×1.4) GHz. For −E cos φ the curvature at π is −E, positive for E negative. | yes |
| E-15, Methods 6 | 103 ns and residual about 1.3×10⁻⁶ | 102.68 ns and 1.20×10⁻⁶ | 2/(2π×.0031) ns and exp(−1400/102.68). Rounding to 103 ns gives 1.25×10⁻⁶. The integration lasts 2000−1400=600 ns. | yes at stated precision |
| F-16 | weak pair potential | about 4.06 MHz per charge hop | 8.11086/2=4.05543 MHz. Even the reported 17 MHz gives a barrier of only 34/103=.330 charging energies. | yes |
| A-13, sample | 40% | 40% | 100(.49/.35−1) | yes |
| A-15, sample | about 20% | 19.54% | 100(1−70/87) | yes |
| A-11, sample | 4.08 | 4.085 | 8.0536/1.9716=4.0848 before rounding | yes |
| Methods 8, sample | .063 | .0628 | 1/(1+exp(94.6/35)) | yes |
| F-29, sample | .041–.086 | .04096–.08588 | 1/(1+exp(94.6/T)) with T=30,40 mK | yes |

I checked the figure scales against the local renders of Figs. 11, 17, 18 and 19. The spectral minima are processing diagnostics. The sweep cannot determine a frequency in the masked region simply by returning the lowest bin.

## 3. Quotations

The supplied claim builder found all 158 registry passages exactly in the supplied text. A separate page check with Unicode normalization and whitespace folding found all 158 on the stated pages. The claim page and the supporting figure can differ. I clarified those locations, including the definition in Appendix F on p. 24 and Fig. 18 on p. 25, Appendix G on p. 25 and Fig. 19 on p. 26, and the conclusion on p. 5 and C15 on p. 18. I compared the repeated claim lines, extraction quotations, abstract and headline excerpts with the same text. The extraction's joined compound on p. 5 now follows the text layer. The short scrutiny headings and index cells are abbreviated labels. The tool name in the prompt belongs to the request. No unmatched paper quotation remains.

## 4. Consistency

The original block and synthesis ratings agreed. After the defence pass, the builder regenerated all 158 records from the registry and scrutiny. All verdicts, severities, confidences and summaries agree with the blocks. Appendix A agrees on all three ratings, and section 9 covers the nine headlines. The final distribution is 73 Supported, 74 Partially Supported, 4 Unsupported, 3 Contradicted and 4 Cannot Evaluate. Severity counts are 12 Major, 73 Minor and 73 empty. No Critical or Cosmetic findings remain.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The spectrum over accessible offset charges can contain a zero. | Yes, B-05 and Topic 2 | Major to Minor | Page 3 gives the zero and half-charge endpoints explicitly. The envelope can reach zero. The charge qualifier resolves the objection on p. 2. |
| C-08 | The drop begins where charging gaps narrow and a round trip crosses the region twice. | Yes, Topic 7 | Keep Major | Appendix G and Fig. 19 measure final populations at fixed pulse length. They cannot isolate crossing events from heating, switching or decay. The causal attribution must narrow. |
| C-13 | The cooldown dependence and low final energies favor defects. | Yes, I-3 | Keep Major | Appendix G, pp. 25–26, leaves the pathways of several events open. Low endpoints constrain direct absorption. They allow an intermediate excitation followed by decay. A majority attribution requires mechanism counts. |
| C-17 | The transitions do little damage to the two observations. | Yes, I-3 | Keep Major | Page 26 states this narrower result. Fig. 19d shows substantial loss of the initial state, so the abstract’s broader resilience claim needs a specified performance test. |
| C-18 | Activation means appreciable mixing during the actual ramp. | Yes, C-18 and Topic 7 | Major to Minor | Pages 16–17 and Figs. 11–12 expressly distinguish symmetry filtering from weak allowed crossings. The useful fast-sweep range survives. The introduction needs the same qualifier. |
| D-07 | The leading spectrum has a zero at half charge and the measured ridge follows its calculated envelope. | Yes, I-1 | Answered with archive evidence, keep Major | Page 4 acknowledges disappearance. The first 100 MHz of the frequency axis are inaccessible and the source excludes six powers. The direct observation of a zero remains Unsupported. |
| D-16 | The fitted Bessel law and the IQ reversal locate the same first root. | Yes, I-1 | Keep Major | E4 calibrates occupation using that law. Page 17 explicitly retains a second harmonic in C12. The evidence supports strong suppression of the first harmonic. |
| D-19 | Two independent observables resolve the ambiguity of the spectral sign. | Yes, I-2 | Keep Major | Figs. 3–4 constrain a spacing and a relative moment. The first is invariant under translation and D1 uses the dominant reference cloud. Branch reassignment remains possible. |
| E-13 | The readout Bessel factor keeps its sign and the fitted branches invert. | Yes, I-2 | Keep Major | C17c excludes a simple detector zero. Fig. 19 and the referencing in D1 leave the populated-state correspondence open. Inversion remains the favored model interpretation. |
| E-14 | The translation in C15 predicts exactly the observed reversal. | Yes, E-14 | Keep Major | Equation C15 on p. 18 assumes translated states. Distinct even densities can have opposite first moments, as the explicit counterexample shows. A π shift requires the additional state model. |
| E-15 | Positive curvature in the averaged well and late readout demonstrate stability. | Yes, I-2 and Topic 6 | Keep Major | Fig. 15 and D1 establish a settling field. A stationary mixture can also give late contrast. The restoring response of a specified occupied state remains unmeasured. |
| F-07 | Diabatic passage is credible given Fig. 12 and the loss in Fig. 19. | Yes, I-4 | Keep Major | Fig. 12 treats selected gaps. Appendix G acknowledges charge dependence. Local speeds and mixing for the occupied branches are needed to establish the proposed cause. |
| F-12 | The loss of contrast and charge sensitivity impose a real operating limit even in a robust circuit. | Yes, I-4 | Keep Major | Pages 5–6 give a concrete compact-island example. The pulse, shunt and bias affect whether the limitation transfers. C-032 and C-034 also restrict the novelty of the mechanism. |
| F-14 | Uniqueness concerns the hardware compared on p. 6. | Yes, F-14 | Major to Minor | Page 6 explicitly cites [30–32] for the mechanism while discussing other junctions and multimode designs. C-032 Eq. 21 and Fig. 4 show the theoretical precedent. The implementation distinction survives clarification. |
| F-16 | The outlook proposes a path and C4 acknowledges the shallow barrier. | Yes, I-5 | Keep Major | Page 17 establishes the scale separation in this sample. The extrapolation to intrinsic protection still requires an accessible regime combining a deep barrier, low leakage and coherence. The pair term supplies a narrower design principle. |

The three Contradicted findings were also tested against rounding (A-14), the distinction between a Fourier coefficient and a barrier height (B-14), and a possible alternative sign convention (D-12). Each concerns a local inconsistency. Each retains Minor severity.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The cited preprint's title differed from the copy read and a surname was garbled. | Standardized the record to v2 and preserved the earlier title distinction. | 01, 04/ref_28, 06, citations.json | A-03, A-06, C-23 | No |
| 2 | Some quotations supplied too little context to identify the condition or processing step. | Specified the parity scale at the zero, the freezing limit, the fast passage and the IQ rotation. Added version and deposit scope. | 04/ref_31, 32, 34, 45, 54, citations.json | C-08, D-07, E-13–15, F-07, F-12, F-14, F-16 | No |
| 3 | The sensitivity example was shifted by one row. | Recomputed the minima at both nominal powers. The neighboring row preserves the missing-line finding. | 05, 06 | D-07, D-16 | No |
| 4 | Three objections had already been qualified by the paper. | Lowered severity from Major to Minor for the reasons in section 5 and moved them to synthesis section 4. | 03 groups B, C, F, 06, claims.json | B-05, C-18, F-14 | No |
| 5 | Some figure and equation anchors obscured the page of the quotation. Several summaries ended at abbreviations. | Distinguished passage and evidence pages, repaired the joined compound, completed summaries and aligned the citation bases. | 00, 02, 03, 06, claims.json, citations.json | Including B-14, C-08, D-07, D-12, E-14, F-12 and F-16 | No |
| 6 | The root estimate and doublet subtraction used inconsistent rounding. | Used 12395 for the rounded phase product and retained consistent digits for the frequency difference. | 03 groups B and D, claims.json | B-20, D-16 | No |
| 7 | Verification status and the model record were pending. | Recorded the separate check, date, model, effort, access limits and source decisions. | 06, 07, run.json, citations.json | All | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-028 now points to the verified version throughout. All three Contradicted verdicts have direct paper evidence.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: all 13 sources used for review evidence were checked within the scopes recorded in citations.json. The 58 background records in Phase 1 remain unverified for content. The application examples (A-24), mechanical proposal (A-25), priority question (F-13) and prevalence claim (F-30) remain open. C-054 confirms the files inspected. Acquisition 1966 timed out, so raw-shot reproduction of the readout and completeness of the repository remain unresolved.
