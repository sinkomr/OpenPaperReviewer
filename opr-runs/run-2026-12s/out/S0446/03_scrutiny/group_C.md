# Group C: Resonator spectroscopy

### C-01: Response is shown at the resonator and at probe self-resonances, not

**Claim (verbatim).** "demonstrates that the SOT can serve as a local broadband microwave probe" (Sec. 3, p. 6; title)

**Internal evidence.** Fig. 2 covers 4.100 to 4.105 GHz. Fig. 8 sweeps 2 to 6 GHz at 0 dBm supplied (about -23 dBm at the sample by Table 1's losses, more than the -26 dBm of Fig. 2), and Ic dips only near 2.2, 2.37, 2.56, 2.87, 3.09 and 4.10 GHz; elsewhere no change is visible. SI 7.3 also reports that the 4.102 GHz resonance is seen "even when the tip is not positioned near the resonator". The paper states the probe self-resonances and the non-local coupling, but the title and this sentence do not carry those limits.

**Literature.** [31] reports Josephson tip detection up to 200 GHz with fitted coupling [C-001]; [37] imaged rf fields to about 12.5 GHz and names cavity resonances of its sensor substrate as the limit [C-004].

**Alternatives.** The absence of response between resonances could be poor coupling or filter rejection; either way broadband detection is not shown.

**Standard practice.** A transfer function across the band (P-9).

**Strongest reading.** The SOT reads out, with DC electronics, microwave signals at frequencies where probe or circuit coupling is strong enough; around the 4.10 GHz resonator this gives a usable spectrum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; paper: SI 7.3, p. 13
- **Would settle it:** Response versus frequency with a known field at the tip, and tip-position dependence of the resonance signal.
- **Summary:** Response is shown at the resonator and at probe self-resonances, not across a broad band, and is not confined to the tip position.

### C-02: The shift and jump appear in both, but the SQUID resonance sits about

**Claim (verbatim).** "local spectroscopy reproduces the power-dependent resonance and nonlinear bifurcation observed in microwave transmission measurements" (Abstract; Sec. 3, Fig. 2c, d)

**Internal evidence.** Both show a downward shift with power and a jump at -26 dBm. Positions of the extrema read at 300 dpi (± 0.05 MHz): transmission 4.10241, 4.10197, 4.10074 GHz; SQUID 4.10183, 4.10137, 4.10050 GHz at -40, -33, -26 dBm. Differences 0.58, 0.60, 0.23 MHz. The linewidth fr/Ql = 4102.4 MHz / 5030 = 0.82 MHz, so the low-power offset is about 0.7 linewidth. The text quotes fr = 4.1024 GHz from the transmission trace.

**Literature.** [56] on nonlinear resonators was not opened.

**Alternatives.** Loading of the resonator by the probe held at the shorted end, a different temperature or cooldown for the two data sets, or a frequency-reference difference. The paper does not say where the tip was during the VNA traces and tests none of these. Defence: Sec. 3 claims the same behaviour (shift and jump), which is shown; no passage reports or explains the offset, and the shifts from -40 to -26 dBm also differ (1.67 and 1.33 MHz).

**Standard practice.** The same transmission measurement with tip engaged and retracted, recorded together with the SQUID trace (P-11).

**Strongest reading.** The SQUID trace follows the same qualitative nonlinear evolution (shift, asymmetry, jump) as transmission.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, d
- **Would settle it:** Simultaneous S21 and ΔIc sweeps, and S21 with the tip retracted.
- **Summary:** The shift and jump appear in both, but the SQUID resonance sits about 0.6 MHz below the transmission one in the two lower-power traces, which the paper does not report.

### C-03: The plotted quantity cannot be identified: its values exceed the legend

**Claim (verbatim).** "Figure 2c shows the change in transmission (S21 ), scaled by the input power" (Sec. 3, p. 6; Fig. 2c)

**Internal evidence.** Legend powers: -40, -33, -26 dBm = 0.10, 0.50, 2.51 µW. Plotted minima: about -0.34, -1.44, -6.1 "µW", ratios 3.4, 2.9, 2.4. If Pin is the legend power (the caption's "input powers"; Sec. 2, p. 5 says reported powers are those at the waveguide), a change in transmitted power cannot be this large. Table 1 (SI 7.6) however uses Pin for the generator power, 23 dB higher, under which the values are possible. The paper does not say which applies.

**Literature.** None needed.

**Alternatives.** A dB dip depth (the ratios would read as -3.4, -2.9, -2.4 dB) multiplied by a linear power; or a VNA port power different from the legend. Both are the review's inference.

**Standard practice.** State the plotted quantity and show |S21| in dB or linear units.

**Strongest reading.** The frequency positions and shapes of the dips are unaffected; the depth cannot be interpreted or compared with ΔIc without a definition of the axis.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; paper: SI 7.6, Table 1
- **Would settle it:** The raw S21 traces and the definition of the plotted quantity.
- **Summary:** The Fig. 2c axis is not defined well enough to check: its values exceed the legend power, though not the generator power as Table 1 uses the term.

### C-04: Matches the red trace within reading

**Claim (verbatim).** "The sample shows a resonance frequency of fr = 4.1024 GHz (red curve) and a loaded quality factor of 5030" (Sec. 3, p. 6)

**Internal evidence.** Red minimum read at 4.10241 GHz; fr/Ql = 0.82 MHz is consistent with the dip width. No fit or uncertainty is shown. The design and the Sonnet model give 4.8 GHz, 17% higher than measured, which the paper states without explanation.

**Literature.** None.

**Alternatives.** None for the measured values.

**Standard practice.** A fit would be normal.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Matches the red trace within reading precision.

### C-05: Response at the magnetic antinode supports magnetic pickup, but electric

**Claim (verbatim).** "In the previous section, we demonstrated that the SOT is sensitive to the magnetic component of an applied microwave field" (Sec. 4, p. 7)

**Internal evidence.** Section 3 says the λ/4 geometry "enables distinguishing" electric and magnetic sensitivity, but no data are taken at the open end. The resonator data are at the shorted end, where the paper says the magnetic field is maximum and the electric field vanishes (p. 6), and the flux-only model of Sec. 4 follows the line cuts approximately. Both support magnetic pickup; neither bounds an electric part collected by the extended arms.

**Literature.** None.

**Alternatives.** Electric (capacitive) coupling to the extended arms.

**Standard practice.** A measurement at the electric antinode.

**Strongest reading.** The SOT responds to the microwave magnetic field (current) of the resonator; whether it also responds to the electric field is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 6; paper: Fig. 3d, e
- **Would settle it:** ΔIc at the open end versus the shorted end at the same drive.
- **Summary:** Response at the magnetic antinode supports magnetic pickup; no open-end measurement tests electric coupling.

### C-06: Within the plotted window Ic is suppressed only across the

**Claim (verbatim).** "A reduction in Ic (black dots) is observed only at the resonance frequency of the resonator due to the enhanced microwave fields at resonance" (Sec. 3, p. 6; Fig. 2e)

**Internal evidence.** Fig. 2e: Ic returns to about 76 µA away from the resonance (upper end); at the low end it is about 74 µA, consistent with the tail of the lower branch. Fig. 8 supports the same over a wider range apart from probe resonances.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Adequate.

**Strongest reading.** Within the 5 MHz window and apart from the probe resonances.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** Within the plotted window Ic is suppressed only across the resonance.

### C-07: The resonance is visible over the feedline; attributing it to lead

**Claim (verbatim).** "due to the non-local coupling of the superconducting contact leads, the CPW resonance can be seen in this measurement at 4.102 GHz" (SI 7.3, p. 13)

**Internal evidence.** A dip near 4.10 GHz is visible in Fig. 8 with the tip over the feedline.

**Literature.** None.

**Alternatives.** A hanger resonator changes the current in the feedline itself near the coupler at resonance (reflection sets up a standing wave), which a local detector over the feedline would also see.

**Standard practice.** A comparison at several distances from resonator and coupler.

**Strongest reading.** The resonance is detectable with the tip over the feedline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** The signal versus distance from the resonator, on both sides of the coupler.
- **Summary:** The resonance is visible over the feedline; attributing it to lead pickup of the distant resonator is one of two explanations.

### C-08: Coupling resonances outside the sample line are indicated; that they

**Claim (verbatim).** "these resonances are attributed to self-resonances of the whole probe" (SI 7.3, p. 13)

**Internal evidence.** No matching peaks in diode transmission (Fig. 7a). The paper's own wording for the eigenmode is "likely".

**Literature.** [61] concerns LC resonances of SQUID susceptometers driven by the Josephson oscillation and seen in their IV curves, not absorption of external radiation by a tip [C-003]; it supports the existence of probe LC resonances only in part.

**Alternatives.** Resonances of the wiring, the probe holder or the sample enclosure; the diode sees transmission, not the field radiated to the tip.

**Standard practice.** Repeat with the probe far from the sample or with another probe.

**Strongest reading.** The dips come from the frequency dependence of coupling to the SQUID and not from the CPW.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 8; C-003
- **Would settle it:** The same sweep with a second probe or with the tip far from the chip.
- **Summary:** Coupling resonances outside the sample line are indicated; that they belong to the probe is not tested.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
