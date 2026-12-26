# Group A: Device and transport observations

### A-01: Schematic and optical image show the stated device

**Claim (verbatim).** "The Josephson Hall bar device consists of a six-terminal monolayer graphene Hall bar encapsulated by hexagonal boron nitride (hBN) and contacted using the edge-contact geometry." (Sec. II, p. 2)

**Check.** The optical image shows six contacts on a rectangular channel; the schematic gives the stack. Fabrication detail is in the SI, which was not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a,b
- **Summary:** Schematic and optical image show the stated device.

### A-02: V12 switches clearly later than V23 and V34

**Claim (verbatim).** "The evolution of the measured voltage reveals multiple switching features occurring at distinct current biases, indicating that different node pairs undergo the superconducting-to-normal transition sequentially rather than simultaneously." (Sec. II, p. 2)

**Check.** V23 and V34 leave zero near 0.535 µA and V12 near 0.59 µA (Fig. 1d,f), so the pairs do not switch together.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d,f
- **Summary:** V12 switches clearly later than V23 and V34.

### A-03: Seen in differential resistance and as back-bending of dc V23

**Claim (verbatim).** "Our key observation is a pronounced negative differential longitudinal resistance (NDLR) in the four-probe response near switching currents" (Abstract)

**Check.** dV23/dI14 reaches −0.177 kΩ at 0.616 µA and dc V23 falls from 15.3 µV (0.575 µA) to 8.0 µV (0.8 µA), so the ac and dc data agree. The sign change also appears against gate, temperature and field. Ordinary artefacts: a lock-in phase or background error would not reproduce the dc back-bending; thermal bistability is not needed, since a resistive-network reimplementation without heating reproduces a negative slope (C-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d
- **Summary:** Seen in differential resistance and as back-bending of dc V23.

### A-04: dV14/dI14 stays non-negative

**Claim (verbatim).** "while no such feature appears in two-terminal measurements." (Abstract)

**Check.** The minimum of dV14/dI14 read from Fig. 1c is −0.0005 kΩ, i.e. zero; Fig. 4a shows no negative region. "Two-terminal" here is V14 on the current leads, and only the 1–4 pair is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** dV14/dI14 stays non-negative.

### A-05: Onsets coincide; the peak of dV14 matches the NDLR minimum, not its on

**Claim (verbatim).** "The onset of NDLR in dV23 /dI14 coincides with the switching of the source-side voltage difference into a finite-voltage state, evidenced by the peak in dV12 /dI14 , and occurs simultaneously with the peak in the two-terminal response" (Sec. II, p. 2)

**Check.** V12 starts to rise near 0.579 µA and dV23 turns negative near 0.575 µA: coincident. The peaks of dV12 (0.613 µA), dV14 (0.610 µA) and the dV23 minimum (0.616 µA) also coincide. The onset is about 35 nA below the dV14 peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c,e
- **Would settle it:** Say that the NDLR extremum, not its onset, coincides with the peaks.
- **Summary:** Onsets coincide; the peak of dV14 matches the NDLR minimum, not its onset.

### A-06: No test offered; the difference is about 10 % and matters to the model

**Claim (verbatim).** "The slight difference between the source-side and drain-side switching currents likely arises from device inhomogeneity." (Sec. II, p. 2)

**Check.** The drain side leaves zero at 0.53 µA and the source side at about 0.58–0.60 µA. No measurement (reversed source and drain, second cooldown, gate dependence of the difference) supports inhomogeneity over, for example, the bias configuration (drain grounded). The model assumes mirror symmetry and so cannot produce it (C-07).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** Swap current source and ground and see whether the earlier-switching side follows the contacts or the bias direction.
- **Summary:** No test offered; the difference is about 10 % and matters to the model.

### A-07: Minimum −0.18 kΩ, smooth gate evolution

**Claim (verbatim).** "The four-probe differential resistance becomes negative over a finite bias window, reaching values of order of −0.2 kΩ, and its magnitude evolves smoothly with carrier density and current bias." (Sec. III, p. 5)

**Check.** The minimum read from Fig. 1c is −0.177 kΩ; Fig. 2c shows a continuous negative branch with density.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Fig. 2c
- **Summary:** Minimum −0.18 kΩ, smooth gate evolution.

### A-08: At 0.5 µA V23 is zero; 8 µV belongs to 0.65–0.8 µA

**Claim (verbatim).** "The associated voltage scale is small (∼8 µV at ∼0.5 µA) and dissipated power is on the order of 10 pW" (Sec. III, p. 5)

**Check.** At 0.50 µA all voltages in Fig. 1d,f are zero. The negative window is 0.58–0.70 µA, where V23 falls from 15 to 8.5 µV. Power: V23·I = 9.7 µV × 0.65 µA = 6 pW; V14·I = 32.7 µV × 0.65 µA = 21 pW. The order of 10 pW holds. If 8 µV means the drop in V23 (15 to 8 µV) and ∼0.5 µA the switching current, the sentence is loose rather than wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** Correct the current to about 0.65–0.8 µA and name the voltage, or say that 8 µV is the size of the drop in V23.
- **Summary:** At 0.5 µA V23 is zero; 8 µV belongs to 0.65–0.8 µA.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
