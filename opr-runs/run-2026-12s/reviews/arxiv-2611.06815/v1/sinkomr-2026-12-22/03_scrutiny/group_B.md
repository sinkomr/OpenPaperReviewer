# Group B

### B-01: Hall signal usable only above 2 V

**Check.** Fig. 2(a) inset and Fig. S4(a) show wild excursions below about 2 V and a smooth trend above. The criterion for 'reliable', the magnetic field and Hall uncertainties are not stated (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figures show erratic values below about 2 V.

### B-02: Temperature-independent Hall density

**Claim (verbatim).** "once Vg ≥ VHall , all curves collapse onto a single trajectory, demonstrating that the mobile carrier density is independent of temperature at fixed absolute gate voltage"

**Internal evidence.** Fig. 2(a): from 3 V up the full spread at one Vg is 0.16-0.37 x 10^13 cm^-2 (about ±4-7 %) with no clear temperature ordering. Near VHall they do not collapse: at 2.0 V values range from 0.85 to 1.9 x 10^13 cm^-2, and one curve stays at 1.6-1.9 x 10^13 up to about 2.8 V. No error bars are given.

**Literature.** A gate-induced density independent of T well above threshold is what gate electrostatics predicts; no special literature is needed.

**Alternatives.** Measurement noise explains the low-bias scatter. A temperature dependence of a few 10^12 cm^-2 would be hidden in the spread.

**Standard practice.** Hall densities normally carry uncertainties from the Hall-slope fit and a stated field range (P-3, P-4). Neither is given.

**Strongest reading.** For Vg above about 3 V, the Hall density at fixed Vg is temperature independent to within roughly ±7 % between 6 and 285 K. Between 2 and 3 V most curves agree but the spread is much larger.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Hall densities with error bars and a plot of ns(T) at fixed Vg, including 2.0-3.0 V.
- **Summary:** Collapse holds to about ±7 % above 3 V; near VHall the spread exceeds a factor of two.

### B-03: Collapse against Vg, not overdrive

**Check.** Shifting curves by the 0.68 V constant-current Vth change would spread them by C x 0.68 V / q = 5.3 x 10^12 cm^-2 (C = 1.255 uF cm^-2). The typical spread above 3 V is about half that and not ordered in T, so Vg gives the better collapse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Overdrive plotting would introduce a spread larger than the typical one observed.

### B-04: Single-population expectation

**Claim (verbatim).** "If transport were governed by a single carrier population, the Hall density would be expected to follow the Vth shift and collapse when plotted against the overdrive voltage"

**Internal evidence.** Asserted without a model. The Vth used is defined at 1 nA, in subthreshold, at Vg below the gate voltage where the capacitive fit extrapolates to zero free density at high temperature (about 0.6 V versus 0.41 V at 300 K).

**Literature.** Not needed.

**Alternatives.** The 1 nA point is a subthreshold quantity: it moves with swing, mobility and band-tail filling, while the charge far above threshold, C(Vg - V0), does not. Thermal swing alone need not give the whole shift: at 6 K, 1 nA is reached at 1.09 V, about 0.5 V above the Hall-extrapolated zero near 0.6 V (Fig. S4(b)), so some gate charge there does not conduct (B-05). That points to localized states or very low mobility near onset, not to Hall density having to follow Vth.

**Standard practice.** A claim that one-population physics is excluded needs a one-population calculation (P-6). None is given.

**Strongest reading.** A rigid shift of the whole charge-voltage relation with the 1 nA Vth is not observed. That absence is not by itself anomalous.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2-3, Figs. 1(b), 2, S4(b)
- **Would settle it:** A single-population electrostatic and transport model with band tails, compared with both Vth(T) and ns(Vg,T).
- **Summary:** A subthreshold constant-current Vth can move with T without moving the above-threshold charge.

### B-05: Two carrier populations

**Claim (verbatim).** "it suggests the presence of two distinct carrier populations: a delocalized population detected by Hall measurements and a localized population that contributes to threshold-voltage formation through thermally activated transport"

**Internal evidence.** The paper infers it from the contrast between Vth(T) and ns(Vg), which does not suffice (B-04). Its own data give some support for localized charge: the 6 K Hall fit extrapolates to zero density near 0.6 V (Fig. S4(b)), yet Id reaches 1 nA only at 1.09 V (Fig. 2(b)). If the capacitance stays constant there, about 4 x 10^12 cm^-2 of gate charge is barely conducting. Nothing measures that population directly.

**Literature.** Band tails in monolayer transistors are discussed in [12] [C-010] (abstract), which treats their effect on turn-on; this does not show the paper's inference.

**Alternatives.** Ordinary band-tail statistics (one gate charge filling localized, then extended states) describes the same thing; contacts or low near-onset mobility could also delay the current.

**Standard practice.** Separating populations needs, for example, capacitance-voltage against Hall charge near onset (P-20).

**Strongest reading.** The data suggest that part of the gate charge near onset is localized or barely mobile at low T. They do not measure a distinct population or show that the Hall-Vth contrast requires one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S4(b); C-010
- **Would settle it:** Capacitance-derived total charge compared with Hall density versus T between 1.0 and 2.5 V.
- **Summary:** Localized charge near onset is plausible from the 6 K offset, but two distinct populations are not measured or required by the Hall-Vth contrast.

### B-06: Similar phenomenology elsewhere

**Claim (verbatim).** "Similar phenomenology has been reported in other strongly disordered electronic systems"

**Internal evidence.** Citation only.

**Literature.** [28] is an abstract-level source on percolation conduction and Hall densities in In-Ga-Zn-O [C-006]; it mentions no threshold-voltage comparison. [27] was reached only as a bibliographic record [C-007]. Neither settles the statement.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Percolation conduction above mobility edges has been discussed for oxide semiconductors.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006; C-007
- **Would settle it:** Full text of [27] and [28], with the specific figure showing T-independent Hall density and T-dependent threshold.
- **Summary:** The cited sources could not be read in full.

### B-07: Measured versus geometric capacitance

**Check.** 1.255/1.369 = 0.917, an 8 % difference, larger than the quoted ±0.017 but plausible for quantum capacitance, interface charge or thickness and permittivity errors. The dielectric constants used for Cgeom are not given, so it cannot be recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agreement to 8 % is reasonable; geometric inputs are not stated.

### B-08: Critical density nc

**Claim (verbatim).** "defines a critical carrier density nc = 6.18 × 1012 cm−2"

**Internal evidence.** nc comes from a linear fit of 6 K Hall data at 2.0-4.5 V, extrapolated to 1.4 V (Fig. S4). Recomputed: 1.255 uF cm^-2 x (1.4 - 0.61 V)/q = 6.2 x 10^12 cm^-2. No Hall density is measured at 1.4 V. The quoted ±0.11 excludes VMIT: ±0.05 V (the step of the Ea data) alone gives ±0.39 x 10^12 (6 %). S4 states these exclusions and the constant-capacitance assumption, so the error bar alone would be a stated caveat. The finding is that the conclusions then treat an extrapolated gate charge as a critical carrier density that reflects the disorder landscape (p. 6).

**Literature.** [16] also calibrated percolation densities by Hall measurement, in Si [C-003].

**Alternatives.** Some gate charge at 1.4 V may be localized, so the mobile density there may be far below C(Vg - V0)/q; that is the trapping picture the paper itself argues for.

**Standard practice.** A threshold density normally carries the uncertainty of the threshold (P-3).

**Strongest reading.** 6.2 x 10^12 cm^-2 is the gate-induced density at 1.4 V from a capacitive extrapolation, with an uncertainty of at least about 7 %. It is not a measured mobile density.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4, S4 text
- **Would settle it:** Capacitance or Hall charge measured at 1.4 V (higher field), and an uncertainty including VMIT.
- **Summary:** An extrapolated gate charge, not a measured mobile density; the error omits VMIT.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-08
- Registry changes made in this phase: none
