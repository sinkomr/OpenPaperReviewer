# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses that matter to its headline: (T1) cavity-enhanced emission and Purcell-factor estimation from ensemble counts and lifetime; (T2) transient spectral hole burning (TSHB) of an ensemble; (T3) resonant PLE of a single emitter and linewidth/spectral-diffusion analysis; (T4) pulsed second-order correlation with a dead-time-limited single detector; (T5) charge-state repumping and photoionization kinetics; (T6) photon-collection-efficiency budget from a lifetime-derived Purcell factor. Ad hoc items were written for T1, T3, T4 and T6; T2 and T5 get one item each. No user concerns (standard review).

### Core cards (all apply; none dropped)

C-AVAILABILITY
- P-1. Are the data behind the main results available, and does the paper say where? (whole paper; no statement found)
- P-2. Is the analysis code available, or the analysis described precisely enough to repeat? (SI Secs. 4–7)

C-UNCERTAINTY
- P-3. Does each headline quantity carry an uncertainty and a stated way of obtaining it? (Q, lifetimes, linewidths, efficiencies, F_P)
- P-4. Are uncertainties carried into derived quantities (F_P range, η_fibre, P_GS1–ES1)? (SI Sec. 6)
- P-5. Is the calibration of powers, detection efficiencies and filter transmissions described? (SI Sec. 3.1, Table 3)

C-CONTROLS
- P-6. For each main result, is there a comparison in which the effect should be absent (cavity detuned, unstamped region, bulk)? (Fig. 2d, Fig. 4b)
- P-7. Were expectations controlled (blind selection of emitters, fixed analysis)? (selection of SE1/SE2, "drift-free scans")
- P-8. For each headline interpretation, is each ordinary alternative tested by a measurement? (Purcell vs other lifetime changes; spectral diffusion vs hyperfine/other broadening; repump mechanism)

C-PROCESSING
- P-9. Is every processing step between raw data and plotted result described? (fits, background subtraction, drift selection, g⁽²⁾ normalisation)
- P-10. Is unprocessed data shown or available for headline results? (histograms in Fig. S9 only)
- P-11. Do the features survive reasonable changes in processing (fit windows, drift-free selection, C_∞ choice)? (Fig. 4a, Fig. 4c)

C-EVIDENCE
- P-12. Is evidence proportional to claim size? (no tier-3 claims; check that tier-2 claims have the evidence a careful paper in the field shows)
- P-13. Does more than one independent measurement support each headline claim? (Purcell: counts, lifetime, spectrum; single emitter: g⁽²⁾, lifetime)
- P-14. Is each abstract/conclusion statement traceable to a result and no stronger than it? (abstract; p.7–8)
- P-15. Does any value lie beyond established limits, and is it accounted for? (F_P, collection efficiency, linewidths vs. transform limit)

C-CONSISTENCY
- P-16. Are samples and values the same everywhere (abstract, text, tables, SI)? (fluence, roughness, Q)
- P-17. Can derived numbers be recomputed from the inputs given? (Table 3; Eq. 7; threshold 0.346; transform limits; 20-fold)
- P-18. Do figures show what the text says, with readable axes? (Figs. 2f, S3a, S5, S8)
- P-19. Do separate measurements show separate data? (SE1 vs SE2 histograms; Fig. 2d vs S5)

C-STATISTICS
- P-20. Number of independent units behind each result, and how it was decided? (one cavity/emitter per result)
- P-21. Effect sizes with uncertainties rather than thresholds only? (g⁽²⁾(0), linewidths)
- P-22. Analysis choices disclosed (which scans/emitters shown, exclusions)?
- P-23. Scatter consistent with the measurement? (Fig. S5, Fig. 3c, Fig. 4a)

### Ad hoc items (technique-specific)

T1 Purcell enhancement from lifetime and counts
- P-24 (ad hoc). Is the lifetime of the same emitter or emitter population measured with the cavity on and off resonance, so that the shortening is attributed to the cavity? Benchmark: Crook et al., Nano Lett. 20, 3427 (2020), which measures on- and off-resonance lifetimes of a single colour centre (opened in this run; C-005).
- P-25 (ad hoc). Is the Purcell factor derived from the lifetime change with the intrinsic Debye–Waller factor and quantum efficiency taken from measurements on the same defect, with uncertainty? Benchmark: Crook et al. (same source; unverified for the SiC V centre inputs, see P-29).
- P-26 (ad hoc). When ensemble counts are used, is the contribution of excited-population change separated from the rate enhancement? Benchmark: unverified judgement (no single standard reference opened).

T2 TSHB
- P-27 (ad hoc). Is the hole width converted to a linewidth with a stated convention and the power dependence shown? Benchmark: Weiss et al., Optica 8, 40 (2021) (opened; C-004).

T3 Single-emitter linewidth and spectral diffusion
- P-28 (ad hoc). Are other contributions to the optical linewidth (hyperfine and spin structure at the applied field, phonon dephasing, power broadening) excluded before the width is attributed to spectral diffusion? Benchmarks: Wolfowicz et al., Sci. Adv. 6, eaaz1192 (2020) (C-001), and Cilibrizzi et al., Nat. Commun. 14, 8448 (2023) (C-002), both opened.
- P-29 (ad hoc). Is the claim that integration leaves coherence unchanged supported by a same-sample unstamped control or by a comparison whose sensitivity is stated? Benchmark: unverified judgement.

T4 Pulsed g⁽²⁾ with a dead-time-limited detector
- P-30 (ad hoc). Is the single-emitter threshold derived for the actual detector dead time, window and background, and is the background level reported? Benchmark: Brouri et al., Opt. Lett. 25, 1294 (2000) (C-009; abstract only, which does not address the threshold; unverified, judgement).
- P-31 (ad hoc). Is the normalisation (C_∞) robust to bunching from spectral diffusion? Benchmark: unverified judgement.

T5 Charge repumping
- P-32 (ad hoc). Is repump efficiency defined with a readout fidelity (threshold error rate) and are the dark-state and mechanism claims limited to what the kinetics show? Benchmark: Mitchel et al., J. Appl. Phys. 101, 013707 (2007), for the charge-transition levels the mechanism argument uses (abstract opened; C-007).

T6 Collection-efficiency budget
- P-33 (ad hoc). Are the quantum efficiency and Debye–Waller inputs from a source that measured them for this defect, and is the efficiency presented as conditional on emission? Benchmarks: Wolfowicz et al. (C-001) and Spindlberger et al., Phys. Rev. Appl. 12, 014015 (2019) (C-003), both opened.
- P-34 (ad hoc). Does the budget's component product reproduce the stated total? Benchmark: matter of arithmetic.

## Part B: Reference triage

Record check (run in this run with `verify_citations.py`, Crossref/arXiv records): all 42 numbered references of the main text and the 5 SI references with identifiers matched on first author and year (47 of 47 `matches`). Notices: none on any main-text reference. One notice on an SI reference: SI ref. 4 (Mandelshtam and Taylor, J. Chem. Phys. 107, 6756 (1997); C-016) carries a correction (doi:10.1063/1.477013); it concerns the harmonic-inversion algorithm behind the FDTD resonance finder and no claim leans on it.

### High priority

| Ref | Role | Where cited | Record | Notices |
|---|---|---|---|---|
| [15] (SI [7]) Wolfowicz et al., Sci. Adv. 6, eaaz1192 (2020) | Source of the key numbers: bulk lifetime 167 ns, Debye–Waller 0.25, benchmark single-V linewidth; η_QE (SI p.15) | pp.2, 3, 8; SI pp.8, 15 | matches | none |
| [16] (SI [10]) Cilibrizzi et al., Nat. Commun. 14, 8448 (2023) | Comparison benchmark for the 675 MHz linewidth; objective NA/transmission; PSB-only claim | pp.2, 8; SI p.17 | matches | none |
| [14] Spindlberger et al., Phys. Rev. Appl. 12, 014015 (2019) | Source of theoretical quantum efficiency; site assignment; lifetimes | pp.2, 3; SI p.9 (SI [8]) | matches | none |
| [38] Weiss et al., Optica 8, 40 (2021) | Basis of the TSHB method | p.5 | matches | none |

### Medium priority

| Ref | Role | Where cited | Record | Notices |
|---|---|---|---|---|
| SI [9] Mitchel et al., J. Appl. Phys. 101, 013707 (2007) | Source of charge-transition levels used in the repump-mechanism argument | SI p.12 | matches | none |
| [33] DeVault et al., Adv. Opt. Mater. 12, 2401101 (2024) | Prior Si-on-SiC photonics; bears on novelty of "we introduce" | p.3 | matches | none |
| [29] Dibos et al., Phys. Rev. Lett. 120, 243601 (2018) (C-014); [30] Dibos et al., Nano Lett. 22, 6530 (2022) (C-015) | Cited by the paper for stamping and N₂ tuning [29, 37] and for TiO₂ thin-film integration [30]; abstracts only, unverified | pp.2, 5 | match | none |
| [17] Ahn et al., Phys. Rev. Appl. 22, 044078 (2024); [18] Astner et al., Quantum Sci. Technol. 9, 035038 (2024); [21] Koller et al., Phys. Rev. Mater. 9, L043201 (2025) (C-013) | Cited by the paper for "spin relaxation times up to 28 s" and the k-site choice; [17] reports "above 27 s" (preprint), [21] quotes "in excess of 20 s" from other works and reports no 28 s value | p.2 | match | none |

### Low priority (background; records match, no notices)

[1]–[13], [19]–[28], [31], [32], [34]–[37], [39]–[42], SI [1]–[6], [11]. Not checked by content. SI [4] has the correction notice noted above.

### Incomplete or placeholder citations

None found. Two citation-in-text slips: the main text cites "[14, 15]" for a theoretically estimated quantum efficiency (p.2) while SI p.15 attributes the same values to "past experiments" [7]; and the SI refers to "Figure 3c" for repump efficiency (it is Fig. 3b).

### Relevant work not cited

- Crook et al., Nano Lett. 20, 3427 (2020) (doi:10.1021/acs.nanolett.0c00339) is in the list as [22] but only for PEC etching; it is a direct precedent for the on/off-resonance lifetime measurement and Purcell-factor formula for a SiC colour centre in a nanobeam cavity (see P-24). It was opened in this run.
- No other specific uncited work is named with confidence.
