# Phase 5: Methods deep-dive

## Topic 1: Samples and their characterization

**What the paper does.** One polycrystalline sample of each compound, made by solid-state reaction from >99.9 % BaCO3, Ln2O3 and RuO2 "as described in Ref. [21]" (p. 2). No diffraction pattern, phase analysis, magnetization or heat capacity of these samples is shown or cited.

**What standard practice requires.** For a claim about magnetic inhomogeneity that is intrinsic to a compound, the sample's phase purity and its bulk transition temperatures are shown or referenced to the same batch, because a second phase or a spread in stoichiometry is the most ordinary source of a second relaxation component or a smeared transition (checklist P-7, P-19).

**Assessment.** Gap. The route is standard and the ordering temperatures seen by µSR (about 10 K and between 12 K and 15 K) agree with the literature values [C-001, C-007], which is indirect evidence that the main phase is right. Nothing shows the absence of minority phases.

**Claims affected.** B-02, F-01, F-03 (as an untested alternative); A-01.

**What would close it.** Powder diffraction with refinement and an impurity limit, and magnetization or heat capacity for the measured batches.

## Topic 2: µSR measurement, calibration and background

**What the paper does.** ZF data for Ho on EMU and for Gd on HIFI; α = 0.984 and 1.256 from 20 G transverse-field runs (p. 3); silver holder; analysis in WiMDA. Constant background Abg = 0.907 % (Ho ZF), 1.5 % (Ho LF field scans), ∼2.4 % (Ho, 2000 G scan), 11 % (Gd). Raw spectra with fits are shown at selected temperatures and fields (Figs. 2, 5, 8a).

**What standard practice requires.** α determined for each instrument and, for LF work, checked against field; background fixed from a reference and held constant; the instrument for each data set stated (checklist P-5, P-8). At a pulsed source the frequency response should be stated when the absence of precession is interpreted [C-003].

**Assessment.** Partly sound, with gaps. Showing raw spectra with fits is good practice, and separate α values are given. Gaps: the instrument used for the Ho LF runs is not named; Abg is called temperature-independent but takes three values for one sample without explanation; the Gd background is 40 % of the signal and its effect is untested (A-03); whether α was re-determined in longitudinal field, where positron trajectories change, is not stated; the pulse width or frequency limit is not given although the argument on p. 3 turns on it.

**Claims affected.** A-03, B-04, C-02, C-05, F-02.

**What would close it.** A table of instrument, α, Abg and how each was fixed for every data set; the stated frequency cut-off; both compounds measured on one instrument.

## Topic 3: Zero-field analysis: fit models and what the residual signal means

**What the paper does.** Ho: two exponentials plus constant at all temperatures (Eq. 2). Gd: exponential plus Gaussian plus constant (Eq. 3). The fitted amplitudes and rates are then interpreted: two components as two kinds of region, the Gaussian as a narrow static distribution, the amplitude ratio against "2:1" and "1:2" expectations.

**What standard practice requires.** Below the ordering temperature of a powder, one third of the polarization is longitudinal and the rest precesses [C-003]; when precession is not resolved the measured signal is that third, and its relaxation is dynamic. Fit-model choice is justified by goodness of fit against alternatives, and correlated parameters are constrained (checklist P-10, P-21, P-22, P-24).

**Assessment.** Gap, and the one that matters most for the zero-field conclusions. The loss of asymmetry at the transition is reported for both compounds (73–79 % in Ho, about two thirds in Gd), and the rate maxima are clear, so the ordering temperatures are soundly established. But the paper then reads the residual signal as if it carried the field distribution of the ordered state. The paper's own numbers show that it does not: the Gaussian rate in Gd corresponds to 1–3 G against calculated fields of 3–5 kG, and is present at 50 K. No χ² is given for any fit; no alternative model is tried; the anti-correlation of A1 and A2 is acknowledged (p. 8) but no constrained fit is shown, and the ratio in Fig. 4 has no error bars.

**Claims affected.** B-02, B-04, B-07, C-02, C-05, C-06, C-07, D-09, F-01, F-02.

**What would close it.** Fits with amplitudes fixed to their paramagnetic values; χ² for competing models; the total relaxing asymmetry against temperature with uncertainties; zero-field data at a continuous source.

## Topic 4: Longitudinal-field analysis and the Redfield fits

**What the paper does.** Field scans at 5, 10, 30, 50 and 60 K with eight fields from 25 G to 3000 G, each spectrum fitted with Eq. 2; λ2(H) fitted with Eq. 4 to give Hloc and τc (Table I); λ1 not fitted. A temperature scan at 2000 G.

**What standard practice requires.** The Redfield form applies for fast fluctuations, γµHlocτc < 1; in an ordered powder the field dependence of the amplitude (recovery of the longitudinal fraction) is treated separately from that of the rate [C-003; C-005, abstract only]; tabulated parameters carry uncertainties and regenerate the plotted curve (checklist P-3, P-16, P-25).

**Assessment.** Gap. Measuring field scans at five temperatures on both sides of the transitions is a sound design, and the qualitative result, that λ2 is suppressed on a kilogauss scale, is visible in the data. The quantitative analysis does not hold together: the tabulated Hloc and τc, put into Eq. 4, give zero-field rates of 47–691 µs⁻¹ against 0.3–0.8 µs⁻¹ plotted; the 5 K and 10 K parameter pairs lie outside the Redfield range; no uncertainties are given; at 30–60 K only the 3000 G point departs from the plateau, and at that point the fitted amplitudes swap. The recovery of the initial asymmetry with field, which is the direct measure of the static internal field, is plotted (Fig. 6) but not analysed.

**Claims affected.** D-03, D-04, D-05, D-06, D-07, E-05, F-01.

**What would close it.** The fit function and parameters that regenerate Fig. 7, with uncertainties; more fields above 1000 G; amplitudes held fixed across field; an analysis of A(H) with the powder expression.

## Topic 5: Muon-site and dipolar-field calculation

**What the paper does.** Candidate sites from the MEOWN code [35] on an 80³ grid; point-dipole fields for the K1 and K2 structures of [18] with the 8.1 K moments, and for the Gd compound with Gd = 7.94 µB and Ru = 1.7 µB (p. 9). One field per site.

**What standard practice requires.** Site determination by a validated electronic-structure method with lattice relaxation, reporting site energies and local geometry [C-004, abstract only]; a stated magnetic structure with ordered moments; fields for every magnetically inequivalent copy of each site (checklist P-26).

**Assessment.** Gap. Using the published neutron structures as input for the Ho compound is appropriate, and the moments used are traceable to Table 1 of [18] [C-001]. The source of the method reports agreement with experiment for several other materials [C-002]. For these two compounds there is no independent validation, no energies or distances, and no spread over inequivalent copies. The Gd calculation rests on a magnetic structure that the paper does not state and that [35] shows to be the Ho K1 vector, with the paramagnetic effective moment in place of the ordered moment. The comparisons drawn from the calculation (E-04, E-05) do not survive a unit check.

**Claims affected.** E-01 to E-07.

**What would close it.** DFT+µ for at least the lowest-energy site; the full list of fields; for Gd, a measured magnetic structure or a scan over candidates.

## Topic 6: Internal consistency and consistency between techniques

**What the paper does.** Combines µSR with neutron results from [18] and with the dipolar calculation.

**What standard practice requires.** One value per quantity throughout, figures that match the text, and quantities from different methods compared in the same units (checklist P-15, P-16, P-17).

**Assessment.** Gap, mostly minor. (i) The text on pp. 5–7 cites "Fig. 5a" and "Fig. 6a" for amplitudes and rates against field, "Fig. 6(a-e)" for the Redfield fits and "Fig. 7a-c" for the 2000 G data; by the captions these are Figs. 6, 7, 7 and 8. (ii) Fig. 2a has two curves labelled 2 K. (iii) TN1 is 46 K in the abstract and "below 50 K [18]" in the text; the Gd transition is 14.5 K against 14.8 K in [21]. (iv) The neutron study reports ordered moments of 1.0–1.6 µB on Ho and Ru between TN2 and TN1 [C-001]; the µSR data show full asymmetry and no oscillation in that range, and the paper does not address the difference. (v) The driver of the behaviour is given as rare-earth anisotropy in one place and as 4d–4f competition "not just" anisotropy in another. (vi) Table I does not reproduce Fig. 7 (Topic 4). Fig. 2, Fig. 5 and Fig. 8a show visibly different noise in every curve, as separate measurements should (P-18).

**Claims affected.** B-07, B-08, D-04, D-08, F-03, F-04.

**What would close it.** Corrected figure references and labels; one TN1 with its source; a discussion of the 12–46 K range against the neutron moments.

## Topic 7: Availability of data and code

**What the paper does.** No data-availability statement. The ISIS proposals are cited ([47], [48]) without DOIs. The MEOWN code is described in [35], which says the code and inputs are available from its corresponding authors and notes a copyright registration.

**What standard practice requires.** A repository identifier for the raw data and the analysis inputs (checklist P-1, P-2). ISIS experiments normally have a data DOI.

**Assessment.** Gap. Without the raw files the fits and the Redfield table cannot be re-derived by a reader, which matters here because the table and the figure disagree.

**Claims affected.** D-04, D-07, E-01 (reproducibility only).

**What would close it.** The ISIS data DOIs, the fit files, and the calculation inputs and outputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code and analysis detail | departs | Topic 7; E-01 |
| P-3 | Uncertainties stated | departs | D-04, D-05, E-01; Topic 4 |
| P-4 | Uncertainties propagated | departs | C-06, C-07, D-05 |
| P-5 | Calibration described | not enough detail to tell | A-03; Topic 2 |
| P-6 | Control comparison | departs | C-05, D-06, F-02, F-04 |
| P-7 | Alternatives tested by measurement | departs | B-02, B-04, D-03, F-01 |
| P-8 | Processing steps described | not enough detail to tell | A-02, A-03; Topics 2, 3 |
| P-9 | Unprocessed spectra shown | complies | Figs. 2, 5, 8a; Topic 2 |
| P-10 | Robustness to fit model | departs | B-01, C-01, C-06, D-09; Topic 3 |
| P-11 | Evidence in proportion to claim | departs | D-03, F-01, F-03 |
| P-12 | Independent lines of evidence | departs | B-07, E-06, F-01 |
| P-13 | Conclusions matched to results | departs | B-07, D-07, E-06, F-01, F-03 |
| P-14 | Values beyond established limits | departs | E-03 (7.94 µB as ordered moment); D-04 (γµHlocτc > 1) |
| P-15 | Same values everywhere | departs | B-08, C-07; Topic 6 |
| P-16 | Numbers can be recomputed | departs | D-04, E-04, E-05; ν = 1/τc complies (D-05) |
| P-17 | Figures show what the text says | departs | B-06, D-08; Topic 6 |
| P-18 | Separate measurements, separate data | complies | Topic 6 |
| P-19 | Number of independent samples | not enough detail to tell | A-01, F-03; Topic 1 |
| P-20 | Analysis choices disclosed | departs | D-05, D-09 |
| P-21 | Scatter fits the measurement | not enough detail to tell | C-06, D-09; Topic 3 |
| P-22 | Residual signal treated as 1/3 tail | departs | B-02, B-03, C-02, C-05, D-03; Topic 3 |
| P-23 | Missing oscillation against frequency limit | departs | B-04; Topic 2 |
| P-24 | Gaussian rate against expected field | departs | C-02, E-04 |
| P-25 | LF: static recovery separated from dynamics; Redfield range | departs | D-03, D-04, D-07; Topic 4 |
| P-26 | Muon sites validated and fully reported | departs | E-01, E-03, E-06; Topic 5 |

## Effect on verdicts

No verdict changed.
