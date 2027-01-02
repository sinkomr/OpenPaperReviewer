# Group D: Time-resolved ARPES

### D-01: Two coherent modes, the lower one interlayer

**Check.** The Fig. 2c insets show both peaks; Fig. S11c shows the low mode falling from 0.65 to about 0.27 THz between 2 and 6 QL while the 1.8 THz mode stays.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fourier peaks and their thickness dependence support the assignment.

### D-02: Measured van der Waals gap

**Check.** Fig. S12 is a single fitted intensity profile giving 2.4 Å between peak centres. No number of profiles, magnification calibration or tilt is given, so 2.4 Å is a local value and ±0.1 Å is not shown to include systematic error. The difference from the 2.96 Å threshold (about 0.5 Å) is large compared with that, so D-03 is not affected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S12
- **Would settle it:** Gap from many columns and images with scale calibration against the SrTiO3 lattice, and the uncertainty budget.
- **Summary:** One line profile of one lamella; the ±0.1 Å is the only stated error.

### D-03: Measured gap places 2 QL BT on the nontrivial side

**Check.** Within the calculation, a distance 0.5 Å below the gap closing is on the inverted side. The word 'putatively' matches the reliance on PBE+D3 theory.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 2.4 Å lies well below the calculated 2.96 Å closing, and the text hedges.

### D-04: Oscillation amplitude larger near Γ

**Check.** The Fig. 2e arrows are longer toward Γ. The amplitudes are of order 1-2 meV against about 2 meV point scatter in the VB trace (Fig. 2c), and no error bars are given, so 'substantially' cannot be tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2e
- **Would settle it:** Amplitude against momentum with error bars from the fits.
- **Summary:** Arrows are longer near Γ, without uncertainties on meV amplitudes.

### D-05: π phase shift between CB and VB

**Check.** Fig. 2d plots fitted curves, not data, and shows near antiphase. Both FFTs have a 0.65 THz peak above the background, which supports the mode in both bands. The phases of the two-cosine fits are not quoted; with VB scatter near ±2 meV and fitted amplitude near 2 meV their precision matters. Antiphase is the plausible reading; its uncertainty is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d; paper: SI Fig. S13
- **Would settle it:** Report the two fitted phases with uncertainties, and the fit window and time-zero treatment.
- **Summary:** The fits show opposite sign, but no fitted phases or uncertainties are given.

### D-06: CB and VB move oppositely only in the nontrivial phase

**Check.** Between d = 2.53 and 2.96 Å the upper CB falls and the VB at Γ rises; between 2.96 and 3.18 Å both fall (read by eye from Fig. 2g). That matches the sentence for the band called CB, which is not the band at the gap edge (D-07). Only three geometries are shown, so this is flagged Low confidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Read from Fig. 2g, the two move together beyond the calculated transition.

### D-07: trARPES reveals the topological nature

**Claim (verbatim).** "by studying the perturbative changes in the band structure we reveal the topological nature" (p. 7-8)

**Internal evidence.** The measured gap of 2 QL BT is between the pseudo surface state (PSS) and the M-shaped VB (Figs. 1c, 2g, 4g). The phase comparison is between the VB and the CB, the next band above the PSS, about 0.36 eV higher (Fig. 1c). For the PSS the SI says the 0.65 THz modulation, 'let alone its phase, is not distinctively resolved'. So the shift of one of the two states that exchange character at the transition is not observed. The link from CB-VB antiphase to topology runs entirely through the frozen-phonon calculation, which the paper calls material specific. The three 'independent observations' share that calculation, and the third (no extra band) is a static spectrum, not a time-domain result. The equilibrium film also sits far from any transition, as the paper states.

The authors can answer that their calculation (SI Fig. S13d) moves the PSS the same way as the upper CB, opposite to the VB, so the CB stands in for the PSS. That is again the calculation, not a measurement of the PSS.

**Literature.** Ref. 27 was read as its preprint [C-005]: it computes Bi2Se3 bands against interlayer distance and gives no phase rule.

**Alternatives.** Any band structure in which the VB and the upper CB have deformation potentials of opposite sign for the breathing mode gives antiphase, whatever the parity at the gap. Nothing measured distinguishes this; the calculation is the only link.

**Standard practice.** A time-domain test of inversion normally tracks the two band edges that exchange (P-21). Needed for 'reveal'; consistency with a calculation needs less.

**Strongest reading.** The measured antiphase of CB and VB, and the amplitude pattern on the VB, are consistent with the frozen-phonon calculation for an inverted 2 QL film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; paper: SI Fig. S13; paper: p. 7
- **Would settle it:** Resolve the 0.65 THz amplitude and phase of the PSS, the band that bounds the gap with the VB, at the momenta of the gap.
- **Summary:** The phase is measured against a band that does not bound the inverted gap.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
