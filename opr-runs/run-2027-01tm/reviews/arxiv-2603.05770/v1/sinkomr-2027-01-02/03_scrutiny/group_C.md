# Group C: Gated devices and Curie temperature

### C-01: Electron-type devices, mobility

**Check.** μ = 1/(n e ρxx): S6-F 1/(5.1e16 m^-2 x 1.6e-19 x 2770) gives 440 cm²/Vs; S5-F 1/(1.44e17 x 1.6e-19 x 1650) = 260 cm²/Vs. Order of magnitude right; S5-F is half the quoted value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Fig. 4(b)
- **Would settle it:** The mobility calculation with inputs.
- **Summary:** The paper's numbers give about 440 and 260 cm2/Vs.

### C-02: CNP at -4 V

**Claim (verbatim).** "we thus identify Vg ∼ −4 V as the condition that positions the chemical potential at the CNP of the In1−x Mnx As/Cd3 As2 heterostructure." (p. 9)

**Internal evidence.** Both ρxx curves peak near -4 V and fall by only 1-3% beyond it. Estimate of the gate capacitance: C/e = ε0 εr/(d e) with εr = 7-9 (assumed for Al2O3) and d = 30 nm gives 1.3-1.7e12 cm^-2/V, so 4 V removes about 5-7e12 cm^-2. S6-F (5.1e12) can be depleted; S5-F (1.44e13) cannot. These densities are single-carrier values, which the paper says it cannot trust for the unpatterned S4 and S5 (p. 7), so the S5-F figure is itself uncertain.

**Literature.** The authors' earlier preprint also reports a resistance maximum at -4 V in similar devices [C-004].

**Alternatives.** Gate screening or saturation by interface traps, or a second conducting channel, can produce a flat maximum without neutrality.

**Standard practice.** Hall coefficient sign on both sides of the maximum.

**Strongest reading.** ρxx is maximal near -4 V in both devices; neutrality is plausible for S6-F and not shown for either.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); paper: Table 1
- **Would settle it:** Hall resistance slope versus Vg through and below -4 V.
- **Summary:** A resistance maximum is seen, but no sign change, and S5-F has too many electrons to be neutral at -4 V.

### C-03: AHE resistance falls with positive gate

**Check.** Half-amplitudes at 6 K: S5-F 4.25, 3.1, 2.05, 1.2, 1.05 Ω from -8 to 8 V; S6-F 20.5, 20, 8, 5, 4.5 Ω from -6 to 6 V. The trend holds (S6-F saturates below -3 V). The text cites Fig. 3(c,d) for Fig. 4(c,d), and calls negative-gate states hole doped without Hall evidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d)
- **Summary:** The loops show the stated trend in anomalous Hall resistance.

### C-04: AHE almost quenched in S6-F

**Claim (verbatim).** "Note that the AHE is almost quenched at large positive Vg in SF-6." (p. 9)

**Internal evidence.** ρxy half-amplitude falls from 20.5 Ω (-6 V) to 4.5 Ω (6 V). A hysteretic loop remains at 3 and 6 V. ρxx falls from 3890 to 2230 Ω over the same range, so ρxy/ρxx² goes from 1.4e-6 to 0.9e-6 S, a factor 1.5 (ρxx from 2 K data).

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** Lower sheet resistance of the Cd3As2 channel alone reduces the measured ρxy (see E-03).

**Standard practice.** Quote σxy and remanence alongside ρxy.

**Strongest reading.** The anomalous Hall resistance is strongly reduced at positive gate; the ferromagnetic signal is not absent. As a statement about the Hall resistance, "almost quenched" (p. 9) is close to Fig. 4(d); the quenching of ferromagnetic order is judged in C-09, so this needs a wording caveat only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b,d)
- **Would settle it:** σxy(H) and magnetometry at each gate voltage.
- **Summary:** The resistance signal falls about 4.5-fold but hysteresis persists and σxy changes far less.

### C-05: TC from Arrott plots

**Claim (verbatim).** "we measure temperature-dependent magnetotransport to extract TC in devices S5-F and S6-F using the well-established Arrott plot method [32]." (p. 9)

**Internal evidence.** In an Arrott analysis the high-field isotherm is extrapolated to zero field term; its intercept on the M² axis changes sign at TC. In Fig. 4(e) every curve, including 12 K (ρyx² ≈ 9 Ω²), levels off at a positive value, and several fall with increasing H/ρyx. Read literally this puts TC above 12 K, whereas Fig. 4(f) gives S5-F 9-11 K. The extraction rule, fit window and any ρxx correction are not given. Fig. 4(e) is at Vg = -5 V, which is not among the S5-F points of Fig. 4(f). ρyx at 6 K is about 7 Ω, roughly twice the Fig. 4(c) half-amplitude near that voltage. A 7 K entry in the legend has no distinguishable curve. Fitting the steep low-field part instead does not rescue the values: by eye it gives negative intercepts already at 4-6 K, so neither choice of window yields 9-11 K.

**Literature.** The method is Arrott's criterion on magnetization isotherms [C-014]. The cited multilayer paper's abstract does not mention it [C-012].

**Alternatives.** Isotherms restricted to 0.2 T may be dominated by rotation and domain processes; disorder and several magnetic components bend them. The authors' preprint on similar devices reports an excess Hall signal at low temperature, which it attributes to a topological Hall effect after fitting and disfavouring two anomalous Hall components [C-004].

**Standard practice.** Isotherms with positive-slope high-field fits and intercepts versus T for each device and voltage, or independent ρxy(T) remanence onset or magnetometry.

**Strongest reading.** Anomalous Hall signals shrink with temperature; the TC values themselves cannot be reproduced from what is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(e); C-014
- **Would settle it:** All isotherms to higher field with the fits, and remanent ρxy(T) at each Vg.
- **Summary:** The one Arrott plot shown does not yield a Curie temperature and no S6-F data are shown.

### C-06: TC tuned with about 10 V

**Claim (verbatim).** "the ferromagnetic Curie temperature (TC ) can be efficiently tuned using a modest gate voltage of ∼ 10 V" (Abstract, p. 2)

**Internal evidence.** Fig. 4(f) gives S6-F TC falling from 12 K at V - VCNP = 0 to 5 K at 4 V (Vg = 0 if VCNP = -4 V). Yet Fig. 4(d) shows an open loop at 6 K at Vg = 0, 3 and 6 V. The remanence/saturation ratio, read from the raster (±0.05), is about 0.29, 0.29, 0.31, 0.3 and 0.17 from -6 to 6 V. A film with TC of 5 K or lower should not keep at 6 K nearly the remanence it has where TC is said to be 11-12 K. S5-F changes by 2 K at most, with ±1 K bars. The Arrott analysis is judged in C-05.

**Literature.** Gate control of TC in III-Mn-V layers is established [C-001; C-002; C-003], so the effect is plausible.

**Alternatives.** The gate may change the anomalous Hall resistance through ρxx with little change in magnetic order (E-03). Disorder could leave blocked clusters above TC, which would also mean a single TC is not the right description.

**Standard practice.** Arrott data for the device that carries the claim, repeat sweeps, and an independent TC estimate (P-8, P-10).

**Strongest reading.** The anomalous Hall resistance and loops depend on gate voltage; a shift of TC, and its size, are not demonstrated.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,e,f)
- **Would settle it:** Remanent ρxy versus T at several Vg in S6-F, through the disappearance of hysteresis.
- **Summary:** The TC values rest on an unshown or inconclusive analysis and conflict with the 6 K loops.

### C-07: Sharp enhancement at CNP in S6-F

**Check.** S6-F points: 11 K at -1 V, then 12, 9, 7, 6, 5 K at 0-4 V. The plotted range is 7 K. On the negative side there is one point, 1 K below the maximum, with ±1 K bars, so a peak (as against saturation) is not resolved. The values depend on C-05.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4(f)
- **Would settle it:** Points below VCNP down to Vg = -6 V or lower, with validated TC.
- **Summary:** One point lies below the CNP and differs from the peak by one temperature step.

### C-08: S5-F nearly constant

**Check.** Seven of the nine values are 9 K and two are 11 K; the rise to 11 K at V - VCNP = -2 and 0 V equals the sum of the half-widths of the ±1 K bars. Near-constancy is what is plotted; the absolute values depend on C-05.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4(f)
- **Would settle it:** Repeat extraction with smaller temperature steps.
- **Summary:** The plotted values are flat except a 2 K rise comparable with the error bars.

### C-09: Quenched to 12 K across gate range

**Claim (verbatim).** "using a modest variation in gate voltage (−6 V ≤ Vg ≤ +6 V), corresponding to a maximum electric field of about 1 MV/cm, we control TC from completely quenched FM order to a maximum value of about 12 K." (Introduction, p. 3 (abstract: tuning vanishes at positive gate))

**Internal evidence.** No plotted TC is zero: the minimum is 5 ± 1 K at Vg = 0, and S6-F has no TC point above Vg = 0 although loops were taken to +6 V. Fig. 4(d) shows hysteresis at 6 K at +3 and +6 V, so ferromagnetic order is present there. The abstract's statement that tuning vanishes at positive gate matches only the flat S5-F values, which are 9 K, not quenched.

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** A remaining loop from a few blocked regions would still be magnetic order; nothing shows it is absent. Read as 'tuning vanishes', the abstract could mean the flat S5-F curve, but that is the device the paper presents as screening-limited, not a quenching design.

**Standard practice.** A Hall or magnetometry measurement showing no remanence down to base temperature.

**Strongest reading.** The anomalous Hall signal is weakened at positive gate; 12 K is the largest plotted value. Neither is a form of quenched ferromagnetic order, so the switching claim does not stand.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(d); paper: Fig. 4(f)
- **Would settle it:** Loops at 2 K for Vg = 3 to 6 V and TC points there.
- **Summary:** Hysteresis at 6 K persists at +6 V, and the lowest plotted TC is 5 K.

### C-10: Field of 1 MV/cm

**Check.** E = V/d: 6 V / 30e-7 cm = 2.0 MV/cm at either end and 4.0 MV/cm peak to peak. The methods give a 30 nm Al2O3 spacer. A field inside the semiconductor would be smaller by the permittivity ratio (about 1.2 MV/cm at 6 V for permittivities of 9 and 15, both assumed), which may be what was meant, but no such definition or permittivity is given. This number enters C-11.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods, p. 12
- **Would settle it:** The stated field definition, or the corrected value.
- **Summary:** 6 V across 30 nm is 2 MV/cm, and the 12 V span is 4 MV/cm.

### C-11: Sensitivity 10 K per MV/cm

**Claim (verbatim).** "corresponding to a sensitivity to electric field (E) of ∆TC /∆E ∼ 10 K/MV/cm)" (Abstract, p. 2)

**Internal evidence.** With 30 nm Al2O3, 1 V is 0.33 MV/cm. The largest plotted change, 12 to 5 K over 4 V (1.33 MV/cm), gives 5.3 K/(MV/cm) (3.8-6.8 with ±1 K on each end). The steepest single step, 12 to 9 K between V - VCNP = 0 and 1 V, gives 9, but with ±1 K on each point it lies anywhere from 3 to 15. Over the full 12 V span (4 MV/cm) the figure is 1.8; with the quoted 10 V (3.3 MV/cm), 2.1. No uncertainty or voltage interval is given.

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** A field defined inside the semiconductor would raise the number; none is stated.

**Standard practice.** State dielectric thickness, permittivity and the voltage interval used.

**Strongest reading.** About 10 K per MV/cm matches only the steepest 1 V step, one temperature step high on each side; the sensitivity over the gate range the abstract refers to is a few K per MV/cm. Because the TC values are not established (C-06), no narrower figure stands.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f); paper: Methods, p. 12
- **Would settle it:** Validated TC(Vg) and a stated field conversion.
- **Summary:** Only one 1 V step reaches about 10 K per MV/cm; over the gate range it is 2 to 5, on TC values not established.

### C-12: Saturates near CNP

**Claim (verbatim).** "The voltage tuning of TC saturates near the charge neutrality point of Cd3 As2" (Abstract, p. 2)

**Internal evidence.** S6-F has points at Vg = -5 V (11 K) and -4 V (12 K) and none further negative; S5-F shows a bump, returning to 9 K at -8 V. Neither is a plateau beginning at neutrality. The CNP is that of the bilayer (C-02), not of Cd3As2 alone.

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** The anomalous Hall resistance of S6-F does level off between -3 and -6 V, as ρxx does; that is a different quantity.

**Standard practice.** Several points on the hole side of neutrality.

**Strongest reading.** No statement about saturation of TC follows from the plotted points.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(f)
- **Would settle it:** S6-F TC from VCNP down to the gate limit.
- **Summary:** The S6-F curve peaks at one point with a single point beyond; no saturation plateau is measured.

### C-13: Screening explains the two devices

**Check.** S5-F has 2.8 times the sheet density of S6-F, so screening is reasonable as a hypothesis. InMnAs is 17 against 12 nm, and Fig. 2 argues that thickness controls tunability. No depletion width is measured or modelled for either device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Devices differing in one variable only, or C-V depletion data.
- **Summary:** The devices also differ in InMnAs thickness, the design variable, and no test separates them.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
