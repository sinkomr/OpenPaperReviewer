# Group D: Loss-DiVincenzo qubits

### D-01: Ramp times prepare the antiparallel state

**Claim (verbatim).** "Initialisation (tramp in) and readout (tramp out) ramp times are automatically calibrated to achieve diabatic passage through the ST− anticrossing, and adiabatic passage through the ST0 anticrossing (white star). This results in |↑↓⟩ preparation and a predominantly unblocked readout signal" (Fig. 4a caption, p. 9)

**Internal evidence.** The map has a single high region at about 200 and 150 ns, both chirp resonances move population to the blocked signal, and Rabi oscillations follow. The simulation of Fig. S17 reproduces the map qualitatively at 20 mT with parameters chosen to fit. Table S1 lists ramps up to 80 µs while Fig. 4a stops near 8 µs.

**Literature.** Adiabatic preparation of antiparallel states by ramp choice is studied in Ref. [68] [C-005] (preprint read).

**Alternatives.** A different prepared state (parallel spins): would be blocked, contrary to the unblocked signal at resonance off.

**Standard practice.** Met for tuning purposes.

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b, S17
- **Summary:** Map, spectroscopy and simulation agree.

### D-02: Both Larmor frequencies detected

**Check.** Two peaks of z about 9 and 10 at 175 and 191 MHz, against a flat background and a threshold of 3; the matching shot redistribution is visible in the raw counts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in raw counts and in z-score.

### D-03: More robust than conventional detection

**Claim (verbatim).** "ANITA detects this change using a statistical test, which is more robust to non-stationary noise and baseline drift than conventional thresholding and peak detection" (p. 9)

**Internal evidence.** Fig. S10 shows the proposed test on simulated data under several noise types. No thresholding or peak-detection method is run on the same data.

**Literature.** No source.

**Alternatives.** A simple two-component fraction per frequency might do as well; Eq. S7 shows the unweighted posterior reduces to it.

**Standard practice.** Head-to-head comparison.

**Strongest reading.** The test tolerates the simulated disturbances of Fig. S10.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10
- **Would settle it:** Run a threshold detector and the test on the same simulated and measured data.
- **Summary:** No comparison with the conventional method is shown.

### D-04: Pair of LD qubits tuned autonomously

**Claim (verbatim).** "our pipeline autonomously tunes up a singlet-triplet qubit and a pair of Loss-DiVincenzo qubits." (Abstract, p. 1)

**Internal evidence.** Fig. 4d (left) shows Rabi oscillations at both detected frequencies, obtained before the manual optimiser (p. 9-10). No decay times or fidelities are given; contrast decays within 10 µs.

**Literature.** Ref. [41] [C-001] reached Rabi oscillations autonomously, with repeated runs.

**Alternatives.** Oscillations from a non-spin drive effect: resonance at two distinct frequencies with blockade readout makes this unlikely. No field dependence of the resonances is shown.

**Standard practice.** Sufficient for 'tuned up'; not for any performance figure (P-11).

**Strongest reading.** Coherent control of both spins was reached on one tile in one run.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4d
- **Summary:** Rabi oscillations on both spins at the detected resonances.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
