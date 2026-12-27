# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device
- **Authors as printed:** Leah Tom, John Nichol, Chris Anderson, Mark F. Gyure
- **Venue:** arXiv preprint, cond-mat.mes-hall, 9 pages, 8 figures (arXiv listing, "Comments")
- **Identifier:** arXiv:2611.34812, version v1, submitted 25 Nov 2026 (page dated 26 Nov 2026)
- **Version reviewed:** v1 (PDF and text extraction supplied in the sandbox). Publicly available: yes (arXiv).
- **Landing page checked:** https://arxiv.org/abs/2611.34812v1, opened in this run. No journal reference, no DOI yet ("DOI via DataCite (pending registration)"), no ancillary files, no correction, expression of concern or retraction notice.
- **Text addressed to a reviewer or an AI system:** none found.

## 2. Abstract (verbatim)

Charge noise from two-level fluctuators (TLFs) limits gate fidelities in semiconductor spin qubits, yet locating individual fluctuators within a device remains challenging. Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot. Applying this method to previously reported measurements from a gated Si/SiGe quantum dot device, we use electrostatic simulations to jointly constrain the fluctuator's three-dimensional position and the magnitude of its electric dipole moment. We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source. The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ. This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices.

## 3. Figures, tables and equations

All values below are as printed or read from the rendered pages (100 to 500 dpi); readings from plots carry the stated uncertainty.

- **Fig. 1 (p. 1).** (a) Cross-section of the simulated stack: oxide 0 to 15 nm, Si cap 15 to 17 nm, SiGe spacer to 67 nm, Si well 67 to 75 nm, SiGe below; sensor dot under plunger gate. (b) Sensor-dot flank biasing and conversion of the TLF-induced conductance change into a gate-referred voltage shift. (c) Definition of the gate-TLF detuning lever arm from relative state lifetimes. Stack parameters in the text (p. 2): well 8 nm, SiGe spacer 50 nm, Si cap 2 nm, ALD Al2O3 15 nm (sums to 75 nm, consistent with panel a).
- **Fig. 2 (p. 2).** Allowed TLF positions with colour for |p| (1 to 10 eÅ). (a) Consistent with the sensor-shift value alone: a large shell-like volume from the oxide to near the well (very large region; not quantified). (b) Consistent with the five detuning lever arms: small clusters in the oxide and top of the SiGe spacer; caption: agreement "for a vertically oriented TLF with electric dipole moments of 3, 4 and 6 eÅ". (c) Both datasets combined: a small cluster near the top, z = 6 to 10 nm. (d) Gate layout at the oxide/gate plane with the search box (x -200 to -10 nm, y 160 to 300 nm). Zoom (read at 500 dpi, ±3 nm on the axis labels): SS2 for x < -160 nm; P for -160 < x < -50 nm and 195 < y < 265 nm; T1 below y = 195 nm; T2 above y = 265 nm; S for x > -50 nm. The TLF arrow sits at x about -157 nm on the SS2/P edge, y = 230 to 261 nm.
- **Fig. 3 (p. 3).** Synthetic-fluctuator test. (a) Five synthetic fluctuators (one circled, vertical, 6 eÅ). (b) Result for the circled one with assumed uncertainties 50 µV (sensor shift) and 1 µeV/mV (lever arms): a large volume, z about 5 to 79 nm. (c) With 20 µV and 0.1 µeV/mV: a thin column, z about 16 to 38 nm. The circled synthetic fluctuator is drawn as an arrow in panel (a), without coordinates; the true location is not overlaid on the results in panels (b) and (c).
- **Fig. 4 (p. 4).** Configurations whose simulated gate-referred shift is below the 20 µV "noise threshold", by orientation (z, x, y). (d) Counts, read from the bars with ±0.2 x10^6 reading uncertainty: z about 1.0 x10^6, x about 4.7 x10^6, y about 5.7 x10^6. Text: for vertical TLFs most sub-threshold configurations have |p| = 1 eÅ; horizontal TLFs of all |p| from 1 to 10 eÅ appear below threshold.
- **Fig. 5 (p. 7, Appendix A).** Gate-referred shift for a trapped charge placed 0.1 nm below the gate/oxide interface (about 2.42 to 2.46 mV across the map), 1 nm below (about 2.6 to 3.1 mV), and 66 nm deep, 1 nm above the well (10 to 50 mV). Maps cover x about -150 to -50 nm, y about 160 to 280 nm. Text: "at least 2.4 mV ... an order of magnitude higher than the experimentally measured value of 200 µV [15]".
- **Fig. 6 (p. 7, Appendix B).** Sensitivity of (a) sensor chemical-potential shift and (b) gate-P detuning lever arm to 16, 18, 20 sensor electrons and to eps_r = 8 instead of 10, along a depth linecut through the sensor-dot centre. The dipole size used for this linecut is not stated. Curve values (read, ±2 units): (a) about 40 µeV for 0 to 20 nm depth, about 60 to 70 µeV near 60 nm, negative beyond; (b) about -25 µeV/mV at depth 0 rising to about 0 at 80 nm.
- **Fig. 7 (p. 8, Appendix D).** Localization of four more synthetic fluctuators (7 eÅ y-oriented; 2 eÅ vertical; 9 eÅ x-oriented; 4 eÅ y-oriented), true positions marked with a yellow cross. Text: large volumes for (a) and (d); better for the vertical one. Cross-references in the text and caption point to "Fig. 6(a)" and "Fig. 6(b)" where Fig. 3(a) appears intended.
- **Fig. 8 (p. 9, Appendix E).** Table-like display of surviving orientation and |p| as constraints are added. Last row (Sensor, P, T2, T1, S, SS2): only z-orientation, |p| = 3 and 4 eÅ. Row without Sensor (P, T2, T1, S, SS2): z, 3, 4 and 6 eÅ. "Sensor, P, T2": z, 3 to 9 eÅ.
- **Equations (p. 3).** Unnumbered: gate-referred shift DeltaV_g,eq = Delta mu_sensor / (e alpha_P); detailed balance Gamma_A->B / Gamma_B->A = exp(-DeltaE / k_B T_eff); DeltaE = sqrt(t^2 + eps^2); lever arm lambda = d eps / d V_g; simulated proxy eps_V = phi_{r+d/2} - phi_{r-d/2}; lambda_sim = (eps_{V0+dV} - eps_{V0-dV}) / (2 dV) with dV = 1 mV.
- **Values stated in the text.** alpha_P = 0.053 eV/V (p. 3); measured detuning lever arms (95 % bounds, ref. [15]) P -5.6 (+0.6/-0.4), T2 1.33 (+0.27/-0.18), T1 0.24 (+0.85/-0.60), S -0.03 (+0.75/-0.43), SS2 0.005 (+0.048/-0.052) µeV/mV (p. 3); measured gate-referred shift 200 µV (p. 7, Appendix A only); localization x = -157 to -156 nm, y = 230 to 261 nm, z = 6 to 10 nm (p. 4); dipole 3 and 4 eÅ (p. 4); synthetic cases (p. 4); mesh-refinement changes of 3 % (sensor chemical potential) and 0.1 % (excluded potential) (p. 7).

## 4. Methods (as stated, with pages)

- Device: the "exact device" of ref. [15], self-consistent Schroedinger-Poisson simulation, Si/SiGe stack as above (p. 2). Tuning: 1 electron under P3, 0 under P4, 18 under the sensor dot "P" (p. 2). Electron density under accumulation gates: 1D density of states in z times 2D Thomas-Fermi in xy (p. 2). eps_r of ALD oxide 10 (nominal), 8 as alternative (p. 7).
- TLF model: point charge switching between two close locations; the multipole of the charge change approximated by a monopole moving between two points (p. 2); monopole displacement 1 to 10 Å taken as proxy for the dipole moment (p. 2).
- Search: x -200 to -10 nm and y 160 to 300 nm on a 1 nm grid; z = 0 to 79 nm at 1 nm, excluding the quantum well and the layer interfaces; three orientations (x, y, z); displacement 1 to 10 Å (p. 2).
- Experimental inputs, all from ref. [15]: sensor flank biasing with RF reflectometry; conversion with alpha_P; detuning lever arms from the ratio of transition rates via detailed balance with an "effective local temperature" T_eff (p. 3).
- Simulated lever arm: each relevant gate lowered 1 mV, electron placed at r - d/2 and r + d/2, excluded potential evaluated; repeat at +1 mV; central difference (p. 3, App. C).
- Acceptance rule: a configuration is consistent only if, for every observable, the simulated interval (numerical uncertainty) overlaps the experimental 95 % confidence interval (p. 3).
- Numerics: local mesh refinement; spline interpolation of smooth observables over a fine 3D grid (App. C, p. 7 to 8).
- Uncertainty sources included: eps_r (8 vs 10), sensor electron number (16, 18, 20), mesh refinement; the maximum relative deviation along one linecut is taken as the uncertainty and propagated (App. B, p. 7).
- Validation: synthetic fluctuators whose simulated observables are fed back to the procedure with assumed uncertainties (p. 4, Fig. 3, Fig. 7).

**Left unstated.**
1. The experimental value and the confidence interval of the sensor-shift constraint used in the triangulation (only "200 µV" appears, in Appendix A; Fig. 3 uses 20 and 50 µV as assumed noise).
2. Whether the overlapping multi-layer gate structure and inter-gate oxides of the real device (described in ref. [15]) are in the simulated geometry; the source of the gate-edge positions (design layout or imaged device); gate voltages and gate metal thickness.
3. The sign convention for the detuning lever arm in simulation and experiment (the two-state labelling A/B is arbitrary), and how it is matched.
4. The number of simulated and interpolated configurations, the spline order and its interpolation error.
5. The dipole size used in the Fig. 6 linecut; the permittivities of Si and SiGe.
6. How the lever-arm uncertainty (with correlations between gates in the fit of ref. [15]) is used: intervals are treated as independent.
7. Any simulated-versus-measured comparison at the surviving configurations (values of the six observables at the final cluster).
8. The source of the 200 µV value and of alpha_P beyond citation [15]; the sampling rate and the aliasing issues noted in [15].

## 5. Supplementary material

The paper has no supplementary file and refers to none. Appendices A to E are inside the PDF (pp. 7 to 9). The arXiv listing has no ancillary files. The experimental data come from ref. [15] (Phys. Rev. B 110, 235305, arXiv:2401.14541); its supplement is part of the arXiv text that was read in Phase 4. Nothing the main text relies on is missing.

## 6. Data and code availability

No data or code availability statement; no repository cited.

## 7. Headline claims

| # | Claim (verbatim or trimmed) | Location | Tier |
|---|---|---|---|
| H-1 | "we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot" | Abstract | 2 |
| H-2 | "We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide" | Abstract; Results p. 4; Conclusion | 3 |
| H-3 | "identifying the material hosting this individual charge-noise source" | Abstract | 3 |
| H-4 | "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ." | Abstract; Results p. 4 | 2 |
| H-5 | "The TLF-induced chemical potential shifts alone were insufficient to constrain the TLF location" | Results p. 4; Fig. 2a | 1 |
| H-6 | "The measurements also rule out the charge-trap model considered in Appendix A." | Intro p. 1; App. A | 2 |
| H-7 | "This method is generally more effective at more precisely localizing vertically oriented fluctuators." | Results p. 4; Conclusion | 2 |
| H-8 | "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations" | Conclusion p. 5 | 2 |

## 8. Open questions

- Q-1 (p. 3, p. 7): What experimental value and confidence interval does the sensor-shift constraint use? Only 200 µV appears, in Appendix A, and ref. [15] calls it "approximately 200 µV" with aliasing and thermal-broadening artefacts.
- Q-2 (p. 3): The detuning-lever-arm intervals for T1, S and SS2 include zero; do those three datasets constrain the location only through "weak coupling" and how does the overlap rule treat them?
- Q-3 (p. 3 to 4): The "95 % confidence" applies to each dataset separately. What confidence does the intersection carry, and are the correlations between lever arms in the fit of ref. [15] accounted for?
- Q-4 (pp. 2 to 3, Fig. 2d): The surviving region lies within about 3 to 4 nm of the SS2/P gate edge (x = -160 nm). Where do the gate-edge positions in the model come from, and how large is the fabrication tolerance compared with the 1 nm claimed?
- Q-5 (p. 2): Does the simulated geometry include the overlapping gate layers and thermal inter-gate oxides described for this device in ref. [15]?
- Q-6 (p. 3): How are the signs of the simulated and measured lever arms matched, given that swapping the labels of the two TLF states flips the sign of every lever arm?
- Q-7 (App. B): Is a single linecut through the sensor-dot centre representative of the relative deviation for TLF positions near the gate edge? Why is eps_r varied only downward (10 to 8)? Are gate geometry, oxide thickness and interface charge excluded on purpose?
- Q-8 (Fig. 3 vs Fig. 2): The real lever-arm intervals (about 0.05 to 0.85 µeV/mV) are mostly wider than the 0.1 µeV/mV of the tight synthetic case, yet the real localization (4 nm in z) is tighter than that case (about 22 nm in z). What explains this?
- Q-9 (p. 2, p. 4): With three axis-aligned orientations and 1 Å displacement steps, is a vertical orientation with 3 to 4 eÅ a property of the data or of the discrete search set? Would a tilted dipole or a fractional charge give other solutions?
- Q-10 (p. 4, Fig. 4d): The text says a vertical TLF is "much more likely" to be measured. The counts read from Fig. 4d imply roughly 95 % of vertical and roughly 72 to 77 % of horizontal configurations lie above threshold, if the search set is the whole domain. Is that "much more likely"?
- Q-11 (p. 2): Is the range "1 Å to 10 Å" (1 to 10 eÅ) "consistent with what has been measured experimentally [18]"? Ref. [18] reports projected dipoles up to about 16 D (about 3.3 eÅ) in amorphous alumina.
- Q-12 (refs. 19 to 36): Eighteen references [19]-[36] have no citation in the text. Are they leftovers of a longer version?
- Q-13 (App. D, Fig. 7 caption): "Fig. 6(a)" and "Fig. 6(b)" appear where Fig. 3(a) and Fig. 7(b) seem intended.
- Q-14 (Results, p. 4): Is the final cluster consistent with ref. [15]'s evidence that the switching is driven by coupling to electrons rather than phonons, given a position 5 to 7 nm from the nearest electron reservoir (the gate at z = 0 or the Si cap at z = 15 nm, for z = 6 to 10 nm)?
- Q-15 (all): Where are simulated and measured values of the six observables compared at the surviving configurations (goodness of agreement), and what code or data allow the search to be repeated?
