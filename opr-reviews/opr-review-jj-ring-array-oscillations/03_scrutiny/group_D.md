# Group D: Low-field oscillations and effective area

Re-read before judging: Sec. V (pp. 4–6), Fig. 3(b,c) (at 220 dpi), Eq. 1; App. B (Fig. S1), App. D (Eqs. S10–S31), App. E (Figs. S4–S5, Eqs. S1–S3), App. F–G (Figs. S6–S7 at 160 dpi), App. J (Fig. S10), App. K (Fig. S11).

Numbers recomputed for this group (Φ0 = 2.0678×10⁻¹⁵ Wb, a = 200 nm, B0 = Φ0/a² = 51.7 mT):

- ΔB for the bare hole, M = 20: Φ0/(20a)² = 1.29 G.
- Eq. 1 with R = 10 rings of sides 22, 24, …, 40 (innermost ring M + 2 islands, outermost N): Neff = 29.36, Aeff = 862 a², ΔB = 0.60 G.
- Measured ΔB = 0.44 G corresponds to f-period 0.44 G / 517 G = 8.5×10⁻⁴, i.e. Atot ≈ 1175 a²; the stated prediction 0.42 G corresponds to 1231 a², so the implied Aff ≈ 370 a² (≈1.5×10⁻¹¹ m²).
- RCSJ simulation of the same N = 40, M = 20 geometry (Fig. S10, hole-only vortices, βL = 0): peak of nhole = 5 at f = 0.0098 and of nhole = 8 at f = 0.0144, giving Δf ≈ 0.0018–0.0020, i.e. an effective area ≈ 500–550 a² ≈ 1.3 × (Ma)².
- RCSJ simulation N = 66, M = 46 (Fig. S11b): ≈13 periods between f = 0.006 and 0.012, Δf ≈ 0.00046 ≈ 1/M² = 0.00047; Eq. 1 gives Neff = 56.1, Δf = 0.00032.
- Fig. S11(a): (−1.67029 − (−6.01396)) G / 34 = 0.1278 G; (7.95481 − 1.67029) G / 49 = 0.1283 G.

### D-01: low-field periodicity from vortices entering the hole

**Claim (verbatim).** "We performed RCSJ simulations for the exact device geometry and show that the periodicity observed in the low-field regime can be explained from vortices entering the central hole of the device." (Sec. V, p. 4)

**Internal evidence.** Fig. 3(b) overlays simulated nhole regions on the measured Ic(B), after rescaling the simulation field axis by an unstated factor. Independently of the rescaling, the measured period falls with hole size across devices (≈0.44 G at M = 20 to ≈0.12–0.13 G at M = 46–50; Fig. 3c, Figs. S7, S11a), roughly as an area set by the hole, and the oscillations are confined to a central field window as the hole-only simulations predict (Figs. 2c, S10). Fig. S11(a) shows about 49 regular periods in one device. The periodic signal is clearly separated from the aperiodic background (P-26).

**Literature.** The earlier work reports the same hole-related interference in Au and TI arrays [C-001].

**Alternatives.** (i) A SQUID-like loop formed by the leads and the whole array: its area would be much larger than the hole and would not scale with M at fixed R; the observed scaling with M argues against it. (ii) Plaquette vortex entry: the period would be B0 = 51.7 mT, far larger. Nothing else ordinary produces a sub-gauss period that shrinks with the hole.

**Standard practice.** The simulation rescaling factor should be stated (P-9, P-29), and the period should carry an uncertainty (P-3). Neither is given, but the qualitative attribution does not need them.

**Strongest reading.** The low-field oscillations are produced by flux quanta entering the central hole; the period is set by an area of the order of, and somewhat larger than, the hole.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: ΔB = 0.44 G, not the 1.29 G of the bare hole

**Claim (verbatim).** "the periodicity of the oscillations, ∆B = 0.44 Gauss, does not scale with Ahole ≡ (M · a)2 , which for this device would result in ∆B = 1.29 Gauss." (Sec. V, p. 5)

**Internal evidence.** Fig. S7(h) shows ≈14 regular oscillations between −4 and +3 G with spacing ≈0.44–0.45 G, consistent with the inset 0.44 G; Fig. 3(b) agrees. 1.29 G is recomputed. The measured period is ≈2.9× smaller than the bare-hole value, far outside any plausible field-calibration error (C-03 constrains that to a few percent). No uncertainty or extraction method is stated, but the discrepancy is large.

**Literature.** None needed.

**Alternatives.** None that would give agreement with the bare hole.

**Standard practice.** P-3, P-9: an uncertainty and the extraction method would be usual; optional for this claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Atot = Aff + Aeff

**Claim (verbatim).** "Instead, we find that the area follows a scaling where Atot = Aff + Aeff ." (Sec. V, p. 5)

**Internal evidence.** The claim combines two terms, each derived separately: Aeff from Eq. 1 (App. D) and Aff from a geometric construction (App. E.2, Eq. S3). Its support is the numerical agreement for one device (D-06) and across the device series (D-07). D-04 finds Eq. 1 at odds with the paper's own RCSJ simulations; D-06 finds the Aff inputs unstated; D-07 finds the series comparison inconsistent with the supplementary data. With one free-like term (Aff, from unstated L, W, α) any measured period can be matched.

**Literature.** Flux focusing by superconducting leads is a standard correction; no source was opened for it in this run.

**Alternatives.** (i) The RCSJ hole-only area (≈1.3 M² for this device, Fig. S10) plus a larger flux-focusing term (≈620 a² instead of ≈370 a²) would fit equally well. (ii) Kinetic inductance or screening of the hole loop could modify the effective area. Neither is excluded.

**Standard practice.** P-13, P-28: the decomposition needs an independent determination of at least one term, for example the flux-focusing term from a field simulation that is integrated over the loop, or devices with different lead geometry at the same M.

**Strongest reading.** The measured period corresponds to an area about 2.9× the hole area; an effective-area concept plus flux focusing is a plausible description, but the specific split into Eq. 1 and Eq. S3 is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04, D-06, D-07
- **Basis:** paper: Eq. 1; App. E.2 Eq. S3; Fig. S10; Fig. 3(c) vs Fig. S7
- **Would settle it:** devices with the same M and R but different lead geometry (L, W), together with stated Aff values and an RCSJ-computed Aeff for each device.

### D-04: Eq. 1, the concentric-ring effective area

**Claim (verbatim).** "This effective area can be described by treating the array as a set of concentric rings, where each of these rings contributes to the oscillations." (Sec. V, p. 5; Eq. 1; App. D)

**Internal evidence.** App. D derives Eq. 1 by treating each ring as an independent loop whose maximum current near f = 0 is ≈ Ic[1 − π²(n − Nk²f)²/Nk²], summing the rings, and minimising over n treated as continuous (Eqs. S27–S30). The algebra is consistent apart from typographical slips (S29 writes N1 in the second denominator). The physical step of adding independent rings sharing one n is an assumption, not derived from the array equations.

The paper's own numerical model tests it. The RCSJ simulations solve the full array with hole-only vortices and βL = 0, the same conditions as the derivation, and give:
- Fig. S10 (N = 40, M = 20): Δf ≈ 0.0019, effective area ≈ 1.3 M², against 2.16 M² from Eq. 1 (Neff = 29.4);
- Fig. S11(b) (N = 66, M = 46): Δf ≈ 0.00046 ≈ 1/M², against Eq. 1's 0.00032 (1.49 M²), with the period independent of βL up to 1 (A-08);
- Fig. S1 (N = M + 10): Δf approaches 1/M² for M ⪆ 10; at M = 10 the simulated area is 1.14 M², against 2.32 M² from Eq. 1 with five rings.
In each case the simulated period is 1.5–2× longer than Eq. 1 predicts. App. B itself states that the simulated period "scales with the inverse of the area" of the hole.

**Literature.** No outside source was cited or opened for Eq. 1.

**Alternatives.** The authors could argue that the simulations omit something the real array has; but Eq. 1 is derived from the same junction model with no extra ingredient (App. D), so that argument would apply to both. Reading errors: the Fig. S10 values come from the labels printed on the panels (f = 0.0098 at nhole = 5, f = 0.0144 at nhole = 8), not from peak counting, and Fig. S11(b) gives the same direction independently.

**Standard practice.** An analytic approximation should be checked against the numerical solution of the same model (P-13, P-27). The paper has that check in its supplement and it disagrees.

**Strongest reading.** The paper shows analytically that, under the independent-ring assumption, outer rings would enlarge the effective area. Its own full simulations of the same model show a much smaller enlargement (≈1.0–1.3× the hole area for the measured geometries), so Eq. 1 does not describe the effective area of these arrays.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. D Eqs. S27–S31; App. B Fig. S1; App. J Fig. S10 panel labels; App. K Fig. S11(b)
- **Would settle it:** the RCSJ-simulated period for each measured geometry (N, M, R = 10) tabulated against Eq. 1.

### D-05: Neff = 29.63 for M = 20

**Check.** Eq. 1 with R = 10 and ring sides 22, 24, …, 40 (the description in Sec. II: innermost ring M + 2 islands, outermost N) gives Neff = 29.36, not 29.63; other plausible conventions give 27.2 (sides 20–38) or 28.3 (21–39). The difference from 29.63 is 0.9% and looks like transposed digits, but the stated value cannot be reproduced and the paper does not list the sides used.

- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; Sec. II ring definition
- **Would settle it:** the list of ring side lengths used in Eq. 1.

### D-06: theoretical 0.42 G vs measured 0.44 G

**Claim (verbatim).** "Finally, by using Atot , in which we also take the flux focusing into account, we find a good correspondence between the experimental and theoretical oscillation periods, where for the latter we find 0.42 Gauss." (Sec. V, p. 5)

**Internal evidence.** The two numbers agree within 5%. The prediction is Φ0/(Aeff + Aff). Aeff comes from Eq. 1, which the paper's own simulations do not reproduce (D-04). Aff comes from Eq. S3 with lead length L, width W and angle α, none of which is given, so 0.42 G cannot be recomputed; it implies Aff ≈ 370 a² ≈ 1.5×10⁻¹¹ m², about 0.9× the hole area. Neither number carries an uncertainty (P-3, P-4), and the Aff construction ("one takes the base of the triangle to be roughly …") is an estimate with no stated error.

**Literature.** None opened.

**Alternatives.** Agreement could be coincidental, given an Aff with unstated inputs and an Aeff that differs from the simulated one. Using the simulated Aeff (≈500–550 a²) would need Aff ≈ 620–680 a² to reach the measured period.

**Standard practice.** P-4, P-21, P-28: a comparison of prediction and measurement needs both with uncertainties and the inputs stated.

**Strongest reading.** For one device, a prediction built from Eq. 1 plus an estimated flux-focusing area lands within 5% of the measured period; this does not test the model because one ingredient is contradicted and the other cannot be recomputed.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Sec. V p. 5; App. E.2 Eq. S3 (L, W, α not given); Fig. S10
- **Would settle it:** the values of L, W, α and Aff for each device, with uncertainties, and the comparison repeated with the RCSJ-simulated Aeff.

### D-07: all devices match except one outlier

**Claim (verbatim).** "The extracted experimental oscillation period matches well with the theoretically predicted period for all devices except for the outlier at {M = 18, ∆B = 0.3 Gauss}" (Sec. V, p. 6)

**Internal evidence.** Fig. 3(c) plots measured points at M ≈ 18 (two: ≈0.60 and ≈0.30 G), 20 (≈0.44), 24 (≈0.30), 30 (≈0.22), 34 (≈0.19), 46 (≈0.12) and 50 (≈0.12), with predictions close to all but the M = 18 point at 0.30 G. App. G says Fig. S7 supplies these points, but Fig. S7 gives: M = 16, 0.36 G (a); M = 18, 0.46 G (b); M = 20, 0.44 G (c, h); M = 24, 0.42 G (d); M = 30, 0.22 G (e); M = 34, 0.19 G (f, i); M = 50, "no oscillations" (g). So: no M = 16 point appears in Fig. 3(c); the M = 18 device has 0.46 G in Fig. S7 but appears at 0.60 and 0.30 G in Fig. 3(c); the M = 24 device has 0.42 G in Fig. S7 but ≈0.30 G in Fig. 3(c); and Fig. 3(c) has a measured point at M = 50 where Fig. S7(g) reports none. Taking Fig. S7 at face value, M = 24 (0.42 vs predicted ≈0.33 G) and M = 16 (0.36 G, against ≈0.66 G from the a/M² guide) do not match, while the M = 18 device does (0.46 vs 0.48 G). The devices that agree in both figures are M = 20, 30, 34 and 46. No uncertainties are given (P-3, P-23), and the extraction method is not stated (P-9).

**Literature.** None.

**Alternatives.** The discrepancy could be a labelling or plotting error in Fig. 3(c) or Fig. S7. Whichever figure is wrong, the claim as written cannot be checked against the data the paper supplies for it.

**Standard practice.** P-16, P-22, P-30: each plotted value should be traceable to its device; excluded or missing devices (M = 16, M = 50) should be stated.

**Strongest reading.** For the structurally intact devices at M = 20, 30, 34 and 46, the measured periods agree with the predicted ones within ≈10%; agreement across the full series is not established because the supplied per-device values disagree with the plotted ones.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c) vs Fig. S7(a–i) insets and caption; Sec. V p. 6; App. G
- **Would settle it:** a table of N, M, film, ΔB (with uncertainty and extraction method) and predicted ΔB for every device measured.

### D-08: the outlier is the disordered device of panel (b)

**Check.** Fig. S6(b) (TI, N = 38, M = 18) is visibly disordered (debris, partially failed lift-off), and App. F says so; that part holds. But Fig. S7(b), the same device, reports ΔB = 0.46 G, not the 0.3 G of the named outlier, and 0.46 G agrees with the predicted ≈0.48 G. Whether the disordered device is the outlier is therefore not established. Disordered device (d) (M = 24) is the one whose Fig. S7 value departs from prediction.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6(b), Fig. S7(b), Fig. 3(c)
- **Would settle it:** identification of which device produced the 0.30 G point in Fig. 3(c).

### D-09: flux focusing raises the flux through the hole

**Check.** Fig. S4 shows field enhancement inside the hole of roughly 1–10% and larger near the leads, so the leads add flux to the loop: the qualitative statement holds, and flux focusing by superconducting leads is a standard effect. The COMSOL map is not integrated to give a number, and the geometric estimate of App. E.2 (Aff ≈ 0.9 hole areas implied for M = 20) is not checked against it (P-28); the quantitative use is judged under D-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-10: about 50 oscillations in the N = 66, M = 46 device

**Check.** Fig. S11(a) shows dense regular oscillations over roughly −8 to +8 G, with marked positions nvortices = 0, 34, 49 at −1.670, −6.014, −7.955 G; the spacings give 0.1278 and 0.1283 G per period, consistent with each other. "Up to nhole = 50" matches the label 49 within one. The central maximum is at −1.67 G, a field offset that is not discussed (P-32).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-11: the shown device is representative

**Check.** The main features (central maximum, low-field oscillations, aperiodic decay) appear in eight of nine devices in Figs. S7–S8; device (g) shows no oscillations, and the intermediate-field behaviour differs between devices (plateaus vs peaks, which the paper itself discusses). The Au N = 40, M = 20 device has the clearest oscillations of the series (Fig. S7h). How many devices were made and measured is not stated (P-30). The claim holds for the low-field oscillations in most devices, not for "all of the devices that were measured".

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S7–S8, Fig. S7(g)
- **Would settle it:** the number of devices fabricated and measured, and which showed low-field oscillations.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (F-02), D-03 (F-02), D-04 (D-03, D-05, D-06, E-08)
- Registry changes made in this phase: none
