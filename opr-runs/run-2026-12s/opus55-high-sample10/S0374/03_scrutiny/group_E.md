# Phase 3, Group E: Quantitative e-ph coupling and anharmonicity

Values below were recomputed with a script, in the work folder, from the parameters in Tables S2 and S3, and compared with readings from 300–400 dpi crops of Figs. 7 and S4d. The function h(T, ω0) = f(−ħω0/2) − f(ħω0/2) equals tanh(ħω0/4kBT).

### E-01: N3 and N6 harden up to TICDW, then soften

**Claim (verbatim).** "the ω(T) of N3 and N6 modes show hardening with increasing temperature upto TICDW (< 61±1 K) followed by softening with further increase in temperature." (p. 10)

**Internal evidence.**
- N6 in HO (Fig. 7b): a maximum of about 80.5–81 cm⁻¹ at 50–100 K, then softening to 76.4 at 300 K. Matches the claim.
- N3 in VO and N6 in VO (Fig. S4d): maxima at about 60–80 K and about 30 K, then softening. Matches.
- N3 in HO (Fig. 7a): hardens from 48.0 (3.5 K) to 55.4 (100 K), then 56.1 → 56.4 from 120 to 300 K. There is no softening.
- The fitted curve for N3 HO, recomputed from Table S2, has its maximum at about 216 K.
- The "TICDW" dashed lines in Fig. 7a,b are drawn at about 82 K and about 120 K, not at 61 K.

**Literature.** None needed.

**Alternatives.** None. This concerns what the figures show.

**Standard practice.** Text and figure should agree (P-18).

**Strongest reading.** N6 in both orientations, and N3 in VO, harden up to about TICDW and then soften. N3 in HO hardens up to about 120 K and is then flat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a,b; Fig. S4d; Table S2
- **Would settle it:** a corrected description of N3 in HO, with the dashed lines redrawn at 61 K.
- **Summary:** Three of the four traces match. N3 in HO (Fig. 7a) shows no softening above TICDW, and its fit peaks at about 216 K.

### E-02: The e-ph term used to quantify coupling

**Claim (verbatim).** "To quantify the strength of e-ph coupling, the ω(T) is fitted by the following equation, 𝜔(𝑇) = 𝜔0 + 𝛥𝜔𝑎𝑛ℎ + 𝛥𝜔𝑒−𝑝ℎ , where 𝛥𝜔𝑎𝑛ℎ is the anharmonic contribution and 𝛥𝜔𝑒−𝑝ℎ (= −𝜆. ℎ(𝑇, 𝜔0 )) is the e-ph coupling contribution." (p. 10)

**Internal evidence.**
- h(T, ω0) = tanh(ħω0/4kBT) contains neither TICDW nor a CDW gap. It decays smoothly on a scale ħω0/4kB ≈ 21 K for N3. With λ = 10.44 the term is still −2.2 cm⁻¹ at 100 K and −0.7 cm⁻¹ at 300 K.
- λ appears additively in a frequency, so it has units of cm⁻¹. It equals the T → 0 softening the term produces. The units are not stated.
- Δω_anh is not written out. With the printed form, [exp(ħω0/2kBT) − 1]⁻¹, Table S2 gives 80.5 cm⁻¹ for N6 (HO) at 300 K, against 76.4 read from Fig. 7b. The Klemens form, 1 + 2/(e^x − 1), gives 75.9, which matches.
- So the N3/N6 fits used a different anharmonic form from E1, the one used for N14–N19 (D-07).

**Literature.** The source of the e-ph term, Kuiri et al. [48], was opened [C-002]. There, "the self-energy of the phonons due to EPC arises from the interband transition at the energy of the phonon mode", in a gapless Weyl state.
- The source also states that when "the bandgap is larger than the energies of the phonons, the electronic transitions at h̄ω0 do not occur", so the term is neglected.
- The source's coefficients are tabulated in cm⁻¹ [C-002].
- In Ta2NiSe7 below TICDW, the CDW gap (~41 meV as quoted on p. 2 from [23]) is far larger than ħω(N3) ≈ 7 meV. By the source's own reasoning, the term should be suppressed on the gapped parts of the Fermi surface, which is where the paper locates the anomaly.
- Phase 7 qualification: the gap is partial ("a partial CDW gap", p. 9) and the state stays metallic (B-01), so excitations at ħω0 survive on ungapped pockets and the source's exclusion applies only in part. The tanh form still contains no TICDW and no gap, and is not a CDW self-energy.

**Alternatives.** Anharmonicity together with the static CDW distortion. Mixing or level repulsion with emerging CDW modes (E-06).

**Standard practice.** A model of renormalization at a CDW: order-parameter coupling, or a self-energy with the gap included (P-25). Fits robust to the choice of model (P-11).

**Strongest reading.** A three-parameter phenomenological fit that describes the measured ω(T). λ is then the amplitude of the low-T softening, in cm⁻¹.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10; p. 2 (Δ_CDW ~ 41 meV); p. 9 (partial gap); Table S2; Fig. 7b; C-002
- **Would settle it:** a fit with a CDW-appropriate self-energy (gap and order parameter included), showing that the fitted coupling and its HO/VO ratio survive the change of model.
- **Summary:** The e-ph term comes from a gapless Weyl-semimetal model, has no TICDW or gap, and gives λ as a shift in cm⁻¹; its source drops it where a gap exceeds ħω, which applies here in part.

### E-03: Values of λ and δ for N3

**Claim (verbatim).** "The extracted effective mode-resolved e-ph coupling constant for N3 Raman mode is found to be (λ) ~ 10.44 (HO) and ~ 2.48 (VO), while the corresponding anharmonicity constant is (𝛿) ~ 0.098 (HO) and ~ 0.29 (VO) for N3 mode" (p. 10)

**Internal evidence.** The values match Tables S2 and S3. With the Klemens form (E-02), the tabulated parameters reproduce the plotted data:
- N3 HO: 47.9 against 48.0 read (3.5 K); 56.35 against 56.4 (300 K).
- N3 VO: 58.1 against 57.9 (3.5 K); 56.7 against 57.1 (300 K).

δ(HO) = 0.098 ± 0.046 is poorly determined (47%). ω0 differs between HO and VO for the same mode (58.48 ± 0.54 against 60.86 ± 0.27), by more than 3σ (E-06). No test of robustness to the fit model or window is shown (P-11).

**Literature.** Not applicable.

**Alternatives.** Correlated fit parameters, since ω0, δ and λ all shape the same curve. Not excluded.

**Standard practice.** State the full fitted model and the parameter correlations (P-2, P-3).

**Strongest reading.** The numbers are reproducible fit amplitudes of an unstated (Klemens + tanh) model. δ(HO) is barely resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S2, S3; Fig. 7a; Fig. S4d
- **Would settle it:** the fitted model written out in full, with the parameter covariance.
- **Summary:** The numbers reproduce the plotted fits, but only with an anharmonic form other than the one printed. δ(HO) is uncertain by 47%.

### E-04: λ "comparable to the strongly coupled systems"

**Claim (verbatim).** "which is comparable to the strongly coupled systems.[39, 49]" (p. 10)

**Internal evidence.** λ = 10.44 is a frequency shift in cm⁻¹ (E-02). Dimensionless e-ph coupling constants of strongly coupled metals are of order 1. A shift amplitude cannot be compared with them without a conversion, and none is given. As a fraction of ω0, the HO softening is 10.44/58.48 ≈ 0.18, a large anomaly. VO gives 2.48/60.86 ≈ 0.04.

**Literature.** [49] is an optical-conductivity study of R5Ir4Si10, cited for strong coupling through gap ratios. That is a different quantity (judged from its title and record; not opened). In [48], opened, the analogous coefficients are 1–5 cm⁻¹ [C-002], so 10 cm⁻¹ is large by that measure but still in cm⁻¹.
- Phase 7 qualification: [39] (Rawat et al., GdTe3 Raman) is cited with [48] for the same h(T, ω0) form (p. 10) and was not opened (no open copy found). If it reports λ from the same fit, in cm⁻¹, the comparison with [39] is in like units. It then compares mode-specific softening amplitudes across materials, which still does not show "strong coupling" in the usual dimensionless sense, and the paper quotes no values from [39] or [49] to compare with.

**Alternatives.** None.

**Standard practice.** Compare like with like: a dimensionless λ, or a relative shift (P-15).

**Strongest reading.** In HO, the N3 feature shows an unusually large low-T softening (about 18% of ω0).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 10; Table S2; C-002
- **Would settle it:** a dimensionless coupling (e.g. from the linewidth, or a calculated λ_qν), compared with values for strongly coupled CDW systems.
- **Summary:** λ is a shift in cm⁻¹; no values from [39] or [49] are given, and a shift amplitude does not measure dimensionless coupling. "Exceptionally strong" rests on it.

### E-05: e-ph coupling along b more than five times that along c

**Claim (verbatim).** "Raman spectroscopy reveals pronounced in-plane anisotropy, with e–ph coupling strength along intrachain b-axis exceeding five times than along interchain c-axis" (Abstract)

**Internal evidence.** From Tables S2 and S3, with uncertainties propagated in quadrature:
- N3: λ_HO/λ_VO = 10.44/2.48 = 4.21 ± 0.60.
- N6: 5.25/1.84 = 2.85 ± 0.69.

Neither ratio exceeds five. The text says "nearly five-fold" (p. 10), which also overstates 4.2. No mode gives more than five. The ratio is quoted without uncertainty (P-4).

**Literature.** None.

**Alternatives.** None for the arithmetic.

**Standard practice.** Quote ratios with propagated uncertainties, for every mode analysed (P-4, P-21).

**Strongest reading.** The fitted λ is about 4 times larger in HO than in VO for N3, and about 3 times for N6. Whether this measures a directional coupling is a separate question (E-06).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S2, S3; p. 10
- **Would settle it:** a corrected ratio with its uncertainty, for every mode fitted.
- **Summary:** The paper's own tables give λ ratios of 4.2 ± 0.6 (N3) and 2.9 ± 0.7 (N6), not more than five.

### E-06: HO/VO λ ratio as evidence of anisotropic e-ph coupling

**Claim (verbatim).** "The nearly five-fold enhancement of λ along the b-axis relative to the c-axis provides clear evidence of highly anisotropic e-ph coupling within the bc-plane." (p. 10)

**Internal evidence.** HO and VO differ only in the polarization of the light (bb against cc, parallel analyzer; p. 7). The phonon is the same N3 Ag mode, at q ≈ 0.
- For an Ag mode, the polarization selects the tensor element (b or c) and so changes intensity only. A phonon has one frequency and one self-energy whatever the light used to observe it.
- The data do not show one frequency. At 3.5 K, N3 is at 48.0 ± 0.2 cm⁻¹ in HO (Fig. 7a) and at 57.9 ± 0.3 cm⁻¹ in VO (Fig. S4d), 10 cm⁻¹ apart. At 300 K the two values are 56.4 and 57.1.
- The two fits give different bare frequencies, ω0 = 58.48 ± 0.54 and 60.86 ± 0.27 (Tables S2, S3).
- So below TICDW the HO and VO fits follow different spectral features, which coincide only at high T.
- In HO at 3.5 K the "N3" peak at about 48 cm⁻¹ is the strongest line of the spectrum (Fig. S3a), with Z1* at 55 cm⁻¹ beside it (Table S1). In VO the 45–65 cm⁻¹ region is weak.

Order of magnitude: a Fano interference could shift an apparent peak only by about Γ/|q| ≈ 3.3/8.9 ≈ 0.4 cm⁻¹ at 4 K (Fig. S5a; Fig. 7c), far below 10 cm⁻¹. So the λ ratio compares the temperature evolution of two different features. It does not compare one coupling measured along two directions.

**Literature.** The model's source treats λ as a property of the mode [C-002]. It does not assign λ a direction set by the polarization of the light.

**Alternatives.**
- A CDW-induced mode (folded or amplitude-like) near 48 cm⁻¹ with a large bb tensor element, superposed on or mixing with N3 in HO.
- Unresolved Z1* and Z2* in the fit window.

Nothing in the paper excludes either. Multi-peak fits of HO and VO with a shared N3 frequency are not shown.

**Standard practice.**
- A control in which the same mode, fitted in both geometries, gives the same frequency (P-6).
- Fits with a shared frequency (P-11).
- A direction-resolved probe of coupling: phonon linewidths along b* and c* by inelastic X-ray scattering, or ARPES along k_b and k_c (P-26).

**Strongest reading.** The ~50 cm⁻¹ Raman response evolves through TICDW very differently in the bb and cc channels: strong softening, broadening and intensity growth in bb, and weak changes in cc. That is a polarization-dependent CDW signature. It is not a measured anisotropy of the e-ph coupling.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 7a (48.0 cm⁻¹ at 3.5 K, HO); Fig. S4d (57.9 cm⁻¹ at 3.5 K, VO); Tables S2, S3 (ω0 differ by > 3σ); Fig. S3a; p. 7 (geometry); C-002
- **Would settle it:** the HO and VO 3.5–100 K spectra (30–70 cm⁻¹) fitted with shared mode frequencies, showing whether one N3 mode with polarization-dependent intensity, or two distinct excitations, is present.
- **Summary:** The "same" N3 mode sits at 48.0 (HO) and 57.9 cm⁻¹ (VO) at 3.5 K. The fits follow different features, so the λ ratio does not measure directional e-ph coupling.

### E-07: Coupling anisotropy shows q_CDW along b and explains the HO ZF modes

**Claim (verbatim).** "Thus, stronger coupling strength along the intrachain direction indicates that the 𝒒⃗𝑪𝑫𝑾 in Ta2NiSe7 is mainly composed of a b-axial component and corroborates the pronounced ZF modes observed for HO relative to VO." (p. 10)

**Internal evidence.** q_CDW = (0, 0.483, 0) is known from diffraction (p. 2; [C-001]), so its direction does not need inferring. The inference rests on E-06, which is not established, and on D-04, which concerns Raman selection.

**Literature.** C-001 gives q along b.

**Alternatives.** As for E-06 and D-04.

**Standard practice.** Not applicable.

**Strongest reading.** q_CDW lies along b. That is known independently, and it is consistent with the bb-dominated CDW Raman response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: p. 2; p. 10; C-001
- **Would settle it:** as for E-06.
- **Summary:** The direction of q_CDW is known from diffraction. Inferring it from a λ anisotropy that is not established adds nothing.

### E-08: Consistency with anisotropic transport

**Claim (verbatim).** "This is consistent with the earlier anisotropic transport measurements,[13] where resistivity along both b- and c-axis (ρb and ρc) exhibits a CDW transition at ~ 60 K, while the interchain resistivity ρc undergoes a markedly steeper decrease at TCDW than the interchain ρb." (p. 10)

**Internal evidence.** No anisotropic transport is measured here; resistance is measured along b only (SI p. 2). Both resistivities are called "interchain", so one must be a slip.
- As described, a stronger anomaly in ρc would sit uneasily with weaker coupling along c, and the paper does not explain the "consistency".

**Literature.** [13] could not be opened (ACS). Unverified.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be judged without [13].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 10
- **Would settle it:** reading [13] for the size of the anomaly in ρb and ρc at TCDW.
- **Summary:** It rests on [13], which could not be read. As described, a steeper ρc anomaly is not obviously consistent with weaker c-axis coupling.

### E-09: Anharmonicity enhanced threefold along c

**Claim (verbatim).** "whereas lattice anharmonicity is enhanced by threefold along c-axis." (Abstract)

**Internal evidence.** Ratios δ_VO/δ_HO from Tables S2 and S3:
- N3: 0.29/0.098 = 2.96 ± 1.42.
- N6: 0.54/0.839 = 0.64 ± 0.10, the opposite sign of the effect.
- N14: 1.32. N16: 1.21. N19: 1.31.

Only N3 gives about 3, and with 48% uncertainty. One of the five fitted modes shows the reverse. The HO and VO "N3" traces follow different features below TICDW (E-06). The δ values for N3/N6 and for N14–N19 use different anharmonic forms (E-02, D-07).

**Literature.** None.

**Alternatives.** Parameter correlation in a three-parameter fit (E-03).

**Standard practice.** Report the anisotropy for every mode, with uncertainties (P-4, P-22).

**Strongest reading.** For the N3-labelled feature, the fitted δ is about 3 (± 1.4) times larger in VO. Across the other modes, δ_VO/δ_HO is 0.6–1.3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S2, S3
- **Would settle it:** the δ ratios with uncertainties for all modes, from fits that use one consistent anharmonic form.
- **Summary:** Only N3 gives about 3 (2.96 ± 1.42). N6 gives 0.64 and N14–N19 give 1.2–1.3, so "threefold" is the one mode chosen.

### E-10: Anharmonicity enhanced along the c direction

**Claim (verbatim).** "Notably, the present results reveal enhanced lattice anharmonicity along c-axis, corresponding to the direction of the distorted interchain atomic arrangement" (p. 10)

**Internal evidence.** The anharmonic decay rate of a q ≈ 0 phonon is a property of the phonon. It does not depend on whether the light is polarized along b or c (E-06), so a δ_VO/δ_HO ratio measures no direction.
- The paper's own ratios are mixed: 2.96 (N3), 0.64 (N6), 1.2–1.3 (N14–N19).
- A ratio near 1.3 for N14–N19 would itself be unexpected for one phonon seen in two geometries, which points to systematic differences between the HO and VO measurements, such as spot, heating or fit.

**Literature.** [50] concerns phonon thermal transport in PdX2 monolayers: anisotropy of phonons propagating in different directions, a different quantity (not opened).

**Alternatives.** Differences between spots or measurements in HO and VO. Different features fitted (E-06).

**Standard practice.** Directional anharmonicity needs q-resolved linewidths, or thermal conductivity along each axis (P-26).

**Strongest reading.** None beyond E-09's narrower numerical statement.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-09
- **Basis:** paper: Tables S2, S3; p. 7 (geometry); Fig. 7a against Fig. S4d
- **Would settle it:** a direction-resolved measurement of anharmonic linewidths (IXS along b* and c*), or a demonstration that the HO and VO fits describe one phonon.
- **Summary:** One phonon's anharmonicity does not depend on light polarization. The δ ratios are mixed across modes (0.64–2.96).

### E-11: N3 FWHM maximum at TICDW

**Claim (verbatim).** "The FWHM (Figure 7c) of the N3 mode exhibits a gradual increase and attains a maxima around the TICDW, and further reduces at higher temperatures, which indicates that the N3 mode became unstable in the vicinity of the transition due to CDW modulation." (p. 10)

**Internal evidence.** Fig. 7c: FWHM 3.3 (3.5 K), a 12.0 ± 0.3 cm⁻¹ peak at about 58 K, and 1.9 (300 K). The observation holds. "Became unstable" is not defined.
- Between 3.5 and 60 K the HO feature moves from 48 to 55 cm⁻¹, through the region where Z1* (55 cm⁻¹) sits. The window ends at 60 cm⁻¹ (Fig. S5a). Unresolved overlap would inflate a single-peak width.

**Literature.** None.

**Alternatives.** Overlap with Z1*/Z2*. Critical fluctuations near TICDW. Not separated.

**Standard practice.** Multi-peak fits with the ZF modes included (P-27).

**Strongest reading.** The width of the N3-labelled HO feature peaks sharply near TICDW, a CDW-related anomaly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c; Fig. S5a; Table S1
- **Would settle it:** multi-peak fits of 35–70 cm⁻¹ that include Z1* and Z2*.
- **Summary:** The FWHM peak at about 58 K is shown. "Unstable" is undefined, and overlap with Z1* near 55 cm⁻¹ is not excluded.

### E-12: 1/|q| maximum near TICDW

**Claim (verbatim).** "the 1/|q| (coupling strength) value attains a maxima (~0.6) nearly to the TICDW, indicating a profound increase in e-ph coupling in the system during CDW formatmation" (p. 10)

**Internal evidence.** The q values in Fig. S5a give 1/|q| = 0.45 (60 K), 0.56 (80 K) and 0.59 (100 K). Fig. S5b peaks at 0.57 ± 0.01 at about 100 ± 5 K. The maximum sits at about 1.6 TICDW, not near TICDW. Its size, about 0.6, agrees.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Text should match figure (P-18).

**Strongest reading.** 1/|q| rises from 0.11 (4 K) to about 0.6 at about 100 K and falls to 0.09 at 300 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5a,b
- **Would settle it:** a corrected statement of where the maximum lies, and an explanation of why it is above TICDW.
- **Summary:** Fig. S5b peaks at about 100 K, not at TICDW ~ 61 K.

### E-13: Fano asymmetry as evidence of strong e-ph coupling

**Claim (verbatim).** "Further, the asymmetric Fano line shape of the N3 mode in HO explicitly indicates evidence of strong e-ph coupling." (p. 10)

**Internal evidence.** In Fig. S5a the line shapes are asymmetric, with |q| from 1.7 to 11.1.
- Every panel ends at 60 cm⁻¹, where the data fall to about zero. N4 (63 cm⁻¹; Table S1) and Z2* (66 cm⁻¹) lie just outside the window, and Z1* (55 cm⁻¹) inside it.
- A truncated window and unresolved neighbours can give apparent asymmetry.
- No Fano analysis is shown for VO, so there is no comparison between orientations.
- "Strong" is not quantified. |q| ≥ 1.7 means moderate asymmetry.

**Literature.** [51] (tubulin Fano lineshapes) is an unusual source for the BWF form (not opened).

**Alternatives.** Overlapping peaks. Window truncation. Not excluded.

**Standard practice.** Fit over a window that includes the neighbouring modes, and check the sensitivity of q to the window (P-27, P-11).

**Strongest reading.** The N3-labelled HO feature has a temperature-dependent asymmetric line shape, consistent with coupling to a continuum. Its strength is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5a; Table S1
- **Would settle it:** BWF fits over 30–75 cm⁻¹ that include N4, Z1* and Z2*, with q reported against the window.
- **Summary:** Asymmetry is visible, but the 60 cm⁻¹ window edge and the nearby N4, Z1* and Z2* are not addressed. "Strong" is not quantified.

## Group E summary

- Verdicts: 0 Supported, 6 Partially Supported, 5 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04, E-06, E-09, E-10, E-13
- Registry changes made in this phase: none
