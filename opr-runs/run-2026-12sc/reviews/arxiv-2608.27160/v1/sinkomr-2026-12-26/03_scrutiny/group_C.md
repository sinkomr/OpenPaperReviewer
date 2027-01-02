# Group C: ODMR imaging

### C-01: antenna drives ODMR

**Check.** Fig. 3e–h shows two-dip ODMR spectra with fits, driven by the BDD antenna. For a ⟨100⟩ field the four NV axes are equivalent, splitting = 2 γ B/√3 with γ = 28.0 GHz/T; the background splitting of about 65 MHz gives B = 0.065 × 1.732 / 56.0 = 2.0 mT, matching the stated field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spectra with the expected splitting for 2.0 mT are shown.

### C-02: temperature ramp during acquisition

**Check.** Figs. 3i–l and 4b show the stage rising 2.85–2.90 K over about 262 s. Each map therefore averages over about 3 K, which the Fig. 3 caption should state per panel.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All five runs show the same ramp of about 2.9 K.

### C-03: Meissner imaging with temperature record

**Claim (verbatim).** "Using this platform, we imaged the temperature-dependent Meissner response of multiple cuprate superconductors while recording the temperature." (abstract)

**Internal evidence.** Fig. 3a–d: field suppression to B/B0 of about 0.5 over the largest crystal at 60.5 K (mean BDD), weaker at 67 and 85 K, absent at 105 K, above every Tc. Spectra in Fig. 3e agree: splitting about 30 MHz at position 3 against 65 MHz in the background. Temperature traces in Fig. 3i–l.

**Literature.** NV imaging of Meissner screening is established [C-002].

**Alternatives.** Stray fields from magnetic debris would not vanish above Tc; panel d is a working null (P-4).

**Standard practice.** Cooling and field history, B0, fit procedure and pixel processing are not stated (P-6, P-14). Needed to reproduce the maps, not to establish the effect.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Screening appears below and vanishes above the transition temperatures, with traces recorded alongside.

### C-04: order of disappearance

**Claim (verbatim).** "As the temperature increased, these signals disappeared successively, beginning with samples having lower superconducting transition temperatures." (p. 3)

**Internal evidence.** Features fade in Fig. 3b (≈67 K) and 3c (≈85 K) one after another. The maps do not label features by material. Matching relative positions with Fig. 1d (feature 5 to Pb-doped Bi-2212, 4 to Bi-2212, 2 and 3 to the two Bi-2223 crystals) gives the stated order; this matching is the reviewer's inference, and the shapes and sizes of features do not all match the outlines in Fig. 1d closely.

**Literature.** None needed.

**Alternatives.** Differences of size, thickness or contact gap also change how early a weak signal drops below contrast, so order of fading is not by itself a measure of Tc.

**Standard practice.** Label the crystals on the maps and state any image flip or rotation (P-15).

**Strongest reading.** The claim as written, given the position matching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** With positions matched to Fig. 1d, the fading order follows Tc; the maps should be labelled.

### C-05: map temperature 94.3 ± 1.1 K

**Claim (verbatim).** "Figure 4 shows magnetic-field maps acquired at 94.3 ± 1.1 K as measured by the BDD thermometer." (p. 3)

**Internal evidence.** The extracted BDD trace of Fig. 4b has mean 94.29 K and standard deviation 1.08 K, in agreement. Much of the spread is the ramp (a uniform 2.96 K ramp alone has standard deviation 0.85 K); the rest is noise and spikes. It contains no calibration uncertainty. The stage reads about 2.9–3.0 K lower.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Say what ±1.1 K is and add the calibration uncertainty (P-2).

**Strongest reading.** The thermometer read 94.3 K on average with a spread of about 1 K over the run; the absolute uncertainty at the sample is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; p. 2
- **Would settle it:** a stated calibration uncertainty and a bound on the sample to thermometer difference.
- **Summary:** The number is the mean and spread of the trace, not an uncertainty of the temperature.

### C-06: Bi-2223 screening at 94.3 K

**Check.** Fig. 4a shows two weak diamagnetic features (B/B0 about 0.97–0.98) at the positions of features 2 and 3, the ones assigned to Bi-2223 by position (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Weak screening is visible in Fig. 4a at the two positions matched to Bi-2223.

### C-07: consistency with ref. [31]

**Claim (verbatim).** "consistent with our previous wide-field NV magnetic-imaging result obtained using a Pt-foil microwave antenna [31]." (p. 3)

**Internal evidence.** None; citation.

**Literature.** The preprint of [31] is a high-pressure study. Its only ambient-pressure series (0 GPa, cBN, Fig. 4b) has its authors' onset marker near 94 K (temperature bars about ±3 K); a shift of about 1 MHz remains at 100 K and none at 106 K [C-002]. Those crystals are annealed to Tc ∼ 110 K, measured at about 4 mT along ⟨111⟩, with temperature from a stage Cernox.

**Alternatives.** The agreement in temperature can be coincidental: in [31] the onset is placed about 16 K below the crystal's nominal Tc, and the crystal here has Tc 12 K lower.

**Standard practice.** Compare like samples and temperature scales (P-8).

**Strongest reading.** An earlier ambient-pressure series by an overlapping group also saw Bi-2223 screening up to about 94 K, on a differently doped crystal and a different temperature scale. That is a match of numbers, not a like-for-like check.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** the same crystal imaged with a Pt antenna and with the BDD antenna in one set-up.
- **Summary:** Ref. [31] saw screening to about 94 K, but on a crystal of different Tc and with a stage thermometer.

### C-08: agreement taken to show negligible microwave heating

**Claim (verbatim).** "This agreement suggests that microwave-induced heating due to the BDD antenna did not significantly affect the transition temperature determined in the present measurements." (p. 3)

**Internal evidence.** No transition temperature is determined from the NV data: Fig. 4 is one temperature at which screening is still present, and Fig. 3d one where it is absent. The comparison (C-07) is between crystals of Tc ∼ 110 K and ∼ 98 K.

**Literature.** [31] does not provide a like-for-like reference [C-002].

**Alternatives.** Heating of several kelvin and a coincidental match of last-visible temperatures. What the paper does limit: at a fixed 2.87 GHz and near 15 K, 100 mW nominal moves the BDD reading by no more than about 0.1 K (Fig. 2b), and screening at 94.3 K on a crystal with zero resistance near 100 K (Fig. 1c) bounds the excess of the sample over the thermometer scale to roughly 6 K at most.

**Standard practice.** Measure the onset against temperature with the microwave power varied (P-4).

**Strongest reading.** Fig. 2b indicates little steady heating at 2.87 GHz and 100 mW. The comparison with [31] adds no test. Major: this is the paper's argument that its on-chip antenna leaves the imaging result unaffected; it needs evidence it lacks, since Fig. 2b was taken near 15 K at one frequency and the text itself says heating may differ during sweeps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3, 4; C-002
- **Would settle it:** screening onset on one crystal at two or more microwave powers, or ODMR-pulse duty cycles, against the BDD temperature.
- **Summary:** No transition temperature is measured, and the comparison crystal had a different Tc.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
