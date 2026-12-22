# Group C: Interference model, CPR and transparency of device A

### C-01: Critical-current pattern stays sinc

**Check.** Review computation for τ = 0.4, 0.8, 0.94, 0.99 at six fields gives |sinc| to four decimals. The same statement is in [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-001
- **Summary:** Reproduced numerically in this review and reported earlier.

### C-02: Inductance pattern depends on transparency

**Check.** Consistent with Eq. 6 evaluated by the review and with [C-001], which reports the inductance pattern to be very sensitive to τ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c; C-001
- **Summary:** Follows from Eq. 6 and agrees with the cited work.

### C-03: Central-lobe relation between LJ and CPR

**Check.** dIΣ/dγ at γ=0 equals I(πB/B0)/(πB/B0) for an odd CPR, giving Eq. 6. It assumes uniform junction width and current density and a linear phase profile, which the paper states or implies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. V, p. 5; Eq. 6; App. B
- **Summary:** Re-derived; holds for uniform current and linear phase.

### C-04: Effective length set by the lattice spacing

**Claim (verbatim).** "Since a < 2ξ, the lattice spacing remains the relevant length scale." (App. B, p. 6)

**Internal evidence.** Geometry gives B0 = Φ0/(a w) = 0.667 mT for a = 1 µm, w = 3.1 µm. Read from Fig. 3d,f: B0 ≈ 0.765 mT (A) and 1.00 mT (B), i.e. 15% and 50% larger. The fitted B0 is not quoted. Side-lobe apexes in Fig. 2b are spaced about 0.81 mT. The paper does not compare these with geometry or with each other.

**Literature.** The cited group's earlier array [C-001] found an effective length (960 nm) close to its lattice period from the critical-current pattern.

**Alternatives.** Different actual widths or gap placement in device B, flux focusing, field calibration or offset. None is addressed.

**Standard practice.** Quote B0 per device and compare with Φ0/(a w) (P-10).

**Strongest reading.** The lattice spacing sets the order of the period. Because B0 is fitted, the extracted phase axis of device A does not use the geometric value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,f; C-001
- **Would settle it:** Quote fitted B0 with uncertainty for both devices, with measured junction widths and the magnet calibration.
- **Summary:** The observed periods imply effective lengths of about 0.87 µm (A) and 0.67 µm (B), not 1 µm, and this is not discussed.

### C-05: Non-sinusoidal CPR in device A

**Claim (verbatim).** "For our high-transparency devices, the extracted CPR deviates significantly from the standard sinusoidal behavior" (Sec. VI, p. 5; Fig. 3e)

**Internal evidence.** Fig. 3e is strongly skewed (maximum near 2.2 rad). Review check using data the paper did not fit: side-lobe apex over zero-field frequency read from Fig. 2b is 0.58, 0.48, 0.41 (±0.02) for lobes 1-3; a sinusoidal CPR gives 0.47, 0.36, 0.30 and τ = 0.896 gives 0.54, 0.43, 0.36. Only device A supports it; 'devices' in the plural is not borne out for B (see D-01).

**Literature.** Skewed CPRs with τ near 0.94 are reported for similar Al/InAs junctions [C-001].

**Alternatives.** A field offset (±15 µT, about 2% of B0) or a few per cent series inductance cannot produce a difference of this size.

**Standard practice.** Met in substance (P-11).

**Strongest reading.** Device A's CPR is clearly non-sinusoidal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, p. 5; Fig. 3e
- **Summary:** Central-lobe shape and, independently, side-lobe heights both lie far from the sinusoidal prediction.

### C-06: Quality of the single-τ description

**Claim (verbatim).** "the CPR is well described by the Beenakker-Furusaki form, Eq. (5), characterized by a single transparency parameter τ ." (Sec. V, p. 5; Fig. 3e; Sec. VI)

**Internal evidence.** In Fig. 3e (600 dpi) the crosses lie above the curve near the maximum (about 3.05 against 2.9 µA) and inside it near φ ≈ 2.9 rad (about 1.5 against 1.8 µA). No error bars, residuals or goodness of fit are given. The side-lobe apexes of Fig. 2b (0.58, 0.48, 0.41 of f(0)) also lie above what τ = 0.896 predicts for that cooldown (0.54, 0.43, 0.36). Several extracted frequencies above 0.65 mT in Fig. C.1 sit where no dip is visible in the colour map, and no traces from that range are shown. This headline flag is 'no' because the conclusions depend on the skew (C-05) and on τ (C-08), not on the adjective.

**Literature.** Single effective τ is also used in [C-001] and [C-003].

**Alternatives.** Distribution of τ, offset field, B0-τ correlation or poor fits of weak resonances near the node.

**Standard practice.** Residuals and frequency uncertainties (P-11).

**Strongest reading.** A single-τ short-junction form reproduces the central lobe to roughly 10% or better in current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; paper: Fig. C.1
- **Would settle it:** Plot residuals with error bars on the resonance frequencies and show traces near the node.
- **Summary:** The fit follows the data closely overall but leaves smooth residuals, with no uncertainties or residual measure.

### C-07: CPR and transparency from the pattern

**Claim (verbatim).** "Applying an out-of-plane magnetic field gives rise to a Fraunhofer-like diffraction pattern, from which the current-phase relation and the effective transparency can be extracted." (Abstract; Sec. V)

**Internal evidence.** Inversion (Eq. C1) and a two-parameter fit work for device A, cooldowns 1 and 2 (Fig. C.2). For device B the resonances could not be fitted, as the paper says.

**Literature.** The inductance-interference route is established [C-001].

**Alternatives.** Series inductance or non-uniform junctions would bias the extracted shape.

**Standard practice.** Phase scale depends on fitted B0, stated in App. C.

**Strongest reading.** As written, where resonances can be fitted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. V
- **Summary:** Demonstrated for device A in two cooldowns; it requires good resonances and an assumed antisymmetric CPR.

### C-08: Effective transparency value

**Claim (verbatim).** "a curve fit results in a value of the effective transparency of τ ≈ 0.93 ± 0.06." (Sec. V, p. 5; Fig. 3d; App. C; Fig. C.2)

**Internal evidence.** Cooldown values are 0.9385 (Fig. 3d) and 0.896 (Fig. C.2). The ±0.06 comes from refitting at the extremes of an assumed ±15 µT offset. Fit statistics, B0 correlation and series inductance are not included. Four digits in Fig. 3d exceed the stated precision. Side-lobe heights (see C-05) confirm a strong skew but do not pin the value: they sit at or slightly above the τ → 1 prediction (0.58, 0.46, 0.40), within reading error of it and above the τ ≈ 0.9 one. The paper does not use them.

**Literature.** Close to τ̄ = 0.94 in [C-001].

**Alternatives.** See C-10 on what one effective number means.

**Standard practice.** An uncertainty budget (P-8).

**Strongest reading.** An effective single-channel-form τ of about 0.9-0.94 for device A.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V, p. 5; Fig. 3d; App. C; Fig. C.2
- **Summary:** Both cooldown values (0.94, 0.896) lie within the quoted interval; the interval covers only the offset field.

### C-09: Claimed fit accuracy

**Claim (verbatim).** "While the fit procedure in principle allows for an accuracy better than 0.1%" (Sec. V, p. 5)

**Internal evidence.** Nothing shows it. The same device changes from 0.94 to 0.896 between cooldowns and Fig. 3e has residuals of several per cent.

**Literature.** None cited.

**Alternatives.** The figure may be a formal fit covariance.

**Standard practice.** Show the covariance and residuals (P-8).

**Strongest reading.** The optimiser may return τ to many digits; physical accuracy at that level is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V, p. 5
- **Would settle it:** The fit covariance matrix, or removal of the statement.
- **Summary:** No fit uncertainty or systematic study shows 0.1%.

### C-10: Narrow distribution of channel transparencies

**Claim (verbatim).** "The good agreement suggests that most of the individual channel transparencies are narrowly distributed around their average value." (Sec. V, p. 5; Sec. VI ('highly homogeneous, nearly ballistic'))

**Internal evidence.** Review calculation: a CPR summed over 70% channels at τ = 0.99 and 30% at τ = 0.5, fitted over B ≤ 0.96 B0 with B0 free, gives a single τ = 0.94 (B0 rescaled 5%) with a largest misfit of 0.022 in f/f0 and rms 0.009. The fitted τ moves between 0.88 and 0.97 as the fit range ends at 0.94 to 0.97 B0; the misfit stays ≤ 0.024, below what Fig. 3e leaves unexplained. A uniform spread 0.805-0.995 is matched by τ ≈ 0.91 to within 0.008. Side lobes do not separate these (both mixtures give nearly the single-τ heights). The 70/30 mix has mean τ 0.84: the fitted value weights the high-τ channels. Headline is 'no': the abstract does not state it.

**Literature.** The paper says [57] found the same in a similar device. [C-001] (supplement) argues for a width of a few per cent in its own array, because a mean τ near 1 leaves no room for many low-τ junctions. That reading uses small phase bias, where the effective τ is the mean; a fit over the whole central lobe is not, and the wafer differs.

**Alternatives.** A ballistic majority plus a low-τ minority; the average alone is what is fitted.

**Standard practice.** A distribution-sensitive observable or a model comparison (P-12).

**Strongest reading.** The data are consistent with a high average effective transparency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; C-001
- **Would settle it:** Fit explicit two-component or Dorokhov-type distributions with the frequency uncertainties and show which are excluded.
- **Summary:** A broad bimodal mix gives nearly the same central lobe and side lobes, so a good single-τ fit does not show a narrow spread.

### C-11: Number of channels

**Claim (verbatim).** "we assume an induced superconducting gap of ∆∗ ≈ 130 µeV [56, 57, 99]. Using this value, we can estimate the number of channels N ≈ 123." (Sec. V, p. 5; Sec. VI)

**Internal evidence.** Recomputed: ΔN = ħ²/(e² τ LJ) = 16.2 meV for 180 pH and 0.93; N = 124. The stated 20% on LJ and the gap choice are not propagated. With cooldown-2 values (LJ ≈ 124 pH from Fig. C.2a, τ = 0.896): ΔN ≈ 24 meV, N ≈ 187. The conclusion quotes 'approximately 123' without either caveat. The symbol N also denotes the junction number.

**Literature.** Gaps of 125 µeV [C-003] and about 140 µeV [C-001] are reported for related material, not for this wafer.

**Alternatives.** C0 or coupling changes between cooldowns, or a real change of the sample in the 120 days in air between them (App. C).

**The paper's reply.** It calls the number an estimate with an assumed gap, states ~20% on LJ (Sec. III) and documents the ageing (Fig. C.2). 123 follows from cooldown-1 data, and no other result uses it, so a stated uncertainty and cooldown label leave the conclusions standing.

**Standard practice.** Propagate uncertainties (P-8).

**Strongest reading.** Of order 100-200 effective channels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. C.2a; paper: Sec. III; C-001; C-003
- **Would settle it:** N with propagated uncertainty for both cooldowns, with the gap measured on this wafer.
- **Summary:** 123 is a cooldown-1 estimate without uncertainty: LJ alone is ±20%, and cooldown-2 data imply about 187.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: splits or merges, none
