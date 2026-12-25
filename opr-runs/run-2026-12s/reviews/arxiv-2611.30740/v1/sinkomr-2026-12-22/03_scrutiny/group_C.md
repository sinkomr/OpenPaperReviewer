# Group C: Spike encoding

### C-01: transduction, encoding and spike generation in one device

**Claim (verbatim).** "such stochastic switching also directly transduces analog magnetic stimuli into neural spikes, integrating magnetic sensing, nonlinear rate encoding, and spike generation within the same device." (abstract)

**Internal evidence.** The junction's post-pulse state depends on field (Figs. 2f, 4a) and is binary (Fig. 3b). That is transduction, a sigmoidal nonlinearity and a stochastic one-bit event in one element. Reset and write pulses come from external electronics and the state must be read; the paper shows this sequence explicitly (Fig. 2e).

**Literature.** Stochastic MTJ neurons with reset and sensing peripherals are established [C-011].

**Alternatives.** A spike here is defined as a successful switch read out each clock cycle; it is not self-generated. That is the usual definition for clocked stochastic neurons.

**Standard practice.** One would expect the number of junctions tested (P-19); it is not given.

**Strongest reading.** As written, at the device-physics level and under clocked external drive.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, 2f; Fig. 4a
- **Summary:** The junction performs the field-to-random-bit conversion; drive and read circuits are external.

### C-02: sigmoidal spike-rate response

**Check.** Fig. 4a shows nine points from -40 to +40 mT following a sigmoid with R^2 = 0.99 at 260 mV. "Spike rate" there is Psw per cycle.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 4a.

### C-03: validation by NEF decoding of measured spike trains

**Claim (verbatim).** "Its physical encoding capability is experimentally validated by reconstructing magnetic inputs from measured spike trains using the Neural Engineering Framework (NEF)." (Sec. 1)

**Internal evidence.** Fig. 4b decodes five constant fields from -20 to +20 mT from measured sequences; decoded values fall within about 1.4 mT of the applied ones. The decoder weights, kernel time constant, number of cycles per point and whether the decoder was fitted to the same sequences are not given in the main text (SI Section 5 not supplied).

**Alternatives.** A decoder fitted and tested on the same five points would reproduce them well regardless; a held-out field would exclude this. Because Psw is monotonic in field (Fig. 4a), information about field is in the rate in any case.

**Standard practice.** Held-out inputs and stated decoder parameters (P-7, P-9).

**Strongest reading.** As written, for constant fields within ±20 mT.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Summary:** Constant fields are recovered from measured sequences; decoder fitting details are not given.

### C-04: mean absolute error 0.544 mT

**Claim (verbatim).** "the NEF-decoding output B_decode agrees well with the input magnetic fields B_in, with a mean absolute error of 0.544 mT (1.36% FS) over the tested range from −20 to 20 mT."

**Internal evidence.** The agreement is visible. Reading Fig. 4b (±0.3 mT) gives errors of about 0.3, 0.2, 0.2, 0.5 and 1.4 mT: mean absolute error about 0.5 mT, root-mean-square about 0.7 mT. The panel prints "RMSE=0.5 mT". An RMSE cannot be below the MAE of the same data, and with errors this unequal it cannot round to 0.5 when the MAE is 0.544. 1.36% uses a 40 mT full scale (±20 mT), not the ±40 mT of the headline range.

**Strongest reading.** As written: the plot-read mean absolute error of about 0.5 mT matches the text. Separately, the RMSE label of Fig. 4b appears too low and should be checked; it is a labelling point that does not change this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3 p. 9; Fig. 4b
- **Summary:** The text's MAE fits the plot; the RMSE label in the figure appears inconsistent with it.

### C-05: encoding ratio 5 to 50

**Claim (verbatim).** "Increasing this ratio from 5 to 50 reduces the encoding error by approximately 50%"

**Internal evidence.** Fig. 4e: mean normalized error about 0.081 at 5 and 0.047 at 50, a 42% reduction (±4 points from reading). The metric is not defined, and the text does not say whether the sinusoidal field was applied or the sequences were synthesized from static statistics. Error levels off near 0.045, so it does not fall as N^-1/2 (which would give 68%); decoder lag or bias is a likely floor (speculation).

**Strongest reading.** The error falls by about 40%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** Tabulated errors and the metric's definition.
- **Summary:** Figure shows about 42%, not 50%.

### C-06: one to five MTJs per SSN

**Claim (verbatim).** "Increasing the number of MTJs per SSN from one to five reduces the encoding error by approximately 50%"

**Internal evidence.** Fig. 4g: about 0.084 to 0.0495, a 41% reduction (±4 points). No five-junction hardware is described and panels extend to 50 junctions, so these are presumably sums of independent identical response curves (inference), which omits junction-to-junction spread.

**Strongest reading.** In a calculation or resampling with identical junctions, the error falls by about 40%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Would settle it:** A statement of how multi-junction outputs were produced, or data from five junctions.
- **Summary:** About 41%, apparently for identical modelled junctions.

### C-07: SSN as a compact front end

**Claim (verbatim).** "The NEF results verify that the SSN can serve as a compact stochastic-spike front end and provide a direct path toward downstream SNN processing."

**Internal evidence.** Constant-field decoding uses measured sequences (C-03). The dynamic-field and multi-junction results, which speak to use as a front end, are not identified as measurements; the Methods describe no time-varying field, and a superconducting magnet is an unlikely source for one on a microsecond clock (inference). Junction spread is not characterized (P-22).

**Alternatives.** The dynamic curves would look like this if generated from the fitted sigmoid with a random-number generator, which would not test the device's time-dependent behaviour.

**Standard practice.** A measured time-varying input, or a plain statement that it is simulated.

**Strongest reading.** Static-field information is recoverable from one junction's measured bit stream; dynamic and multi-junction performance is, as far as the text shows, modelled. The sentence is hedged ("can serve", "provide a direct path"), static decoding is measured (Fig. 4b), and each cycle starts from a reset to P (Sec. 2.1, p. 5), so a time-varying input synthesized from static statistics is a reasonable model if stated as one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Fig. 4d-4g; Methods p. 13
- **Would settle it:** Decoding of a measured time-varying field, or a statement of how Figs. 4d-4g were generated with junction-to-junction spread included.
- **Summary:** Only static decoding is identified as measured; the front-end conclusion rests partly on modelled dynamics.

### C-08: elimination of digitization and spike-generation stages

**Claim (verbatim).** "Owing to the binary MTJ output and minimal peripheral circuitry, the SSN eliminates the need for separate multibit digitization and stochastic spike-generation stages."

**Internal evidence.** A binary state needs only a one-bit read, and the randomness is intrinsic: both stages named are indeed not needed in principle. "Minimal" peripheral circuitry is not shown: reset and write drivers, a clock, a reference and a sense amplifier are needed, the write voltage must be held to about 1 mV for about 1 mT (from the slope of Fig. 2g), and none of this is built or budgeted in the main text.

**Strongest reading.** No multibit ADC or separate random-number generator is needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Fig. 2e, 2g
- **Would settle it:** A circuit design with energy, area and write-voltage tolerance per channel.
- **Summary:** Stage removal follows from the principle; "minimal" circuitry is not demonstrated.

### C-09: 170-fold transistor reduction

**Check.** The estimate and its assumed baseline are only in Supplementary Figure 5, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.3
- **Would settle it:** Supplementary Figure 5 with the transistor budget of both chains.
- **Summary:** Basis of the estimate was not supplied.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
