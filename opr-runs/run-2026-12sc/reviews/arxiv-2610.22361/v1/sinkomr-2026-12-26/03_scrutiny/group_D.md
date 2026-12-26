# Phase 3: Group D, Thermal Hall data and two-band analysis

### D-01: Low-field sign reversal on cooling

**Claim (verbatim).** "resolving a prominent sign inversion below 1 T on cooling [Fig. 2(a)]. With increasing field, this sign reversal is rapidly suppressed" (p. 3; Fig. 2(a))

**Internal evidence.** Fig. 2(a) shows +0.13e-2 W K-1 m-1 T-1 at 2.23 K and 0.5 T, crossing zero near 4 K, and about zero at 1 T and 2.7-3 K. Several consecutive points on a smooth curve support it. One sample is measured and no error bars are drawn. The amplitude at 2.1 K is judged separately (D-02).

**Literature.** Sign changes of this kind are reported for other multiband systems [C-013].

**Alternatives.** Misalignment leakage is handled by antisymmetrization with zero-field cooling; vortex-history effects are addressed only by protocol.

**Standard practice.** A repeat on a second sample would strengthen it (P-7).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** At 0.5 T κxy is positive below about 4 K and negative above; the positive part disappears by 1-2 T.

### D-02: Sharp low-field peak at 2.1 K

**Claim (verbatim).** "accompanied at 2.1 K by a sharp low-field peak below 1 T [Fig. 2(b), inset]" (p. 3; Fig. 2(b))

**Internal evidence.** From the figure's vector coordinates, Fig. 2(b) gives κxy/T = 1.4e-3 W K-2 m-1 at 2.1 K, 0.5 T; Fig. 2(a) gives 0.13e-2 × 0.5/2.23 = 0.30e-3 at 2.23 K, while being flat from 2.2 to 2.9 K. The peak reaches 2.2e-3 at 0.2 T. At 0 T, where κxy must vanish, the 2.1 and 2.4 K sweeps read +0.4e-3 and -0.45e-3. At 2.4 K and above the two data sets agree.

**Literature.** A low-field κxy peak exists in CeCoIn5 [C-010].

**Alternatives.** Vortex pinning history (the two protocols differ), imperfect antisymmetrization while κxx changes steeply with field, or a real strong temperature dependence between 2.1 and 2.23 K.

**Standard practice.** Error bars, repeated sweeps and field-cooled comparison (P-11).

**Strongest reading.** A positive low-field signal at 2.1 K whose size is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); paper: Fig. 2(b)
- **Would settle it:** Repeat 2.1 K and 2.25 K by both protocols, field-cooled and zero-field-cooled, with error bars.
- **Summary:** The field sweep is about five times larger at 0.5 T than the temperature sweep at 2.23 K, and is not zero at zero field.

### D-03: Phonon skew scattering excluded

**Claim (verbatim).** "the exponential freeze-out of both signed channels as T → 0 [Fig. 3(b)]—in stark contrast to the large phonon peak in κph [Fig. 1(d)]—rules out any anomalous phonon skew-scattering contribution in the vortex state." (p. 3; Fig. 3(b))

**Internal evidence.** Fig. 3(b) plots modelled |κxy,e| and |κxy,h|, which vanish as T → 0 by construction. No measurement below 2.1 K is shown, and at 2.1 K the measured signal exceeds the model several-fold (D-07), leaving room for another contribution.

**Literature.** Not needed.

**Alternatives.** Phonon or vortex skew scattering adding to the low-field signal.

**Standard practice.** Test with data: low-temperature κxy against κph, or a sample with different phonon scattering (P-3).

**Strongest reading.** The normal-state near-agreement with Wiedemann-Franz suggests an electronic signal above Tc.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** κxy below 1 K, or the model residual compared with κph(T,H).
- **Summary:** Fig. 3(b) is the two-band model itself, not data, so it cannot exclude a contribution the model omits.

### D-04: Curves are Eq. (1) with zero-field BRT factors

**Claim (verbatim).** "where Re,h (T ) ≤ 1 are the parameter-free BRT suppression factors fixed by specific heat for the electron and hole gaps." (p. 3, Eq. (1); Fig. 3(a) caption)

**Internal evidence.** Curve coordinates were read from the PDF and compared with Eq. (1) using Table S1 gaps and Fig. 3(d) coefficients. With zero-field R(T) the rms mismatch grows from 0.18e-3 at 0.5 T to 0.85e-3 at 4 T. With ∆i(T,H) = ∆i(T)·sqrt(1 - H/Hc2(T)) it is 0.02e-3 or less at all six fields. The supplement states this scaling for the mixed-state κxx model (Eq. (19), H < 0.75 Hc2), not for Eq. (1), which writes Re,h(T) and argues the factorization from the low-field limit. The plotted fits therefore use R(T,H), also above 0.75 Hc2. See figures/fig3a_eq1.png.

**Literature.** Not needed.

**Alternatives.** A different field law could also fit.

**Standard practice.** State the model actually fitted (P-4).

**Strongest reading.** The factors are fixed by the specific-heat gaps, with no extra free parameter, once the supplement's field scaling is applied to them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); paper: Eq. (1); paper: SM, BRT model in the mixed state
- **Would settle it:** Eq. (1) rewritten with Re,h(T,H) and the field range of the scaling.
- **Summary:** The drawn curves apply the supplement's sqrt(1 - H/Hc2(T)) gap scaling, which Eq. (1) and its description omit.

### D-05: Fit captures the temperature evolution and sign reversal

**Claim (verbatim).** "Fitting Eq. (1) over 2.3 K < T < 5.8 K under the normal-state boundary condition be (H)−bh (H) = µ0 H accurately captures the low-field temperature evolution and sign reversal" (p. 3; Fig. 3(a))

**Internal evidence.** The drawn curves miss the plotted data by 0.34e-3 W K-2 m-1 T-1 rms at 0.5 T, up to 0.6e-3 between 4 and 5.5 K (rms 0.12-0.31e-3 at 1-4 T), with one coefficient free at each field. be and bh do not follow from the mobilities: in the normal state ce µe and ch µh would give bh/be = 0.45, the fits give 0.74 at 0.25 T and 0.26 at 4 T. Guides to be and bh reach about 0.5 T at H = 0 although each is proportional to |tan θi|, which vanishes there. No fit uncertainties of method are given.

**Literature.** Not needed.

**Alternatives.** Other one-parameter forms per field.

**Standard practice.** Report the fit, residuals and the constraint from Eq. (10) (P-4).

**Strongest reading.** A flexible two-band form follows the sign and the overall trend of the sweeps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); paper: Fig. 3(d)
- **Would settle it:** Fit with coefficients fixed from mobilities, or show how χ² depends on them and on the gap assignment.
- **Summary:** Sign and trend are followed with one free coefficient per field, but the 0.5 T curve misses data by up to 0.6e-3.

### D-06: Crossover near 1 T

**Claim (verbatim).** "the extracted coefficients be (H) and bh (H) reveal a crossover near 1 T from compensated two-carrier transport to an electron-dominated regime [Fig. 3(d)]" (p. 3; Fig. 3(d))

**Internal evidence.** be - bh = µ0H is imposed, so only the sum is fitted. bh stops rising above 1 T, but be > bh at all fields and "compensated two-carrier" is not defined by the numbers. The result depends on the gap field law used in the fit (D-04).

**Literature.** None.

**Alternatives.** Change of slope produced by the assumed ∆(H).

**Standard practice.** Refit under alternative field laws (P-4).

**Strongest reading.** The fitted bh is flat above 1 T under the model used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** be, bh under several gap field laws, with uncertainties.
- **Summary:** The break depends on the fit model and on dashed guides, and be exceeds bh on both sides.

### D-07: Coefficients account for the low-field peak

**Claim (verbatim).** "directly accounting for the low-field peak observed at base temperature in Fig. 2(b)." (p. 3)

**Internal evidence.** At 2.1 K with the Fig. 3(d) coefficients and either gap law, κxy/T = 0.26, 0.37, 0.44, 0.46e-3 W K-2 m-1 at 0.25, 0.5, 0.75, 1 T. Fig. 2(b) shows 2.1, 1.4, 1.1, 0.0e-3: about 8 and 4 times larger at 0.25 and 0.5 T, and the opposite field dependence. See figures/peak_2p1K.png.

**Literature.** Not needed.

**Alternatives.** With these coefficients even Re = 0, Rh = 1 gives only 1.1e-3 at 0.25 T, about half the measured value.

**Standard practice.** Overlay model and field sweep (P-6).

**Strongest reading.** The model reproduces the sign at 2.1 K, not the peak.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); paper: Fig. 3(d); paper: Eq. (1)
- **Would settle it:** A model curve drawn over Fig. 2(b).
- **Summary:** Eq. (1) with the fitted coefficients gives 0.26-0.46e-3 at 2.1 K and 0.25-1 T, rising with field; the data peak at 2.2e-3 near 0.2 T.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
