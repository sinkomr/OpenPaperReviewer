# Group C: Avalanche mechanism

### C-01: Avalanche-initiated regenerative switching under open gate

**Claim (verbatim).** "Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V" (Abstract, p. 1)

**Internal evidence.** Three lines of evidence are offered. (1) Fig. 1e: photocurrent concentrates at J2, but the map spans VAK ≤ 3.8 V, far below any breakover voltage, so it locates the reverse-biased junction and not an avalanche (C-02). (2) Fig. 1f: a Miller-form fit gives n ≈ 32, but the fitted data span VAK ≈ 17–24 V and saturate near 20 V, so they are not from the 183 V device (C-04), and how M was obtained is not stated (C-03). (3) Fig. 1g: VBO rises with temperature at CG = 0 V, the sign expected for avalanche, but by ≈ 1.5 %/K, about fourteen times the coefficient of a Si avalanche junction of similar breakdown voltage (C-07). The regenerative part (snapback after breakover, gate-lowered VBO in Fig. 2a/2e) is consistent with PNPN action; no single-junction control is shown (B-07).

**Literature.** Avalanche at the reverse-biased centre junction triggering breakover is the textbook picture ([35], unverified here). C-001 shows avalanche in MoS2 FETs analysed with the same empirical model, but defect-mediated, with slew-rate- and history-dependent breakdown.

**Alternatives.** (a) Punch-through of a 2–3 µm base at high bias: its weak or negative temperature coefficient argues against it, given Fig. 1g. (b) Electrothermal S-type NDR: would usually lower VBO with temperature, also against Fig. 1g. (c) Trap- or adsorbate-controlled conduction in ambient air (devices measured "under ambient conditions", p. 12): not excluded; C-001 finds trap occupancy shapes TMD breakdown. (d) Parallel paths through the Si+ substrate or the surface at high voltage: substrate state not stated. (e) Contact (Schottky) breakdown: not excluded.

**Standard practice.** P-8, P-13, P-26, P-27, P-29: a single-junction control, the bias dependence of the photocurrent up to breakover, M defined from a stated unmultiplied current, and a temperature coefficient compared with a model.

**Strongest reading.** Breakover at CG = 0 V has a positive temperature coefficient and is followed by regenerative snapback, which is consistent with avalanche at J2 initiating PNPN switching; the alternatives (c)–(e) are not excluded by measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-01, C-03, C-06
- **Basis:** paper: Fig. 1e, 1f, 1g; Methods p. 12; C-001; C-003
- **Would settle it:** the photocurrent map and multiplication factor measured at biases approaching VBO in the same device, with a single-junction device swept identically.
- **Summary:** Positive temperature coefficient and snapback fit avalanche-triggered PNPN switching, but each line of evidence is weakened and alternatives are untested.

### C-02: Photocurrent map corroborates avalanche at J2

**Claim (verbatim).** "The regenerative feedback underlying thyristor operation is triggered by an avalanche process localized at the high-field J2 junction, corroborated by spatially resolved photocurrent mapping (Fig. 1e)." (p. 5)

**Internal evidence.** Fig. 1e: photocurrent up to 0.14 µA localised at x ≈ 6.2 µm (J2) for VAK from ≈ 0 to 3.8 V. This shows that J2 is the reverse-biased junction collecting photocarriers, as expected for forward VAK. Avalanche needs fields reached only near breakover (tens to hundreds of volts here); the map does not reach that range. Spot size is given as ~1 µm (Methods) against domains ~2–3 µm wide, enough to tell junctions apart.

**Literature.** None needed.

**Alternatives.** Photocurrent at the reverse-biased junction occurs without any multiplication.

**Standard practice.** Photocurrent vs bias up to near breakover, showing gain above unity.

**Strongest reading.** The map identifies J2 as the reverse-biased, field-carrying junction at low bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** C-01
- **Basis:** paper: Fig. 1e
- **Would settle it:** photocurrent maps at biases up to near VBO, with gain.
- **Summary:** The map at VAK ≤ 3.8 V locates the reverse-biased junction J2; it cannot show avalanche.

### C-03: Impact-ionization index n = 32

**Claim (verbatim).** "The avalanche breakdown under open-gate conditions is further verified by fitting the I-V data to the empirical model36, [ln(1-1/M) vs. ln (VDS)], yielding an ionization index of n=32 (Fig. 1f)" (p. 5)

**Internal evidence.** The slope of the plotted fit, read at 300 dpi, is ≈ 2.8/0.08 ≈ 35 ± 5, consistent with 32. The linear region uses about seven points between ln V = 2.85 and 2.93 (VAK ≈ 17.3–18.7 V); above ln V ≈ 2.98 (≈ 19.7 V) ln(1−1/M) is ≈ 0, i.e. M is very large. How M was computed is not stated: in the cited method M = IDS/Isat with Isat a saturation current [C-001], and in current-source mode, where voltage is the measured response, the choice of the unmultiplied current is not obvious. n depends on that choice and on the fit range (P-9, P-11). No uncertainty is given. Which device and data were fitted is contradicted by the caption's attribution (C-04).

**Literature.** The model and the ln(1−1/M) linearisation follow C-001, which reports n = 6–16 in MoS2 FETs.

**Alternatives.** A steep current rise from any threshold mechanism gives a large slope in this plot; the fit confirms the shape, not the mechanism.

**Standard practice.** P-26: M from a stated reference current, the fit range stated, n with uncertainty and its sensitivity to the range.

**Strongest reading.** A Miller-form fit to one unidentified data set between ≈ 17 and 19 V has slope ≈ 32, describing a very abrupt current rise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1f; p. 5; C-001
- **Would settle it:** the raw I–V, the definition of M and the unmultiplied current used, and n with its fit-range sensitivity, for the device of Fig. 1d.
- **Summary:** The plotted slope is ≈ 32, but M's definition, the data's origin and an uncertainty are not given.

### C-04: The n = 32 fit is for the device of Fig. 1d

**Claim (verbatim).** "showing the high impact ionization value n=32 for Fig. d" (Fig. 1f caption, p. 4)

**Internal evidence.** Fig. 1f's x axis spans ln VAK = 2.85–3.18, i.e. VAK = e^2.85 ≈ 17.3 V to e^3.18 ≈ 24.0 V, and the multiplication saturates (ln(1−1/M) → 0) at ≈ 19.7 V. Fig. 1d's blocking branch starts at ≈ 30 V and breaks over at 183 V. The fitted data therefore do not overlap the voltage range of Fig. 1d at all, and the breakdown voltage implied by the fit (≈ 20 V) is about one ninth of the 183 V it is said to describe. The abstract places both numbers in one sentence about the same open-gate operation.

**Literature.** Not needed: a matter of the paper's own axes.

**Alternatives.** An x-axis label error (for example, a log base other than e, or VAK in other units): log10 would give 700 V–1500 V, which also does not match. No reading of the axis reconciles the two panels.

**Standard practice.** P-16, P-18.

**Strongest reading.** n = 32 comes from a device or sweep with a ≈ 20 V breakdown, not from Fig. 1d.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 1f axes; Abstract p. 1
- **Would settle it:** the identity of the data fitted in Fig. 1f and the fit repeated on the Fig. 1d sweep.
- **Summary:** Fig. 1f spans 17–24 V and saturates near 20 V, outside the 30–183 V blocking branch of Fig. 1d it is said to describe.

### C-05: n ≈ 32 shows efficient avalanche that outperforms conventional semiconductors

**Claim (verbatim).** "A high impact ionization index (n ≈ 32) was recorded under open-gate conditions, demonstrating efficient avalanche multiplication which outperforms that of conventional semiconductors." (Conclusion, pp. 10–11)

**Internal evidence.** No comparison of n values is shown; refs [39]–[44] (Si, Ge, GaAs, SiC, GaN avalanche papers) are listed but never cited in the text, and the comparison of thyristor metrics (p. 9) is not in the main text (G-04). In the empirical Miller form, n sets how abruptly M rises as V approaches VB; it is not a measure of ionization efficiency (multiplication per unit field or length). A larger n means a sharper knee, which depends on the junction profile, the fit range and the choice of reference current (C-03).

**Literature.** The cited method paper itself says its n = 6–16 "is considerably higher than for silicon", "confirming more efficient avalanche multiplication in MoS2, possibly due to the quantum confinement and reduced dielectric screening" [C-001]: the paper follows its reference in reading n as efficiency. Neither shows that a larger fitted exponent means more efficient ionization. The Si values behind that comparison ([39], Miller 1957) were not opened here.

**Alternatives.** An abrupt knee from a non-avalanche threshold process, or from the fit range alone.

**Standard practice.** P-12, P-26: efficiency compared through ionization coefficients α(E), β(E) or multiplication vs field, measured on comparable structures.

**Strongest reading.** One fit gives a large Miller exponent, meaning a very abrupt current rise; no comparison is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-03
- **Basis:** paper: Conclusion p. 11; Fig. 1f; C-001
- **Would settle it:** ionization coefficients vs field extracted from M(V) with the field profile, compared with Si and wide-gap values on a common basis.
- **Summary:** No comparison is shown, and a large Miller exponent measures knee sharpness, not ionization efficiency.

### C-06: VBO increases with temperature at CG = 0 V

**Check.** Fig. 1g (one device): VBO ≈ 29, 39, 54, 60, 67, 71 V (± 1 V) at 21, 40, 60, 80, 100, 120 °C, at a nearly constant breakover current ≈ 5.5 nA. The trend is monotonic and clear for this device. No device statistics at CG = 0 V vs temperature are shown (Fig. 3e is at CG > 0 per the text). The inset y axis "log IAK (nA)" with values 4–8 matches linear nA (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1g
- **Summary:** In one device VBO rises monotonically from ≈ 29 to ≈ 71 V between 21 and 120 °C at CG = 0 V.

### C-07: Positive temperature coefficient indicates avalanche

**Claim (verbatim).** "An increase in breakdown voltage with rising temperature indicates avalanche-dominated carrier multiplication." (Fig. 1g caption, p. 4)

**Internal evidence.** From Fig. 1g: (71 − 29) V / 99 K ≈ 0.42 V/K, or ≈ 1.5 %/K relative to the 21 °C value (calculation; ± 0.1 %/K from the ± 1 V reading). One device; no repeat or reverse temperature sweep, in ambient air.

**Literature.** The sign is right: avalanche breakdown voltage increases with temperature, and its fractional change is predicted to decrease with doping [C-002, abstract]; C-001 reports VCr rising with temperature in MoS2 FETs. The size is not: a Si avalanche junction with Vbd ≈ 31 V has a coefficient of 31.2 ± 0.3 mV/°C [C-003], i.e. ≈ 0.10 %/K. Fig. 1g's coefficient is ≈ 14 times larger at a similar breakdown voltage. No TMD value from theory or experiment is cited to account for this.

**Alternatives.** Temperature-dependent changes other than phonon scattering raise VBO: desorption of adsorbates on heating in air changing doping and depletion widths, trap emptying, or reduced transistor gains. None is tested (no vacuum, no cycling).

**Standard practice.** P-27: compare the coefficient with an avalanche model; repeat up and down in temperature; several devices.

**Strongest reading.** The sign of the temperature coefficient is consistent with avalanche-initiated breakover; its size is far above that expected from avalanche in Si, and other causes are not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-06
- **Basis:** paper: Fig. 1g; C-002; C-003; C-001
- **Would settle it:** VBO(T) measured in vacuum, up and down in temperature, on several devices, compared with an avalanche model for the TMD junction.
- **Summary:** The coefficient has the avalanche sign but ≈ 1.5 %/K, about 14× a Si avalanche junction; other causes are untested.

### C-08: Exponential increase of IAK with illumination evidences avalanche

**Check.** No figure shows IAK vs illumination intensity at fixed bias; Fig. 4 shows VBO and ON-state voltage vs power. The exponential dependence is asserted, and an exponential rise of current with light is not specific to avalanche (photogating, barrier lowering also give it).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 4
- **Would settle it:** photocurrent vs optical power and bias, with gain vs bias.
- **Summary:** The exponential light dependence is asserted without data and would not by itself identify avalanche.

### C-09: High n attributed to reduced screening, high field and 1D confinement

**Claim (verbatim).** "It is attributed to reduced dielectric screening, a high electric field within the narrow depletion region, and quantum confinement at the 1D interface36,37." (p. 5)

**Internal evidence.** No calculation or measurement in the paper connects n to screening or confinement.

**Literature.** [36] offers screening and confinement as a possible reason for high n in MoS2 FETs ("possibly due to the quantum confinement and reduced dielectric screening") [C-001], not for lateral junctions. [37] is a theoretical study of exciton drift and charge-transfer exciton capture at a WSe2–MoSe2 interface [C-007]; it does not address impact ionization or multiplication.

**Alternatives.** C-001 itself finds impact ionization in MoS2 to be defect-mediated, an alternative to the attribution.

**Standard practice.** An attribution needs a test that distinguishes it, such as dependence on dielectric environment.

**Strongest reading.** The attribution is a hypothesis taken from [36], which offers it tentatively for a different device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** C-03
- **Basis:** C-001; C-007
- **Would settle it:** n measured with different dielectric environments (encapsulation) or junction widths.
- **Summary:** One reference offers it as a possibility for MoS2 FETs; the other concerns exciton transport, not ionization.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-03, G-02), C-03 (C-05, C-09)
- Registry changes made in this phase: none
