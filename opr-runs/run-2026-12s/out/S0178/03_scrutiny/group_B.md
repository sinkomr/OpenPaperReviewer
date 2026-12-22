# Phase 3: Group B, Longitudinal magnetoresistance and its angle dependence

### B-01: Negative longitudinal MR

**Claim (verbatim).** "Under this configuration, all CGeSn devices exhibit pronounced NLMR, whereas the reference sample (C0) maintains a conventional positive magnetoresistance over the entire field range" (Results, p. 6)

**Internal evidence.** Fig. 2(a): MR peaks near 2.5 to 3.5 T then falls to about -0.35 (C6), -1.4 (C12) and -1.55 % (C18) at 9 T. Measured from the low-field maximum the fall is about 1.3 to 1.9 %. NTT and RIKEN devices show it too (Fig. S5).

**Literature.** A negative MR in a GeSn strip was reported earlier [C-006].

**Alternatives.** Current jetting is unlikely at these mobilities (E-02). The observation itself does not depend on its cause.

**Standard practice.** Several devices are shown for the carbon films (P-11). Only one C0 device is shown.

**Strongest reading.** As written. "Pronounced" refers to an effect of order 1 % at 9 T and 5 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Fig. S5
- **Summary:** At 5 K and B parallel to I the carbon films turn to decreasing resistance at high field while C0 rises by about 21 %.

### B-02: Reproduction across devices

**Claim (verbatim).** "Core aspects of which were reproduced across multiple Hall bar devices (Fig. S5(a,b)) fabricated from isolated regions of the source wafers and independently verified in three laboratories" (Results, p. 6)

**Internal evidence.** Fig. S5 shows five further devices. Only B ∥ I magnetoresistance is shown; no planar Hall or angle data. NTT C18 devices peak near +1 % against +0.3 % for the main device; RIKEN devices reach about -5 to -10 % at 13.5 T and 1.5 K.

**Literature.** none needed

**Alternatives.** Device size and temperature, which the SI says it cannot separate.

**Standard practice.** Planar data from a second device would be normal (P-11).

**Strongest reading.** Negative longitudinal MR is reproduced qualitatively in devices from two further laboratories.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5, SI-5
- **Would settle it:** Planar angular data from at least one independently fabricated device.
- **Summary:** Negative MR recurs in NTT and RIKEN devices, but no other aspect is reproduced and amplitudes differ severalfold.

### B-03: Fit quality

**Check.** The gray curves in Fig. 2(a,c) track the data of C6, C12 and C18, with small departures near 9 T. A good fit of a multi-parameter form with a B² term does not identify the origin of that term.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,c)
- **Summary:** The plotted fits follow the carbon-film data closely over ±9 T.

### B-04: Two WAL models agree

**Claim (verbatim).** "The Lu-Shen formalism corresponds to the strong spin orbit coupling limit of this more general description, and both approaches yield consistent values for the extracted transport parameters." (Results, p. 6)

**Internal evidence.** Fig. S3(a): the phase coherence lengths differ by about a factor of two for every film and angle. Fig. S3(b): C_W agrees to about 0.02 to 0.04 T^-2 Ω^-1 cm^-1 (about 25 % for C6 at 0°). SI-2 attributes the l_φ difference to the fit range.

**Literature.** Nakamura et al. [C-018] is the source of the 3D form.

**Alternatives.** Fit-range dependence, as SI-2 says.

**Standard practice.** Fit ranges should be stated (P-6).

**Strongest reading.** C_W, sign and trend, agrees between models; l_φ does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3(a)
- **Would settle it:** Both models fitted over the same stated field range.
- **Summary:** Fig. S3(a) gives l_φ of 26 to 35 nm from the 3D model against 14 to 17 nm from Lu-Shen, a factor of about two.

### B-05: C_W increases with carbon

**Claim (verbatim).** "for magnetic fields applied parallel to the current, the extracted value of CW , increases monotonically with carbon incorporation (Fig. 2(d)), providing a quantitative link between NLMR and alloy composition." (Results, p. 7)

**Internal evidence.** Fig. 2(d): 0.08, 0.23, 0.24 T^-2 Ω^-1 cm^-1; no uncertainties, C12 and C18 differ by 0.01. C_W is an absolute conductivity coefficient, and σ0 itself rises with doping. Recomputed C_W/σ0 with ρ0 from Fig. 3(e,f) (C6 σ0 = 1/3698e-6 = 270, C12 = 561 S/cm): 3.0e-4 and 4.1e-4 T^-2. With ρ = R0·w·t/L from Fig. S1(d) (w/L = 140/250, t from Table 1): σ0 = 256, 640, 738 S/cm for C6, C12, C18 and C_W/σ0 = 3.1e-4, 3.6e-4, 3.3e-4 T^-2.

**Literature.** none needed

**Reply from the paper.** The increase is literal, and the net negative MR at 9 T also grows (-0.35, -1.4, -1.55 %). From the low-field maximum the fall is about 1.3, 1.9, 1.9 %: larger above C6, then flat; this net value mixes in the interference term.

**Alternatives.** Higher conductivity from heavier doping scales every magnetoconductance term. Not excluded.

**Standard practice.** Normalize by σ0, give fit uncertainties (P-2).

**Strongest reading.** The absolute coefficient is larger in C12 and C18 than in C6; the relative field-induced enhancement changes little and not monotonically.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. 3(e,f), Fig. S1(d)
- **Would settle it:** C_W/σ0 with fit uncertainties for several devices per composition.
- **Summary:** Absolute C_W is 0.08, 0.23, 0.24, but divided by zero-field conductivity it is roughly flat and not monotonic.

### B-06: C_W comparable to topological semimetals

**Claim (verbatim).** "Importantly, the magnitude of CW is comparable to that reported for established topological semimetals [35, 36, 40, 41], with the additional benefit of composition tunability in CGeSn alloys." (Results, p. 7)

**Internal evidence.** No numbers are quoted from the cited works. The paper gives C_W in T^-2 Ω^-1 cm^-1. Its relative size is C_W/σ0 = 3e-4 to 4e-4 T^-2 (B-05).

**Literature.** Lv et al. (ref. 41) report C_W = 0.030 and 0.051 T^-2 [C-004], a relative coefficient about 100 times larger. Wang et al. (ref. 35) report C_W in T^-2 Ω^-1 (sheet units, order 1e-6 to 1e-7) [C-005]; C6 to C18 multiplied by a 300 nm thickness give about 2e-6 to 7e-6 T^-2 Ω^-1, a similar order. Ref. 36 (abstract only) and ref. 40 (no C_W value located) were not compared.

**Alternatives.** none needed

**Standard practice.** A table of values converted to one definition (P-9).

**Strongest reading.** The sheet value is of the order reported for thin WTe2; in relative terms it is far below ref. 41.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); C-004; C-005
- **Would settle it:** A table of C_W/σ0 (or MR at a stated field) for CGeSn and each cited material.
- **Summary:** Cited coefficients have different definitions and units; ref. 41 gives 0.030 to 0.051 T^-2, about 100 times the relative value here.

### B-07: Angular crossover

**Check.** Fig. 2(e) shows it for C12; Fig. 2(f) shows the same crossover in C_W for C6 and C18.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(e,f)
- **Summary:** C12 curves and fitted coefficients for all three carbon films change continuously with tilt.

### B-08: Coherence length isotropic

**Check.** l_φ stays within 14 to 18 nm (Lu-Shen) with no systematic angle dependence. The absolute value is model dependent (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f), Fig. S3(a)
- **Summary:** Both fit models give angle-independent l_φ, although they disagree on its value.

### B-09: Sign-change angle shows role of carbon

**Claim (verbatim).** "The angle at which this sign change occurs increases monotonically with carbon concentration, emphasizing the role of carbon in enabling and strengthening the conductivity enhanced transport." (Results, p. 7)

**Internal evidence.** Zero crossings read from Fig. 2(f): about 22°, 40°, 43°. A two-term form C∥cos²θ + C⊥sin²θ gives tan²θ_c = C∥/|C⊥|: 26°, 41°, 43° from the fitted end values, close to the read values. |C⊥| falls from 0.33 to 0.27 while mobility falls from about 500 to 120 cm²/Vs.

Relative to zero-field conductivity (B-05), C∥/σ0 stays near 3×10⁻⁴ T⁻² while |C⊥|/σ0 falls from about 13 to 4×10⁻⁴ T⁻² (C6 to C18). In absolute terms C∥ is what grows.

**Literature.** none needed

**Alternatives.** The crossing is set by the balance of an isotropic-in-doping in-plane term and weaker orbital MR in lower-mobility films.

**Standard practice.** Uncertainties and normalization (P-2).

**Strongest reading.** The crossing angle increases from C6 to C12 and C18.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c,f)
- **Would settle it:** The same analysis on a carbon-free film with matched mobility.
- **Summary:** The angle rises (about 22, 40, 43°), but relative to conductivity this comes from a shrinking out-of-plane orbital term, not from a growing in-plane term.

### B-10: Reference coefficient stays negative

**Check.** The plotted values are all negative. In relative terms (σ0 ≈ 18 S/cm) they are large, about -1.3e-3 to -1.9e-3 T^-2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(f)
- **Summary:** C0 coefficients lie between -0.022 and -0.034 at all five angles.

### B-11: Angular persistence comparable

**Claim (verbatim).** "The angular persistence of the NLMR observed in the CGeSn samples is comparable to that reported in Na3 Bi and Cd3 As2 [33, 44]" (Results, p. 7)

**Internal evidence.** C_W stays positive to about 22 to 43° of tilt, and in plane ρ(φ=90°) also falls below ρ0 (Fig. 3(e,f)).

**Literature.** Xiong et al. describe the Na3Bi signal as acutely sensitive to deviations of B from E [C-002, their own article on the ref. 44 experiment]. Burkov predicts an angular width that narrows as the anomaly term grows [C-003]. Ref. 33 (Cd3As2 nanowires) gives angle data only in a figure that was not read quantitatively [C-014].

**Alternatives.** A broad, weakly angle-dependent negative MR is what a mechanism not locked to E·B gives.

**Standard practice.** Angular width against field (P-13).

**Strongest reading.** The negative MR disappears as B is tilted out of plane.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e,f), Fig. 3(f); C-002; C-003
- **Would settle it:** Angular width of the negative MR against B, for in-plane and out-of-plane rotation, compared numerically with refs. 33 and 44.
- **Summary:** In Na3Bi the negative MR is a narrow, field-sharpening plume; here it survives tilts of 20 to 45° and persists at B perpendicular to I in plane.

### B-12: Robust conductivity-enhanced regime

**Claim (verbatim).** "Taken together, the magnetic field and angular dependence establish a robust conductivity enhanced transport regime that evolves systematically with carbon incorporation while preserving an isotropic WAL background, behaviors characteristic of the chiral-anomaly" (Results, p. 7)

**Internal evidence.** The in-plane negative MR and its loss on tilting out of plane are shown. Tilting adds orbital positive MR, so this θ dependence does not test locking to E·B. The in-plane angle does, and there ρ(90°) also falls (C-10). The carbon evolution is not monotonic once normalized (B-05).

**Literature.** A negative MR alone is not diagnostic [C-023].

**Alternatives.** Doping-dependent localization, spin (Zeeman) or impurity-band effects, isotropic in plane, combined with orbital MR out of plane. Not excluded.

**Standard practice.** In-plane angle dependence and doped control (P-4, P-13).

**Strongest reading.** Carbon-alloyed films show a negative in-plane MR of about 1 % that competes with orbital MR when the field is tilted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,d,f), Fig. 3(f)
- **Would settle it:** Out-of-plane and in-plane rotation at fixed |B| separating the part that depends on the angle to I.
- **Summary:** A field-induced conductivity increase at in-plane field is shown; that its field and angle dependence is characteristic of the chiral anomaly is not.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-11
- Registry changes made in this phase: none
