# Methods deep-dive

## Topic 1: Powder diffraction and structure models

**What the paper does.** Indexing and solution (EXPO2014), Rietveld refinement (FullProf) with IRF from Si640f and texture corrections; PLATON check (p3-4, Table 1).

**What standard practice requires.** Graphical inspection of the fit is the first test, with R factors and χ2 read with caution [C-007]; consistent esds, units and constraints.

**Assessment.** Sound for cells and positions: fits look flat, and recomputed distances reproduce Table 2 and DFT trends. Gaps: U(eq) units and some esds (B-09), coordination number (B-08), basal reflection index (002) vs (020).

**Claims affected.** B-02, B-08, B-09, B-11.

**What would close it.** Deposited CIFs checked against Tables S2-S4; state constraints.

## Topic 2: Sample identity, composition and air sensitivity

**What the paper does.** ICP-OES/TXRF (K, Rb), EDX (Rb), glovebox handling, hydrolysis series.

**What standard practice requires.** Composition for each compound studied and evidence that the measured specimen is the characterised phase.

**Assessment.** Good for K and Rb powders. Gap: Cs composition; the transport and optical specimens are not shown to be the refined phase (transport crystals grown at -80 °C for five weeks, powders at -50 °C for 3.5 h); extreme air sensitivity is stated.

**Claims affected.** C-03, D-03, G-01.

**What would close it.** PXRD or Raman on the transport crystals and DRIFT powders before and after measurement.

## Topic 3: Transport and photocurrent

**What the paper does.** Two-probe I-V with silver paste, 75-300 K, Arrhenius fit 150-300 K; 779 nm photocurrent at 250 K.

**What standard practice requires.** Contact-resistance control or four-probe, stated geometry, number of crystals, thermal estimate for photoresponse (unverified judgement, P-15, P-16).

**Assessment.** The activated fall of conductance is clear. Gaps: no geometry; Fig. 12 units differ from the text by 10^6; the fit value is 2Ea; bias stated as 1 V and 0.2 V; temperature range 20-300 K (methods) vs 75-300 K (results); heating alone could explain the photocurrent.

**Claims affected.** D-01 to D-06.

**What would close it.** Four-probe R(T) on several crystals; modulated photoresponse.

## Topic 4: Diffuse-reflectance gap analysis

**What the paper does.** Kubelka-Munk, Tauc and Boltzmann fits (p9).

**What standard practice requires.** Apply the method as defined [C-003], show a reference sample, give uncertainties including model choice.

**Assessment.** Gap: the direct assignment is chosen by discarding indirect results that the source formula does produce; Cs arithmetic error; K parameters not printed; no Tauc plots shown; no pristine reference; no batch data.

**Claims affected.** E-01 to E-06.

**What would close it.** Pristine WTe2 spectrum, Tauc plots, all fit parameters, an independent edge-character test.

## Topic 5: DFT

**What the paper does.** ABINIT PAW PBE-D3, smearing, stated cutoffs and grids; charged and strained models.

**What standard practice requires.** Stated settings; awareness of PBE gap underestimation; treatment of spin-orbit coupling is normally stated for W and Te compounds (unverified judgement).

**Assessment.** Mostly sound and clearly reported. The paper does not say whether spin-orbit coupling was included; SOC is important in WTe2 and could change the gaps. This is a note. The text's comparison of the K indirect gap with experiment has no reported value behind it (F-02).

**Claims affected.** F-01 to F-05, B-12.

**What would close it.** State SOC treatment or repeat with SOC; supply input files.

## Topic 6: Availability

**What the paper does.** CCDC numbers; other data on request.

**What standard practice requires.** Underlying data for headline numbers.

**Assessment.** Crystallography deposited; transport, optical and DFT data not deposited; DFT inputs said to be in the ESI, not reached (publisher host refused by session network settings).

**Claims affected.** D-03, E-03.

**What would close it.** Deposit spectra, I-V data and inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6; A-02, A-03 |
| P-2 | Uncertainties on headline values | departs | D-04, E-03 |
| P-3 | Calibration and reference | complies for PXRD; not enough detail for transport | Topic 1, 3 |
| P-4 | Pristine WTe2 control | departs | G-02, E-03 |
| P-5 | Alternatives tested | departs | D-05, E-06, C-05 |
| P-6 | Processing described and robust | departs | E-02, Topic 4 |
| P-7 | Conclusions matched to results | departs | G-01, G-02, G-03 |
| P-8 | Independent methods agree | not enough detail to tell | E-05 |
| P-9 | Consistency of values and samples | departs | D-01, D-05, F-02, C-03 |
| P-10 | Recompute derived numbers | departs | D-04, E-04, C-05 |
| P-11 | Figures match text | departs | D-01 (Fig. 12 units) |
| P-12 | Sample and batch numbers | departs | D-03, E-01 |
| P-13 | Coordinates reproduce geometry | departs in B-08, otherwise complies | Topic 1 |
| P-14 | Fit indicators and esds | departs (esds, units) | B-09 |
| P-15 | Contact resistance and geometry | departs | D-01, D-03 |
| P-16 | Photothermal exclusion | departs | D-05, D-06 |
| P-17 | Gap method as defined | departs | E-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
