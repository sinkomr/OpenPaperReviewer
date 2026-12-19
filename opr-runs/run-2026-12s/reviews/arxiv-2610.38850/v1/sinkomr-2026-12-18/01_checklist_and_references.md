# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (i) AC lock-in transport (SR860 with Keithley 6221) in a PPMS DynaCool: resistance, Hall and magnetoresistance of a TaP crystal; (ii) second-harmonic (2ω) transverse voltage measurement in a Co2MnGa Hall bar, aimed at separating nonlinear Hall from Joule-heating thermoelectric signals; (iii) LLM-agent control with retrieval (not a physical technique; the checklist cannot cover it, so its evaluation items are written ad hoc). Ad hoc items are written for (i), (ii) and (iii) (five each at most, all listed below; (iii) takes P-24 to P-26 only).

Dropped core items: C-PROCESSING 3 (robustness to processing choices) applies only partly (the paper shows raw data and defers processing), kept as P-11; none dropped outright. C-STATISTICS 1 (sample size) is kept because the unit of replication here is one crystal and one film.

### Core cards

- P-1 (C-AVAILABILITY 1): Are the data behind the main results available, and where? Applies to all figures; main text, SI p. 16.
- P-2 (C-AVAILABILITY 2): Is the analysis code available, or described well enough to repeat? Applies to the quality gates (SI Sec. 2.2), Co2MnGa fits and the agent itself.
- P-3 (C-UNCERTAINTY 1): Does each headline quantity carry an uncertainty and a stated method? Applies to Fig. 2 values, Fig. 3 curves, Fig. 4 exponents and ratios.
- P-4 (C-UNCERTAINTY 2): Are uncertainties carried into derived quantities (SNR, thresholds, power-law exponents, conductance basis)?
- P-5 (C-UNCERTAINTY 3): Is each instrument calibration described? Applies to current normalization (programmed against actual current), lock-in phase, source ranges.
- P-6 (C-CONTROLS 1): Is there a comparison in which the effect should be absent? Applies to the reference-resistor test (SI Fig. 5), the 2ω channel against a resistor, and any agent-off baseline.
- P-7 (C-CONTROLS 2): Protection against expectation: blinding, prespecified analysis, human-versus-agent baseline.
- P-8 (C-CONTROLS 3): For each headline interpretation, is every ordinary alternative tested by measurement? Applies to the origin of the 2ω transverse voltage (Fig. 4) and to the cause of the overload and current-dependence results (Fig. 2).
- P-9 (C-PROCESSING 1): Is every processing step described? Applies to block statistics, symmetrization, frequency normalization, odd-part extraction.
- P-10 (C-PROCESSING 2): Is unprocessed data shown alongside processed data for the headline results?
- P-11 (C-PROCESSING 3): Do the features survive reasonable changes in processing? Applies to the threshold choices (factor 3, 1%, 10, 5 µΩ) and the [1, g, g²] fit.
- P-12 (C-EVIDENCE 1): Is the evidence for each tier-3 claim ("generalizable", "beyond predefined routines") of exceptional strength?
- P-13 (C-EVIDENCE 2): Does more than one independent line of evidence support each headline claim?
- P-14 (C-EVIDENCE 3): Does each statement in the abstract and conclusions correspond to a specific result stated no more strongly than that result?
- P-15 (C-EVIDENCE 4): Is any value beyond an established limit or best reported value left unexplained? Applies to TaP magnetoresistance and resistance values against Ref. 13.
- P-16 (C-CONSISTENCY 1): Are the same samples and values stated identically everywhere? Applies to sample lists (SI Fig. 7c: four examples), the 30-window count, token totals, the R span 3.28%.
- P-17 (C-CONSISTENCY 2): Can quoted numbers be recomputed from stated inputs (3u = 3.126 µΩ, SNR 6.81, 2×3×3+2×2×3 = 30, condition number, token sums)?
- P-18 (C-CONSISTENCY 3): Does each figure show what the text says? Applies to Fig. 2b (Y/I called resistance), Fig. 2d (within-window u against total target), Fig. 3 (steps 3 to 6 without data).
- P-19 (C-CONSISTENCY 4): Do separate panels show separate data? Applies to Fig. 2b and 2c (similar Y/I levels at different temperatures) and Fig. 4 M1 against M2.
- P-20 (C-STATISTICS 1): Independent units and sample size: one crystal, one film, one agent run per task?
- P-21 (C-STATISTICS 2): Are conclusions based on effect sizes with uncertainties rather than thresholds alone? Applies to the gate decisions and frequency-shape claim.
- P-22 (C-STATISTICS 3): Analysis choices disclosed: how were the shown examples chosen, how many agent decisions were made, how many were rejected or overridden?
- P-23 (C-STATISTICS 4): Is the scatter what the measurement should give? Applies to the 20-reading blocks (three degrees of freedom) and Fig. 4 exponent errors.

### Ad hoc items

For (iii), LLM-agent evaluation (no standard benchmark exists specific to autonomous lab instruments; the sources are the benchmark references for the self-driving-laboratory literature and the paper's own SI limits, so these items stay "unverified judgement" except where a source is opened in Phase 4):
- P-24 (ad hoc): Is the agent's contribution isolated from the human-defined procedure and from retrieved same-material protocols (ablation, human-operated baseline, held-out material)? Applies to p. 2, p. 10, SI Sec. 6. Benchmark: unverified judgement; the paper's own SI Sec. 6 sets out a held-out protocol.
- P-25 (ad hoc): Is the safety layer tested adversarially (out-of-envelope proposals rejected, counts reported) and does the agent's access path bypass it? Applies to p. 2, SI Sec. 1.2, 4. Benchmark: unverified judgement.
- P-26 (ad hoc): Are model identity, version, prompts and settings reported so a decision can be rerun? SI p. 16. Benchmark: unverified judgement.

For (i), lock-in transport:
- P-27 (ad hoc): In an AC transport measurement of a low-resistance sample, are the in-phase (resistive) and quadrature channels both reported, with the quadrature offset identified (pickup, phase setting), and is the quality gate applied to the in-phase signal that carries the resistance? Applies to Fig. 2b, 2c. Benchmark: Ma et al. (Ref. C-004 below) document phase conventions for first- and second-harmonic lock-in signals and test several frequencies; standard lock-in practice (manual) otherwise unverified judgement.
- P-28 (ad hoc): Is current linearity assessed at fixed source range or with the actual current measured, since programmed-current accuracy depends on source range (SI Fig. 5 itself shows a range-dependent ~4% shift)? Applies to Fig. 2b. Benchmark: the paper's SI Fig. 5 and SI p. 6 (internal); vendor manual not opened: unverified judgement.
- P-29 (ad hoc): Are TaP magnetoresistance and carrier properties compared with published values on the same material (Arnold et al.) and is current jetting considered for the field-even transverse and asymmetric longitudinal signals? Applies to Fig. 3. Benchmark: Arnold et al. 2016 (C-001), opened.

For (ii), 2ω nonlinear transport:
- P-30 (ad hoc): Are Joule-heating and thermoelectric contributions to the 2ω transverse voltage tested with a quantitative temperature-rise estimate, frequency dependence extending past the thermal cutoff, geometry or thickness dependence, and with misalignment (out-of-plane field component, planar Hall mixing) excluded? Applies to Fig. 4. Benchmark: Ma et al. 2019 (C-004) for protocol (quadratic I–V, frequency tests, phase); thermal-cutoff and geometry tests are unverified judgement.
- P-31 (ad hoc): Is the expected anomalous-Nernst magnitude estimated from the reported ANE coefficient for this film geometry? Applies to Fig. 4 and Ref. 25. Benchmark: Guin et al. 2019 (C-002), opened.
- P-32 (ad hoc): Is a symmetry argument given for whether an intrinsic nonlinear Hall (Berry curvature dipole) signal is allowed in the film's magnetic point group and geometry? Applies to Fig. 4. Benchmark: unverified judgement (reviewer recollection, not opened).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 30 of the 34 references that have a DOI or arXiv identifier (the identifiers were found by searching Crossref with the reference text; the entry for Ref. 22 was matched on arXiv). The records of all 30 match the references as cited (first author, year and title agree), apart from one word: the record of Ref. 28 (Szymanski et al., Nature 624, 86 (2023)) reads "...synthesis of inorganic materials" where the paper prints "...of novel materials". Verification (Phase 7) opened the correction notice on that record (doi:10.1038/s41586-025-09992-y, 19 Jan 2026): it concerns the identification of compound structures and the "material novelty" wording, and says the article text, title included, was updated; the paper cites the earlier wording. It cites Ref. 28 only as background for robotic automation (p. 7), so no verdict is affected. Ref. 12 (van der Pauw, 1958) has no DOI (the Crossref hit was a 1991 reprint), Ref. 11 (Shoenberg) is a book, and Refs. 23 and 24 are vendor documents: not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 13 Arnold et al., Nat. Commun. 7, 11615 (2016) | benchmark and background for TaP as a Weyl semimetal; current-jetting artefacts | p. 2 ("13–15"), p. 4 | matches | none found | medium (benchmark for P-29; claim C-01) |
| 25 Guin et al., NPG Asia Mater. 11, 16 (2019) | source of the large anomalous Nernst response that makes the thermal alternative serious | p. 5 | matches | none found | high (sole support for the thermal-origin premise of the Co2MnGa headline investigation) |
| 34 Han et al., Nat. Commun. 11, 6167 (2020) | basis of the TaP sample preparation | p. 10 | matches | none found | medium (basis of a method) |
| 22 Lewis et al., NeurIPS 33 (2020) | basis of the RAG method | p. 2 | matches | none found | low |
| 23 / 24 Quantum Design manual and MultiPyVu note | basis of the safety limits "learned from instrument manuals" and the control library | p. 2 | not checked (vendor documents) | n/a | low (not opened; used only for architecture description) |
| 17, 20, 26 self-driving-laboratory references | background for "extends self-driving laboratory concepts" | p. 7 | match | none found | low |

Background references, low priority (1 to 12, 14 to 21, 26 to 33): records match, no notices except Ref. 28 as above; Refs. 11, 12, 23, 24 not checked. Ref. 16 is spelled "H"ase" in the list (a typesetting error for Häse).

Incomplete or placeholder citations: none found in the text.

Relevant work the paper does not cite, where a specific source can be named:
- Ma, Q. et al., "Observation of the nonlinear Hall effect under time-reversal-symmetric conditions" (arXiv:1809.09279; Nature 565, 337 (2019)): the established 2ω protocol the paper's own frequency (177.77 Hz) and second-harmonic detection follow, with phase and frequency checks; a reader would expect it cited for the measurement. Opened (arXiv version), as C-004.
