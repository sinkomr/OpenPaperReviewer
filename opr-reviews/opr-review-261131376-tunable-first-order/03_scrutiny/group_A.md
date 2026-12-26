# Group A: Devices and zero-field band structure

### A-01: Device set

**Check.** Methods describe D1, D2 (single-gated, D2 hBN-aligned) and D3 (dual-gated Hall bar), all hBN-encapsulated with graphite gates. A plain statement of what was done; consistent between main text and Methods. That compressibility and transport come from different devices matters for D-04 and E-03, not for this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Stacking order identification

**Claim (verbatim).** "The stacking order of the pentalayer graphene was determined using wide-field infrared imaging and further confirmed by Raman spectroscopy." (Methods, p. 7)

**Internal evidence.** No IR image or Raman spectrum is shown for any of the three devices. Indirect evidence is strong, though: the zero-field dµ/dn (Fig. 1b) and the LL fan with linearly dispersing, crossing levels of different slopes (Fig. 1d,f) match the Bernal M/b/B subband structure, whereas a rhombohedral pentalayer would have a flat low-energy band and a very different LL spectrum.

**Literature.** IR and Raman identification of ABA vs ABC stacking is routine (no source opened for it in this run).

**Alternatives.** Mixed stacking domains within a flake; nothing shown excludes a domain away from the probed spot, but the SET probes locally and the spectrum it sees is Bernal-like.

**Standard practice.** Showing the IR/Raman maps of the measured flakes (P-26) would be normal; optional for this claim given the internal consistency.

**Strongest reading.** The devices are Bernal pentalayers at the probed locations, as the spectra themselves indicate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,d,f; Methods

### A-03: Three peaks and three bumps at zero field

**Check.** Fig. 1b shows a sharp peak at n ≈ 0, a small peak near 0.42 and a large peak near 0.6 ×10^12 cm^-2 on top of broad bumps (dashed guides). As described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Only the Hartree calculation reproduces the data

**Claim (verbatim).** "We find that only the latter reproduces the salient features of the measured dµ/dn." (p. 2, Fig. 1c)

**Internal evidence.** Comparing Fig. 1b with 1c (read at 250 dpi): the Hartree trace reproduces the dominant peak (≈0.65 vs ≈0.6 ×10^12 cm^-2 measured) and broad bumps near −0.7 and above +1. The linear-potential TB trace has a sharp peak near −0.4 that the data lack and a plateau rather than a peak at 0.4-0.7. So the Hartree trace is clearly closer. But the sharp CNP peak, one of the three "prominent peaks", appears in the Hartree trace only as a very small feature, and the small peak at ~0.42 is only weakly matched. The traces are offset vertically and no residual or quantitative measure of agreement is given.

**Literature.** Self-consistent screening in gated multilayers [23], [24] is established background; not opened in this run (low priority).

**Alternatives.** Other models (different γ values in a linear potential, disorder broadening) were not compared; the selection is between two models only (P-29).

**Standard practice.** A quantitative comparison, or at least identification of which features each model captures, would be normal. Optional for a qualitative model choice.

**Strongest reading.** The Hartree model is a much better description than a linear potential and captures the dominant peak and broad features; it does not reproduce all three peaks.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c
- **Would settle it:** overlay of data and Hartree trace on the same axis, with the CNP and 0.42 features identified in the calculation.

### A-05: Assignment of zero-field peaks

**Claim (verbatim).** "Analysis of the self-consistent band structure associates the rightmost peak with the reduced density of states as the chemical potential passes through the gap in the light Bernal-like subband, and the other peaks and broad features with Lifshitz transitions" (p. 2)

**Internal evidence.** Fig. S1b,d marks densities i-viii on the Hartree trace with Fermi contours; the large peak sits where the b-band contours vanish, consistent with a gap. The "other peaks" are not clearly reproduced (A-04), so their assignment to Lifshitz transitions is by association with calculated weak features. Terminology alternates between "light Bernal-like" and "light bilayer-like" (cosmetic).

**Alternatives.** The CNP peak could be the gap of the monolayer-like band at finite D in a single-gated device, or disorder-related; not discussed.

**Strongest reading.** The rightmost peak is plausibly the b-subband gap; the other assignments are tentative.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1
- **Would settle it:** showing which Fermi-surface change produces each experimental feature in the Hartree calculation, with D varied.

### A-06: Band parameters and Dirac-point energies

**Claim (verbatim).** "Overall, the excellent agreement between the zero-field data and the self-consistent calculations allows us to constrain the hopping parameters and determine the relative Dirac-point energies of the three subbands" (pp. 2-3)

**Internal evidence.** Methods first say parameters were adopted from [19], then list eight values that "find good agreement". Several differ from [19]: γ4 = 0.08 eV here vs 0.041 eV in the fit quoted in [19] [C-007]; γ1 = 0.37 vs 0.39 eV; γ0 = 3.00 vs 3.1 eV. Which parameters were varied, how, and with what uncertainty is not stated. One dµ/dn trace with three peaks cannot determine eight correlated parameters independently. No Dirac-point energies are quoted numerically.

**Literature.** [19] gives representative graphite parameters and pentalayer LL spectra [C-007]; the paper's values are within the typical spread but not the cited values.

**Alternatives.** Different parameter sets could give similar zero-field traces (parameter correlation, P-29).

**Standard practice.** Stating fitted vs fixed parameters and uncertainties (P-17, P-29); cross-checking with LL crossing fields as in [21] [C-003].

**Strongest reading.** One parameter set consistent with the zero-field data was found and used as a starting point for labelling LLs.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods TB parameters; C-007
- **Would settle it:** a fit of the LL crossing fields in Fig. 1d with the same parameters, with parameter uncertainties.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06 (B-05)
- Registry changes made in this phase: none
