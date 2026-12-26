# Group C: low-temperature characterization

### C-01: Tc values

**Check.** The dotted lines of Fig. 5(a) sit at the quoted values, within the transitions. D5 is about 0.12 K lower, more than the quoted widths. The shoulders are treated under A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values match the curves.

### C-02: σ1 falls on cooling

**Check.** Fig. 4(b): σ1 at 10 K and 4.5 K is well below the 20 K value between about 10 and 55 cm⁻¹.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the data.

### C-03: sub-gap σ1 from thermal quasiparticles

**Claim (verbatim).** "In the low-frequency range below 2∆, the thermal quasiparticle excitation gives rise to the value of σ1" (Sec. III.B, p. 4)

**Internal evidence.** At 4.5 K, T/Tc ≈ 0.33 and Δ/kT ≈ 16 cm⁻¹ × 1.44 K·cm / 4.5 K ≈ 5, so thermal quasiparticles are few; the paper's own MB curve is near zero below the gap. The data are about 0.5–0.7×10³ Ω⁻¹cm⁻¹ at 17–33 cm⁻¹ and rise to about 15×10³ below 5 cm⁻¹, more than the 20 K normal-state value of 8×10³; at about 8–14 cm⁻¹ they fall to the axis or below it, inside the 10–55 cm⁻¹ fit window. At 10 K the data follow the MB shape and exceed it by about 1×10³ near 25 cm⁻¹ (2.3 against 1.3×10³), so the MB thermal term is more than half of the signal there.

**Literature.** Pracht et al. report setup standing waves and diffraction as severe below 10 cm⁻¹ [C-002], and excess sub-gap σ1 beyond MB theory in granular Al [C-003].

**Alternatives.** Instrumental artefacts at low frequency, stray or leaked radiation, or excess absorption from disorder or inhomogeneity. The paper addresses none.

**Standard practice.** Mark the unreliable range and separate excess from thermal contributions (P-22, P-23).

**Strongest reading.** At 10 K, MB thermal quasiparticles account for the larger part of the sub-gap σ1 above about 10 cm⁻¹; they do not account for the measured values at 4.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** A noise floor and reference-repeat spectrum for the TDS setup.
- **Summary:** Thermal quasiparticles explain much of the 10 K sub-gap σ1, but the paper's own MB curve gives nearly none at 4.5 K, where the data lie above it.

### C-04: MB fit of σ1

**Claim (verbatim).** "The σ1 in the superconducting state is fitted based on Mattis-Bardeen theory [58], [59] with 2∆ as the fitting parameter and with 10–55 cm-1 as the fitting range." (Sec. III.B, p. 4)

**Internal evidence.** The fit is shown (Fig. 4b) for D3 at three temperatures. It follows the data above the gap; it falls below them inside the gap (C-03). No goodness of fit or dependence on the 10–55 cm⁻¹ window is given, and only D3 spectra are shown.

**Literature.** MB analysis is standard [C-003].

**Alternatives.** An excess sub-gap σ1 inside the fit window can shift the fitted 2Δ.

**Standard practice.** Show the effect of the window on 2Δ (P-14).

**Strongest reading.** The fit was done as stated and describes the above-gap σ1; its effect on 2Δ is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** A statement of what was done, matched by the figure; fit quality is taken up under C-07.

### C-05: Lk from σ2

**Claim (verbatim).** "σ2 (ν → 0) is extrapolated to calculate ns . The sheet kinetic inductance Lk is then derived" (Sec. III.B, p. 5)

**Internal evidence.** σ2 and the MB curve agree from about 7 to 40 cm⁻¹ (Fig. 4c). Cross-check: Lk ≈ ħRs/(πΔ0) with DC Rs at 14.5 K and the quoted Δ0 gives 2.54, 2.59, 2.74 pH/sq for D1, D3, D5, against 2.85, 2.84, 3.09 reported, reported values higher by 10–13 %.

**Literature.** The relation is as in [C-003].

**Alternatives.** A reference substrate of different thickness (Δd ≠ 0 while Δd = 0 is assumed) would change σ2: at 15 cm⁻¹ a 10 µm mismatch adds a phase of about 0.23 rad, about 2 % on σ2 for this film.

**Standard practice.** State the extrapolation and its sensitivity (P-2).

**Strongest reading.** Lk of the right size is obtained, consistent with the dirty-limit estimate to 10–13 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Eqs. 4, 5; C-003
- **Summary:** Standard route, and the result agrees with the dirty-limit estimate within 10–13 %.

### C-06: Tc and gap vary little

**Claim (verbatim).** "the critical temperature and energy gap exhibit little variation." (Abstract; Sec. III.B)

**Internal evidence.** Tc: 13.81, 13.80, 13.68 K, a spread of 0.9 %. 2Δ0: 32.04, 32.55, 32.33 cm⁻¹, a spread of 1.6 %. In Fig. 5(b) the raw points of the three pieces at equal temperature differ by up to about 3 cm⁻¹.

**Literature.** None needed.

**Alternatives.** A real variation smaller than the gap resolution would be hidden.

**Standard practice.** An uncertainty on 2Δ0 (P-16).

**Strongest reading.** Tc varies by about 1 % and the gap shows no difference above a few per cent among three pieces on one line of wD.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d,e
- **Summary:** Both vary far less than the 9 % seen for Lk at D5, within the resolution of the data.

### C-07: 2Δ0 values

**Claim (verbatim).** "The fitting curves are plotted, and 2∆0 for each sample are shown in the inset of Fig. 5(b)." (Sec. III.B, p. 5)

**Internal evidence.** Values come from Eq. 3 fits with Tc fixed. Residuals in Fig. 5(b) are about +2.5 cm⁻¹ at 6 K and −3 to −4.5 cm⁻¹ at 11–12 K, several times the 0.5 cm⁻¹ spread between pieces. D3 alone has points at 1.6 and 4.5 K. No uncertainty is given. 2Δ0/kBTc = 32.3 cm⁻¹ / (13.8 K × 0.695 cm⁻¹/K) ≈ 3.4.

**Literature.** Eq. 3 is Sheahen's empirical rule [C-006].

**Alternatives.** A different temperature law or T coverage would move 2Δ0 by more than the quoted differences.

**Standard practice.** Error bars and a free-residual check (P-14, P-17, P-19).

**Strongest reading.** 2Δ0 ≈ 32 cm⁻¹, with an uncertainty of order 1 cm⁻¹ that the paper does not state; differences between pieces are not resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-006
- **Would settle it:** Fit uncertainties, and D1 and D5 data below 6 K.
- **Summary:** Plausible values, but fit residuals exceed the differences between pieces and no uncertainty is given.

### C-08: Lk0 values

**Claim (verbatim).** "the zero-temperature sheet kinetic inductance Lk0 as the fitting parameter is obtained and shown in the inset of Fig. 5(c)" (Sec. III.B, p. 5)

**Internal evidence.** Inset values 2.85, 2.84, 3.09 pH/sq. Eq. 6 is a two-fluid law applied to data obtained with MB fits; points at 13 K depart from the curves. No uncertainty is given, although δLk0 is compared with Rs at the few-per-cent level.

**Literature.** Pracht et al. use the same two-fluid law for superfluid density [C-003].

**Alternatives.** Phase-reference error (Δd) and fit-window choice could move each value by a few per cent.

**Standard practice.** Uncertainty from repeat cooldowns or fits (P-18, P-19).

**Strongest reading.** Lk0 ≈ 2.8–3.1 pH/sq, with D5 highest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** Uncertainties on Lk0, including repeat mounting of one piece.
- **Summary:** Values are plausible but carry no uncertainty.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-08
- Registry changes made in this phase: none
