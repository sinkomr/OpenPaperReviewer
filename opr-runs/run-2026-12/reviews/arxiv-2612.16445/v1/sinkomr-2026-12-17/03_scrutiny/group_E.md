# Group E: Weak antilocalization and the Rashba parameter

### E-01: HLN adapted to 3D with alpha ~ 10^6

**Claim (verbatim).** "Although the HLN formulation was originally derived for a strict 2D system, it is routinely adapted to 3D systems, with an enlarged effective α parameter. We estimated α (∼ 106 ) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (p. 8)

**Internal evidence.** The paper's own text sets alpha = -1 for WAL per 2D channel (p. 8) and then fits alpha ~ 10^6. Fig. 5(a) plots Delta sigma in 10^2 S/um; the value of ~ -500 S/um at 2 K and 5 T for the 22.3 nm film, divided by the e^2/(pi h)/t = 5.5e-4 S/um of a single sheet of that thickness, is 9e5. The film's zero-field conductivity is ~1250 S/um (rho = 8e-8 ohm cm), so the "quantum correction" is ~40% of the conductivity, whereas the weak-antilocalization correction is of order 1e-5 S on a sheet conductance of ~28 S (4e-7). Parallel channels do not add up this way: in a film of this size the quantum correction of independent channels adds as ~(number of independent sheets) x 1e-5 S, so 10^6 sheets are required; the standard 3D weak-localization correction is of order e^2/(2 pi^2 hbar l_phi) ~ 350 S/m at l_phi = 35 nm (recomputed from a formula recalled, not opened in this run), about 10^6 below the fitted amplitude of 5e8 S/m. The adaptation is asserted, with no reference.

**Literature.** [45] (C-008, abstract only) is a 2D theory: its abstract states that the spin-orbit effect is studied "in two dimensions". [56] (C-004) and [30] (C-001) apply the 2D forms to sheet conductance in units of e^2/(pi h) = 1.2e-5 S with prefactor of order one, and [30] checks that l_in exceeds the thickness before treating the film as 2D.

**Alternatives.** The fitted function is a smooth, monotonic, field-dependent magnetoconductance whose shape can be reproduced by four free parameters (alpha, B_phi, B_so, D); the classical term -D B^2 absorbs part of it. The amplitude shows the signal is the classical orbital magnetoconductance of the sample (C-06).

**Standard practice.** Fit in units of e^2/(pi h) per sheet with alpha of order 1, over the field range of the quantum correction, with parameter uncertainties (P-23 to P-25).

**Strongest reading.** The HLN functional form has been fitted to a magnetoconductance whose size is 10^6 times a quantum correction; the fitted B_phi, B_so and alpha are not those of a weak-antilocalization correction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 8 (alpha ~ 10^6), Fig. 5(a), Fig. 3(c); C-004; C-001
- **Would settle it:** a low-field magnetoconductance in units of e^2/(pi h) per sheet with alpha of order one, or a different analysis of the classical MR.
- **Summary:** The fitted amplitude (alpha ~ 10^6) is a million times the quantum-correction scale, so the HLN extraction is not valid as applied.

### E-02: The fit reproduces the data

**Check.** Fig. 5(a) and Fig. S8: the red curves follow the data to within the symbol size at all temperatures, for four films. Four free parameters at each temperature, no residuals; the fit quality is as stated. It says nothing on the meaning of the parameters (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fitted curves follow the plotted data closely; the quality of the fit is not in doubt.

### E-03: B_so and B_phi comparable to LAO/STO

**Check.** [48] (C-005, full text) gives B_SO of 0.1-1 T for LAO/STO "as already observed in undoped samples", so the paper's 1-10 T lies at or above the top of that range; [56] (C-004) works at 1.5 K with fields up to 4 T; [55] and [57] were not read in full. The values are of the same order only at their edges, and the parameters themselves are in doubt (E-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-004
- **Summary:** The cited LAO/STO B_so range reaches 1 T in the source read, below the 1-10 T found here.

### E-04: Spin-orbit scattering dominates below 50 K

**Check.** Fig. 5(b), (c): B_so ~ 1-3 T against B_phi 0.15-0.7 T up to 30 K; at 50 K B_phi (1.8-3.8 T) is at or above B_so (1.6-2.7 T), so the order reverses at the 50 K point itself. Taken at face value, the statement holds at every measured temperature below 50 K (2-30 K). The parameters are not a valid WAL result (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** As fitted, B_so exceeds B_phi at every measured temperature from 2 to 30 K; the fits are in doubt.

### E-05: l_phi of ~35 nm at 10 K

**Check.** Recomputed from B = hbar/(4 e l^2): 0.2 T gives 28.7 nm, 0.7 T gives 15.3 nm, 1.8 T gives 9.6 nm, matching Fig. 5(e); l_phi is 29-35 nm at 10 K and 6.6-9.6 nm at 50 K. Conversion is right; the film thicknesses of 32.5 and 41.2 nm exceed l_phi, so the 2D condition is not met for them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The l_phi values follow from the fitted B_phi; they depend on fits that are in doubt.

### E-06: l_phi > thickness confirms quality

**Check.** l_phi is set by inelastic and spin-flip scattering, not by crystalline perfection; the paper's own Fig. 5(e) shows l_phi nearly the same (29-35 nm) for films of 11.4 to 41.2 nm, so it is not a measure of film quality. In the 32.5 and 41.2 nm films l_phi is below the thickness.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(e)
- **Summary:** The inference from l_phi to structural quality is not a valid one and the thick films contradict it.

### E-07: l_phi ~ T^-1/2, electron-electron dephasing

**Check.** Fig. 5(e): the drawn fits fall from 34-37 nm (10 K) to 8-11 nm (50 K), a ratio of 3.4-4.1, and the data for the 41.2 nm film go from 21.7 nm (20 K) to 9.6 nm (50 K). The exponents are p = 0.75-0.87 (10-50 K fits) and 0.89 (20-50 K data), against 0.5 which gives a ratio of 2.2 over 10-50 K. The label "~T^-0.5" does not match the lines. At p near 0.8-0.9 the mechanism cannot be assigned to electron-electron scattering alone on the paper's own argument. [58] (C-010, abstract only) could not be used for the exponents.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(e)
- **Summary:** The exponent read from the drawn fits is 0.75-0.9, not 0.5.

### E-08: alpha_R of 1.2e-12 eV m from the WAL analysis

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract)

**Internal evidence.** alpha_R = hbar^2/(2 m l_so) (p. 8). The text states neither m, nor the film, nor the temperature. Recomputed: with m = 2.8 m0 (the value assumed for SrNbO3 in [59] and [30]) and l_so = 11 nm, alpha_R = 1.24e-12 eV m; the l_so values in Fig. 5(f) span 4-12 nm, giving 1.1e-12 to 3.4e-12 eV m, and 3e-12 to 1e-11 eV m with m = m0. So 1.2e-12 is the lowest of a range that depends on an unstated mass. l_so comes from B_so of the HLN fit, which is not a valid quantum-correction fit (E-01, C-06). The 11.4 nm film shows a rise of B_so from ~1 to 10 T at ~10 K with no explanation. No uncertainty is given.

**Literature.** [30] (C-001) and [59] (C-002) derive alpha_R the same way, with the mass stated, from 2D fits in units of e^2/(pi h); [59] also tests tau_so against tau_p.

**Alternatives.** A different mass or l_so changes alpha_R by a factor of 3; the extraction of l_so itself is in doubt.

**Standard practice.** Mass, film, temperature and uncertainty stated; the mechanism tested (P-26, P-27).

**Strongest reading.** If the HLN extraction were valid, alpha_R would be ~1e-12 to 3e-12 eV m for an assumed m = 2.8 m0; with the fits in doubt, no value is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01, C-06
- **Basis:** paper: p. 8, Fig. 5(f); C-001; C-002
- **Would settle it:** a valid 2D fit (E-01) with m stated, and a test of tau_so against tau_p.
- **Summary:** alpha_R rests on an HLN fit 10^6 above the quantum scale and on an unstated effective mass.

### E-09: The Rashba coupling is interfacial

**Claim (verbatim).** "a giant interfacial Rashba spin-orbit coupling parameter" (Abstract)

**Internal evidence.** The WAL analysis is applied to the magnetoconductance of the whole sample, in which the film, the substrate layer and the interface all contribute (the paper's own argument, B-07). Nothing localizes the spin-orbit scattering at the interface: no gating, no thickness-independent sheet analysis, no insulating-substrate control, no tau_so against tau_p scaling (the Dyakonov-Perel signature of Rashba). l_so is 8-12 nm at 2 K for the four films (Fig. 5f), nearly thickness independent, which is compatible with an interface origin and equally with a bulk spin-orbit scattering in a heavy-element metal. The STA lattice is cubic (centrosymmetric) in the bulk.

**Literature.** [30] (C-001) measures STA on an insulating substrate, "to exclude interface conduction", and finds alpha_R of 8.8e-13 to 1.7e-12 eV m (the published abstract: up to 9.9e-13), the same size as this paper's 1.2e-12: so the same value is obtained without an STO interface. [59] (C-002) shows tau_so ~ 1/tau_p for SrNbO3, a test not done here. [56] (C-004) shows the gate dependence in LAO/STO.

**Alternatives.** Elliott-Yafet scattering from the Ta 5d states in a metal film (l_so of 3-10 nm in Pt, as cited in [30]); bulk spin-orbit coupling.

**Standard practice.** An insulating-substrate control and tau_so versus tau_p (P-6, P-26, P-31).

**Strongest reading.** Nothing in the paper separates an interfacial Rashba origin from an intrinsic one; the nearest control in [30] gives the same magnitude without the interface.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: Fig. 5; C-001; C-002
- **Would settle it:** the same series on an insulating substrate and tau_so versus tau_p.
- **Summary:** The interfacial Rashba origin is not tested, and the cited STA-on-LSAT work finds the same alpha_R without an interface.

### E-10: Among the highest alpha_R for oxide heterointerfaces

**Claim (verbatim).** "ranking among the highest reported for oxide heterointerfaces" (Abstract)

**Internal evidence.** Fig. 5(d), read: this work 1.2e-3 eV nm (= 1.2e-12 eV m), against LaAlO3/STO ~2e-3, AlOx/KTO ~7e-3, EuO/KTO ~9e-3, CaZrO3/STO ~1.2e-2 eV nm, and SrNbO3/STO ~9e-4 and SrIrO3/STO ~5e-5 (+/- 0.1 decade each). Of the seven oxide entries it is third lowest, above only the two metallic-oxide film values. The text and the abstract say the opposite of the figure.

**Literature.** [59] (C-002) states that oxide heterointerface values are "on the order of 10-12 -10-11 eVm" and that its own 1e-12 is "comparable to or smaller than" them. [56] (C-004) finds LAO/STO up to ~5e-12 eV m with gate voltage. The paper's text compares it with SrNbO3 (1.0e-12) as "comparable".

**Alternatives.** None needed.

**Standard practice.** Compare like with like and say where the value ranks (P-13, P-15).

**Strongest reading.** If the value stood, it would be comparable to SrNbO3 and STA films on LSAT and lower than most oxide-interface values in the paper's own figure; the claim of ranking among the highest is not true to the paper's own data. The paper's Introduction (p. 2) words a narrower form, "exceeds values reported in other metallic oxide thin films", and Fig. 5(d) does place 1.2e-3 eV nm above SrNbO3 (~9e-4) and SrIrO3 (~5e-5). That narrower form is not established either: the margin over SrNbO3 is 1.2 against 1.0e-12 eV m with no uncertainty on either, the same-size STA values of [30] (8.8e-13 to 1.7e-12 eV m, C-001) are on an insulating substrate, and the value itself is not established (E-08). So no narrower form stands and the severity stays Critical.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-08
- **Basis:** paper: Fig. 5(d); C-002; C-004
- **Would settle it:** a rewritten comparison restricted to metallic oxide films.
- **Summary:** The paper's own Fig. 5(d) puts the value third lowest of seven oxide entries.

### E-11: Comparable to alpha_R of SrNbO3 [30, 59]

**Check.** [59] (C-002) reports alpha_R "on the order of 1x10-12 eVm" for SrNbO3 on LSAT, so the comparison number is supported for [59]. Ref. [30] (C-001) is the SrTaO3 paper, which reports STA values of 8.8e-13 to 1.7e-12 eV m (preprint), so the citation of [30] for SrNbO3 is wrong, and the previous STA value it contains is the same size as this paper's own. Fig. 5(d) labels the point "SrNbO3/STO", but the source used LSAT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Summary:** The SrNbO3 value is supported by [59]; [30] is the SrTaO3 paper and reports a similar STA value.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-08
- Registry changes made in this phase: none
