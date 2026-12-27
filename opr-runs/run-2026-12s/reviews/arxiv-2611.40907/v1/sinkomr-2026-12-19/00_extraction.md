# Phase 0: Extraction map

Page numbers are the PDF page numbers (they equal the printed page numbers). Values read from plots were read from panels cropped and rendered at 300 dpi (Fig. 2b at 400 dpi).

## 1. Bibliographic header

- **Title:** Characterisation of Superconducting Qubits up to 2 K
- **Authors, as printed:** Songyuan Zhao, Valentino Seferai, Wridhdhisom Karar, Martin Weides (James Watt School of Engineering, University of Glasgow; Quantcore Technologies Ltd., Glasgow)
- **Venue:** arXiv preprint, quant-ph (cross-lists cond-mat.supr-con, physics.app-ph)
- **Identifier:** arXiv:2611.40907
- **Version reviewed:** v1, submitted 30 Nov 2026, 29 pages (main text pp. 1-18, Supplementary Information pp. 19-23, references pp. 24-29)
- **Publicly available:** yes
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2611.40907v1, opened 2026-12-19) shows no correction, expression of concern, withdrawal or retraction, and lists no ancillary files. The arXiv-issued DOI is marked "pending registration".

## 2. Abstract (verbatim from the PDF)

"Superconducting transmons are conventionally operated at millikelvin temperatures, motivating the development of Josephson-junction technologies with larger superconducting energy gaps. In this study, we fabricate Nb/Al/AlOx/Al/Nb multilayer transmons and investigate their microwave response between 50 mK and 2 K. Usadel-equation calculations using literature-based material parameters predict a proximity-enhanced gap in a 10 nm Al layer of approximately 85% of the bulk Nb value. At 50 mK, a device with an 8.755 GHz qubit transition exhibits energy-relaxation times of 1.5-2.5 µs and Ramsey dephasing times of 2.0-3.0 µs. Time-domain measurements track the evolution of these coherence times to 400 mK. Power-dependent resonator spectroscopy reveals an identifiable dispersive signature up to 2 K, albeit with substantial deterioration near the highest temperature. The dressed-resonance frequency shift and inverse quality-factor change exhibit Bose-Einstein-like temperature dependences, consistent with a driven open-system circuit-QED model. In contrast, an Al-based reference circuit measured in the same cryostat shows substantial degradation by 500 mK. These results establish the persistence of a coupled microwave response at elevated temperature."

The abstract on the arXiv listing is word for word the same (checked against the listing text, 2026-12-19). Keywords (p. 1): "High-temperature superconducting qubits, Multilayer Josephson junctions, Superconducting proximity effect".

## 3. Figures, tables and equations

**Fig. 1 (p. 5).** Optical dark-field and SEM micrographs of the qubit island (cross 400 µm end to end, 50 µm wide) and of the multilayer junction; layers M1, M2, M3 are Nb. No scale bars were checked beyond the caption.

**Eqs. (1)-(6) (p. 6).** One-dimensional Usadel equation for the spectral angle, Matsubara frequencies, self-consistency for Δ(x), density of states N_S(x,E)/N_0,S = Re cos θ, zero-current boundary condition at free surfaces, Kupriyanov-Lukichev boundary conditions at S/S' interfaces. Eq. (6) contains the interface resistance-area product R_B, but no value of R_B is given anywhere; the text says "a clean Nb/Al interface described by Eq. (6)" (p. 7).

**Table 1 (p. 7).** Material parameters for the Usadel calculation. Al: Tc = 1.2 K, σ = 1.8 × 10^8 S/m [25], ξ0 = 1600 nm [28], ξ = 147 nm [28]. Nb: Tc = 9.2 K, σ = 1.1 × 10^7 S/m [31], ξ0 = 38 nm [28], ξ = 6.7 nm [32]. Model geometry: 120 nm Nb with a variable-thickness Al layer, at 50 mK, single Nb/Al bilayer.

**Fig. 2 (p. 8).** (a) Δ(x) and N_S(x,E) for 1, 10, 20, 30, 40 nm Al on 120 nm Nb. (b) Density-of-states map against Al thickness (1-100 nm) and energy, with lines at Δ_Nb = 1398 µeV and Δ_Al = 182 µeV. Values read from the 400 dpi crop of (b): gap onset at 5 nm Al ≈ 1285 ± 15 µeV (92% of 1398 µeV); at 10 nm Al ≈ 1175 ± 15 µeV (84%); text on p. 8 says "approximately 92% and 85%". In (a) the Nb order parameter is ≈ 16.3 K (= 1398 µeV/k_B) and the Al order parameter at 10 nm is ≈ 8 K. Numbers in the text (p. 2): Al Tc ≈ 1.2 K, Δ ~ 180 µeV, f_pb = 2Δ/h ~ 90 GHz; the recomputed 2Δ/h for 182 µeV is 88 GHz.

**Fig. 3 (p. 9), Qubit 3 at 50 mK.** (a) Punchout: dressed resonance 5.7717 GHz at −50 dBm, 5.7735 GHz above −10 dBm; read from the plot the switch is abrupt at ≈ −13 dBm. (b) Two-tone spectroscopy: 8.755 GHz (0→1), 8.690 GHz (0→2 two-photon), 8.625 GHz (1→2); the implied anharmonicity is 8.625 − 8.755 = −130 MHz. (c) T1 fit 2.13 µs, decay shown over 0-8 µs. (d) T2* fit 2.79 µs. Caption: T1 and T2* "lie in the ranges 1.5-2.5 µs and 2.0-3.0 µs, respectively, depending on the measurement run".

**Table 2 (p. 10), three devices at 50 mK.** (f_r GHz, f_q GHz, Δf_PO MHz, α MHz, T1 µs, T2* µs): Qubit 1: 4.68, 5.500, 2.4, −140, 4.0-7.0, 4.5-5.5 (tunable, at its sweet spot); Qubit 2: 5.14, 8.850, 1.2, −130, 1.0-2.5, 1.0-2.5; Qubit 3: 5.77, 8.755, 1.8, −130, 1.5-2.5, 2.0-3.0. T1 and T2* are "observed ranges across five measurement runs". Text (p. 10): "The resulting dispersive punchout shift is 1.8 MHz".

**Fig. 4 (p. 11), Qubit 3, 50-450 mK.** "averages of five measurements, with error bars representing the standard deviation". Read from the 300 dpi crop (± 0.05 µs):
- (a) T1: 50 mK 1.94 ± 0.12; 100 mK 1.91 ± 0.13; 150 mK 1.73 ± 0.27; 200 mK 1.72 ± 0.14; 250 mK 1.66 ± 0.14; 300 mK 1.29 ± 0.19; 350 mK 1.36 ± 0.24; 400 mK 1.21 ± 0.26; 450 mK 1.04 ± 0.21. Two curves, "Anferov et al. fit" (model of Ref. [5] App. H) and "Quasiparticle fit" (Eqs. (1)-(2) of Ref. [38]); no fit parameters or goodness of fit are given.
- (b) T2*: 50 mK 2.13 ± 0.30; 100 mK 1.46 ± 0.30; 150 mK 1.04 ± 0.17; 200 mK 0.81 ± 0.11; 250 mK 0.67 ± 0.12; 300 mK 0.65 ± 0.26; 350 mK 0.54 ± 0.20; 400 mK 0.35 ± 0.14. Curves: "Bose-Einstein fit" (Ref. [39]) and "Anferov et al. fit" (Ref. [5] Eq. (1)/App. H). Text: "The existing data and fitted models describe the observed temperature dependence within the resolution of the present measurement series."

**Fig. 5 (p. 12), punchout maps of Qubit 3's readout resonator at 50 mK, 1000 mK, 1600 mK, 2000 mK.** Colour scales differ between panels (|S21| ranges −6 to 4, −4 to 4, −2 to 4, −2 to 4 dB). Read from the 300 dpi crop: low-power (dressed) dip near 5.7717 GHz at 50 mK and 1000 mK (depth ≈ −6 dB and ≈ −4 dB), near 5.7715 GHz and ≈ −1.5 dB at 1600 mK, and at 2000 mK a faint blocky feature near 5.7712-5.7715 GHz at −65 to −45 dBm with the transition to the high-power resonance (5.7735 GHz) as a diagonal between ≈ −40 and ≈ −30 dBm. The power at which the 5.7735 GHz resonance appears moves from ≈ −13 dBm (50 mK) to ≈ −33 dBm (1000 and 1600 mK). Text (p. 12): resolvable separation at 50 mK, 1 K, 1.6 K; at 2 K "a power-dependent difference ... is still identifiable, although the low-power resonance is less well defined." No quantitative extraction at 1.6 K or 2 K is shown.

**Eq. (7) (p. 13).** y(T) = A / (exp(h f_fit / k_B T) − 1), two fit parameters, A and f_fit.

**Fig. 6 (p. 14).** x-axis log temperature. Read from the 300 dpi crop:
- (a) decoupled resonance (0 dBm): Δf/f0 rises to ≈ +0.065 × 10^-5 at ≈ 600 mK, falls to ≈ +0.04 × 10^-5 at 1000 mK and to −0.037 × 10^-5 at 1200 mK and −0.069 × 10^-5 at ≈ 1400 mK; Δ(1/QL) ≈ +0.04 × 10^-5 up to 1000 mK, then −0.15 × 10^-5 at 1200 mK and −0.19 × 10^-5 at ≈ 1600 mK. Last point ≈ 1.6 K.
- (b) dressed resonance (−60 dBm): last data point at ≈ 1200 mK, Δf/f0 = −1.37 × 10^-5 (± 0.03) and Δ(1/QL) = −2.9 × 10^-5 (± 0.1). No dressed-resonance points are plotted above ≈ 1.2 K. Dashed Bose-Einstein curve continues to ≈ 1.4 K.
- (c) QuTiP simulation: Δf/f0 = −1.73 × 10^-5 and Δ(1/QL) = −7.7 × 10^-5 at the last point, ≈ 1300 mK (right axis spans 0 to −9 × 10^-5, against 0 to −3 × 10^-5 in (b)).
Text values (pp. 13-16): readout −60 dBm at the VNA output "corresponding to a resonator occupancy of approximately 4-8 photons"; decoupled reference at 0 dBm; R² = 0.991 and f_fit = 9.3 GHz for the detuning; R² = 0.985 with f_fit fixed to 5.77 GHz; R² = 0.976 for 1/Q with f_fit = 9.3 GHz; simulation f_fit = 9.97 GHz, R² = 0.996 against the simulated detuning. "The temperature-dependent changes in the high-power decoupled reference resonance are approximately an order of magnitude smaller than those of the low-power dressed resonance."

**Eqs. (8)-(11) (pp. 15-16).** Eq. (8): Boissonneault et al. [46] Eq. (3.11) transformed Hamiltonian with the third-order term ζ a†a² σz, ζ = −g^4/Δ^3 (two-level qubit). Eq. (9): ω_r,σz(n) = ω_r + ζ + σz[χ + ζ(2n+1)]. Eq. (10): GKSL master equation with thermal collapse operators for resonator and transmon levels and a dephasing operator. Eq. (11): multilevel transmon-resonator Hamiltonian with coherent drive. Steady state solved with qutip.steadystate; S21 from ⟨a⟩, circle fit [44].

**Fig. 7 (p. 17), Al reference device, punchout at 50, 100, 250, 500 mK.** The 500 mK panel has a different frequency window (7.282-7.286 GHz against 7.286-7.290 GHz) and colour scale (−3.8 to −2.6 dB); the dispersive feature is not visible there. Text: clear at 50 and 100 mK, "less stable at 250 mK", "begins to break down" at 500 mK.

**Fig. S1 (p. 19), Fig. S2 (p. 20).** Cryostat wiring and room-temperature setups (schematics). Text (S1, S2): input attenuators 20 dB at 3 K, 100 mK and 30 mK; stainless-steel input coax; Cu coax between mixing chamber plate and sample; NbTi output coax; isolator at 30 mK; HEMT (LNF-LNC4_8G) at 3 K; no parametric amplifier.

**Table 3 (p. 21), simulation parameters.** f_r = 5.7735 GHz, f_q = 8.755 GHz, E_C/h = 130 MHz, g/2π = 73.3 MHz, γ1/2π = 80 kHz, γφ/2π = 25 kHz, Q_i = 1.45 × 10^6, Q_L = 6.40 × 10^4. Truncation 8 transmon levels, 12 resonator states; drive "0.01 photons"; check with 9 and 13 levels agrees "to within 5%" at 1 K.

**Fig. S3 (p. 22).** T_φ from 1/T2* = 1/(2T1) + 1/T_φ; 50 mK T_φ ≈ 4.7 ± 1.5 µs (recomputed from the Fig. 4 values: 4.7 µs, agrees); 400 mK ≈ 0.4 µs. Fits as in Fig. 4b.

**Fig. S4 (p. 23), Al transmon at 50 mK.** Resonator dressed 7.2885 GHz, bare 7.2870 GHz (shift 1.5 MHz); qubit 4.215 GHz, 0→2 two-photon 4.10 GHz, 1→2 3.99 GHz; T1 = 14.8 µs, T2* = 6.3 µs (fit labels 14.80 µs and 6.33 µs).

## 4. Methods

**Samples and fabrication (Section 2, p. 4).**
- Sapphire substrates; piranha clean; in-situ deposition of Nb base, Al, static oxidation at 2000 Pa for 60 min, Al cap, Nb counterelectrode; e-beam lithography; Cl2/BCl3/Ar ICP-RIE with 10% over-etch; CF4/O2 for the upper Nb wiring; process "adapted from Anferov et al. [22]".
- Nominal stack: 120 nm Nb (M1), 10 nm Al, AlOx 1-2 nm, 5 nm Al, 50 nm Nb (M2), 200 nm Nb (M3). "All thicknesses in this section are nominal deposition values based on previous calibrations" (p. 5).
- Residual sidewall dielectric "may contribute to two-level-system (TLS) loss".
- Al qubit chip fabricated by the National Physical Laboratory (p. 17); its materials and layout are not described beyond "Al/AlOx/Al transmon qubit coupled to an Al readout resonator".

**Samples measured (list as the paper gives it).**
- Abstract: "Nb/Al/AlOx/Al/Nb multilayer transmons"; one device with an 8.755 GHz qubit transition, plus an "Al-based reference circuit".
- Methods p. 10: "Three resonator-qubit systems coupled to a common feedline were characterised at 50 mK" (Table 2).
- Results p. 10: "Unless otherwise stated, the results ... correspond to Qubit 3".
- Conclusion p. 18: "a transmon with a transition frequency of 8.755 GHz" and "an Al reference device".
- Which samples carry data: Qubits 1 and 2 appear only in Table 2 (50 mK values); all figures (3-6) show Qubit 3; Fig. 7 and S4 show the Al device.

**Measurements.**
- Dilution refrigerator, mixing-chamber plate nominally 30 mK, "all data were acquired with the mixing chamber stabilised at 50 mK" (p. 20). Temperature set by a stage heater with PID, 15 min settle (p. 12). Thermometer position and sample-stage temperature are not described.
- Powers are "referenced at the point of generation" (VNA or AWG output); no on-chip power or total line attenuation is given (pp. 10, 12).
- Spectroscopy with a Keysight E5071C VNA; time domain with Tabor WX2184C AWG, IQ mixers, Spectrum digitiser; heterodyne readout; 4096 or 8192 shots per point; control tone through the feedline and the weakly coupled resonator.
- No parametric amplifier; HEMT at 3 K.
- Circle fit of Ref. [44] for resonance frequency and Q_L, at −60 dBm (dressed) and 0 dBm (decoupled).
- T1 from exponential decay after a π pulse; T2* from decay of a Ramsey signal. Fit functions, fit uncertainties and the way readout population was normalised are not stated.
- Fit of Eq. (7) by "least-squares regression"; fitting range, weights and the number of points are not stated.
- QuTiP steady-state simulation per temperature, S21 from ⟨a⟩, circle fit.

**What a reader would need that is left unstated.**
- Resonator, ground-plane and feedline materials of the Nb device (only the junction stack is described) and the resonator material and geometry of the Al device.
- Value of R_B and any sensitivity of the 85% result to R_B, film conductivity, coherence length or Al thickness.
- Any measurement of the multilayer's Tc, gap or junction I-V (the gap is computed, not measured).
- Fit parameters (gap, quasiparticle density, A) and uncertainties for Fig. 4 and Fig. S3; the number of free parameters per fit.
- Total attenuation and calibration behind "4-8 photons"; how the thermal photon number was estimated.
- Whether the five runs of Table 2 and the five measurements of Fig. 4 are the same runs; whether the five runs were separate cooldowns.
- How the qubit and the chip were thermalised to the plate temperature above 400 mK; whether qubit state populations were measured above 400 mK.
- Whether any simulation parameter was adjusted to match the temperature data.
- The detail of simulation modification (1), which "fix[es] the thermal occupation factors at constant values" (p. 16).
- Data and code availability.

## 5. Supplementary material

Supplementary Information S1-S5 (pp. 19-23) is part of the PDF and was read in full: cryostat configuration, measurement setup, simulation parameters, pure-dephasing times, Al reference-qubit characterisation. The main text refers to no other supplementary item. The arXiv page lists no ancillary files; the paper has no published version yet. No supplementary item is missing.

## 6. Data and code availability

The paper has no data or code availability statement; it says only that a circle-fit implementation "is available in the open-source Qkit repository [60]" (p. 21).

## 7. Headline claims

1. Title (p. 1): the study is a "Characterisation of Superconducting Qubits up to 2 K". Tier 2.
2. Abstract: "Usadel-equation calculations using literature-based material parameters predict a proximity-enhanced gap in a 10 nm Al layer of approximately 85% of the bulk Nb value." (also pp. 3, 8, 18). Tier 2.
3. Abstract: at 50 mK the 8.755 GHz device has "energy-relaxation times of 1.5-2.5 µs and Ramsey dephasing times of 2.0-3.0 µs". Tier 1.
4. Abstract: "Time-domain measurements track the evolution of these coherence times to 400 mK." Tier 1.
5. Abstract: "Power-dependent resonator spectroscopy reveals an identifiable dispersive signature up to 2 K, albeit with substantial deterioration near the highest temperature." Tier 2.
6. Abstract: "The dressed-resonance frequency shift and inverse quality-factor change exhibit Bose-Einstein-like temperature dependences". Tier 2.
7. Abstract and p. 15: this is "consistent with a driven open-system circuit-QED model"; it "can be understood through the third-order occupation-dependent term in the Jaynes-Cummings Hamiltonian and the Bose-Einstein occupation factors" (p. 4). Tier 2.
8. p. 13: the decoupled-resonance changes are an order of magnitude smaller, so "the temperature dependence of the resonator-qubit interaction [is] the dominant contribution to the observed response in the dressed resonance". Tier 2.
9. Abstract: "an Al-based reference circuit measured in the same cryostat shows substantial degradation by 500 mK"; p. 18: this "is consistent with the larger superconducting energy gap of the Nb-based electrodes". Tier 2.
10. Abstract: "These results establish the persistence of a coupled microwave response at elevated temperature." Tier 2.
11. p. 4: "Nb/Al/AlOx/Al/Nb multilayer transmons can sustain dispersive coupling at temperatures far exceeding those accessible to conventional Al-based devices, thereby positioning them as promising technologies for scalable quantum architectures." Tier 2.
12. p. 11: "The devices ... were not specifically optimised for coherence ... this does not affect the central novelty of the present study". Tier 1.

## 8. Open questions

- Q-1. The title and keywords refer to qubits "up to 2 K", but time-domain data stop at 400-450 mK (Fig. 4) and no qubit spectroscopy is shown above 50 mK. Which quantities were measured above 450 mK? (pp. 1, 11)
- Q-2. The dressed-resonance points in Fig. 6b end at ≈ 1.2 K, the decoupled points at ≈ 1.6 K and the simulation at ≈ 1.3 K. What is the quantitative evidence between 1.2 K and 2 K beyond the maps of Fig. 5? (pp. 12, 14)
- Q-3. What are the fit parameters and fit quality for Fig. 4 and Fig. S3 (effective gap, quasiparticle fraction, amplitudes), and how many free parameters does each curve have for 8-9 points? (p. 11, 22)
- Q-4. Is the gap implied by the quasiparticle fit of T1 consistent with the Usadel gap of ≈ 1.2 meV? (pp. 8, 11)
- Q-5. Is the Fig. 4 mean at 50 mK for T2* (≈ 2.13 µs, s.d. 0.3) compatible with the Table 2 range 2.0-3.0 µs and the Fig. 3d value 2.79 µs, and are the "five runs" the same data? (pp. 9-11)
- Q-6. With f_fit free (9.3 GHz) R² = 0.991 and with f_fit fixed at 5.77 GHz R² = 0.985: can the fit distinguish the two values, and so tell the qubit frequency from the resonator frequency as the thermal scale? (p. 15)
- Q-7. The simulated Δ(1/QL) at ≈ 1.2-1.3 K is ≈ 7 × 10^-5 against ≈ 3 × 10^-5 measured, while Δf/f0 agrees within ≈ 20%. Was any parameter tuned, and is the factor 2-3 in the loss discussed? (p. 14)
- Q-8. For Table 3 values ζ = −g^4/Δ^3 ≈ −1.1 kHz, so the third-order term of Eq. (9) gives ≈ 2ζ⟨n⟩ ≈ −2 kHz per thermal photon; the measured shift at 1.2 K is ≈ −79 kHz with ⟨n⟩ ≈ 4. Does the term account for the size of the shift? (pp. 13-15, 21)
- Q-9. Simulation modification (2) removes the third-order term and "the model still produces changes" with temperature (p. 17), and modification (1) fixes the occupation factors yet still gives temperature-dependent changes (p. 16). What then carries the temperature dependence?
- Q-10. The simulated drive is "0.01 photons" (p. 21) against "4-8 photons" in the experiment (p. 13); how was the experimental photon number calibrated, and is the model in the same power regime?
- Q-11. The dressed resonance is measured at −60 dBm and the decoupled reference at 0 dBm, 60 dB apart. Does the reference isolate the resonator's own temperature dependence at the low power where TLS are unsaturated? (p. 13)
- Q-12. The Al reference differs from the Nb device in fabrication (NPL), resonator frequency (7.29 against 5.77 GHz), qubit frequency (4.215 against 8.755 GHz), punchout shift (1.5 against 1.8 MHz) and T1 (14.8 against ≈ 2 µs), and only one device and no repeat is shown. Which of these, other than the gap, could cause the loss of the dispersive feature at 500 mK? (pp. 17, 23)
- Q-13. What are the resonator, feedline and ground-plane materials of the Nb device? The text attributes a Q drop near 1.2 K to Al bondwires. (pp. 4, 13)
- Q-14. At 1-2 K the qubit transition (8.755 GHz) would be roughly 40-45% thermally excited if it were in equilibrium with the plate. Is the qubit state, or the sample temperature, measured, and does the dressed dip in Fig. 5 show the expected second state? (pp. 12-13)
- Q-15. The interface parameter R_B is not given in Table 1, and no sensitivity of the 85% value to R_B, conductivity, ξ or Al thickness is shown; no measured Tc or gap of the multilayer is shown. (pp. 6-8)
- Q-16. Qubit 1 is tunable; was it used to detune the qubit from the resonator as a no-qubit control at high temperature? Qubit 2 and Qubit 1 have no temperature data. (p. 10)
- Q-17. No data or code availability statement. (p. 18)
- Q-18. "subsequent fabrication iterations have achieved improved coherence times" has no data or reference. (p. 11)
- Q-19. The Fig. 5 panels use different colour scales, so the visibility of the dressed dip across temperature cannot be compared by eye; is there a common-scale or fitted amplitude? (p. 12)
- Q-20. Table 2 states T1 and T2* "across five measurement runs" while Fig. 3 gives "the measurement run" ranges; are the 5 runs consecutive in one cooldown? (pp. 9-10)
