# Group B: LSF-LIPSS formation and carrier density

### B-01: LSF features at 1, 5, 10 wt%

**Check.** Fig. 4(a,b) show clear ripples perpendicular to E; in 4(c) they are faint and at spot edges, as the text says. One field per sample; no FFT period is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Periodic ripples near 0.9 µm are visible in Fig. 4, faintly at 10 wt%.

### B-02: No LIPSS on the undoped film

**Claim (verbatim).** "for the undoped film (inset in Figure 4(d)), LIPSS formation is not observed in the analyzed fluence interval (up to 1000 mJ/cm2)." (Sec. 3.2, Fig. 4d)

**Internal evidence.** One optical micrograph at 614 mJ/cm2 with d = 20 µm and v = 1 m/s; the doped films are shown at 590 mJ/cm2, d = 4 µm, v = 2.5 m/s. The statement about all fluences to 1000 mJ/cm2 is not accompanied by images, and the processing conditions of that series are not stated.

**Literature.** ZnO LIPSS have been reported without deliberate doping [C-003 abstract, 800 nm].

**Alternatives.** At d = 4 µm each point receives a different number of pulses than at d = 20 µm (and v differs), so the absence may depend on dose. At 1 m/s the pulse step is 2 µm against 5 µm. A 0.9 µm ripple is at the limit of an inset with a 50 µm scale bar.

**Standard practice.** The control should match substrate, d, v and fluence relative to threshold, and be imaged by SEM (P-6, P-24).

**Strongest reading.** No ripples are visible in the one undoped image shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d and caption; Sec. 3.2
- **Would settle it:** SEM of undoped films processed with the same d, v and fluence series as the doped films.
- **Summary:** One optical micrograph taken at different scan spacing and speed from the doped films.

### B-03: Weaker ablation at 1 wt% attributed to n and disorder

**Check.** Table 1 gives n = 3.4e19 at 1 wt% and 3.0e19 at 5 wt%, so the "higher free-electron density" cannot distinguish them; against 10 wt% the difference exists but disorder, grain size and Yb content change together.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 4
- **Would settle it:** Films differing in n at fixed structure.
- **Summary:** The compared films differ in n by little and no test separates the causes.

### B-04: Pulse separation quoted as 2 ns

**Claim (verbatim).** "corresponding to the “landing” of the individual pulses (pulse-to-pulse time separation of 2 ns) at a laser scanning speed of 2.5 m/s." (Sec. 3.2)

**Internal evidence.** 1/(500e3 s-1) = 2.0e-6 s = 2 µs, not 2 ns. The spatial step v/f = 2.5 m/s / 500 kHz = 5 µm is correct.

**Literature.** Arithmetic only.

**Alternatives.** Unit slip.

**Standard practice.** P-17.

**Strongest reading.** The pulse separation is 2 µs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 2.2 (500 kHz)
- **Would settle it:** Correct the unit.
- **Summary:** 500 kHz gives 2 µs between pulses.

### B-05: Lower carrier-density limit of about 1e19 cm-3

**Claim (verbatim).** "these features allow establishing a lower limit of free carrier density for the formation LSF-LIPSS of ~ 1019 cm-3" (Sec. 3.2)

**Internal evidence.** The limit is bracketed by 10 wt% (n = 9.3e18, ripples "barely" present) and undoped (8.8e18, none reported). These differ by 6 %, and the 10 wt% film already shows some ripples below the stated limit.

**Literature.** No source gives such a threshold here. The Dufft abstract reports LSF-LIPSS on single-crystalline ZnO, with no doping mentioned, at 800 nm [C-003]; the wavelength and pulse conditions differ and no carrier density is given, so it does not test the number, but it shows that ripples on ZnO as such do not require Yb doping.

**Alternatives.** The two films differ in Yb content (5.9 % against 0), texture, grain size and processing geometry (B-02). Both n values come from rows of Table 1 that fail the Hall identity (A-05). A 6 % difference in seed density cannot plausibly switch the outcome.

**Standard practice.** A threshold needs films spanning n at otherwise fixed properties, on one substrate and one dose (P-8).

**Strongest reading.** Ripples were seen on doped films with tabulated n from 9.3e18 to 3e19 cm-3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 4; Sec. 3.2
- **Would settle it:** A series with n from 1e18 to 1e20 at fixed Yb content and structure (for example by O2 pressure), same laser dose.
- **Summary:** Rests on 9.3e18 against 8.8e18 cm-3, in films that differ in composition, structure and scan conditions.

### B-06: Coherent LSF-LIPSS above 1e19 cm-3

**Claim (verbatim).** "For RT carrier densities ne > 1019 cm-3, coherent propagation of LSF-LIPSS has been successfully achieved upon irradiation with 350 fs laser pulses at 1030 nm at high repetition rate (500 kHz)" (Abstract)

**Internal evidence.** Coherent ripples appear for 5 wt% films on fused silica (Figs. 5c,d, 7) and sapphire (Fig. 8b,c) at v = 2.5 m/s. On soda-lime glass, 1 and 5 wt% films with n about 3e19 show ripples broken by ablation (Figs. 4, 5a,b).

**Literature.** Period about 0.92 µm, 0.9 λ, consistent with LSF-LIPSS.

**Alternatives.** Coherence depends on substrate at the same growth conditions (C-01), so n > 1e19 is not sufficient. Only one composition (5 wt%) is shown coherent.

**Standard practice.** Images cover fields of about 10 to 50 µm; no large-area FFT, diffraction or coherence-length figure supports "large-scale" (P-22).

**Strongest reading.** 5 wt% Yb2O3 films on fused silica and on sapphire show coherent LSF-LIPSS in the imaged fields at 500 kHz and 2.5 m/s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, 7, 8
- **Would settle it:** SEM or optical diffraction over mm areas, for 1 and 10 wt% on silica and sapphire too.
- **Summary:** Shown for 5 wt% films on silica and sapphire in small fields; not on soda-lime glass.

### B-07: Key role of free carrier density demonstrated

**Claim (verbatim).** "As a general conclusion, we have demonstrated the key role of free carrier density in the formation and coherent propagation of LSF-LIPSS." (Sec. 4)

**Internal evidence.** No comparison varies n with everything else fixed. 1 and 5 wt% on glass have nearly equal n and different morphology; 5 wt% films at similar n differ between glass and silica; 10 wt% and undoped films have nearly equal n and different outcome. Coherent ripples are shown for 5 wt% films on silica at about 3e19 (Fig. 5c, grown at 2e-2 mbar) and in the optimized films grown at 7e-3 mbar (Figs. 7, 8; Table 2 gives 1.9e20 for this composition on glass). The paper reports no thresholds and draws no comparison in n between these two sets, so the roughly six-fold change in n (glass values) is not used as a test. The strongest reply is that the low-pressure film on silica is ablated down to the substrate at 471 mJ/cm2 (Fig. 7a), a lower fluence than the 618 mJ/cm2 of the 2e-2 mbar film (Fig. 5c), which would fit easier energy coupling at higher n; but this compares single images at different fluences of films that also differ in oxygen stoichiometry and structure.

**Literature.** The cited Dufft study explains the HSF-LIPSS on single-crystalline ZnO by photoexcitation changing transient optical properties [C-003, abstract], in which the carriers that matter are laser-generated.

**Alternatives.** Doping changes Yb content, texture, grain size and defects together with n. The undoped control differs in scan conditions (B-02). An avalanche seeded at 9e18 or 3e19 cm-3 differs by about ln 3.4 = 1.2 e-foldings, a modest change (hypothesis).

**Standard practice.** A causal role needs n varied independently, matched dose relative to each threshold, and measured thresholds (P-8, P-24).

**Strongest reading.** Some Yb-doped films form LSF-LIPSS where the one undoped film shown does not. That is an effect of doping as a whole, not a demonstrated effect of carrier density.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5; Tables 1, 2; C-003
- **Would settle it:** Threshold and coherence maps against n at fixed Yb content (O2-pressure series) on one substrate, plus an undoped film with high n.
- **Summary:** Carrier density is never varied with other film properties and processing held fixed.

### B-08: Low n at 10 wt% causes homogeneous melting

**Claim (verbatim).** "the diminution of the free carrier density below 1019 cm-3 hampers the formation of LIPSS inducing a relatively homogenous melting and sublimation process." (Sec. 3.2)

**Internal evidence.** Fig. 4(c) shows molten areas with faint ripples at 10 wt%.

**Literature.** None cited.

**Alternatives.** The 10 wt% film also has the highest Yb content, smallest grains and a different texture, and its n is from an inconsistent Table 1 row. Each could change melting and ripple formation.

**Standard practice.** P-8.

**Strongest reading.** The 10 wt% film forms faint ripples and melts broadly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Table 1
- **Would settle it:** Same as B-05.
- **Summary:** Composition, grains and texture change together with carrier density.

### B-09: High rate, speed and n near 1e20 enable LSF-LIPSS

**Claim (verbatim).** "the use of a high repetition rate, a high scanning speed and, more importantly, the presence of an initial carrier density close to 1020 cm-3 … enables the formation of LSF-LIPSS." (Sec. 3.2)

**Internal evidence.** Repetition rate is fixed at 500 kHz in all processing shown. Speed is varied only for the undoped film. Coherent ripples appear both at about 3e19 (Fig. 5c) and in the optimized films of Figs. 7 and 8 (about 1.9e20 on glass), so a density near 1e20 is not shown to be needed.

**Literature.** Dufft et al. used 800 nm (abstract) [C-003]; a comparison across laboratories and wavelengths cannot isolate three factors at once.

**Alternatives.** Longer wavelength alone lengthens the period and shifts the transient optical response.

**Standard practice.** Each factor needs to be varied (P-8).

**Strongest reading.** LSF-LIPSS form under the single parameter set used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; C-003
- **Would settle it:** Vary repetition rate and speed at fixed dose, and n at fixed structure.
- **Summary:** Repetition rate is never varied, and coherence is also seen at about 3e19 cm-3.

### B-10: 1e20 cm-3 close to metallic at 1030 nm

**Claim (verbatim).** "an initial carrier density close to 1020 cm-3 (thus close to the point where the material will show a metallic behavior at 1030 nm)" (Sec. 3.2)

**Internal evidence.** The optimized 10 wt% film has 3.55e20 cm-3 (measured on soda-lime glass, Table 2), above the value named, and the film of the same target and pressure on fused silica transmits about 76 % at 1030 nm (Fig. 6); it is not metallic there. The remark is a parenthesis in Sec. 3.2; the abstract and Sec. 4 state their density condition (above 1e19 cm-3) without it, so removing it changes no conclusion.

**Literature.** Drude estimate (calculation; m* and ε∞ assumed): Re ε = 0 at n = ε∞ ε0 m* ω²/q². With ω = 1.83e15 s-1 (1030 nm), m0 = 9.11e-31 kg, ε0 = 8.85e-12 F/m, q = 1.60e-19 C, the value for a free mass and ε∞ = 1 is 1.05e21 cm-3; times ε∞ m*/m0. For ε∞ = 3.5–4 and m* = 0.24–0.35 m0 it is 0.9e21 to 1.5e21 cm-3, about ten times 1e20.

**Alternatives.** Laser excitation can raise n to that range during the pulse; the claim is about the initial density.

**Standard practice.** P-17.

**Strongest reading.** At 1e20 cm-3 free carriers give noticeable NIR absorption but the film stays dielectric at 1030 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6 (10 wt%, 3.55e20 cm-3, about 76 % at 1030 nm)
- **Would settle it:** Ellipsometry giving ε(1030 nm) of the films.
- **Summary:** A Drude estimate puts metallic response at 1030 nm near 1e21 cm-3, and a 3.55e20 film transmits 76 %.

### B-11: Perfect consistency with Dufft and Feng

**Claim (verbatim).** "Our observations are perfectly consistent with the work by Dufft [50] and with the more recent work by Feng and coworkers [52]." (Sec. 3.2)

**Internal evidence.** No quantitative comparison is given.

**Literature.** The Dufft abstract reports LSFL of 630–730 nm at 800 nm, near the wavelength [C-003]; 0.92 µm at 1030 nm is similarly near the wavelength. Its full text and Feng et al. [C-007] were not opened.

**Alternatives.** Agreement in period scale is expected from Sipe-type theory and does not test a role of initial doping.

**Standard practice.** P-14.

**Strongest reading.** The LSF period is of the same relative size as in the Dufft abstract.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-007
- **Would settle it:** A table of periods and fluence regimes side by side.
- **Summary:** Periods are similar in relative size; only an abstract was read for one source.

### B-12: Earlier ZnO work mainly saw HSF-LIPSS

**Claim (verbatim).** "in most of the early studies on LIPSS formation in ZnO under ultrashort laser pulses, mainly high spatial frequency (HSF) LIPSS are observed." (Sec. 3.2)

**Internal evidence.** Cited works only.

**Literature.** The Dufft abstract reports both LSFL and HSFL [C-003]; the other cited studies were not opened, so "mainly" cannot be judged.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** HSF-LIPSS have been reported in ZnO.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** Read [46]–[49] and [6].
- **Summary:** Most cited studies were not opened.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 5 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05, B-07
- Registry changes made in this phase: none
