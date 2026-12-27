# Group E: Neural-network simulation

### E-01: Successful classification of MNIST and CIFAR-10

**Claim (verbatim).** "we show successful data classification on MNIST and CIFAR-10 data sets using a multi-layer perceptron (MLP) model and a convolution neural network (CNN) model respectively" (Abstract; Sec. 3.4, p. 24–27; Fig. 6)

**Internal evidence.** The results are a software simulation: models trained at 32-bit float, then weights mapped to 2–5 fixed-point bits with the LTP non-linearity αp, and the test accuracy computed (p. 23–25). Heat maps in Fig. 6 are indexed by αp and bit count only. At the measured αp = 3.35: MNIST 93.6 % (5 bits), 89.1 % (4 bits); CIFAR-10 83.1 % (5 bits), 67.9 % (4 bits). In the same bit rows at αp = 0.05 the values are 98.3 %, 96.5 %, 90.1 % and 85.6 %, so non-linearity alone costs 4.7, 7.4, 7.0 and 17.7 points (recomputed). Training accuracies are 99.16 % (MLP) and 92.23 % (CNN); the floating-point test accuracy is not given, so the loss against software cannot be stated. What enters the simulation from the device is one scalar (αp from one cycle) and a bit count: not the measured conductance values, not the 8-cycle spread (Fig. 4a), not the device-to-device spread (σ/μ ≈ 0.5, Fig. 2g), not read noise, retention drift, on/off ratio, or array effects. The text does not say how negative weights are represented or what on/off ratio is assumed (P-30). Neighbouring cells of the heat maps are not monotonic (for example MNIST 3-bit: 85.0 % at αp = 1.25, 88.2 % at 1.55, 89.1 % at 2.75, 82.8 % at 3.05), which suggests single runs with no seed averaging; no repeats or error bars are given. The abstract says the "weight updates … are calibrated against" the measured characteristics, but inference-only simulation has no weight updates.

**Literature.** C-010 and C-018 (abstracts) describe the NeuroSim framework, which includes variation and circuit models that this paper does not use. The paper cites [1]–[4], [55]–[61] for hardware demonstrations; none is used for comparison of accuracy.

**Alternatives.** The quantization (bit width) alone explains much of the accuracy change at low bit counts; the α dependence is a model parameter, not a device test.

**Standard practice.** Report software baseline, repeats, and at least device variation (P-30, P-21).

**Strongest reading.** A simulation that uses one measured non-linearity factor and a bit count gives 83–94 % at 5 bits for these two networks, with the loss against floating point not stated and without any device variation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Fig. 6, p. 24–27, Fig. 2g, Fig. 4a
- **Would settle it:** the floating-point baseline, repeated runs, and a simulation that includes the measured cycle-to-cycle and device-to-device spread and the real conductance range.
- **Summary:** Idealized simulation with one device parameter; baseline and variation are missing.

### E-02: Bit requirements

**Claim (verbatim).** "while a 4-bit device is sufficient to obtain high test accuracy for MNIST digits (since it’s a simpler classification task), at least a 5-bit device is needed to obtain reasonably high-test accuracy (above 80 %) for the CIFAR-10 data set" (Sec. 3.4, p. 27)

**Check.** CIFAR-10: 83.1 % (5 bits, >80 %) and 67.9 % (4 bits, <80 %) at αp = 3.35: supported. MNIST at 4 bits is 89.1 % against 96.5 % at αp = 0.05 and 98.3 % at 5 bits with no non-linearity: "high" is generous (a 7-point loss). Both statements are single-run simulations (E-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 6a, b
- **Would settle it:** E-01.
- **Summary:** The CIFAR-10 statement matches Fig. 6b; 89 % is not "high" for MNIST.

### E-03: αp ≈ 3.35

**Check.** p. 22 gives αp = 3.3725; 3.35 is the nearest cell of the heat-map grid (spacing 0.3, from 0.05). Rounding only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 3.3725 rounds to the 3.35 grid cell.

### E-04: Simulation method

**Check.** The method (Keras models, NeuroSim-style fit, mapping to limited-precision weights, Python inference) is described on p. 12 and 23–25 at the level of a summary; it is consistent with Fig. 6. Code and the mapping are not available (P-2), so the numbers cannot be repeated. The statement "synaptic weights … calibrated against our experimentally measured LTP-LTD characteristics" holds in the narrow sense of one fitted αp (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The described procedure matches the figures; no code is available.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
