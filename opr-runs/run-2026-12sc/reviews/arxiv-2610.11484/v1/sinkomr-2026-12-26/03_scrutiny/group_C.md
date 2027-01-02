# Group C scrutiny

### C-01: rings come from intra-pocket scattering at M

**Claim (verbatim).** "The ring-like scattering wave vectors observed in these FFT maps originate from intra-pocket scattering within the electron-like band centered at the M point" (Sec. 2.2; Fig. 2(a)-(d))

**Internal evidence.** Ring-like FFT features disperse electron-like with q near 0.4 to 0.55 Å⁻¹ (Fig. 2(d)), matching 2kF of a pocket with kF about 0.23 Å⁻¹.

**Literature.** Ring scattering within the M electron pockets is the established reading of QPI on this material [C-004].

**Alternatives.** Inter-pocket scattering would appear near other wave vectors; the size and dispersion fit the intra-pocket assignment.

**Standard practice.** Standard analysis (P-4).

**Strongest reading.** As stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)-(d); C-004
- **Summary:** Size and dispersion match the known electron pocket.

### C-02: parabolic fits give band bottom and mass

**Claim (verbatim).** "Parabolic fitting of the extracted QPI dispersions allows us to determine the band bottom and effective mass of the electron-like pocket at the M-point (figure 2(f) and figure S9)." (Sec. 2.2; Fig. 2(e), (f))

**Internal evidence.** Fits of E = ħ²k²/2m* + E0 to points between ±30 meV (Fig. 2(e)). Points start at |E| = 6 meV at 0.4 K, so much of the window lies within gaps of up to 21 meV, where the dispersion is Bogoliubov, E² = ε² + Δ², not ε. E0 (−65 to −88 meV) is an extrapolation two to three times beyond the window. No error bars. Fig. S9 shows that widening the window to −46.5 to 30 mV changes the results, most at high current.

**Literature.** Parabolic electron bands at M are established; no cited work validates a normal-state fit on in-gap data.

**Alternatives.** Gap-induced bending of the in-gap dispersion, whose size changes with current, would change fitted E0 and m* with no normal-state change.

**Standard practice.** Fit window outside the gap, uncertainties and window sensitivity are normally reported (P-2, P-4, P-6).

**Strongest reading.** The extraction gives effective parameters with a systematic bias of unknown size; kF is comparatively robust.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)-(f); fig. S9
- **Would settle it:** Refit using only |E| well above Δ2, or with the Bogoliubov form, with uncertainties.
- **Summary:** Normal-state fit includes in-gap points, has no errors and depends on the window.

### C-03: band bottom and mass show a transition near I4

**Claim (verbatim).** "Both parameters exhibit a clear transition near current I4: the band bottom shifts downward while the effective mass decreases" (Sec. 2.2; Fig. 2(f))

**Internal evidence.** Fig. 2(f) shows E0 stepping from −75.5 to −83.5 meV between 4 and 4.5 nA and m* from 2.65 to 2.42. In fig. S9 with the wider window the E0 step is gone (about −78 to −79.5 meV); the trend only steepens above about 3.5 nA (roughly 10 to 27 meV per decade, read from the plot).

**Literature.** Not reported elsewhere.

**Alternatives.** An abrupt step that depends on the fit window is what a fitting systematic produces. E0 and m* are anticorrelated in a fit at nearly fixed kF, so the two panels are not independent confirmations.

**Standard practice.** Error bars and window robustness (P-2, P-4, P-7).

**Strongest reading.** E0 decreases and m* falls with current, more steeply at high current; an abrupt transition is not robust.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f); fig. S9
- **Would settle it:** The step with error bars surviving an above-gap fit window.
- **Summary:** The sharp step disappears when the fit window changes.

### C-04: mass drop is a local dxy pull-down by dz2

**Claim (verbatim).** "the observed reduction in effective mass only reflects a local effect, namely, the “pulling down” of the electron-like dxy band near EF via its hybridization with the upward-shifted dz2 band." (Sec. 2.2)

**Internal evidence.** No measurement shows the pull-down, its locality or the dxy character of the fitted pocket. Fig. 1(d) is stated to be schematic, and Sec. 2.2 says the momentum resolution does not fix the band positions.

**Literature.** No source supplies this.

**Alternatives.** A uniform strain-induced renormalization, a fit artefact from the growing gap (C-02), or field-induced change would give the same numbers.

**Standard practice.** A spatially local, orbital-specific effect needs a spatially resolved or orbital-selective measurement or a calculation of it (P-5, P-11).

**Strongest reading.** The fitted mass falls at high current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02, C-03
- **Basis:** paper: Sec. 2.2; Fig. 2(e), (f)
- **Would settle it:** Calculation or measurement showing the dxy-derived electron band shifts through coupling with dz2.
- **Summary:** Mechanism asserted without any observation that selects it.

### C-05: constant kF means constant doping

**Claim (verbatim).** "The nearly identical normal-state kF extracted from the fitting curves across all 11 currents (figure 2(e) and Supplementary Material Note II) indicates that the doping concentration remains unchanged." (Sec. 2.2)

**Internal evidence.** Fig. 2(e) curves cross EF together; computing kF from the plotted E0 and m* gives 0.228 and 0.232 Å⁻¹ at the two ends. YSR oscillation periods are also unchanged (fig. S10).

**Literature.** Luttinger counting ties pocket area to carrier density.

**Alternatives.** Only one direction in k is measured and the pocket is elliptical; compensating shape change is possible but contrived. A change below the unquoted uncertainty is allowed: a 2% change in kF is about 4% in density.

**Standard practice.** An uncertainty on kF would bound the doping change (P-2); YSR gives an independent check (P-3).

**Strongest reading.** Doping is unchanged within a few percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e); fig. S10; Supplementary Note II
- **Summary:** Two methods give a constant kF.

### C-06: band reconstruction is therefore the primary cause

**Claim (verbatim).** "This confirms that band reconstruction is the primary cause of the gap enhancement." (Sec. 2.2)

**Internal evidence.** The only support is that doping is unchanged.

**Literature.** [26] attributes the gap increase partly to enhanced correlations, not only reconstruction [C-002]; the paper's own Sec. 3 assigns the first stage mainly to correlations.

**Alternatives.** Strain-enhanced correlations or nematic/stripe fluctuations, field effects, and changed coupling to the substrate phonon all leave kF unchanged.

**Standard practice.** Excluding one alternative does not establish another (P-5).

**Strongest reading.** Carrier doping is unlikely to be the cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Sec. 2.2; Sec. 3; C-002
- **Would settle it:** Controls excluding correlation, field and interface-coupling changes.
- **Summary:** Ruling out doping does not select band reconstruction.

### C-07: dxy hole band disappears at I3

**Claim (verbatim).** "The hole-like dxy band, visible around -70 meV at lower currents (e.g., I2), disappears once the dz2 band merges with the dxz/yz band top at I3 (figure 2(g))" (Sec. 2.2; Fig. 2(g))

**Internal evidence.** Fig. 2(g) compares FFT cuts at I2 and I3. Neither panel shows a resolvable dispersing ridge along the drawn blue curve; the region near −70 meV is dominated by a saturated q ≈ 0 blob in both. The blob and its side streaks are broader in q at I2 than at I3, but neither panel shows a ridge along the curve.

**Literature.** Not reported elsewhere.

**Alternatives.** Contrast, set-point normalization or noise differences between two maps.

**Standard practice.** A disappearance claim needs the feature visible first, then line cuts showing its loss above noise (P-4, P-7).

**Strongest reading.** Intensity near −70 meV narrows in q between I2 and I3; the loss of a particular hole band cannot be read from the panels shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(g)
- **Would settle it:** Momentum distribution curves at both currents showing the hole band at I2 and its absence at I3.
- **Summary:** No dispersing band is visible in either panel.

### C-08: hybridization and enhanced gap are visualized by QPI

**Claim (verbatim).** "We visualize the novel evidence of this band hybridization and resulting enhanced superconducting gap through quasiparticle interference imaging" (Abstract; Sec. 4)

**Internal evidence.** The momentum-space evidence offered for hybridization is the change in E0 and m* (Fig. 2(f)), a parameter of the M pocket, and the loss of a band (Fig. 2(g)). Neither shows two bands mixing. The paper itself says the schematic does not resolve the hybridization because of limited momentum resolution (Sec. 2.1). The gap part rests on the BQPI of Fig. 3, judged under D-02.

**Literature.** [26] had no momentum-space evidence [C-002], so this would be new.

**Alternatives.** As under C-02, C-03 and C-07: fit systematics and contrast differences.

**Standard practice.** Visualizing hybridization would mean resolving the mixed dispersions near the crossing at Γ (P-5, P-11).

**Strongest reading.** Normal-state QPI shows an M electron pocket whose fitted parameters drift with current.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-02, D-02
- **Basis:** paper: Fig. 2(e)-(g); Sec. 2.1; fig. S9
- **Would settle it:** QPI or ARPES resolving an anticrossing between the dz2 and dxz/yz or dxy dispersions.
- **Summary:** No QPI panel shows bands hybridizing.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-07, C-08
- Registry changes made in this phase: none
