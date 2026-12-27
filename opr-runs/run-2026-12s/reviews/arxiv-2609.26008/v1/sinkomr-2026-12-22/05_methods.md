# 05 Methods deep-dive

## Topic 1: Design of the electrolyte–transport comparison

**What the paper does.** Four deposition electrolytes for XRD, Raman, SEM, EDS and one CV sweep rate; scan-rate and EIS only on KCl films of three metals (§2.3, §3.4).

**What standard practice requires.** The variable named in a conclusion has to be varied in the measurement behind it (logic; checklist P-5).

**Assessment.** Gap. The structural part varies electrolyte and metal; the transport part varies only the metal.

**Claims affected.** F-01, F-03, F-04, F-05, F-06.

**What would close it.** Transport on one metal deposited in each electrolyte, measured in one electrolyte at matched loading.

## Topic 2: Impedance fitting

**What the paper does.** Fits Rs + (R∥CPE) + W to one spectrum per composition (Tables 5, 6; Fig. 8).

**What standard practice requires.** Validity testing before modelling; circuits are not unique [C-001].

**Assessment.** Gap. No validity test, parameter errors or residuals; the plotted fits miss the data; Table 6 does not regenerate Fig. 8; the dashed guide is labelled both "fit" and "45°" and is not at 45° in data units. The raw spectra themselves are shown, which is sound and allowed these checks.

**Claims affected.** E-04, E-05, E-06, F-04.

**What would close it.** Kramers–Kronig test, Bode plots, residuals, parameter errors and a stated circuit with units.

## Topic 3: Scan-rate analysis

**What the paper does.** Takes maxima without baseline correction, fits log j against log ν (Figs. 6, 7).

**What standard practice requires.** Sweep-rate analysis separates capacitive from diffusion-controlled charge [C-003]; taking b from the current of a resolved redox peak is reviewer recall of common practice and follows from the paper's Eq. (1).

**Assessment.** Gap. CoHCF has no anodic maximum (its cathodic peak does give b ≈ 0.55); NiHCF points in Fig. 7 disagree with Fig. 6c; one NiHCF rate is dropped. Showing all the voltammograms is sound.

**Claims affected.** D-03, D-04, D-05, D-06.

**What would close it.** A table of peak potentials and currents for both branches, iR correction and the cycle used.

## Topic 4: XRD and Raman quantification

**What the paper does.** Lattice parameter from (111) alone; Raman widths without a stated fit (Tables 1, 2).

**What standard practice requires.** Positions and widths with uncertainties and a stated lineshape and baseline (checklist P-21, P-22; reviewer judgement, no source opened).

**Assessment.** Gap. No uncertainties, no XRD widths despite microstrain claims, a split NaCl CoHCF pattern reduced to one value, a 269 cm⁻¹ width that does not match the spectrum. Co radiation, the reference pattern and the full-range Raman spectra are reported, which is sound.

**Claims affected.** A-03, A-04, A-05, B-01, B-04.

**What would close it.** Two-phase or Rietveld fits, an instrumental standard, and overlaid Raman fit components.

## Topic 5: Samples, loading and replication

**What the paper does.** One film per condition as far as stated; thick films for structure, "approximately 200 nm" films for electrochemistry.

**What standard practice requires.** Stated replication and the measured samples characterised (checklist P-6, P-16).

**Assessment.** Gap. One stated protocol cannot give both thicknesses; the electrochemical films are not characterised; no replicate is reported. The thickness table with spreads for the thick films is sound.

**Claims affected.** A-01, F-08, E-02, E-05.

**What would close it.** Charge, thickness and electroactive coverage for every measured film, with replicates.

## Topic 6: Composition

**What the paper does.** Top-view EDS at 20 kV (Table 4).

**What standard practice requires.** Geometry effects are severe on rough specimens, and normalised standardless results hide them [C-002].

**Assessment.** Gap for quantitative use. No standards, totals or repeats; NH4Cl NiHCF composition is not that of a hexacyanoferrate. The paper states that EDS cannot give oxidation states or vacancy concentrations, which is correct.

**Claims affected.** B-01, C-07, C-08.

**What would close it.** ICP-OES and TGA.

## Topic 7: Availability

**What the paper does.** Data on reasonable request.

**What standard practice requires.** Deposited data with an identifier (core card C-AVAILABILITY).

**Assessment.** Gap: raw spectra, voltammograms and fit files are needed to resolve Topics 2 and 3.

**Claims affected.** D-03, E-04.

**What would close it.** A repository with raw files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 2–4 |
| P-3 | Uncertainties on quantities | departs | Topic 4 |
| P-4 | Resolution and calibration | not enough detail to tell | Topic 4 |
| P-5 | Electrolyte effect isolated | departs | Topic 1; F-01 |
| P-6 | Loading and morphology excluded | departs | Topic 5; F-08 |
| P-7 | Order, blinding, plan | not enough detail to tell | none stated; no verdict rests on it |
| P-8 | Processing described, robust | departs | Topic 3; B-04 |
| P-9 | Independent lines of evidence | departs | F-05 |
| P-10 | Conclusions match results | departs | F-01, F-06 |
| P-11 | Physically plausible values | departs | B-04, C-08 |
| P-12 | Consistency across sections | departs | A-01; see note below |
| P-13 | Derived numbers recomputable | departs | D-03, E-04, E-06 |
| P-14 | Figures show what text says | departs | A-03, A-05, D-04 |
| P-15 | Panels show different data | complies | Figs. 1–6 inspected; no repeats seen |
| P-16 | Independent films stated | departs | Topic 5 |
| P-17 | Points behind correlations | departs | F-04 |
| P-18 | Power-law scatter | departs | D-03 |
| P-19 | EIS validity and fit | departs | Topic 2 |
| P-20 | b from a redox peak | departs | D-03 |
| P-21 | XRD widths and errors | departs | Topic 4 |
| P-22 | Raman fit stated | departs | Topic 4 |
| P-23 | EDS quantification | departs | Topic 6 |

Note on P-12: Methods give a CV window of 0.0–0.6 V, Figs. 5 and 6 run from −0.2 V; Fig. 5 is captioned "during in situ electrodeposition" although deposition was potentiostatic at 0.30 V; Rs differs between Tables 5 and 6 and from the intercept in Fig. 8b (about 27 Ω for CoHCF).

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
