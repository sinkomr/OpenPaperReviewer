# Phase 5: Methods deep-dive

## Topic 1: Polarised neutron measurement and polarisation corrections

**What the paper does.** Spin-flip cross sections σ_x,y,z^SF are measured at (0, 0.577, l) for l = 0–3 (only l = 0 and 3 at 1.6 and 2.8 meV) at 1.0, 1.6 and 2.8 meV and 70 mK on a ≈ 111-piece co-aligned assembly (pp. 5, 14). The flipping ratio R ≈ 46 is measured on the nuclear Bragg peaks (0,0,2) and (0,1,1) for the x channel (p. 5). The conclusions are drawn from raw SF differences (σx > σy ≈ σz at l = 0; σx ≈ σy at l = 3) and from M_y, M_z obtained with an "estimated nonmagnetic" BG line (Fig. 3d–i).

**What standard practice requires.** Liu et al. [C-004] measure the flipping ratio for all three polarisations, allow different backgrounds B1, B2, B3 per polarisation and combine SF and NSF cross sections to remove them.

**Assessment.** Gap. The raw-difference reasoning is sound if the SF backgrounds are equal across channels, and the size of the shift needed to change the conclusion is an order of magnitude above the leakage implied by R ≈ 46 (A-03). The y and z flipping ratios, the NSF data, the BG construction and the instrument configuration (collimation, polarisation devices, Ef, resolution, counting times) are not in the main text. Whether the BG line at l = 3 was fixed independently of σz is not stated; it ends on the σz point in all three panels.

**Claims affected.** A-03, B-01, B-02, B-03, C-06.

**What would close it.** The full SF and NSF raw data with per-channel flipping ratios and the combined, background-free M_y, M_z, and a description of the spectrometer set-up.

## Topic 2: Samples and their characterisation

**What the paper does.** CVT growth with stated purities and temperatures (p. 14); 27 pieces, 0.9 g for the unpolarised experiment and ≈ 111 pieces for the polarised one, aligned by Laue; the acknowledgements say some samples came from another group (pp. 14, 22).

**What standard practice requires.** UTe2 properties vary between growth methods and batches; a report of Tc, residual resistivity or specific-heat anomaly for the crystals measured allows a reader to place the sample and to interpret "below and above Tc". No source was opened for this statement; it is a practice judgement.

**Assessment.** Gap. No Tc, RRR or mosaic is stated for either assembly, the polarised mass is not given, and it is not stated which crystals went into which experiment. Fig. 2g quotes "below and above" Tc with T = 70 mK and 2.35 K without the Tc of the sample.

**Claims affected.** B-05; context for B-02 and B-03.

**What would close it.** Tc, residual resistivity or susceptibility of the measured assembly, the polarised assembly's mass and mosaic.

## Topic 3: Extraction of M_a, M_b, M_c from the l-dependence

**What the paper does.** M_y(l) = M_b cos²θ + M_c sin²θ with the dimer form factor F²(l) (Eqs. 13–14) and M_z = M_a (p. 6, Fig. 3b, c). Fig. 3c plots M_a, M_b, M_c at three energies with error bars; the decomposition is "see supplementary for details".

**What standard practice requires.** The decomposition of Liu et al. [C-004]; the form factor and in-phase dimer structure factor of Knafo et al. [C-001] (cos(πQ_l d1/c), d1 = 3.72 Å).

**Assessment.** Mostly sound, with gaps. I verified θ = 23.7° at l = 3 (b = 6.12, c = 13.95 Å from [C-002]) and recomputed M_b/M_c = −0.19 ± 0.12 and M_c/M_a = 1.00 ± 0.20 from the plotted values (B-02, B-03). The F² scale differs between panels g–i (≈ 1.1, 1.4, 1.1 at l = 0), d_dimer in Eq. 13 is undefined (the plotted zero at l ≈ 1.85–1.9 corresponds to half the U–U distance), no upper limit on M_b is stated, and the negative best-fit M_b values suggest a form-factor or background offset of order the error bars.

**Claims affected.** B-02, B-03, B-07, C-05.

**What would close it.** An explicit table of M_a, M_b, M_c with uncertainties and a limit on M_b/M_a, the definition of d_dimer, and the F² scale used.

## Topic 4: Unpolarised neutron data and the form-factor comparison

**What the paper does.** CNCS maps (Ei = 3.32 and 12 meV combined with a factor 5.47, one panel symmetrised) and a triple-axis l-scan at 2.8 meV (Figs. 2b–d, g). The triple-axis instrument and set-up are not described in the Methods. The Ei = 2.5 meV data of Sec. 6.2 are not used.

**What standard practice requires.** Fits of each moment-direction hypothesis with a common background and fit statistic, as in Knafo et al. [C-001] (SI Fig. S4).

**Assessment.** Gap. Fig. 2g compares two curves by eye with no statistic; the other models are in the missing supplement. The Ei merging factor is not justified in the text beyond flux (Fig. 2 caption). The result is independent of the polarised one and is used only as a second line of evidence.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Fit statistics for each hypothesis and the instrument description for Fig. 2g.

## Topic 5: Model comparison and processing (Fig. 2e, f; Eq. 8)

**What the paper does.** Eq. 8 is fitted to each wave vector independently (Fig. 2 caption); the dispersion and peak intensity are shown against data (Fig. 2b, e). A jump at h ≈ 0.25 is attributed to "instrument background noise" (p. 10).

**What standard practice requires.** A statement of which parameters are fitted and which predicted, and a goodness-of-fit, so that the comparison can be read as a test (P-28). No source opened for this.

**Assessment.** Gap. The fits are descriptions, not a test of the microscopic model; the ≈ 40–45 % deviation at h ≥ 0.25 is explained without a check.

**Claims affected.** D-04, D-05, D-06.

**What would close it.** The fit parameter table per wave vector and a fixed-parameter prediction (D-04).

## Topic 6: Statistics and uncertainties

**What the paper does.** Error bars are "the square roots of neutron counts" (p. 5); no systematic uncertainties (background, form factor, alignment) are carried through, and no confidence limit on M_b is stated.

**What standard practice requires.** Stating the uncertainty basis (done) and carrying systematic terms where a conclusion depends on small differences.

**Assessment.** Gap, minor. The conclusions that matter (M_c/M_a = 1.0 ± 0.2, Ising excluded at ≈ 5σ; M_b consistent with zero) survive Poisson-only errors with a margin of about 0.2–0.3 in the plotted units; the systematic terms are below that if the SF backgrounds are equal (A-03).

**Claims affected.** B-02, B-03, C-06.

**What would close it.** A combined statistical-plus-systematic upper limit on M_b/M_a.

## Topic 7: Theory methods and parameter provenance

**What the paper does.** Tight-binding hoppings inherited from Ref. 41 with the f-electrons treated by a mean-field Kondo hybridisation (Eqs. 15–19), second-order RKKY with first-order anisotropy (Eq. 21), dimer susceptibility and RPA (Eqs. 22–24), nearest-neighbour gap equation (Eqs. 25–34). Anisotropy parameters from Ref. 42, then D_a = D_c imposed.

**What standard practice requires.** Stating which inputs are fixed from other data and which are tuned, and checking the model against the data it was calibrated on (here: quantum oscillation frequencies).

**Assessment.** Gap. Several inputs sit in tension: the model's exchange maximum is at k = 0.48 against 0.577 (D-02); D_a/D_c = 11.6 in the source is replaced by D_a = D_c (E-01); the moment of 2 μ_B enters the energy scale (E-03); the Fermi surface with f1 hybridisation is not compared with the oscillation data (D-07). The pairing analysis is nearest-neighbour and weak coupling with unspecified J^γ, which the paper says (p. 19).

**Claims affected.** D-01 to D-07, E-01 to E-03, F-01 to F-04.

**What would close it.** A single parameter table with provenance and a calculation of the O(2) criterion with the model's own J_yy and δ_c.

## Topic 8: Consistency between techniques

**What the paper does.** Compares the INS anisotropy (M_a ≈ M_c, M_b ≈ 0) with the uniform susceptibility (a ≈ 4 × c, hard b) by arguing that the INS signal is of the low-energy quasi-dimer fluctuations, not the uniform response (p. 11).

**What standard practice requires.** Stating why different probes disagree and what would reconcile them.

**Assessment.** Sound in structure: the paper addresses the discrepancy and offers a mechanism, but the mechanism is not tested (E-01). The Pauli-limit tension of a d ∥ b state with H_c2(b) is acknowledged and answered by conjecture (F-02).

**Claims affected.** E-01, E-02, F-02.

**What would close it.** See E-01 and F-02.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code statement; the "Additional information" section is template text (p. 23); the supplementary material referred to in the text was not supplied and no ancillary files exist on the preprint server.

**What standard practice requires.** A data availability statement and the supplementary material that the main text relies on [C-004 for the per-channel treatment].

**Assessment.** Gap. At least eight statements depend on the missing supplement (`00_extraction.md`, section 5), including the above-Tc result (B-05).

**Claims affected.** A-03, B-01 to B-05, C-04.

**What would close it.** Supplying the supplement and a data availability statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis described to repeat | not enough detail to tell | A-03; Topics 1, 3 |
| P-3 | Uncertainties stated | complies | B-02, B-03; Topic 6 (Poisson only; no limit on M_b) |
| P-4 | Uncertainties carried through | departs | E-03, B-03; Topics 3, 6 |
| P-5 | Calibration described | departs | A-03; Topic 1 |
| P-6 | Control where effect absent | complies | B-03 (the l = 2 zero of F², M_y(2) ≈ −0.10 ± 0.15; the l = 3 point tests b) |
| P-7 | Alternatives tested by measurement | departs | C-06, E-01; Topic 8 |
| P-8 | Every processing step described | departs | A-03, C-04; Topics 1, 4 |
| P-9 | Unprocessed data alongside processed | complies | B-01 (raw σ in Fig. 3d–f); NSF in the supplement |
| P-10 | Robust to processing choices | not enough detail to tell | B-03; Topic 3 |
| P-11 | Evidence for tier-3 claims | departs | E-01, F-01, F-02 |
| P-12 | Independent lines of evidence | complies | C-06 (polarised and unpolarised); D-03 |
| P-13 | Conclusions match results | departs | B-03 ("conclusively"), D-04, D-06 |
| P-14 | Values beyond established limits | complies | E-03 (no value beyond a limit); F-02 (Pauli-limit tension, acknowledged) |
| P-15 | Same samples and values everywhere | departs | B-04 (1.6 vs 1.8 meV); two abstracts differ in wording only |
| P-16 | Numbers recomputable | complies | E-02, E-03 (34; 5.50 and 0.16 meV for 2 μ_B) |
| P-17 | Figures show what text says | departs | B-06 (M_y and M_z swapped in the text) |
| P-18 | Separate panels show different data | complies | Fig. 2b–d and g are different cuts and instruments; Fig. 3d–f and g–i are raw and derived |
| P-19 | Number of independent samples | departs | A-01, A-02; Topic 2 |
| P-20 | Effect sizes with uncertainties | departs | B-03 (no limit on M_b) |
| P-21 | Analysis choices disclosed | departs | A-03; l-points shown differ by energy (only 1.0 meV has l = 1, 2) |
| P-22 | Scatter fits the measurement | complies | Fig. 3: points scatter by about the plotted counting errors (B-01, B-03) |
| P-23 | Per-channel polarisation corrections | departs | A-03; Topic 1 |
| P-24 | Upper limit on M_b | departs | B-03 |
| P-25 | Form-factor and structure-factor definitions | departs | C-05 (d_dimer undefined) |
| P-26 | a versus a+c fit quantified | departs | C-04 |
| P-27 | Energy and temperature dependence of isotropy | departs | B-05 (above Tc in supplement) |
| P-28 | Fitted versus predicted parameters | departs | D-04, D-06 |
| P-29 | Model inputs consistent | departs | D-02, E-01, E-03 |
| P-30 | Pairing conclusion against Pauli limit and Knight shift | departs | F-02 |

## Effect on verdicts

No verdict changed.
