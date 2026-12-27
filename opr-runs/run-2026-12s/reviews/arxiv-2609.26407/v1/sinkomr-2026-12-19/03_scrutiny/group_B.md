# Group B: Lock-in thermography Ettingshausen measurement

### B-01: LIT gives a precise, isothermal S_xy

**Claim (verbatim).** "it enables the precise quantification of Sxy in isothermal condition, whereas the direct Nernst measurement for the bulk samples inevitably includes the parasitic contribution by the off-diagonal thermal conduction" (pp. 3–4)

**Internal evidence.** Fig. 3 shows clean, odd-in-H, lock-in amplitude and phase images with the expected 0°/180° phase for opposite current directions (Fig. 3d,f), and an f-dependence that a 1-D diffusion model fits (Fig. 3e, room temperature only). The even/odd separation (Eqs. 3–6) is standard. What is missing: the formula that converts A_odd/j, φ_odd (and κ_xx, T) into S_xy is stated nowhere ("see Methods", p. 5, but Methods p. 8–9 stop at A_odd and φ_odd); how the 0-Hz extrapolation was done at every temperature (Fig. 3e shows one temperature); the origin of the error bars; any check against a reference sample of known S_xy; and the thermal contact at 500–560 K. The sign is fixed by comparison of φ_odd with other materials (p. 4).

**Literature.** The LIT method is established for Ettingshausen and Peltier-type effects (refs. 13, 38, 39; records match, not opened, so I do not judge them).

**Alternatives.** Peltier and Joule contributions are removed by the odd-in-H and first-harmonic analysis; remaining H-odd thermal contributions (Righi–Leduc heat flow, magnetoresistance-related terms that are odd in H are not expected) are not discussed. Whether "isothermal" holds is asserted.

**Standard practice.** P-24: the Onsager/Bridgman conversion needs κ_xx and a stated thermal boundary condition, and a calibration run on a known sample. P-3, P-9, P-10 are partly missed.

**Strongest reading.** The LIT data give reproducible H-odd Ettingshausen signals whose temperature dependence is well resolved for a = 0 and 0.2; their conversion to absolute S_xy, and the words "precise" and "isothermal", are not demonstrated in the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4–5, 8–9 (no conversion formula); Fig. 3e (one temperature only)
- **Would settle it:** the conversion formula with its assumptions, a run on a reference sample, and the error budget.
- **Summary:** Clean H-odd signals are shown, but the conversion to S_xy, its uncertainty and the isothermal claim are not documented.

### B-02: clear and homogeneous signals

**Check.** Fig. 3c,d (p. 17): a = 0 and 0.2 show uniform amplitude and a uniform phase across the bar at the lowest temperature; at 380–430 K and 450–500 K bright thin vertical lines appear near the bar edges and the phase map becomes noisy. a = 0.4 is faint and a = 0.6 is undetectable, as the text itself says (p. 4). "Clear and homogeneous" fits a = 0 and 0.2 at lower T, not the whole set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** True for a = 0, 0.2 at low T; the text itself says a = 0.6 is undetectable, and edge features appear at higher T.

### B-03: A_odd/j finite to T_C and decaying above

**Check.** Fig. 3g (p. 17, read at 400 dpi): a = 0, 4.5 ± 0.4 (335–410 K) to 2.6 ± 0.5 at 480 K, then 1.2 ± 0.5 at 498 K and 0.3–0.8 (±0.5) at 535–565 K; a = 0.2, 3.2–3.8 to 430 K then 2.4 ± 0.4 at 460 K and ≈ 0.5–0.8 at 485–490 K; a = 0.4, ≈ 1.0 ± 0.4 at 350 K down to ≈ 0.1–0.2 above 400 K. The text matches these within the error bars. Note Fig. 4a,b show S_xy (a = 0) at 498 K as 3σ from zero; Fig. 3g shows 2.4σ. The conversion issue is in B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3g shows finite A_odd/j up to T_C and a decay to within about 1σ of zero by 535 K.

### B-04: S_ONE negligible

**Internal evidence.** The argument is that a = 0.6 (T_C = 295 K, paramagnetic above 330 K) gives A_odd/j ≈ 0.1 ± 0.1 over 330–560 K (Fig. 3g), so no sizeable ordinary signal is seen at 0.33 T. Refs. 44, 45 are cited for consistency: the second is a multilayer study and its abstract does not discuss the ordinary Nernst effect [C-005]; the first is a study of Cr-doped MnSb thin films whose abstract does not discuss it either (it notes that the sign of the normal Hall signal depends on Cr doping) [C-006]. The bodies of both were not read, so neither is checked as support for the paper's statement.

**Calculation (assumptions stated).** Single-band estimate S_ONE ≈ S_xx × θ_H, with θ_H = ρ_xy/ρ_xx at 0.33 T taken from the Hall curve labelled 500 K for a = 0 (Extended Data Fig. 4a: ≈ 0 up to about 1 T, ρ_xy ≈ 0.5×10⁻⁸ Ω m at 3 T). Scaling the 3 T value linearly to 0.33 T overestimates it: ρ_xy(0.33 T) ≤ 0.5×10⁻⁸ × 0.33/3 = 0.055×10⁻⁸ Ω m; with ρ_xx ≈ 4.1×10⁻⁶ Ω m this gives θ_H ≤ 1.3×10⁻⁴. With |S_xx| ≈ 13.5 µV/K (Extended Data Fig. 3a): S_ONE ≲ 1.8×10⁻⁹ V/K = 0.018×10⁻⁷ V/K. Fig. 4a gives S_xy(a = 0) = −0.24 (498 K), −0.16 (515 K), −0.11 (533 K), −0.06 (551 K) ×10⁻⁷ V/K, so the estimated S_ONE is at least 13, 9, 6 and 3 times smaller than the observed tail (the 551 K value is 0.06 ± 0.08, not significantly different from zero). The estimate is a one-band order of magnitude; a compensated semimetal such as MnSb can differ by factors of several, and the Hall curve at 500 K is not linear.

**Alternatives.** The a = 0.6 sample has ρ_xx ≈ 8 ×10⁻⁶ Ω m, about twice that of a = 0 and different carrier mobility, so it is not an exact null for a = 0 above T_C.

**Strongest reading.** By the one-band estimate and the a = 0.6 null, the ordinary contribution is small compared with the observed signal (3–13 times below at 498–551 K, with an uncertainty of a factor of several). It is not measured for a = 0 and 0.2, which have lower resistivity and a different magnetic state, and the field dependence (linear in H for an ordinary effect) is not shown at more than one field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g; Extended Data Figs. 3a, 4a; C-005
- **Would settle it:** the H-odd Ettingshausen signal at T > T_C for several fields (0.1–1 T): an ANE from fluctuations or magnetisation changes with M, an ordinary one is linear in H.
- **Summary:** S_ONE is small by a one-band estimate (3–13 times below the tail) and by the a = 0.6 null, but it is not measured for a = 0 and 0.2, at one field only.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
