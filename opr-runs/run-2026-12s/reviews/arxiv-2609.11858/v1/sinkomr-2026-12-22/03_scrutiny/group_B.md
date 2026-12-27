# Group B: Two-color observations

### B-01: quarter-cycle modulation

**Check.** A sinusoid fit to the column-averaged Fig. 2 images gives best periods of 2.83 to 2.94 fs for H6-H12 (quarter cycle of 3.5 um: 2.92 fs), R^2 0.66 to 0.92. The vector curves of Fig. 4a give 3.0 to 3.15 fs, about 7% longer for H6-H10; the difference between the two delay axes is not explained. Four beats per cycle is consistent with [C-012] for isotropic media.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The modulation is clear in Fig. 2 and in the Fig. 4a curves.

### B-02: odd harmonics unaffected

**Claim (verbatim).** "the odd harmonic intensity is largely unaffected by the two-color phase delay, confirming that the weak second harmonic does not directly modify the underlying high-harmonic generation process." (p. 2)

**Internal evidence.** No figure shows any odd harmonic against delay. Fig. S1 compares one-color and two-color spectra at an unstated delay.

**Literature.** Not applicable.

**Alternatives.** Odd yield could vary with delay, for example as cos^2(sigma), and go unnoticed in a single spectrum.

**Standard practice.** Plot H5, H7, H9 against delay beside the even orders (P-4).

**Strongest reading.** At one delay, adding the second harmonic leaves the odd peaks unchanged.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. S1
- **Would settle it:** odd-harmonic delay traces.
- **Summary:** No odd-harmonic delay dependence is shown.

### B-03: no clear H4 modulation

**Check.** A sinusoid fit to Fig. 2 gives H4 an amplitude about half or less of that of H6-H12, with R^2 about 0.25 against 0.65 to 0.92. "Clear" modulation is absent, as claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** H4 modulation is much weaker and less regular than in higher orders.

### B-04: positive chirp above the gap

**Claim (verbatim).** "We observe a positive chirp for above band gap harmonics" (Abstract)

**Internal evidence.** The optimum delay increases with order in Fig. 2 (green dots; our fits of the images give the same order, whether at the first maximum or over the whole trace) and independently in the oscillations of the Fig. 4a curves (H8 +0.24 to +0.40, H10 +0.49 to +0.66 fs across time windows; H12 there is unstable, -0.45 to +0.86 fs). Fig. 4 states the delay convention (early time: 1.75 um arrives earlier); Fig. 2 does not. The model, run here, gives the same sign for short trajectories.

**Literature.** The two-color method identifies recollision from an order-dependent optimum phase [C-002]; the foundational works, read in abstract, use the same even-harmonic modulation [C-013], [C-014].

**Alternatives.** A delay-axis sign error would reverse the sign; dispersion of the second harmonic is common to all orders and cannot make an order dependence. The optimum phase is defined modulo a quarter cycle, so steps near 1.5 fs would be ambiguous; observed steps are 0.6 fs or less.

**Standard practice.** State the sign convention and uncertainty of each optimum phase (P-10, P-2). Neither is done for Fig. 2.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Optimum delay rises with order in two presentations of the data.

### B-05: chirp value 0.19 fs/eV

**Claim (verbatim).** "Based on the peak modulation time of each harmonic (Fig. 2, green label), we extract a modulation chirp of 0.19 fs eV-1 in this photon energy range." (p. 2-3)

**Internal evidence.** The dots and Fig. 3d give 0, 0.21, 0.31, 0.40 fs, a slope of 0.18 to 0.19 fs/eV (2.13 to 4.25 eV). We extracted the Fig. 2 images and mapped colors to values with the color bar. The dots sit at the first modulation maximum, and positions read there from the column averages give 0.18 to 0.23 fs/eV, so the quoted value is recovered. Sinusoid fits over the whole 0-7.9 fs trace (period 2.92 fs) give 0.25 to 0.33 fs/eV; fits to single later cycles give 0.22 to 0.28. The Fig. 4a oscillations give 0.33 to 0.44 fs/eV for H6-H10, but 0.1 to 0.3 with the noisy H12 included in central windows. The procedure behind the dots is not described and no uncertainty is given.

**Literature.** Not applicable.

**Alternatives.** The authors may have fitted unrendered data; the images are normalized and clipped at 0.4.

**Standard practice.** Fit each delay trace and report phase uncertainties (P-2, P-6).

**Strongest reading.** A positive modulation chirp of about 0.2 to 0.3 fs/eV; 0.19 is the first-maximum value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 image data; Fig. 4a curves
- **Would settle it:** the delay traces I_q(tau) with the fit and its uncertainties.
- **Summary:** 0.19 is recovered at the first maximum; whole-trace fits give up to 0.33, and no uncertainty is stated.

### B-06: emission chirp is measured

**Claim (verbatim).** "Here, we measure high-harmonic emission chirp in a prototypical one-dimensional Mott insulator, which encodes strongly driven doublon-holon dynamics at sub-optical-cycle timescales." (Abstract)

**Internal evidence.** The measured quantity is the order dependence of the optimum two-color delay; the paper itself calls it "modulation chirp". In the paper's model with the SI parameters, recomputed here, recombination time against photon energy has slope about 0.61 fs/eV (0.65 over H6-H10), while the optimum-delay slope is 0.20 fs/eV: a factor of three between emission chirp and the measured quantity. The paper compares only the latter and nowhere converts it.

**Literature.** The method extracts trajectory information through a model of the optimum phase [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Show the model mapping from optimum phase to emission time, with its uncertainty (P-10).

**Strongest reading.** An order-dependent two-color phase, which encodes sub-cycle dynamics through a model, is measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2-3, SI II equations
- **Would settle it:** a model-based retrieval of emission times from the measured phases, or wording limited to modulation chirp.
- **Summary:** A modulation-phase chirp is measured; it differs from the model's emission chirp by about three.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05, B-06
- Registry changes made in this phase: none
