# Phase 5: Methods deep-dive

## Topic 1: Synthesis, product identity and stoichiometry

**What the paper does.** Two preparations with masses and times (Sec. II). No product characterization.

**What standard practice requires.** Identification of the phase that carries the signal (P-13, unverified judgement).

**Assessment.** Gap. The recipes are clear enough to repeat. The products are unidentified; the wet-route ligand and oxidant balance does not favour a Co(acac)3 solid (A-04), and Zn is used in twofold excess over Eq. (2) (E-03).

**Claims affected.** A-03, A-04, E-03, E-05, E-07.

**What would close it.** XRD, IR, UV-vis of the soluble part and elemental analysis of both products.

## Topic 2: Controls

**What the paper does.** Compares two routes that differ in precursor, additive, water and heating.

**What standard practice requires.** Comparisons in which the claimed effect should be absent (checklist card C-CONTROLS, P-3, P-4).

**Assessment.** Gap. No blank, no Zn-free or O2-free preparation, no unheated or peroxide-free wet preparation.

**Claims affected.** E-01, E-03, A-03, B-02.

**What would close it.** EPR of each reagent, of ground Co(acac)3 alone, and of both routes under N2.

## Topic 3: CW EPR acquisition, saturation and intensity

**What the paper does.** Instrument, frequency, modulation and powers are stated. Spectra have field axes and no intensity axis.

**What standard practice requires.** Calibrated field, stated gain and mass for intensity statements, a power series for saturation (P-2, P-9, P-10; unverified judgement).

**Assessment.** Acquisition settings for frequency and modulation are reported well. Gaps: two powers only; no spin count; no field standard; powers for Fig. 3 not stated.

**Claims affected.** B-03 to B-06, C-03, D-06.

**What would close it.** Saturation curves and double integrals against a standard.

## Topic 4: Powder simulation

**What the paper does.** Gives a full parameter set for an EasySpin simulation (Sec. III.B) [C-007, record only].

**What standard practice requires.** Residuals, uncertainties, fit sensitivity (P-12, unverified judgement).

**Assessment.** The parameters are printed in full, and an independent first-order calculation reproduces the plotted curve (2.5 % rms of peak to peak). Gaps: residual against experiment 7.6 %; Axx = Azz = 10 MHz gives 5.7 %; in-plane g-strains have no effect; gzz is masked by a strain of about 88 G. Method of the check: S = 1/2, one I = 7/2, coaxial tensors, first-order field positions, Gaussian g/A strain correlated per axis, H-strain added in quadrature, 5 G peak-to-peak Lorentzian, traces digitized from the embedded image, one scale factor fitted and residual taken over the digitized range. The strain conventions were not checked against EasySpin's documentation, which this session could not open.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** A second microwave frequency and a global least-squares fit with error estimates.

## Topic 5: Spin-Hamiltonian values against other work

**What the paper does.** Reports g near 2.00 and compares with no literature values.

**What standard practice requires.** Comparison with reported species (P-11).

**Assessment.** Gap in the paper, which makes no comparison. Reported examples have g = 2.084, 2.007, 1.957 with A = 28 G [C-002], and isotropic g = 2.03 with A = 32 MHz [C-001]. Near-2.0 g values and small A are described as characteristic of Co(III)-superoxo species [C-002], so the fitted values are broadly compatible but not diagnostic.

**Claims affected.** E-01, C-05.

**What would close it.** A tabulated comparison with calibrated g values, and DFT for the proposed adduct.

## Topic 6: Temperature dependence and long-term stability

**What the paper does.** States that both were measured.

**What standard practice requires.** Showing the data (card C-AVAILABILITY, P-1).

**Assessment.** Gap: neither data set is shown.

**Claims affected.** D-01 to D-04, F-01, F-02.

**What would close it.** The temperature series and intensity against time.

## Topic 7: Replication, uncertainty and data availability

**What the paper does.** One spectrum per condition; data on request.

**What standard practice requires.** Number of preparations and uncertainties (P-2, P-8), deposited data (P-1).

**Assessment.** Gap.

**Claims affected.** C-02, C-05, D-04.

**What would close it.** Replicate batches and deposited raw spectra and simulation script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topics 6, 7 |
| P-2 | Uncertainties and calibration | departs | C-05; Topic 7 |
| P-3 | Blanks and controls | departs | Topic 2 |
| P-4 | Alternatives for the signal | departs | E-01; Topic 2 |
| P-5 | Processing and fitting described | not enough detail to tell | B-04, C-04; Topic 4 |
| P-6 | Second technique for headlines | departs | E-01, F-01 |
| P-7 | Internal consistency | departs | A-01, B-04, D-06; Eq. (1) |
| P-8 | Number of preparations | departs | Topic 7 |
| P-9 | Spin count behind intensity | departs | C-03 |
| P-10 | Saturation power series | departs | B-03; Topic 3 |
| P-11 | g and A against literature | departs | C-05; Topic 5 |
| P-12 | Fit constrains parameters | departs | Topic 4 |
| P-13 | Product phase identified | departs | Topic 1 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later revised Topic 5 and lowered D-06 (see 07_verification.md).
