# Group G: Network simulation (Fig. 7, S6, Table S2)

### G-01: Soft-bound fits and nonlinearity

**Check.** The fits of Fig. 7a,b (soft-bound for the potentiation, linear-range fit for the depression) describe the measured curves by eye; the potentiation curve is well described and the depression is close to a straight line over 60 pulses. The paper states that the depression exponent "is not well constrained" and that only the measured range is used, and that nu from the points directly agrees within 1 % (0.144 and 0.632). The fits depend on pulses 3 to 60 (A-03) of one train per branch. Software [26] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fits agree with the plotted curves; the depression exponent limit is stated.

### G-02: Optical writing and erasing of an image in the simulated array

**Claim (verbatim).** "A uniform exposure of the whole array to 58 pulses at 455 nm then removes 78 % of the contrast (Figure 7g), which illustrates the optical writing and erasing of an image in the array without any electrical signal." (Sec. 3.3, p. 12)

**Check.** Figs 7d-g are a simulation with an assumed 10 % device-to-device variability (no array was measured). The erasure of a potentiated pixel by the 455 nm depression curve uses the curve measured from the rested state (see G-05), because no depression train starting from a potentiated state was recorded in batch A (batch B shows erasure by 1450 nm and by bias, not by 455 nm). The word "illustrates" is accurate for a model; it does not demonstrate array operation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-05
- **Basis:** paper: Fig. 7d-g, p. 12; S6, p. 24
- **Would settle it:** a small array or several devices written at 365 nm and erased at 455 nm in sequence.
- **Summary:** An illustration from a model that applies a rested-state depression curve to potentiated pixels.

### G-03: MNIST accuracy of 88.7 % and 85 % against 97.5 %

**Claim (verbatim).** "a perceptron which weights are updated only through the measured potentiation and depression pulses of Figure 1b reaches 88.7 ± 1.0 % accuracy (ten seeds), against 97.5 % for floating-point weights, and 85 ± 2 % when the measured cycle-to-cycle scatter is included" (Sec. 3.3, p. 12)

**Internal evidence.** The values agree between the text, Fig. 7h and Table S2 (88.7 +/- 1.0 and 85.1 +/- 2.3 at Q = 22; 97.5 % floating point), with ten (twenty) seeds. The network, the update rule and the noise model are fully described in S6. The code was not opened. "Measured" applies to the shapes of two single trains from the rested state, fitted and normalised separately (G-05); the "measured noise" is the plateau scatter of those trains (0.024 and 0.093), a cycle-to-cycle scatter of one device. The reported number depends on the update-size parameter Q (88.7 % at the unoptimised Q = 22, 89.8 % at the selected Q = 11, Table S2). The abstract states the numbers without saying that they come from a simulation.

**Literature.** For training with resistive devices, accuracy depends on balanced up and down changes and on the number of states (C-004: about 600 states and up/down asymmetry within 5 % for a 0.3 % error penalty); a device with 6 to 19 levels and strongly different branches is expected to lose accuracy, in line with the 9 to 12 points seen here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-05
- **Basis:** paper: Fig. 7h, p. 13; Table S2, p. 25; C-004
- **Would settle it:** the simulation with a device model fitted to up-down sequences measured on one device, and the released code.
- **Summary:** The numbers are consistent across text, figure and Table S2; they rest on separately normalised single-branch fits.

### G-04: Where the accuracy loss comes from

**Claim (verbatim).** "The loss compared with floating point therefore comes mainly from the size and the nonlinearity of the first updates rather than from the number of levels or the noise, and it decreases when the photon dose per pulse is reduced." (Sec. 3.3, p. 12)

**Check.** With continuous states and no noise the 5 ms device already loses 8.8 points (97.5 to 88.7), so most of the loss is independent of levels and noise; the noise adds 3.6 points (85.1) and the 6-level quantisation about 2 to 4 points (Fig. 7h dashed). The 10 ms device (single pulse up to 35 % of the range) is at 73.4 +/- 9.3 %, recovering to 88.4 % with a smaller update size (Table S2), and Fig. S6b shows accuracy rising with lower nonlinearity. "Mainly" is right; "rather than" understates that noise and levels account for about a third of the total loss at 5 ms. The dependence on dose per pulse (5 against 10 ms) is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Most of the loss remains with continuous noise-free states; noise and levels add about a third.

### G-05: Each weight a differential pair driven only by the fitted single-branch pulses

**Claim (verbatim).** "with each weight being stored as a differential pair of devices updated only through the fitted potentiation (365 nm) and depression (455 nm) pulses" (Sec. 2, p. 3; S6)

**Internal evidence.** S6: the state g of each device is normalised to the window of its own branch (potentiation: from the first pulse of the potentiation train to Gmax; depression: from Gmin to the first pulse of the depression train) because "the two photocurrents are measured at two different wavelengths, they are not on the same conductance scale". In the simulation a device receives potentiating and depressing pulses in any order along these two normalised curves. In the data, each curve is a single train from the rested state (about 600 nA at both wavelengths): the depression window runs from about 610 to 480 nA and the potentiation window from about 600 to 820 nA. No train in which one device is potentiated and then depressed (or the reverse) is shown for batch A, so the assumption that the depression curve applies to a potentiated state, and that the two normalised windows map onto a single state variable, is untested; the 455 nm train of Fig. S2 starts from about 1650 nA and ends at the level of the 365 nm plateau, which is a different trajectory from the one used. Moreover the device is read by a writing pulse (B-12), while the simulation reads weights without altering them (read noise only), and every cell would need wavelength-selective optical addressing. The paper discloses the normalisation ("convention of NeuroSim") and the open-loop updates.

**Literature.** Training benchmarks require both directions of update on the same device (C-004); the paper's Sec. 4 acknowledges that the 10 ms case "comes from two single-branch fits" and calls it an indication.

**Strongest reading.** The simulation shows what a network would do if the two measured single-branch curves were valid along up-down sequences, with non-disturbing reads; this is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S6, pp. 23-24; Fig. S2, p. 20; Sec. 4, p. 14; C-004
- **Would settle it:** an alternating potentiation and depression sequence on one device (365 nm up, 455 nm down, repeated) and the weight-update curves extracted from it.
- **Summary:** The network numbers assume that single-branch curves from the rested state apply to up-down sequences, which is not measured.

## Group G summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-05 (G-02, G-03)
- Registry changes made in this phase: none
