# Group F: Twin-boundary conduction

### F-01: similar length scales

**Claim (verbatim).** "Due to the similarity of phase coherence lengths and twin boundary spacings (∼100 nm), we consider the role of twin boundaries as additional conducting paths." (Abstract)

**Internal evidence.** l_phi runs from about 50 to 135 nm with temperature (Fig. 3), and the 100 nm spacing is unsupported (D-05). No mechanism connects a dephasing length to boundary conduction.

**Literature.** Not needed.

**Alternatives.** Coincidence.

**Standard practice.** Vary twin density and observe the transport response (P-6).

**Strongest reading.** It is a reason to examine twins.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Sec. V
- **Would settle it:** Films with controlled twin density.
- **Summary:** A numerical coincidence can motivate the question but is not evidence of a link.

### F-02: Drude-plus-twin model

**Claim (verbatim).** "any carriers localized at the 60◦ twin boundaries contribute to the longitudinal conductivity" (Sec. V, Eq. (9a), p. 5-7)

**Internal evidence.** In the model, boundary carriers add to sigma_xx only (Eqs. 8, 9a), which follows for w much less than a. The rest of Eq. (9) is one carrier with mobility mu. If mu were constant, Eq. (10) would return the same value at every B; in Fig. 8 it falls from about 175 to 124 cm^2/Vs for sigma_twin = 0, and no curve is flat. The paper calls mu an effective mobility expected to fall with field (p. 7), but models no second carrier or other cause. Separately, Eq. (6), R_Hall = B/(n_twin e h), has units of ohm per metre; a factor w is missing. The w to 0 limit is unaffected.

**Literature.** Multi-channel Drude analysis is the usual treatment.

**Alternatives.** A second carrier species or channel, which the model omits.

**Standard practice.** A fit with residuals, two or more carriers (P-17).

**Strongest reading.** A boundary network would add a conduction term; boundary carriers would enter sigma_xx in this model. A constant-mobility single carrier does not describe the measured tensor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (9), (10), Fig. 8
- **Would settle it:** A simultaneous multi-carrier fit of sigma_xx(B) and sigma_xy(B) with and without a shunt term.
- **Summary:** The added sigma_xx term follows within the model, but mu(B) varies, so the rest needs more than one constant-mobility carrier.

### F-03: upper bound on twin conductivity

**Claim (verbatim).** "an analysis of the longitudinal magnetoconductivity yields an upper bound of 7.3 × 10−4 S for twin boundary conductivity" (Abstract)

**Internal evidence.** The data bound s = sigma_twin h/a at 7.3e-5 S (about 19 percent of the zero-field sheet conductance 1/2.6 kOhm). For carriers of one sign, sigma_xy/(B(sigma_xx - s)) cannot rise with B, so the rising slope is a valid rejection criterion even with several carriers, though the paper argues it with one. sigma_twin = s a/h: with a = 100 nm, h = 10 nm gives 7.3e-4 S, h = 21 nm gives 3.5e-4 S (Fig. 6e shows a twin crossing a film about 21 nm thick, by its scale bar), and h = 34 nm, if twins cross the transport film, 2.1e-4 S. Shallower twins would raise the ceiling. One film, one 13-14 T window, no uncertainty.

**Literature.** Field dependence of mobility is cited to [35], [36], not opened.

**Alternatives.** Electron-hole mixing breaks the monotonicity argument and the bound. Any field-independent parallel path, not only twins, is bounded equally.

**Standard practice.** Uncertainty from a, h, geometry factors and fit window (P-4).

**Strongest reading.** If all carriers are of one sign, a field-independent parallel sheet conductance in pn thick is at most about 7e-5 S.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, p. 7, Fig. 6e, Table I
- **Would settle it:** Measured a and h per film and a multi-carrier fit with uncertainties.
- **Summary:** A bound on the shunt sheet conductance holds under assumptions; the per-boundary value depends on an assumed a/h.

### F-04: twin mobility

**Claim (verbatim).** "resulting in a carrier mobility as high as 142 cm2 /(V·s)" (Abstract)

**Internal evidence.** 7.3e-4 S / (3.22e17 m^-2 x 1.6e-19 C) = 0.0142 m^2/Vs = 142 cm^2/Vs: arithmetic correct. The numerator is an upper bound (it may be zero), the denominator an unverified DFT number for a different composition. With h = 34 nm the ceiling is about 40 cm^2/Vs (about 70 at 21 nm); with a = 200 nm, h = 10 nm about 280.

**Literature.** Not needed.

**Alternatives.** Twin mobility near zero is equally consistent with the data.

**Standard practice.** Propagate assumptions (P-4).

**Strongest reading.** Given a = 100 nm, h = 10 nm, one carrier sign and n = 3.22e13 cm^-2, the twin mobility is at most about 142 cm^2/Vs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V, p. 7
- **Would settle it:** A measurement on samples with different twin densities.
- **Summary:** It is a ceiling built from a ceiling and an assumed density, not a measured mobility.

### F-05: demonstration of twin conduction

**Claim (verbatim).** "we demonstrate the role of 60◦ twin boundaries in providing additional conduction paths in (Bi1−x Sbx )2 Te3 thin films" (Sec. I, p. 1)

**Internal evidence.** The transport analysis gives only an upper limit, and zero twin conductance satisfies it (the lowest curve of Fig. 8 is monotonic). No film without twins, no twin-density series and no local transport or spectroscopy on a boundary is reported. The DFT result is a calculation on an idealized cell. The abstract ("we consider", "upper bound") is more cautious than this p. 1 sentence, but no passage reports a measurement that requires twin conduction.

**Literature.** Kim et al. [C-004] varied twin density in Bi2Te3 and saw electron density rise and mobility fall; that does not show conduction along the boundaries in these films.

**Alternatives.** Bulk, interface-layer and surface channels account for any conduction seen.

**Standard practice.** Twin-density variation, scanning tunneling spectroscopy on a boundary, or transport anisotropy (P-6, P-10).

**Strongest reading.** Calculations suggest 60 degree twins could host conducting states; transport limits but does not detect their conductance.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. V, Fig. 8, p. 7
- **Would settle it:** Transport on films of matched composition and thickness with measured, different twin densities.
- **Summary:** No measurement requires any twin-boundary conduction.

### F-06: new understanding of twin contributions

**Claim (verbatim).** "These results provide a new understanding of the contributions of twin boundaries to carrier conduction in non-degenerate TIs" (Sec. VI, p. 8)

**Internal evidence.** The statement depends on F-05.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-9.

**Strongest reading.** The work frames a hypothesis about twin conduction worth testing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: Sec. VI
- **Would settle it:** The experiment of F-05.
- **Summary:** It rests on a twin contribution that was not detected.

## Group F summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
