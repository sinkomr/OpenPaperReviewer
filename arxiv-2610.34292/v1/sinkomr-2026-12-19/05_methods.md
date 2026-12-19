# Phase 5: Methods deep-dive

## Topic 1: Transport measurement and the raw angle scans

**What the paper does.** 105 µA square-wave current of alternating polarity, 100 averages per point, nanovoltmeter detection, 11 T rotated in plane, piezo rotator in a VTI (S.I. 1, pp. 16–17). Raw angle scans for eight Cu thicknesses are shown (Figs. 2, S1) with up and down sweeps, so the hysteresis is visible without processing.

**What standard practice requires.** Current-polarity differencing to remove thermal terms (derivation, B-02); a field above the spin-flop value, which [21] reports as 7.5–9 T at 150 K (C-001); the temperature and field stated for each panel.

**Assessment.** Sound for the acquisition and for showing the raw scans of all samples; gap: temperature and field are stated only for the CoO/Pt reference (p. 6), the number of devices per thickness is not given, and the error bars are the standard deviation of the 100 repeats of one device (instrument noise), not a sample-to-sample uncertainty.

**Claims affected.** B-01, B-02, B-03, B-05, G-01.

**What would close it.** Caption statements of T and µ₀H for Figs. 2, 3, S1; a statement of the number of devices.

## Topic 2: Extraction of the amplitudes in Fig. 3

**What the paper does.** Extracts "amplitudes of both the hysteretic and sinusoidal components" from R_xy (p. 8) and plots them divided by R̄_xx. The procedure is not described. The 5 nm sample (Fig. S1(f)) is not plotted although seven samples are listed for 0–6 nm (S.I. 2).

**What standard practice requires.** A stated procedure; the cited [21] has one (S5: shift of one sweep onto the other for the hysteresis, a sin² fit to the branch minima and maxima for the sinusoid, C-001), and notes that the sinusoid is a Cu-layer artifact. All samples shown, and the unprocessed data (P-9, P-10, P-11).

**Assessment.** Gap. Cross-checks (B-08): the hysteretic amplitudes at 3, 6 and 25 nm are of the right size when R_xx is estimated from the paper's own sheet resistances (implied 24.9, 23.4, 2.0 mΩ against raw switching steps of 15–30, 15–30 and ≈ 2 mΩ); the sinusoidal amplitude at 6 nm is about three times the raw swing (64 against 22 mΩ peak to peak); at 0 and 25 nm it agrees to 1.3. Whether this is the sin² extrapolation of [21] or an error is not decidable from the paper.

**Claims affected.** B-06, B-08, C-01, F-02, F-03, F-05, F-06.

**What would close it.** A table of R_xx, ΔR_xy, the two amplitudes and the fit windows for all eight samples, with the 5 nm point.

## Topic 3: The sinusoidal component as evidence

**What the paper does.** Calls the sinusoid "not directly correlated with the Néel vector orientation in CoO [21]" (p. 6), and then uses its sign reversal (abstract), its amplitude ratio to the hysteresis (p. 7) and its growth (p. 8) as evidence of the SMR/OMR superposition.

**What standard practice requires.** Evidence for a Néel-vector effect rests on the quantity that follows the Néel vector (the hysteretic switching step); a background that grows linearly with field (S6 of [21], C-001) is characterised separately.

**Assessment.** Gap in the use of the signal, though not in the signal: the raw scans and the hysteretic amplitude are sound evidence; the sinusoid is a Cu-layer background by the authors' own source, so its zero crossing (F-04) and its amplitude ratio (C-01) are not evidence of the orbital mechanism.

**Claims affected.** B-05, B-06, C-01, F-01, F-04, F-05.

**What would close it.** Field and temperature dependence of the sinusoid for the 2–6 nm samples, and an argument for each use of it.

## Topic 4: Thickness series and current division

**What the paper does.** Varies Cu from 0 to 25 nm with Pt fixed; computes current fractions with the linear Fuchs–Sondheimer formula and room-temperature parameters (S.I. 3); the measured bilayer resistivities are used as a check and then set aside.

**What standard practice requires.** A model of ΔR/R against t for the proposed source (SMR-type or interface-type forms; P-25, unverified benchmark C-006, C-007); the sheet resistance of the actual stacks (P-30), which this experiment measures.

**Assessment.** Gap with sound parts. The arithmetic reproduces (D-01) and the 6 nm Cu share is robust (≥ 0.89 over ℓ and ρ choices; 0.935 with the measured resistivities); the 3 nm share is 0.41–0.93. The paper offers only the current fraction as a model, which predicts × 1.15 (3 → 6 nm) and × 1.06 (6 → 25 nm) against the observed × 2.8 and × 0.73 for the hysteresis (F-02). Calculation with stated assumptions: an interface source with fixed conductance change scales as 1/t (× 0.24 for 6 → 25 nm); an SMR-type bulk source with λ ≈ 4–6 nm gives 0.6–1.1 (F-03). This is a discriminating test that is not used.

**Claims affected.** D-01, D-02, F-02, F-03, F-05, F-06, F-07.

**What would close it.** R_xx(t_Cu) fitted for the Cu resistivity; models of both source types fitted to all eight points; denser points between 6 and 25 nm.

## Topic 5: Structural and chemical characterisation

**What the paper does.** XRR on two samples (4, 25 nm), HAADF-STEM with GPA on one (thickness unstated), EELS maps and a profile on one (S.I. 4).

**What standard practice requires.** Characterisation of the samples that carry the argument (P-29); an interface-sensitive probe for a claim about interface chemistry (P-28), with resolution matched to the feature.

**Assessment.** Sound for epitaxy and the dislocation array (A-05, A-07; the 1.3 nm period recomputes from the lattice constants); gap for the chemical claim: the EELS profile has a 10–90 % Cu rise of about 1.3 nm (three 0.4 nm probe steps), the oxygen of a Cu–O interface bond would sit within about 0.2 nm, and the profile shows no oxide layer of order 1 nm (E-01, E-02). It is compatible with the paper's hypothesis and with its absence.

**Claims affected.** A-02 to A-07, E-01, E-02, E-04, F-08.

**What would close it.** Atomic-resolution EELS fine structure or XPS across the CoO/Cu interface, and structural data for the 0, 3 and 6 nm samples.

## Topic 6: Controls and alternative sources

**What the paper does.** The 0 nm sample (CoO/Pt) is a control for the Pt contribution; the comparison with CoO/Cu* from [21] stands in for a control for the Cu contribution; the Pt cap is argued to prevent top oxidation.

**What standard practice requires.** A control in which the claimed source is removed or replaced (P-26): in [21] α-Fe₂O₃/Cu* serves that purpose for Cu*. Here no equivalent exists for the trilayer; the Pt cap and the Cu/Pt interface are present in every sample and not varied.

**Assessment.** Gap. The existing data exclude a top-surface Cu oxide as the source and show that a Cu-related MR dominates from 6 nm; they do not separate an orbital from a non-orbital Cu-related interface effect, an interface from a bulk-Cu source, or the Pt cap and Cu/Pt interface from the CoO/Cu interface.

**Claims affected.** F-05, F-07, F-09, F-10, G-02.

**What would close it.** α-Fe₂O₃/Cu/Pt or NiO/Cu/Pt; CoO/Cu/X for non-Pt caps; a Pt-thickness series at fixed Cu.

## Topic 7: Reproducibility, statistics and availability

**What the paper does.** One sample per thickness is implied; no repeat device; no data or code availability statement; error bars are instrument-noise standard deviations (S.I. 1).

**What standard practice requires.** Replicate devices or growths for a reproducibility claim (P-20); a data statement (P-1, P-2).

**Assessment.** Gap. The thickness series has internal consistency (monotonic hysteretic amplitude) that partly substitutes for replication, but the claim of "reproducible and stable" generation is not tested (G-01); the omitted 5 nm point is an unexplained selection (P-22).

**Claims affected.** G-01, B-08, B-06.

**What would close it.** A data statement, the 5 nm point, replicates.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 7; no statement in the paper |
| P-2 | Analysis repeatable | departs | Topic 2; Fig. 3 extraction undescribed |
| P-3 | Uncertainties on quantities | departs | Topic 1; Topic 4 (no uncertainty on 82 %/94 %); D-01 |
| P-4 | Uncertainty carried into derived values | departs | Topic 4; D-01 sensitivity |
| P-5 | Instrument calibration described | not enough detail to tell | Topic 1, 5 (XRR/EELS settings, thickness calibration) |
| P-6 | Control where effect should be absent | departs | Topic 6; F-05, F-07 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 2, 7 (omitted 5 nm point, extraction) |
| P-8 | Alternatives tested by measurement | departs | Topic 6; F-05, F-07, F-10 |
| P-9 | Processing steps described | departs | Topic 2 |
| P-10 | Unprocessed data shown | complies | Topic 1 (Figs. 2, S1) |
| P-11 | Robustness to processing choices | not enough detail to tell | Topic 2; B-08 |
| P-12 | Evidence strength for tier-3 claims | departs | F-07, F-08, F-09, F-10, G-02, G-03 |
| P-13 | Independent lines of evidence | departs | F-05, F-07, G-01 |
| P-14 | Conclusions matched to results | departs | F-08, F-10, G-01–G-03; B-09 |
| P-15 | Values beyond established limits | complies | C-01, C-04 (0.26 % equals [21], no limit exceeded) |
| P-16 | Samples consistent everywhere | departs | A-03; Fig. 3 has 7 of 8 samples (Topic 2) |
| P-17 | Derived numbers recompute | complies | D-01 (82/94 %, 33/10 Ω); A-07; D-03; departs for the 6 nm sinusoid, B-08 |
| P-18 | Figures show what the text says | complies | Figs. 1, 2, S2 for what the text says; S1 labels (Q-15) cosmetic |
| P-19 | Separate panels show separate data | complies | Fig. 2(b)–(d) and Fig. S1(a),(d),(g) are consistent with one another and different |
| P-20 | Sample number stated | departs | Topic 7; G-01 |
| P-21 | Effect sizes with uncertainty | departs | C-01, C-02 (no uncertainties) |
| P-22 | Analysis choices disclosed | departs | Topic 2, 7 (5 nm omitted) |
| P-23 | Scatter fits the measurement | complies | Fig. 2 branches coincide to within a few mΩ away from switching; no scatter anomaly found |
| P-24 | Magnetic part separated from non-magnetic MR | departs | Topic 3; F-04 |
| P-25 | Thickness dependence matched to a model | departs | Topic 4; F-02, F-03 |
| P-26 | Control with the source removed or replaced | departs | Topic 6; F-05 |
| P-27 | Reproducibility, second temperature or field | departs | Topic 1, 7; G-01 |
| P-28 | EELS resolution and bonding probe | departs | Topic 5; E-04 |
| P-29 | Structure of the samples that carry the data | departs | Topic 5; A-03 |
| P-30 | Resistivity model checked on trilayers | departs | Topic 4; D-01, D-02 |
| P-31 | Model temperature and sensitivity | departs | D-01: room-temperature parameters for 200 K data and no sensitivity shown in the paper; this review's estimate changes the fractions by < 0.01 for the temperature and by 0.68–0.93 (3 nm) and 0.885–0.976 (6 nm) over ℓ |

## Effect on verdicts

No verdict changed in this phase; the Phase 3 verdicts already incorporate the topics above.
