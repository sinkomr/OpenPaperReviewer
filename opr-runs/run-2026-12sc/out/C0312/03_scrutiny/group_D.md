# Group D: heating and transients

### D-01: steady microwave heating

**Claim (verbatim).** "the stage-mounted thermometer showed almost no temperature change, whereas the BDD thermometer exhibited a clear temperature increase at higher nominal microwave powers" (p. 3)

**Internal evidence.** Fig. 2b: BDD 15.12–15.19 K up to 100 mW, 15.40 K at 316 mW, 16.22 K at 1000 mW; stage 9.83–9.92 K. The rise is about 1.1 K at 1 W, near 1 mK/mW.

**Literature.** None needed.

**Alternatives.** Rectified or induced voltage in the thermometer circuit; not tested (P-12). A rise roughly proportional to power fits either.

**Standard practice.** Switch the drive and record the time response; repeat.

**Strongest reading.** The claim as written, about the readings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The BDD reading rises about 1 K at 1 W while the stage barely moves.

### D-02: ±2 K fluctuations and spikes

**Check.** In the extracted traces the excursions about a linear baseline reach +2.1 and −2.6 K; the typical (robust) scatter is 0.2–0.5 K. The description is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The traces show isolated excursions of about 2 K, the largest 2.6 K.

### D-03: fluctuations and stage transients as a demonstration

**Claim (verbatim).** "These observations demonstrate that the integrated thermometer can continuously monitor the local thermal environment during cryogenic NV imaging." (p. 3)

**Internal evidence.** The BDD trace follows the stage ramp with a nearly constant offset in all five runs (Figs. 3i–l, 4b), which shows continuous monitoring of slow changes. The "observations" the sentence points to are the stage transients and BDD spikes. In traces extracted from the figures' vector graphics, 37 of 38 BDD excursions larger than 1 K fall in a 7 s window that repeats every 26.3 s (half of a 52.6 s cycle; five cycles make one run), 33 of them in the first half. The same times recur in different runs (Figure 1 of the synthesis), and 15 point up, 23 down. In Fig. 4b downward spikes near 23, 51, 76, 104 and 129 s are visible by eye. The stage bumps in Figs. 3i and 3j recur once per cycle, 16–22 s into it.

**Literature.** None needed.

**Alternatives.** Electrical disturbance locked to the acquisition cycle: favoured by the periodicity and by adjacent down and up spikes about 2 s apart. Heating that varies with the drive frequency could also recur with a sweep, but 1–2.6 K dips below the baseline lasting one or two 2 s samples are not expected from a drive whose steady effect at 100 mW is about 0.1 K (Fig. 2b, at 2.87 GHz near 15 K).

**Standard practice.** Log the microwave frequency and on/off state with each thermometer reading; repeat a run with the microwaves off (P-5, P-12).

**Strongest reading.** The thermometer tracks the slow ramp continuously. The spikes and bumps do not demonstrate sensing of fast thermal events. Minor: continuous monitoring of the ramp stands, and the paper says the spikes may be electrical (D-05); a caveat that fast features are not temperature is what is needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3i–l, 4b
- **Would settle it:** the same traces with microwaves off, and time-stamped against the sweep frequency.
- **Summary:** Slow ramps are tracked, but the spikes recur with the acquisition cycle and go both ways.

### D-04: heating depends on microwave frequency

**Claim (verbatim).** "This difference suggests that the observed heating depends on the microwave frequency." (p. 3)

**Internal evidence.** The comparison is a steady reading at 2.87 GHz near 10–15 K (Fig. 2b) against single-sample excursions during sweeps at 60–105 K. Temperature, thermometer sensitivity and drive pattern all differ. The "heating" includes downward excursions, which a heater cannot produce. The recurrence with the acquisition cycle (D-03) is compatible with a fixed frequency in each sweep, but equally with pickup at that frequency.

**Literature.** None cited.

**Alternatives.** Frequency-dependent electrical pickup in the thermometer or its leads; switching transients. The paper names pickup itself but still draws the heating conclusion.

**Standard practice.** Steady-state power dependence at several frequencies across the sweep range (P-5).

**Strongest reading.** Something in the BDD reading depends on the phase of the acquisition; it is not shown to be heat. Minor: the sentence is hedged, the next one names pickup, and neither the abstract nor the conclusion draws frequency dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3i–l, 4b
- **Would settle it:** Fig. 2b repeated at the frequencies where spikes occur, with a time-resolved response on switching.
- **Summary:** The excursions include downward ones and follow the cycle, so heating is not established.

### D-05: the paper's caveat on spikes

**Check.** The caveat is correct, and the periodicity and sign of the excursions (D-03) indicate the electrical contribution is probably dominant for the isolated spikes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The spikes need not be temperature changes, as the text says.

### D-06: conclusion on detecting laser and microwave heating

**Claim (verbatim).** "the integrated BDD thermometer can detect temperature changes induced by laser and microwave excitation that are not clearly detected by the stage-mounted thermometer" (conclusion)

**Internal evidence.** Laser: Fig. 2a (B-03). Microwave: Fig. 2b, BDD +0.25 K at 316 mW and +1.1 K at 1000 mW while the stage stays flat (D-01). That is what the sentence states; it does not rest on the transients, which are not shown to be thermal (D-03, D-04).

**Literature.** None needed.

**Alternatives.** Pickup proportional to power is not excluded for the steady rise (P-12); a flat stage and a smooth rise make heating the plausible reading.

**Standard practice.** A switching-time or off-resonance control would strengthen it.

**Strongest reading.** The claim as written, for laser heating and for steady microwave heating at powers above the 100 mW used for imaging.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figure 2 shows BDD rises with laser and high microwave power that the stage thermometer does not show.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
