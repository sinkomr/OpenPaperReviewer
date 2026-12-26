# Group F: Hydrogen sensing

### F-01: Resonance shifts with H2

**Claim (verbatim).** "The response is monotonic and concentration-dependent across more than two orders of magnitude" (p. 13; Fig. 5d, 5e)

**Internal evidence.** Fig. 5e shows dips moving from about 200 to 290 MHz from 0 to 1000 ppb. The 0, 10 and 15 ppb dips are indistinguishable, and Fig. 5f shows non-monotonic points (40 ppb above 50 ppb). One trace per concentration, no repeats, no order of exposure.

**Literature.** Not needed.

**Alternatives.** Drift with time in sequential exposures; humidity or carrier-gas changes (see F-02).

**Standard practice.** Randomized order, repeats, gas-only blanks.

**Strongest reading.** The plotted dip generally moves up with nominal H2 from about 20 ppb to 1 ppm in one series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d-f
- **Would settle it:** Repeated randomized exposures.
- **Summary:** An upward trend is plotted; it is flat below 20 ppb, not strictly monotonic and unreplicated.

### F-02: Detection limit 20 ± 4 ppb

**Claim (verbatim).** "We further demonstrate reversible, catalyst-free hydrogen detection to 20 ± 4 ppb in dry air via RF resonance shifts" (Abstract, p. 1; pp. 13-15; Fig. 5f)

**Internal evidence.** No sigma, noise record, blank repeats, n, gas-dilution calibration or origin of ±4 ppb is given. The paper defines the limit as the lowest concentration giving more than three times the noise, and 20 ppb is the lowest tested point above its 3-sigma line (Delta f about 1.6); 15 ppb reads 0.3 and 20 ppb reads 6. Where that line comes from is not shown, and the paper's own fit would cross it at 1.6/0.451 = 3.5 ppb. Fig. S6b also plots about 20 ppb at 0 % RH as an 'estimated' limit, with no method. Frequency points in Fig. 5d are spaced a few MHz apart, and the dips are broad, so sub-MHz Delta f values at 10-15 ppb are not resolved. Reversibility is judged in F-03.

**Literature.** H2 physisorbs on graphene with 48 meV binding (C-004), less than 2 kT at 300 K, so coverage at 20 ppb is minute; N2 and O2 at about 1e7 times higher partial pressure also physisorb. That makes a selective, large shift surprising and in need of controls.

**Alternatives.** Changes in flow, pressure, water or carrier composition between cylinders and dilution; drift; contamination of the H2 line. No carrier-only dilution control, inert-gas control or interferent test.

**Standard practice.** Blank statistics, calibrated dilution, repeats, carrier-only switching (P-17).

**Strongest reading.** One series of traces shows a dip shift at nominal concentrations of 20 ppb and above.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5f; arithmetic; C-004
- **Would settle it:** Blank noise, repeated calibrated exposures and carrier-only switching at matched flow and humidity.
- **Summary:** The limit rests on an unexplained noise line, one series and no gas controls.

### F-03: Reversible with full recovery

**Claim (verbatim).** "baseline S11 is fully recovered upon purging with dry N₂, confirming reversible adsorption with no permanent surface modification" (p. 13; Fig. S6)

**Internal evidence.** Fig. 5d contains no recovery trace. Fig. S6a shows normalized Delta f returning near baseline between three pulses at several humidities, with H2 concentration unstated and normalization hiding amplitude. 'No permanent surface modification' has no before/after surface data.

**Literature.** Physisorption at 48 meV would be fast and reversible (C-004).

**Alternatives.** A drift or flow response also returns when gas is switched back.

**Standard practice.** Show S11 before, during and after, at stated concentrations.

**Strongest reading.** A normalized shift signal returns toward baseline after pulses in Fig. S6a.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6a; Fig. 5d
- **Would settle it:** Absolute-frequency time traces with concentrations.
- **Summary:** Recovery appears only in normalized traces at unstated concentration.

### F-04: Linear power law

**Claim (verbatim).** "The data follow a power-law dependence Δf = 0.451 × C¹·⁰⁰¹, where the exponent of unity confirms a linear response" (p. 14; Fig. 5f)

**Internal evidence.** Read from Fig. 5f (about 15 %), the points at 20, 30, 40, 50 and 100 ppb (6, 12, 24, 21, 45) lie within about a third of 0.451 x C^1.001 (9, 14, 18, 23, 45). A least-squares fit of log values to those five points gives an exponent of 1.2 with a standard error of 0.2, compatible with 1. The points at 10 and 15 ppb (0.2, 0.3) lie below the 3-sigma line, and those at 500 and 1000 ppb fall under the line in the region marked as saturation. So the data support rough proportionality over less than one decade, not over the 'more than two orders of magnitude' of Table S2, and not an exponent known to 0.001. No fit range or uncertainty is given.

**Literature.** Henry's law would give proportionality at low coverage.

**Alternatives.** A threshold or sigmoidal response, given the step between 15 and 20 ppb.

**Standard practice.** State range, weights, errors and residuals.

**Strongest reading.** Between about 20 and 100 ppb the plotted points are compatible with proportionality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f; Table S2; fit in this block
- **Would settle it:** Fit with uncertainties over a stated range, with repeats.
- **Summary:** Proportionality fits only about 20-100 ppb; the exponent's precision and a two-decade linear range are not shown.

### F-05: Matches platinum-group-metal sensitivity

**Claim (verbatim).** "matching platinum-group-metal sensitivity with no catalyst" (Abstract, p. 1; pp. 4, 14)

**Internal evidence.** Rests on the 20 ppb limit (F-02). The benchmarks are 40 ppb (Pd-Co/C60) and 20 ppb (Pd-Au).

**Literature.** Ngo et al. report 40 ppb with signal-to-noise 10 (C-003), a demonstrated concentration with a margin, not a 3-sigma extrapolation; Wang et al. test down to 20 ppb with Pd-Au at 60 °C (C-005).

**Alternatives.** Not applicable.

**Standard practice.** Compare limits defined the same way.

**Strongest reading.** The quoted number would be comparable if it were established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Fig. 5f; C-003; C-005
- **Would settle it:** Establishing F-02.
- **Summary:** The comparison depends on an unestablished detection limit.

### F-06: Three orders better than catalyst-free graphene

**Claim (verbatim).** "improving on prior catalyst-free graphene sensors by three orders of magnitude" (Abstract, p. 1)

**Internal evidence.** The paper gives 'approximately 300-fold' (p. 14), 'one to three orders of magnitude' (p. 14) and '250-2000x' (Table S2). Against the stated best of 5-40 ppm, 5 ppm/20 ppb = 250, which is 2.4 orders. The factor reaches three orders only against the weaker sensors in the list (40 ppm gives 2000), while the text itself gives 300-fold over the best.

**Literature.** The prior-art value has no verified source (F-07).

**Alternatives.** Not applicable.

**Standard practice.** One stated comparator.

**Strongest reading.** If 20 ppb held and 5 ppm were the best prior value, the gain would be 250.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-02, F-07
- **Basis:** paper: p. 14; Table S2
- **Would settle it:** One verified prior value and an established limit.
- **Summary:** The paper's own numbers give 250- to 2000-fold, with 300-fold in the text, against an unverified comparator.

### F-07: Best prior catalyst-free graphene limit 5-40 ppm

**Claim (verbatim).** "Among all catalyst-free graphene sensors, the best previously reported limit of detection is 5–40 ppm" (p. 14; also p. 3, ref. 22)

**Internal evidence.** Ref. 22 is titled 'Highly Sensitive NO2 Gas Sensor Based on Ozone Treated Graphene', an NO2 study. Table S2 instead gives 5-40 ppm to its ref. 12 (Tang et al. 2025, by its title a graphene H2 chemiresistor study, C-015; record only, text not reached), and 10-100 ppm to ref. 14, which is Schedin et al.

**Literature.** Chung et al. (C-002) is confirmed by record only; its title concerns NO2. Schedin et al. studied NO2, NH3, H2O and CO, and the text read here reports no H2 limit (C-014).

**Alternatives.** Not applicable.

**Standard practice.** Cite hydrogen-sensing studies.

**Strongest reading.** The paper may rest the 5-40 ppm figure on Tang et al. rather than ref. 22; that could not be checked, and one study would not show it is the best among all.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: reference list; Table S2; C-002; C-014; C-015
- **Would settle it:** A verified survey of catalyst-free graphene H2 sensors.
- **Summary:** The main-text source is by its title an NO2 study; the supplement's source was not read.

### F-08: Sensitivity falls monotonically with humidity

**Claim (verbatim).** "While sensitivity decreases monotonically with increasing RH" (p. 14; Fig. S6 caption)

**Internal evidence.** Fig. S6b peak signals read about 9.9, 4.1, 1.1, 2.4, 1.3, 2.0, 1.0, 0.3 at 0, 1, 5, 10, 15, 20, 30, 40 % RH; the detection-limit line also rises and falls.

**Literature.** Not needed.

**Alternatives.** Run-to-run scatter larger than the humidity effect, which itself would matter.

**Standard practice.** Repeats with error bars.

**Strongest reading.** Response is much lower at 40 % RH than in dry air.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6b
- **Would settle it:** Replicated humidity series.
- **Summary:** The bars rise and fall with humidity.

### F-09: Operative across humidity range

**Claim (verbatim).** "the quantum island transduction mechanism remains operative across the full humidity range tested, with three complete gas pulse cycles clearly resolved at every RH condition" (pp. 14-15)

**Internal evidence.** Fig. S6a overlays eight normalized traces; several pulses are clear, but the 40 % and 30 % cycles are hard to separate from fluctuations in the overlay, and normalization removes the amplitude. The mechanism label is not established (C-01).

**Literature.** Not needed.

**Alternatives.** Response to gas switching itself.

**Standard practice.** Separate, absolute traces.

**Strongest reading.** Pulse-correlated signal is visible at most humidities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6a
- **Would settle it:** Individual traces with blanks.
- **Summary:** Pulses are visible in several traces; 'clearly resolved at every RH' is not evident.

### F-10: H2 physisorbs, high dissociation barrier

**Claim (verbatim).** "the binding energy is approximately 48 meV and the dissociative chemisorption barrier exceeds 2.6 eV" (p. 13)

**Internal evidence.** Used correctly to argue that H2 does not dissociate on pristine graphene. The paper's samples are residue-covered, not pristine.

**Literature.** Costanzo et al. give 48 meV binding and a lowest barrier of 2.67 eV from DFT (C-004).

**Alternatives.** Not applicable.

**Standard practice.** None.

**Strongest reading.** As written, for ideal graphene.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The source reports these values.

### F-11: Physisorbed H2 dipole shifts the resonance

**Claim (verbatim).** "the weak electrostatic dipole perturbation induced by physisorbed H₂ molecules in the near-field of the nanodome confinement potential is sufficient to produce a measurable resonance frequency shift" (pp. 13-14)

**Internal evidence.** No charge sensitivity of this device, dipole estimate or occupancy estimate is given. The refs. quote RF-SET sensitivities of cryogenic devices.

**Literature.** The RF-SET values are not properties of this device (refs. 43-45, not opened; no verdict rests on them).

**Alternatives.** Flow, moisture, drift or circuit changes move an RF resonance.

**Standard practice.** Gas controls and a quantitative model.

**Strongest reading.** None beyond the observed shifts.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01, F-02
- **Basis:** paper: pp. 13-14; Fig. 5d
- **Would settle it:** Controls plus a measured charge sensitivity.
- **Summary:** No measurement or estimate links H2 dipoles to the shift.

### F-12: Response time under 30 s

**Claim (verbatim).** "Graphene SET, 20 RT None Coulomb <30 s Full Yes This" (Table S2, p. 24)

**Internal evidence.** No response-time analysis appears. The pulses in Fig. S6a rise over several minutes on a 100 min axis.

**Literature.** Not needed.

**Alternatives.** Slow rise could be gas-exchange time.

**Standard practice.** Fit a step response with stated gas-exchange time.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2; Fig. S6a
- **Would settle it:** Step-response data.
- **Summary:** No data support a 30 s response time.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
