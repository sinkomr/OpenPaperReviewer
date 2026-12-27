# Group D: Temperature dependence of the single mode (200-350 K)

Re-read: pp. 12-16, Figs. 4(b,c), 5, S2, S4 (rendered and inspected); [25] and [17] read in full.

Values read from Fig. 5 for the recomputations below (T: g_eff, 4πMeff in kOe, α): 350 K: 2.29, 2.7, –; 330 K: 2.48, 2.5, 0.19; 300 K: 2.45, 3.5, 0.149; 275 K: 2.20, 5.8, 0.120; 250 K: 1.95, 9.1, 0.108; 225 K: 1.89, 10.6, 0.101; 200 K: 1.80, 17.6, 0.091.

### D-01: single resonance shifts to lower field on cooling, 3200 → 2000 Oe

**Check.** Fig. 4(b) (values match 14 GHz; the caption does not say) shows Hr ≈ 3200 Oe at 350 K falling to ≈ 2000 Oe at 200 K; Figs. 3(a) and S3(a) show the same shift in the raw 14 GHz spectra.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3(a), 4(b), S3(a)

### D-02: shift consistent with growing internal field and anisotropy

**Check.** In Eq. 3 a larger 4πMeff lowers Hr at fixed f. The decrease of Hr tracks the growth of M (Fig. 4(b) overlay) and of the fitted g²·Meff combination (see D-03), so the statement "consistent with" is a fair reading of Eq. 3.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4(b), 5(c), Eq. 3

### D-03: g_eff 2.3 → 2.45 → 1.8 ± 0.2

**Claim (verbatim).** "The effective g factor (gef f ) is about 2.3 at 350 K. It reaches a maximum of about 2.45 ± 0.03 between 300 and 330 K. It then falls to about 1.8 ± 0.2 at 200 K" (p. 13)

**Internal evidence.** The quoted numbers match Fig. 5(a). The paper itself warns that g_eff and 4πMeff "are strongly correlated" and that the error "grows strongly" on cooling. At 200-275 K the resonance fields (≲ 2-3 kOe at 14 GHz, lower at lower f) are several times smaller than the fitted 4πMeff (6-17 kOe). The product g²·4πMeff, which is what the data constrain when Hr ≪ Meff, rises smoothly (≈ 21 kOe at 300 K, 28 at 275 K, 35 at 250 K, 38 at 225 K, 57 at 200 K), while the split between g and Meff is the part the data barely fix. A g of 1.8 for an Fe/Co metal is below the free-electron value and below every value cited for the parent (P-12); the paper does not discuss this limit beyond "read with care".

**Literature.** "if the fitting range is in the limit of Hk << Hres << Meff ... it is no longer possible to extract g and Meff independently" [C-003]. Parent bulk Fe5GeTe2 in-plane g is 2.05-2.23 from 10-300 K [C-002].

**Alternatives.** Fit degeneracy (above); unsaturated low-field points at low frequencies (at 200 K the 2-5 GHz resonances would fall at a few hundred Oe or less, near or below in-plane saturation, Fig. S1(b)); the onset of the second mode near 200 K distorting single-mode fits. Which frequencies entered each fit is not stated (P-2, P-22).

**Standard practice.** P-22, T-MODEL-FITTING 2: correlated parameters should be reported jointly (correlation or confidence region), or one fixed (e.g. g from 300 K) to test the trend.

**Strongest reading.** The fitted g_eff ≈ 2.3-2.5 at 300-350 K; below about 275 K the individual g_eff values are not separately determined and the "fall to 1.8" is not established as a property of the material.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a,c), p. 13; C-003; C-002
- **Would settle it:** refit 200-275 K with g fixed at its 300 K value and compare χ², or measure out-of-plane FMR, where g and Meff decouple.

### D-04: effective gyromagnetic response evolves with the magnetic environment

**Claim (verbatim).** "Such a temperature dependence suggests that the effective gyromagnetic response evolves with the magnetic environment." (p. 13)

**Internal evidence.** Rests entirely on the g_eff trend of D-03, which is not established below 275 K. Between 300 and 350 K the changes (2.29-2.48) are a few error bars and sit across TC, where [C-005] attributes g changes in the parent to critical fluctuations.

**Literature.** [C-003] on the g–Meff degeneracy.

**Alternatives.** Fit degeneracy; critical fluctuations near TC; effective-parameter artefacts above TC (D-10).

**Standard practice.** As D-03.

**Strongest reading.** g_eff varies by about ±0.1 between 300 and 350 K; nothing more specific about "the magnetic environment" is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 5(a); C-003
- **Would settle it:** a g determination free of the Meff correlation (out-of-plane geometry or a wider frequency range) at each temperature.

### D-05: 4πMeff rises from 2.7 to 17 (k)Oe

**Claim (verbatim).** "4πMef f which increases with cooling, from 2.7 ± 0.3 Oe at 350 K to 17 ± 3 Oe at 200 K [Fig. 5(c)], indicating a strong enhancement of the effective magnetization at lower temperatures." (p. 15)

**Internal evidence.** Fig. 5(c) and Fig. S2(b) show ≈ 2.7 kOe and ≈ 17.6 kOe; the text's "Oe" is a unit error (and 3515 Oe at 300 K on p. 8 confirms kOe), a Cosmetic inconsistency (P-13). The rise of the constrained combination g²·Meff (×2.7 from 300 to 200 K, D-03) is robust; the individual 4πMeff values below 275 K inherit the degeneracy with g. If g were held at 2.2-2.45, 4πMeff at 200 K would be about 9.5-12 kOe instead of 17.6 kOe; still well above 4πMs = 4.9 kOe (Fig. S2(a)).

**Literature.** [C-003] (degeneracy). [C-001] and [C-006] report hard-axis saturation fields of order 2 T at 2 K for 20-28% Co, so values of 10-17 kOe at 200 K are of a plausible order.

**Alternatives.** As D-03; also the thin-film (demagnetizing factor 1) form of Eq. 3 applied to a bulk crystal of unstated shape (P-25).

**Standard practice.** P-22; P-24 (sample dimensions) and P-25.

**Strongest reading.** The effective magnetization term grows strongly on cooling from ≈ 3 kOe near 300 K to roughly 10-18 kOe at 200 K; the specific 17 ± 3 kOe depends on the g value the fit chose.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c), Fig. S2(b), p. 15; C-003
- **Would settle it:** joint confidence regions for (g, Meff) at each temperature, or out-of-plane FMR.

### D-06: KU negative, reaching about −2.5×10^6 erg/cm3 at 200 K

**Claim (verbatim).** "The calculated KU shows a negative sign at room temperature, and increases with lowering temperature. The predominantly negative values of KU are consistent with easy-plane magnetic anisotropy ... reaching approximately (-2.5× 106 ) erg/cm3 at 200 K." (p. 16)

**Internal evidence.** Recomputed: 4πMs = 4.9 kOe gives Ms ≈ 390 emu/cm³; KU = (390/2)(4.9 − 17.6) kOe ≈ −2.5×10⁶ erg/cm³, matching Fig. 5(d). With g held at 2.2-2.45 (D-05), KU(200 K) would be about −0.9 to −1.4×10⁶ erg/cm³; the sign is robust (it stays negative for any g below ≈ 3.4), the magnitude is uncertain by a factor of about two to three. No error bars are shown on KU although 4πMeff carries ±3.6 kOe at 200 K (≈ ±0.7×10⁶ erg/cm³ by itself) (P-4). Converting emu/g to emu/cm³ needs a density that is not stated (P-24). At 300-350 K, KU is within its own uncertainty of zero (4πMeff − 4πMs ≈ 0.2 ± 0.3 kOe at 300 K), so "negative sign at room temperature" is not resolved.

**Literature.** Easy-plane anisotropy for 20-28% Co [C-001], [C-006].

**Alternatives.** Degeneracy with g; shape (demagnetizing) term not that of a thin film; Ms normalization.

**Standard practice.** P-4, P-14, P-24, P-25.

**Strongest reading.** KU is negative (easy-plane) and grows in magnitude on cooling to of order −10⁶ erg/cm³ at 200 K; at room temperature it is indistinguishable from zero.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 5(d), Fig. S2, p. 16; C-001; C-003
- **Would settle it:** hard-axis (H ∥ c) M(H) on the same crystal at 200-300 K, which gives the anisotropy field without the FMR fit.

### D-07: increasingly pronounced easy-plane contribution on cooling toward 200 K

**Claim (verbatim).** "The effective magnetic anisotropy evolves strongly with temperature, with an increasingly pronounced easy-plane contribution upon cooling toward 200 K." (abstract)

**Internal evidence.** The qualitative trend survives the g–Meff degeneracy: whatever g is assumed between 2.0 and 2.45, the fitted effective field term at 200 K exceeds 4πMs by a factor of about two or more, while near 300 K it matches 4πMs (D-05, D-06). The resonance-field shift itself (D-01) is larger than the growth of M alone would produce: from 300 to 200 K, 4πMs grows by about 50% (3.3 → 4.9 kOe, Fig. S2(a)) while g²·Meff grows by about 170%.

**Literature.** Independent magnetometry reports a large easy-plane anisotropy field of order 2 T at 2 K for 28% Co [C-001] and for x = 0.20, which "still keeps a large anisotropy field" at 250 K [C-006].

**Alternatives.** A shape-anisotropy artefact would scale with Ms and could not give a term several times 4πMs; an unsaturated state at low frequencies could bias the fit but not create a term this large across 3-17 GHz. Not excluded: a change in sample magnetic state at low field near 200 K affecting the low-frequency points.

**Standard practice.** P-22, P-25: a hard-axis M(H) on the same crystal would be the direct check; it is not given.

**Strongest reading.** The claim as written: the effective easy-plane term is near zero around room temperature and becomes large by 200 K. Its size is uncertain by a factor of two to three (D-06).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b), 5(c,d), S2; C-001; C-006

### D-08: α falls from 0.18-0.19 to ≈ 0.096

**Claim (verbatim).** "Gilbert damping (α) gradually decreases from ∼ (0.18 − 0.19) at 340-320 K to (∼ 0.096) at 200 K" (p. 15)

**Internal evidence.** By Eq. 4, α = slope × g_eff·μB/(2h), so α inherits g_eff. The measured quantity, the ΔH-vs-f slope ∝ α/g, falls by about one third from 330 to 200 K (0.077 → 0.051 in α/g) and by about 17% from 300 to 200 K. With g fixed at 2.45, α(200 K) would be ≈ 0.12, not 0.091-0.096. About half of the reported fall therefore comes from the g_eff trend that D-03 finds not established. Fig. 5(b) shows ≈ 0.091 at 200 K, the text 0.096 (P-13). Fig. 5(b) shows no error bars ("smaller than the symbol") although Fig. 2(d) at 300 K scatters by ~±50 Oe around the line over only ten points (P-19). The 320-340 K values straddle TC, where the paper itself calls α "an effective damping".

**Literature.** [C-005]: in a bulk Fe5GeTe2 crystal most of the measured α is eddy-current damping (α ≈ 0.048 of αexp ≈ 0.06), which depends on thickness and on resistivity; resistivity changes with temperature, so an extrinsic part of the slope can also change with temperature.

**Alternatives.** g_eff artefact; temperature-dependent eddy-current damping; two-magnon scattering changing with anisotropy; near-TC fluctuation broadening. None is separated (P-23).

**Standard practice.** P-4, P-19, P-23.

**Strongest reading.** The effective damping derived from the ΔH-vs-f slope decreases on cooling, by roughly a third between 330 K and 200 K at fixed g (≈ 0.19 → ≈ 0.12-0.13); the further fall to ≈ 0.09-0.10 rests on g_eff = 1.8.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 5(a,b), Eq. 4, p. 15; C-003; C-005
- **Would settle it:** report the ΔH-vs-f slope itself with its uncertainty at each temperature, and α computed with a fixed g.

### D-09: Kittel fits not reliable below 200 K

**Check.** Consistent with [C-003]: as Meff grows and Hr shrinks, the fit becomes degenerate. The same degeneracy already affects 200-275 K (D-03), which the paper fits; that the cut-off is placed at 200 K and not higher is a judgement call the paper partly acknowledges.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 13; C-003

### D-10: field-polarized state above TC precesses uniformly

**Claim (verbatim).** "At these temperatures, the applied field aligns the ferromagnetic correlations that remain above TC . This field-polarized state precesses uniformly. Its resonance therefore still follows Eq. 3." (p. 13)

**Internal evidence.** No Kittel fit at 340 or 350 K is shown. Fig. S1(b) shows M at 350 K still rising steeply with field up to 15 kOe, so M changes across the 1-4 kOe resonance range, which Eq. 3 (constant Meff) does not allow; the paper notes this ("M changes with the applied field") but still calls the precession uniform.

**Literature.** None cited.

**Alternatives.** Paramagnetic or critical-fluctuation resonance with field-dependent susceptibility; a fit to Eq. 3 can still succeed numerically without the state being a uniform ferromagnetic precession.

**Standard practice.** Show the f(Hr) data and fit at 340-350 K, and M(H) over the resonance fields.

**Strongest reading.** The 340-350 K spectra can be fitted with Eq. 3 to give effective parameters; uniform precession is asserted, not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13, Fig. S1(b)
- **Would settle it:** the 340-350 K f(Hr) data with fit residuals and M(H) at the same fields.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07 (F-03, G-01), D-08 (G-01)
- Registry changes made in this phase: none
