# Phase 3: Group D

### D-01: Combined threshold 70 keV

**Claim (verbatim).** "we derive an upper limit on the effective energy threshold of the detector of 70±20 (stat)±30 (syst) keV" (Abstract; Sec. V; Fig. 4)

**Internal evidence.** The method integrates the source spectrum from high energy until it matches the qubit rate, so efficiency = fraction of hits above threshold. Integrating the plotted vector histograms: 91% of ²²⁴Ra hits lie above 70 keV (Fig. 4 top and Fig. S2 agree), not 51%. An efficiency of 0.51 is reached only near 5.6 MeV, inside the α peaks. The text agrees as far as it goes: about 60% of the source's emissions are 5–9 MeV α particles (Sec. V), and Fig. S2 puts 62% of chip hits above 3 MeV, more than the 51% detected. With A0 that is about 0.25 s⁻¹ of hits above 3 MeV against 0.51×0.40 = 0.20 s⁻¹ detected. The text alone does not give the fraction of chip hits, so the number rests on the two plotted spectra. The quoted errors (±20±30 keV) also cannot follow from an efficiency of 51 (+11/−10)%: between 40 and 100 keV the fraction changes only from 0.94 to 0.88. The run used and its rate are not given.

**Literature.** Not needed.

**Alternatives.** A speculative reading: Fig. 4 top integrates to 0.230 s⁻¹ and reaches 0.209 s⁻¹ at 70 keV and 0.167 s⁻¹ at 320 keV. The total measured rates of the long run at day 2.4 in Fig. 3, constant term C included, are about 0.207 (combined) and 0.170 s⁻¹ (Q2). The paper does not allow this to be confirmed.

**Standard practice.** State input rate, run, background subtraction and propagated efficiency error (P-3, P-14).

**Strongest reading.** The authors call the value an effective upper limit under a sharp-threshold assumption. Under that assumption the plotted spectrum and 51% give an upper limit of only about 5.6 MeV, some 80 times the quoted one.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. S2, Sec. V (α fraction, efficiencies)
- **Would settle it:** Redo the inversion with the source-only rate, or measure detection probability versus NTD energy event by event.
- **Summary:** The plotted spectrum puts 91% of hits above 70 keV while only 51% are detected; MeV alphas alone outnumber the detections.

### D-02: Q2 threshold 320 keV

**Claim (verbatim).** "the same procedure to Q2 alone gives … 320 ± 20 (stat)" (Sec. V; the full value in the typeset formula is 320±20 (stat) +60/−90 (syst) keV)

**Internal evidence.** The plotted ²²⁴Ra spectrum has 73% of hits above 320 keV; the Q2 efficiency is 34–39%. An efficiency of 0.39 is reached only near 6.2 MeV. 320 keV corresponds to 0.167 s⁻¹ in Fig. 4 top, near the total Q2 rate at day 2.4 (0.170 s⁻¹, including C2 = 0.077).

**Literature.** Not needed.

**Alternatives.** A different run or normalisation cannot change the fractions, which are independent of normalisation.

**Standard practice.** As D-01 (P-3, P-9).

**Strongest reading.** None: the number does not correspond to the stated efficiency.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. S2, Sec. V
- **Would settle it:** Publish the run, rate and calculation.
- **Summary:** About 73% of source hits exceed 320 keV, roughly twice the Q2 efficiency it is derived from.

### D-03: Lower efficiency for softer spectrum

**Claim (verbatim).** "Measurements with radioactive sources producing different deposited-energy spectra further show that the detection efficiency decreases for lower-energy interactions." (Abstract; Sec. V)

**Internal evidence.** Q2 only: about 23% with external Th γ rays against about 39% with ²²⁴Ra. No uncertainty, date, rate, live time or background treatment is given for the 23%. The ²²⁴Ra value is 39 (+8/−11)% from variations, 34±5% from the reference fit, so the gap is roughly 1.5–2 of the larger errors, with the Th error unknown.

**Literature.** [C-001] also saw Th γ events with low efficiency; it gives no comparison of spectra.

**Alternatives.** Different day, P(g), live time, NTD problems noted in this measurement, or interaction depth and position (α near the surface versus Compton electrons in the bulk).

**Standard practice.** Matched conditions and uncertainties on both values (P-2, P-5).

**Strongest reading.** The measured Q2 efficiency was lower in the Th run than in the Ra runs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, p.5–6
- **Would settle it:** Quote the Th efficiency with its error and rate data, or show efficiency versus NTD energy within one dataset.
- **Summary:** A single Th-run value with no uncertainty is lower, but the difference and its cause are not established.

### D-04: Thresholds consistent across sources

**Claim (verbatim).** "Despite the different sources and detection efficiencies, the inferred thresholds are consistent within uncertainties." (Sec. V)

**Internal evidence.** Compared: 320±20 (+60/−90) keV (Ra) and 400 (+200/−130)(+50/−90) keV (Th). The Ra value does not follow from the Ra efficiency (D-02). The plotted Th spectrum gives about 290 keV for 23% (16% of hits lie above 400 keV). A 270–400 keV threshold would imply 70–75% efficiency for Ra, not 39%.

**Literature.** Not needed.

**Alternatives.** None can reconcile one sharp threshold with both efficiencies and both plotted spectra.

**Standard practice.** Recompute both with one procedure (P-9).

**Strongest reading.** The two printed numbers overlap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4, Fig. S2
- **Would settle it:** Fix D-02 and test one threshold against both spectra.
- **Summary:** The printed values overlap but a common threshold cannot give both measured efficiencies from the plotted spectra.

### D-05: What [63] says

**Check.** [63] reports simultaneous event-by-event reconstruction of deposited energy and in-plane position from a fit to several qubits, while noting saturation degeneracy and missing calibration [C-003]. It does not report that the two cannot easily be disentangled event by event.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Reword to the limitation that applies to a two-qubit, binary-count analysis.
- **Summary:** The cited work demonstrates joint event-by-event reconstruction, with stated degeneracies, rather than showing it is not feasible.

### D-06: Projected thresholds in [39]

**Check.** In the preprint of [39], chip-level thresholds for simulated multi-qubit designs run from tens of eV to above 1 keV (about 675 eV for a currently achieved design), and the 0.44 eV figure is energy absorbed in one qubit, not deposited in the chip [C-004]. "Hundreds of eV" is fair; "as low as 0.1 eV" mixes the two quantities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Quote chip-level values for both.
- **Summary:** The sub-eV figure in the source is an in-qubit energy threshold, not a chip deposit threshold.

### D-07: Response duration independent of energy

**Check.** No distribution of zero counts or decay time against energy is shown, and no NTD–qubit event matching is described, so the energy of individual qubit events is unknown (P-1, P-10). The 0.7 ms decay has no figure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Would settle it:** Plot zero count against NTD energy for matched events.
- **Summary:** A statement about correlation with energy is made without per-event energies or any plot.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
