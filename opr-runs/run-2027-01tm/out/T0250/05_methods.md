# Methods deep-dive

## Topic 1: Low-field magnetometry

**What the paper does.** Loops ±0.5 T on samples cut from the PNR pieces; thick heterostructures by PPMS-VSM, bare film and thin-LSMO sample by MPMS SQUID (p. 3). Samples warmed above TC and zero-field cooled.

**What standard practice requires.** For features within about ±20 Oe, the field at the sample must be known: remanent flux of the superconducting magnet has to be measured or removed [C-001] [C-003].

**Assessment.** Gap. Warming and cooling demagnetizes the sample, not the magnet. No Pd standard, flux gate, magnet reset, point spacing rationale, background subtraction or normalization uncertainty is given. Loops at several temperatures for each sample are shown, which is useful.

**Claims affected.** D-01, D-04, D-05, D-06, D-11, D-13, E-01, E-02, E-06.

**What would close it.** Pd or paramagnetic reference under the identical field sequence, or a repeat on an electromagnet with a field sensor.

## Topic 2: PNR modelling

**What the paper does.** Refl1D, models built stepwise; the SI shows nine of ten with χ² (pp. 3–9), 95 % intervals in Fig. 2.

**What standard practice requires.** Report starting values, priors and bounds, and posteriors for the final models [C-014].

**Assessment.** Partly sound: showing the model sequence is a strength and makes the checks here possible. Gaps: final-model bounds absent; quoted interface thickness (10.2 nm) and roughness at or beyond the stated 10 nm range; adding parameters that include the simpler model raises χ² (Model 3 → 4: 2.01 → 2.27; Model 9 → 10: 2.53 → 2.66; and, for the nearly nested Model 8 → 9: 2.12 → 2.53), which indicates unconverged fits; SI says BT is nonmagnetic through Model 6 while Table I gives a BT moment; χ² 1.93 in text against 1.69 in SI; seed thickness uncertainties blank ("69.0±", "11.9±") and the sublayer labels top/bottom appear exchanged relative to the profile; seed LSMO total 80.9 nm against 74.55 nm from HRXRD. SI Fig. 10 caption calls the sample "S4", a name used nowhere else.

**Claims affected.** B-01, B-02, B-03, B-05, B-06, B-08, B-10.

**What would close it.** Converged fits with posteriors for matched magnetic and nonmagnetic interface/BT models, with reduced data and model files.

## Topic 3: XAS and XMCD

**What the paper does.** TEY at 30°, 0.7 T, Mn and Te edges; I0 normalization; field reversal shown for Te; single LSMO film for Mn comparison.

**What standard practice requires.** The probed depth must be matched to the layer in question; TEY samples a few nm [C-002] [C-009].

**Assessment.** Gap for Mn; the Te treatment is cautious and sound (field reversal and stated inconclusiveness). The Mn signal through the nominal overlayers is not explained; temperature, energy calibration and reference spectra are absent.

**Claims affected.** C-01, C-04, C-05, C-07.

**What would close it.** Depth-resolved spectroscopy (STEM-EELS) or thin-overlayer samples; state which piece was measured.

## Topic 4: Consistency between techniques

**What the paper does.** Compares thickness (HRXRD/PNR) and moments (magnetometry/PNR) qualitatively.

**What standard practice requires.** Numbers from two techniques in common units (P-7).

**Assessment.** Gap. From Table I the areal moment per LSMO thickness is about 1.8 µB/Mn (direct) and 2.3 µB/Mn (seed) at 300 K against 1.34 and 1.85 from magnetometry; at 110 K direct, (72.9×1.35 + 10.2×1.61 + 15.4×0.44)/72.9 × 350 / 160 ≈ 3.7 against about 3.15. PNR is at 0.7 T; the loops are close to saturation well below that, so field does not obviously account for it. HRXRD and PNR thicknesses differ by about 6 nm.

**Claims affected.** A-03, D-02, B-02.

**What would close it.** State sample area and volume used; co-refine or constrain PNR with the measured moment.

## Topic 5: Samples, replication and availability

**What the paper does.** One sample per condition; growth recipes given in detail.

**What standard practice requires.** State the number of samples; make data available.

**Assessment.** Growth description is good. No replicates, no M(T), no data or code statement; Raman and XRR data mentioned in the SI are not shown.

**Claims affected.** D-03, E-05, B-04.

**What would close it.** A second growth of each recipe; deposit reflectivity data, models and loops.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Uncertainties on headline values | departs | D-02, D-05; Topic 2 |
| P-3 | Field and energy calibration | departs | Topic 1, Topic 3 |
| P-4 | Matched control | departs | D-11 |
| P-5 | Alternatives tested by measurement | departs | D-01, E-06 |
| P-6 | Consistency across paper and SI | departs | B-10, D-09; Topic 2 |
| P-7 | Recomputable derived numbers | departs | Topic 4 |
| P-8 | Figures match text | departs | D-09, E-01; otherwise consistent |
| P-9 | Processing described and robust | departs | Topic 1, C-08 |
| P-10 | Evidence in proportion | departs | B-02, E-01 |
| P-11 | Number of independent samples | departs | Topic 5 |
| P-12 | PNR bounds and priors reported | departs | Topic 2 |
| P-13 | Nested models justify layers | departs | B-02, B-06 |
| P-14 | TEY depth against probed layer | departs | C-04, C-05 |
| P-15 | Field reversal and reference spectra | not enough detail to tell | C-04, C-06 |
| P-16 | Magnet remanence removed or measured | departs | D-01, D-13 |
| P-17 | Background and normalization documented | not enough detail to tell | D-02 |

## Effect on verdicts

No verdict changed.
