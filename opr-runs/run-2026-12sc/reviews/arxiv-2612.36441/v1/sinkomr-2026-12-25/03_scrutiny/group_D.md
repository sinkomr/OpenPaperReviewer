# Group D: two critical currents

### D-01: Multiple steps and two thresholds

**Claim (verbatim).** "The voltage–current characteristics exhibit multiple voltage steps and two distinct critical currents" (Abstract; Sec. II E, Fig. 5)

**Internal evidence.** Fig. 5a,d show a low-current onset of voltage and a larger jump at higher current, with intermediate steps at some temperatures.

**Literature.** Intermediate resistive steps are reported in FIB-W meanders [C-010].

**Strongest reading.** As written, for sample a.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a-d
- **Would settle it:** Nothing needed.
- **Summary:** Directly visible.

### D-02: Heating argued unlikely from absence of hysteresis

**Claim (verbatim).** "No discernible hysteresis was observed in the V–I curves upon reversing the current sweep direction, suggesting that thermal bistability is unlikely to be the dominant mechanism responsible for the voltage steps." (Sec. II E, p. 11)

**Internal evidence.** No pair of up and down sweeps is shown, and sweep rate and sweep scheme are not stated. Fig. 5a shows that just before the upper jump near 1.04 mA the device already carries about 12 mV, about 12 µW in a micrometre-scale bridge. The upper transition is an abrupt jump to the normal-state line.

**Literature.** Electron heating in the resistive state is the established origin of hysteresis in an SNS junction [C-019]; its absence does not by itself show that dissipation leaves the local temperature unchanged.

**Alternatives.** Hotspot growth at constrictions gives steps and jumps and can be nearly reversible (P-10).

**Standard practice.** Pulsed or duty-cycled measurements are the usual test.

**Strongest reading.** Hysteresis was not noticed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II E, p. 11; Fig. 5a; C-019
- **Would settle it:** Overlaid up and down sweeps, pulsed V–I with varied duty cycle, and an on-chip temperature estimate under bias.
- **Summary:** Heating is neither shown absent nor estimated.

### D-03: AB better at low T, Bardeen at high T

**Claim (verbatim).** "As shown in Fig. 5(d), the AB relation provides better agreement with the experimental data at low temperatures, whereas the Bardeen expression provides slightly better agreement at elevated temperatures." (Sec. II E, p. 13; Fig. 5d)

**Internal evidence.** Refitting the points taken from Fig. 5d reproduces the paper's parameters. Below 3.8 K (15 points) AB leaves rms 0.010 mA and Bardeen 0.027 mA. Above 3.8 K (6 points) Bardeen leaves 0.019 and AB, refitted there, 0.021 mA. The paper fits the two forms to disjoint ranges, and neither follows the drop from 0.59 mA (3.77 K) to 0.45 mA (3.92 K).

**Strongest reading.** AB with a BCS gap describes the low-temperature IcHigh(T) better than the Bardeen form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d; Eqs. (2)-(4)
- **Would settle it:** Both forms fitted to each range, with residuals shown.
- **Summary:** Only the low-temperature preference is shown.

### D-04: Crossover in the IcHigh mechanism

**Claim (verbatim).** "The observed temperature dependence of IcHigh may therefore reflect a crossover from Josephson-coupling-limited transport to a regime in which suppression of the superconducting order parameter within the W islands becomes increasingly important." (Sec. II E, pp. 13–14)

**Internal evidence.** The AB relation is the zero-voltage supercurrent of a tunnel junction [C-007]. The upper transition starts from a resistive state at about 12 mV (Fig. 5a), far above 2Δ/e ≈ 1.5 mV for Δ = 1.764 kB × 5.05 K = 0.77 meV. IcHigh × R_N = 1.03 mA × 48 Ω ≈ 49 mV against πΔ/2e ≈ 1.2 mV for one junction, so about 40 junctions in series would be needed; none are demonstrated. The curve shape alone does not identify a mechanism.

**Literature.** [33] (abstract) finds AB behaviour at low T and Ginzburg–Landau near Tc for the critical current of a granular array [C-006]; it concerns a zero-voltage critical current.

**Alternatives.** Thermal runaway set by cooling power and resistance, or depairing in one constriction (P-10, P-12).

**Strongest reading.** IcHigh(T) is flat at low T and falls at higher T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 5a, 5d; Eqs. (2)-(3); C-007; C-006
- **Would settle it:** Differential resistance and local-temperature data showing what state the device is in just below IcHigh, and the number and normal resistance of the junctions.
- **Summary:** A fit in a resistive, dissipating state cannot establish Josephson-limited transport.

### D-05: Power-law fit of IcLow

**Claim (verbatim).** "The fit yields IcLow(0) = 0.52 mA, T∗c ≈ 4.90 K, and n = 4.23." (Sec. II E, p. 14; Eq. (5), Fig. 5d)

**Internal evidence.** IcLow is defined at |V| = 0.1 mV. Fig. 2b gives about 1.6 Ω at 4.78 K and 2.8 Ω at 4.90 K, so 0.1 mV is reached at about 60 and 36 µA from that resistance alone; the plotted 47 and 31 µA are comparable to these, so they reflect the voltage criterion on an already resistive device rather than critical currents. Eq. (5) also gives 0.16 mA at 4.5 K against a measured value of about 0.10 mA, and 0 at 4.90 K where a point of 0.031 mA is plotted. No parameter uncertainties are given.

**Literature.** [34] uses a (1−t)^s form, not 1−t^n [C-011].

**Strongest reading.** IcLow is about 0.52 mA at low temperature and falls steeply above about 3 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 5d; Sec. II E
- **Would settle it:** Refit using only temperatures with zero low-bias resistance, with a stated criterion study.
- **Summary:** The fit summarises low-temperature data; Tc* and n are not reliable.

### D-06: IcLow as phase-slip onset

**Claim (verbatim).** "the extracted T∗c is close to the zero-resistance transition temperature of approximately 4.6 K ... consistent with the interpretation that IcLow corresponds to the onset of dissipation associated with the formation of phase-slip lines" (Sec. II E, p. 14)

**Internal evidence.** Tc* = 4.90 K is set partly by points above the zero-resistance temperature, where the plotted current is voltage criterion divided by resistance (D-05). Agreement of two temperatures would in any case hold for any dissipation mechanism, since a critical current must vanish where zero resistance ends. No phase-slip signature (Shapiro response, excess-current analysis, imaging) is measured.

**Literature.** [17] (abstract) identifies phase-slip lines by Shapiro steps, interference and imaging [C-017].

**Alternatives.** Flux flow, a weak contact region, or Josephson switching of a weak link (P-4).

**Strongest reading.** IcLow marks the first measurable dissipation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 5d; Sec. II E
- **Would settle it:** Microwave-driven V–I (Shapiro steps) or local imaging of the dissipative line.
- **Summary:** The stated consistency does not discriminate phase slips.

## Group summary

Supported: 1, Unsupported: 3, Partially Supported: 2
