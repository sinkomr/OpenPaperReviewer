# Phase 3: Group D: Applications and significance

### D-01: The higher −2 V current after the sequence is visible in the single record shown

**Check.** Read from Fig. 7c: about 2.7 mA before and 4.1 mA after. Single sequence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7c
- **Summary:** The higher −2 V current after the sequence is visible in the single record shown.

### D-02: The −2 V current is already about 3.7 mA

**Claim (verbatim).** "The device is also able to demonstrates Pavlovian associative conditioning property where repeated pairing of electrical stimuli enhances the response of the previously neutral stimulus." (Abstract; Sec. 4.1)

**Internal evidence.** Sequence: −2 V alone (2.72 mA), −3 V alone, then paired steps (−2 V then −3 V), then −2 V alone. The first −2 V segment of the paired block, which precedes its first −3 V step, already carries about 3.7 ± 0.1 mA: roughly three quarters of the total rise to 4.04 mA happens before the first pairing. The rest (to about 4.15 mA) accrues while −3 V pulses, which raise conductance on their own (8.6 to 9.4 mA in the −3 V-only block), continue. Fig. 9b shows the −2 V current rising from 3.16 to about 4.7 mA after intervening −3 V pulses in a sequence with no pairing.

**Literature.** No outside source is needed; the finding is from the paper.

**Alternatives.** Non-associative potentiation: any strong negative pulses raise the conductance read at any negative voltage. This explains the data fully; nothing excludes it.

**Standard practice.** P-3: the defining control is the same number of −3 V pulses without −2 V, or unpaired presentation, and extinction.

**Strongest reading.** The −2 V current is higher after a train containing −3 V pulses (history-dependent potentiation).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 7b, 7c, 9b
- **Would settle it:** Paired versus unpaired versus US-only sequences on reset devices, comparing the change in the NS response.
- **Summary:** The −2 V current is already about 3.7 mA, up from 2.72, after the −3 V pulses alone and before any pairing; no unpaired control exists.

### D-03: The current rises smoothly and superlinearly through 1 V with no threshold feature or stated criterion

**Claim (verbatim).** "The device exhibits a characteristic activation threshold with a threshold voltage Vth = 0.99V and a corresponding threshold current Ith = 0.12 mA." (Sec. 4.2, Fig. 8b)

**Internal evidence.** Fig. 8b shows a continuous curve from zero to about 2.7 mA at 2.5 V. The marked point has no discontinuity or change of slope, and the paper gives no definition that selects it. The DC sweeps (Figs. 3a-b) are likewise smooth power laws at 1 V.

**Alternatives.** Any nonlinear resistor shows "low" current at low voltage and more at high voltage.

**Standard practice.** P-11: a threshold that separates no response from response, and relaxation afterwards.

**Strongest reading.** Current increases nonlinearly with pulse voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 8b, 3a, 3b
- **Would settle it:** A stated threshold criterion and repeated measurements showing switching on and relaxation.
- **Summary:** The current rises smoothly and superlinearly through 1 V with no threshold feature or stated criterion; text (0.12 mA) and figure (0.14 mA) also differ.

### D-04: After 7 or 8 V the current at 2.5 V rises about 40-fold to 116 or 134 mA

**Claim (verbatim).** "the device exhibits an enhanced electrical response following stronger stimulation, analogous to injury-induced sensitization in biological nociceptors" (Sec. 4.2, Figs. 8c-e)

**Internal evidence.** Uninjured about 3 mA; injured 116 and 134 mA at 2.5 V, that is 2.5 V/0.134 A = 19 Ω and 0.33 W. The ±5 V sweeps in Fig. 2a reach about 55 mA. No measurement after waiting or reverse bias shows a return.

**Literature.** The cited benchmark [52] reports relaxation back to the high-resistance state, and describes full electroforming as permanent damage [C-001].

**Alternatives.** Partial breakdown, an Ag bridge or thermally induced damage.

**Standard practice.** P-11.

**Strongest reading.** A high-voltage pulse leaves the device far more conducting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 8d, 8e, 2a; C-001
- **Would settle it:** Read the low-voltage current repeatedly after the 7 and 8 V pulses, and after reverse bias.
- **Summary:** After 7 or 8 V the current at 2.5 V rises about 40-fold to 116 or 134 mA, above any ±5 V sweep current, with no recovery shown; irreversible conductance change is not excluded.

### D-05: Final currents of 116

**Claim (verbatim).** "the overall trend suggests that the electrical response is also influenced by the duration of the injury stimulus" (Sec. 4.2, Fig. 8c)

**Internal evidence.** The spread is about 7%, with no repeats. The caption describes "time intervals of 1, 3 and 5 s" while the text describes durations.

**Alternatives.** Cumulative change from applying the pulses one after another.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8c
- **Would settle it:** Repeats on fresh devices in randomised order.
- **Summary:** Final currents of 116, 122 and 124 mA come from single records on a device whose state these pulses change strongly; order and reset are not stated.

### D-06: Dot and dash currents differ because their applied voltages differ (−2 V

**Claim (verbatim).** "The ability of the device to discriminate electrical pulse patterns is additionally demonstrated through Morse code-based encoding of the word “SCIENCE”." (Sec. 5; Sec. 4.3)

**Internal evidence.** Fig. 9b reproduces the pulse train; dots 3.2 to 5.4 mA, dashes 12.2 to 13.2 mA, so the classes are separable. Pulse duration, the actual Morse distinction, is not read out by the current level.

**Alternatives.** A fixed resistor or diode driven with the same waveform would give a separable record too.

**Standard practice.** Equal-amplitude pulses of different width, with the dot/dash decision made from device state.

**Strongest reading.** The device current follows the two input amplitudes without overlap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 9a, 9b
- **Would settle it:** Equal-amplitude encoding and comparison with a passive resistor.
- **Summary:** Dot and dash currents differ because their applied voltages differ (−2 V, −3 V); the record mirrors the input and no discrimination or decoding by the device is shown.

### D-07: The simulation reaches 96.1%

**Claim (verbatim).** "The differential encoding significantly improves the recognition accuracy to approximately 96%" (Sec. 4.4, Fig. 10b)

**Internal evidence.** Confusion-matrix diagonal 963+1124+990+977+936+843+924+983+910+958 = 9608 of 10000. Weights are α times a difference of two look-up values from the LTP curve (8.05 to 9.75 mA, a 1.21 window); α, Nmax, noise and seeds are not stated; LTD data are not used in Eq. 6.

**Alternatives.** The accuracy mainly reflects the ideal network with quantised weights; the rescaling α removes the small device window.

**Standard practice.** P-12: include cycle and device variation, asymmetric LTD updates, code.

**Strongest reading.** A network simulation with idealised weight levels taken from the LTP curve reaches 96.1% on MNIST.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.4; Figs. 10b, 10c
- **Would settle it:** Code, stated parameters and a run with measured noise and LTD.
- **Summary:** The simulation reaches 96.1%, but it uses a smooth fit of one LTP curve with no noise, variation or drift, so it does not show hardware performance.

### D-08: Sec. 4.4 gives about 90% for the single-memristor configuration and about 96% for the two-memristor one

**Claim (verbatim).** "the experimentally obtained conductance characteristics are employed in an artificial neural network for MNIST handwritten-digit recognition, achieving an accuracy of approximately 96% in a single memristor configuration" (Sec. 5)

**Internal evidence.** Not marked headline: the headline accuracy result is D-07, and this is a misstatement of its configuration in the conclusion. Sec. 4.4: "enable a recognition accuracy of approximately 90% for the single-memristor configuration" and differential encoding with two "to approximately 96%". Fig. 10b labels the curve "Dual Memristor STE".

**Strongest reading.** About 96% with two memristors per weight, in simulation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4.4; Fig. 10b
- **Would settle it:** Correct the conclusion.
- **Summary:** Sec. 4.4 gives about 90% for the single-memristor configuration and about 96% for the two-memristor one.

### D-09: No curve

**Claim (verbatim).** "enable a recognition accuracy of approximately 90% for the single-memristor configuration" (Sec. 4.4)

**Internal evidence.** Fig. 10 shows only the dual-memristor network and the baseline. The text refers to Fig. 10b, which lacks a single-memristor curve.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.4; Fig. 10
- **Would settle it:** Show the single-memristor training curve.
- **Summary:** No curve, matrix or table for the single-memristor network is shown.

### D-10: The legend gives AUC 0.998 to 1.000

**Check.** All ten legend values are 0.998 or higher; consistent with 96% accuracy in the confusion matrix.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 10d
- **Summary:** The legend gives AUC 0.998 to 1.000.

### D-11: The device shows history-dependent analog conduction

**Claim (verbatim).** "These results highlight the potential of the sol-gel-grown VO2 thin-film as the active layer in Ag/VO2 /Si device to mimic different properties signal conduction in neurons in human brain in a single device platform offering prospects for neuromorphic computing systems." (Abstract)

**Internal evidence.** What stands: analog bipolar hysteresis and pulse-dependent current change in an Ag/VOx/Si structure. What does not: see D-02, B-04, A-06, A-10.

**Alternatives.** A control without VO2 has not been measured, so the role of the film is inferred.

**Strongest reading.** The structure is a candidate for further study as an analog memristive element.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 3-4
- **Would settle it:** The controls listed under D-02, B-04 and A-10.
- **Summary:** The device shows history-dependent analog conduction; associative learning, non-volatility and VO2 as the active element are not established.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
