# Group D: RF rectification

Re-read before this group: Sec. 2.3 (p. 6), Sec. 4.3, Fig. 4 and caption (220 dpi), Figs. 2b–e for comparison. Read for this group: [16] (C-001).

### D-01: DC response against temperature and field

**Check.** Fig. 4b shows VDC(B) at 2–16 K and Fig. 4c VDC(T) at fields between −9 and 9 T, at 2.05 GHz and 0 dBm, reaching about 36 μV in magnitude and vanishing above about 12 K. The data are antisymmetrized (D-02), so the plotted voltage is the odd-in-field part. As a statement of what was measured, the claim holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Antisymmetrization removes "other minor effects"

**Claim (verbatim).** "all the data are antisymmetrized to exclude other minor effects" (Sec. 2.3, p. 6)

**Internal evidence.** The paper says that changing temperature or field "would induce an external radio signal inside the chamber and result in an additional symmetric DC response". The size of the removed symmetric part is never shown, so "minor" is not demonstrated (P-15). Antisymmetrization is a sound way to isolate an odd-in-field signal, but it also makes odd symmetry a property of the processing rather than a finding for Fig. 4b, c.

**Literature.** None.

**Alternatives.** A large even-in-field DC response, for example from rectification at contacts or at the voltmeter input (P-49) or from heating, would be hidden by the processing and would bear on the mechanism (D-06).

**Standard practice.** Show raw ±B data or the even part alongside the odd part (P-14, P-15).

**Strongest reading.** The odd-in-field part of VDC is isolated; the size of the removed part is unknown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 6 (symmetric part not shown)
- **Would settle it:** raw VDC(+B) and VDC(−B) curves, or the symmetric part, at one temperature.

### D-03: VDC follows R2ω

**Claim (verbatim).** "The field- and temperature-dependent DC responses exhibit similar characteristics to those of the second-harmonic resistance (Figures 2c and e), suggesting a close correlation between nonreciprocal transport and DC rectification." (Sec. 2.3, p. 6)

**Internal evidence.** The shapes agree closely: VDC(B) in Fig. 4b has the same odd, saturating-then-falling form as R2ω(B) in Fig. 2e; VDC(T) at 9 T in Fig. 4c peaks near 5–6 K and vanishes near 12 K, like R2ω(T) in Fig. 2c. The sign comparison is muddled by D-04. The claim is worded as a correlation, which the figures show.

**Literature.** The same correspondence was the main evidence in [16] for NbSe2 [C-001].

**Alternatives.** A correlation in shape is also expected if both signals are thermoelectric (B-04, D-06); this does not affect the correlation itself.

**Standard practice.** A quantitative comparison would be stronger (P-74); for a correlation claim the shapes suffice.

**Strongest reading.** VDC and R2ω have the same field and temperature dependence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Fig. 4c field labels

**Claim (verbatim).** "Rectification response versus temperature with RF signal applied under different magnetic fields." (Fig. 4c caption, p. 16)

**Internal evidence.** In Fig. 4b, VDC is positive for B > 0 (for example about +35 μV at +8 T and 4 K). In Fig. 4c, by its colour scale, the red curves (B > 0) are negative and the blue curves (B < 0) positive, about −35 μV at +9 T near 5 K. Both panels are at 2.05 GHz and 0 dBm. Fig. 2c gives R2ω > 0 for B > 0, and the paper's equation puts VDC and the 2ω term on the same factor γB, so Fig. 4b agrees with Fig. 2c and Fig. 4c does not. One of the two panels carries a sign or label error (P-3, P-5).

**Literature.** None.

**Alternatives.** Different sign conventions for the two panels, not stated.

**Standard practice.** Consistent sign conventions across panels.

**Strongest reading.** Fig. 4c shows VDC(T) at several fields; the sign assigned to each field disagrees with Fig. 4b.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4b against Fig. 4c; Fig. 2c
- **Would settle it:** a corrected colour scale or a statement of the sign convention used in each panel.

### D-05: 2ω and DC terms share the factor γB

**Check.** For V = R0 I (1 + γBI) with I = √2 I0 sin ωt, the I² term gives γBR0I0² (1 − cos 2ωt), i.e. a DC term and a 2ω term of equal amplitude; the paper's equation (p. 6) writes this as γBR0I0² sin(2ωt − π/2) + γBR0I0². This is the expansion used in [16], which states that "the second term and the third DC term carry the same γB term" [C-001].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: The rectenna builds on the nonreciprocal superconducting response

**Claim (verbatim).** "Building on this nonlinear superconducting response, we demonstrate a nickelate superconducting rectenna" (Abstract; title; Fig. 4c caption: "indicating the same origin of the nonreciprocity and rectification")

**Internal evidence.** The evidence is the shape correspondence of D-03 and the equation of D-05. No quantitative test is made: the RF current induced in the film is not estimated, so VDC is not compared with γBR0I0² using γ from Fig. 2f (P-74). Taking the paper's own numbers, VDC ≈ 36 μV with |γ| ≈ 3 T⁻¹A⁻¹, B = 9 T and R0 ≈ 100 Ω would need I0 = (36 × 10^−6/(3 × 9 × 100))^1/2 ≈ 115 μA of RF current in the film at 0 dBm into the emitter; whether that is realistic for the near-field coupling used is not discussed. The emitter is a resistor dissipating up to 1 mW (0 dBm) to 100 mW (20 dBm) next to the sample (Sec. 2.4), and the paper itself attributes the fall of VDC at high power to "the heating effect induced by the RF input" (p. 7). No measurement separates rectification of RF current from a heat-driven signal: for example, driving the emitter with DC or low-frequency current at the same dissipated power, or measuring the film temperature with RF on (P-59, P-60, P-66).

**Literature.** A vertical or lateral temperature gradient in a superconducting film in field produces a Nernst voltage that is odd in B; superconducting fluctuations alone generate a measurable Nernst signal near and above Tc [C-012, abstract]. With ∇T along z and B in-plane perpendicular to the measured direction, such a voltage lies along the measured direction and could share the field and temperature dependence of R2ω. Thermal gradients are known to mimic current-induced harmonic signals [C-011, abstract]. [16] attributes its antenna response to rectification by vortex flow in asymmetric pinning, using the same shape-correspondence argument [C-001]; it does not address heating either.

**Alternatives.** (1) Nernst voltage from heat delivered by the emitter: odd in B, same T and B dependence, linear in RF power as rectification is (Fig. 5d). Not excluded. (2) Rectification of RF current that does not involve the superconducting nonreciprocity, for example at contacts: would be largely even in B and removed by D-02. (3) Bolometric change of a DC offset: even in B, removed by D-02.

**Standard practice.** For a rectenna claim, show the response is to the RF field rather than to heat (P-66, P-73), and compare VDC with the transport γ quantitatively (P-74).

**Strongest reading.** RF power applied to a nearby emitter produces an odd-in-field DC voltage in the film with the same field and temperature dependence as R2ω; that it arises from rectification of RF current by the film's nonreciprocal response, rather than from a thermoelectric response to emitter heating with the same symmetry, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 2f, 4b, 4c; Sec. 2.4, p. 7 (heating noted); C-001; C-011; C-012
- **Would settle it:** VDC measured with the emitter driven by DC (or kHz) current at the same dissipated power as the RF runs, at the same T and B.

### D-07: Microwave excitation produces a measurable DC voltage

**Check.** Fig. 4e shows VDC switching between about 1 μV and about 17 μV as a 10 dBm RF signal is turned off and on, about ten times, and Fig. 5b shows clean on/off steps of about 0.5–1.5 μV at 14.8, 21.6 and 34.6 GHz with a noise of about 0.05 μV. The device converts applied microwave power into a DC voltage, whatever the mechanism (D-06). T, B and frequency for Fig. 4e are not stated (P-71).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Maximum output power at load matched to the sample, about 350 Ω

**Claim (verbatim).** "The maximum output power occurs when the load resistance is comparable to the sample resistance, around 350 Ω." (Sec. 2.3, p. 6; Fig. 4f)

**Internal evidence.** Fig. 4f (4 K, 9 T) peaks at RL ≈ 0.35–0.45 kΩ with about 5.8 pW. The four-terminal resistance of the film at 4 K and 9 T is about 75 Ω (Fig. 2b, top curve at 4 K; Fig. 2d, between the 3.5 K and 4.5 K curves), not 350 Ω; 350 Ω is close to the normal-state value (about 330 Ω). The source resistance seen by the load is a two-terminal resistance including wire-bond contacts and leads, which is not reported; or the film may be heated towards the normal state by the RF (Q-10). The RF power and frequency for Fig. 4f are not stated (Q-11).

**Literature.** None.

**Alternatives.** Contact resistance in the two-terminal circuit; RF heating of the film.

**Standard practice.** State the two-terminal source resistance at the operating point (P-3, P-71).

**Strongest reading.** Output power peaks for a load near 0.4 kΩ, as expected for a matched source of that resistance; that this equals the sample resistance at the operating conditions is not shown, and Fig. 2 suggests a four-terminal value about five times lower.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; Fig. 2b, 2d
- **Would settle it:** the two-terminal resistance of the film-plus-contacts at 4 K and 9 T, with and without the RF on.

### D-09: Output power follows the theoretical curve

**Claim (verbatim).** "The evolution of the output power under different load resistances fits the theoretical rectification power drawn in sage green." (Sec. 2.3, p. 6; Fig. 4f)

**Internal evidence.** The peak position agrees. Away from the peak the measured points lie well above the sage curve: about 2.3 pW against about 1.2 pW at 0.05 kΩ, and about 2.1 pW against about 0.8 pW at 5 kΩ (read from the plot). The caption calls the curve "a guideline" and gives no formula or parameters (P-50, P-51). For a source of 0.4 kΩ, the ideal matched-load form P/Pmax = 4RSRL/(RS + RL)² gives 0.39 at 0.05 kΩ and 0.27 at 5 kΩ, i.e. about 2.3 and 1.6 pW for Pmax = 5.8 pW; the measured curve is closer to that than to the plotted guide on the low side and broader on the high side.

**Literature.** None.

**Alternatives.** A source resistance or EMF that changes with load (for example through heating).

**Standard practice.** State the formula and parameters of the model curve.

**Strongest reading.** The output power has a maximum near a matched load; the measured curve is broader than the plotted guide.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f and caption
- **Would settle it:** the formula and parameters behind the sage curve, with residuals.

### D-10: Feasibility for rectification and energy harvesting

**Claim (verbatim).** "These dynamic responses and load-dependent output-power measurements demonstrate the feasibility of infinite-layer nickelates for superconducting rectification and low-temperature energy-harvesting applications." (Sec. 2.3, p. 6)

**Internal evidence.** The device delivers at most about 6 pW to a load (Fig. 4f) at 4 K and 9 T. The input power for Fig. 4f is not given, so no RF-to-DC efficiency can be formed; if it were 0 dBm, as in Figs. 4b, c, the efficiency would be about 6 × 10^−9. Operation needs a several-tesla in-plane field. The superconducting rectifiers the paper cites report rectification efficiencies of tens of percent at up to 120 MHz [C-009, C-010].

**Literature.** C-009: half-wave rectification up to 120 MHz with 43% peak efficiency; C-010: efficiency up to 43%, up to 40 kHz.

**Alternatives.** Not applicable.

**Standard practice.** An energy-harvesting claim reports conversion efficiency at a stated input power (P-12).

**Strongest reading.** The film delivers picowatt DC power to a load under RF drive at 4 K and 9 T; feasibility for energy harvesting is not quantified.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 4f; C-009; C-010
- **Would settle it:** the RF-to-DC efficiency at the operating point, with the input power stated.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07 (F-02, F-03)
- Registry changes made in this phase: none
