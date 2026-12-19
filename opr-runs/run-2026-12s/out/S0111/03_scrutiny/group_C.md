# Group C: Moiré alignment

### C-01: Twist angle ϑm ≈ 1°

**Check.** SM Eq. S4 with ns = 4.72e12 cm^-2 = 4.72e16 m^-2: As = 4/ns = 8.47e-17 m², λs = sqrt(2 As/√3) = 9.89 nm; δ = 1.8%, a = 0.246 nm: ϑ = arccos[1 - ((1+δ)²a²/λs² - δ²)/(2(1+δ))] = 1.011° (recomputed; the paper gives 1.01°). The resistance peaks at ±5e16 m^-2 (Fig. 3a,b) give λ ≈ 9.6 nm and ϑ ≈ 1.07° (calculation); the two agree to within about 0.06°, which is what a 5% change of ns gives (±0.05° in ϑ at this angle, calculation). The two Landau fans in Fig. S1 emerging from ±ns support the same number. No uncertainty is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The angle is recomputed from the fan density and agrees with the position of the resistance peaks.

### C-02: The secondary resistance rise is a moiré superlattice

**Check.** Secondary resistance features at ±n_m with a matching pair of Landau fans from ±ns (Fig. S1), with ns = 4/As consistent with a moiré miniband filled by four-fold degeneracy, is the standard signature of the hBN-graphene superlattice. Alternatives (a second gate-induced density plateau, contact doping) do not give symmetric fans.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Symmetric secondary peaks plus two Landau fans from ±ns identify the moiré superlattice.

### C-03: The RF signal shows the superlattice densities

**Check.** In Fig. 3c,e there are faint vertical lines at the dashed lines n = ±5e16 m^-2; in the linecuts (3d,f) the features are bumps of 0.1-0.2 (x1e-2, read ± 0.1) on a baseline of 4.5e-2 in |S11| (a 2-4% effect), clearer on the positive side. The scatter of the traces is smaller than these bumps (visual, ≲ 0.05e-2). No signal-to-noise or comparison with the DC peak height is given. As an observation that "the RF signal is also sensitive" it is shown, if weakly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Faint features at the known densities are visible in Fig. 3c-f; their size is a few percent of the baseline and is not quantified.

### C-04: The readout is used to identify the alignment

**Claim (verbatim).** "Furthermore, we use the gate based readout to identify a small-angle alignment between the hBN and BLG flake." (Abstract; Sec. III; Conclusion)

**Internal evidence.** The densities nm are located by DC resistance peaks and the fans (C-01, C-02); the RF features (C-03) are marked at those densities by dashed lines and are read after the fact. The angle ϑm = 1° comes from the DC peaks and the quantum Hall fan (SM). The Conclusion says the RF "results are in agreement with independent quantum Hall measurements returning the twist angle", but the RF data do not return an angle; no angle or density is extracted from them.

**Literature.** The identification of moiré superlattices by capacitance or compressibility is known in principle (capacitance probes all states, C-001), but the paper does not cite or compare a case where it was done without transport or fans.

**Alternatives.** Not applicable to the angle; the RF features could also be caused by the resistance peaks themselves (B-09), so they are not independent of the DC evidence.

**Standard practice.** To claim identification, the feature position should be extracted from the RF data alone and compared with the independent value (P-12, P-22).

**Strongest reading.** The RF response shows weak features at the same densities as the DC moiré peaks, consistent with the alignment identified by DC and quantum Hall data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3c-f; SM p. 11, Fig. S1
- **Would settle it:** Extracting the position of the RF features from the RF data alone, with an uncertainty, and comparing with the quantum Hall value.
- **Summary:** RF shows faint imprints at the DC-defined densities, but the alignment and angle are identified by DC and quantum Hall data, not by the RF readout.

### C-05: Effectiveness for future twistronic applications

**Check.** The sentence combines agreement with quantum Hall data (the RF shows features at the same densities, C-03) and a claim of effectiveness for twistronic devices. In a device with a strong superlattice, features are expected to be larger; this is a prospect that the data do not test (one weak feature in one device). Plausible, untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** RF data from a device with a strong moiré effect, such as magic-angle twisted bilayer graphene.
- **Summary:** One faint feature in one device does not test the usefulness for twistronic devices.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
