# Group D: Oscillator strength and mechanism

### D-01: Unusually large T0 oscillator strength

**Claim (verbatim).** "we observe an unusually large oscillator strength in the zeroth Landau level transition of the Dirac fermion, compared to transitions with higher indices" (Abstract; title)

**Internal evidence.** Fig. 1c,d: the T0 contrast in R_B/R_0 is several times that of T1. Reflectivity contrast is not oscillator strength: it depends on the dielectric background, which the paper itself argues amplifies T0 (D-06). No σ1 or fitted weight from data is given; Fig. 5a(v) is a calculation.

**Literature.** For Dirac fermions the Kubo weight of the first line already exceeds the next ones [C-004].

**Alternatives.** Line-shape amplification, different linewidths, and overlap with other absorption.

**Standard practice.** Kramers-Kronig or Drude-Lorentz extraction of σ1 (P-10).

**Strongest reading.** The T0 reflectivity feature is unusually strong.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d, Fig. 5a
- **Would settle it:** Integrated spectral weights from σ1 at each field.
- **Summary:** The T0 reflectivity feature is much larger than T1 and T2; no oscillator strength is extracted from the data.

### D-02: Beyond Kubo expectation

**Claim (verbatim).** "despite the energy of T1 approximately reaching twice that of T0, the observed oscillator strength disparity is considerable and beyond expectation." (p. 8)

**Internal evidence.** Fig. 5a(v) already has T0/T1 ≈ 1.5 for Γ ~ 0 and 2.0 for Γ≫0. My Kubo calculation for Eq. (1) (full lower band, one polarization) gives T0:T1:T2 = 1 : 0.69 : 0.57 at 17.5 T and 1 : 0.75 : 0.64 at 8 T.

**Literature.** Ref. 68, cited for "generally similar" matrix elements, gives peak weights proportional to 1/(√n + √(n−1)) for graphene, which fall with n [C-004].

**Alternatives.** The excess over 1.3–1.5 may be real; it has not been measured.

**Standard practice.** Compare measured and calculated weights (P-10).

**Strongest reading.** The reflectivity contrast ratio exceeds the conductivity-weight ratio expected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a(v); C-004
- **Would settle it:** Measured σ1 weights compared with the Kubo values.
- **Summary:** No measured strength ratio is given, and the theory already predicts T0 stronger than T1, as the paper's own Fig. 5a(v) shows.

### D-03: Broadening raises T0 weight

**Claim (verbatim).** "With more extensive Landau level broadening, the contribution from −0 → +1 transition renders the relative spectral weight of T0 significantly increased." (p. 8–9; Fig. 5a)

**Internal evidence.** The direction is right: if E_F empties the bottom of the −0 band, filling it partly restores −0 → +1, at most up to the filled value. In Fig. 5a(v) (read ± 0.1) T0/T2 goes from 2.2 to 4.2, a doubling, as for a full release of one of two transitions in a level scheme without dispersion along B. T1/T2 also rises, from 1.5 to 2.1, although emptying −0 does not affect T1 or T2; nothing in the main text explains this.

The size depends on what is counted. In this review's calculation for Eq. (1) with dispersion along B (8 and 17.5 T, E_F 5 to 15 meV below the −0 edge), T0 integrated over all momenta along B keeps 87–94% of its filled value, but the part within 20 meV of the transition edge, which makes the peak, keeps 50–71%. So unblocking changes the total weight little and the peak by up to a factor of two. E_F and Γ are not given. Thermal energy at 5 K (0.43 meV) is negligible.

**Literature.** Not applicable.

**Alternatives.** Supplementary IV may fix E_F, Γ and the integration window; it was not available.

**Standard practice.** State the model, E_F and integration limits (P-10).

**Strongest reading.** Broadening can raise the T0 peak weight towards, not above, its unblocked value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 5a, p. 8
- **Would settle it:** The Supplementary IV model with dispersion along B, E_F, Γ and integration window.
- **Summary:** Unblocking can raise the T0 peak, by at most about a factor of two; how much it does in LaAlSi is not shown, and Fig. 5a(v) also changes T1/T2 without explanation.

### D-04: Attribution of the anomaly

**Claim (verbatim).** "This phenomenon, supported by model calculations, can be attributed to the combined effects of the partial excitation of Dirac fermion and the resonant dielectric coupling with the Weyl plasma." (Abstract)

**Internal evidence.** Partial excitation can act in the stated direction (D-03). Fig. 5b shows that a dielectric background reshapes a Lorentzian (D-06). Fig. 5c, a combined calculation, shows a T0-dominated map; its parameters are not in the main text (D-07). That these effects account for the measured T0 in LaAlSi needs E_F, Γ and the plasma edge of this crystal. The zero-field reflectivity R_0, which was the normalization, is not shown in the main text.

**Literature.** Ref. 13 (room temperature) places a plasma edge near 900 cm^-1 (112 meV) for the RAlSi family, highest for LaAlSi; its LaAlSi screened plasma frequency is about 1045 cm^-1 (130 meV) in a figure and "approximately 1500 cm−1" (186 meV) in the text [C-002] (D-05). A value within a T0 linewidth of 100 meV is therefore possible, not established.

**Alternatives.** Linewidth differences, overlap with other interband absorption, or background carriers of any kind; a plasma edge does not identify Weyl carriers as its source.

**Standard practice.** Measure R_0, fit it, and show that the T0 enhancement follows (P-3, P-11).

**Strongest reading.** Partial excitation and coupling to a plasma edge are plausible contributors that can enlarge the T0 feature; their sizes in LaAlSi are not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 8–9; C-002
- **Would settle it:** R_0 at 5 K with its Drude-Lorentz fit, and a magneto-optical model using it that reproduces T0/T1 without free intensity factors.
- **Summary:** Both mechanisms can act in the stated direction, but the main text does not show that together they account for the T0 feature in LaAlSi.

### D-05: Plasma energy from ref. 13

**Claim (verbatim).** "According to an existing report13, the plasma energy is approximately 100 meV, coinciding with the T0 transition." (p. 9)

**Internal evidence.** No measurement of the paper's own is given.

**Literature.** Kunze et al. [C-002], room temperature, read as arXiv v1: "a plasma edge is observed at around 900 cm−1 for all five compounds" (112 meV), at the highest frequency for LaAlSi. For LaAlSi the screened plasma frequency is about 1045 cm^-1 (130 meV) in the ε1 zero-crossing inset of its Fig. 2, and "approximately 1500 cm−1" (186 meV) in its text; the two disagree. The magnetic compounds give about 700 cm^-1.

**Alternatives.** The 5 K value, or the published version, may differ.

**Standard practice.** Use the measured R_0 of the same crystal (P-11).

**Strongest reading.** Ref. 13 puts the LaAlSi plasma edge in the region of 110 to 190 meV at room temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** The R_0 spectrum at the measurement temperature.
- **Summary:** "Approximately 100 meV" is at best a low, rough value: ref. 13 gives LaAlSi values above 112 meV, 130 meV in a figure and 186 meV in its text.

### D-06: Dielectric coupling mechanism

**Check.** Fig. 5b illustrates textbook behaviour of R near a plasma edge. The words "bulk Weyl plasmon in our case" are assessed in D-04 and D-05, not here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** Standard Drude-Lorentz optics: a resonance near a plasma edge gives a larger reflectivity feature.

### D-07: Calculated map reproduces data

**Claim (verbatim).** "which reproduce the experimental results" (p. 9; Fig. 5c)

**Internal evidence.** Fig. 5c resembles Fig. 2a for T0 and T1. No overlaid spectra, parameters or plasma frequency are in the main text.

**Literature.** Not applicable.

**Alternatives.** Adjustable amplitudes, widths and background could reproduce a map by construction.

**Standard practice.** Spectrum-by-spectrum overlay with parameters (P-4).

**Strongest reading.** A calculation looking like the data is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, p. 9
- **Would settle it:** Supplementary IV and overlaid line cuts.
- **Summary:** The model parameters are in supplementary material that was not available, and only a colour map is shown.

### D-08: Fermi level placed in valence band

**Claim (verbatim).** "we set the Fermi level in the valence band to align with the carrier type determined by Hall effect measurement" (p. 8)

**Internal evidence.** Supplementary V not available.

**Literature.** Ref. 14 reports a negative Hall slope, electrons dominant [C-001]; ref. 13 also states electrons [C-002]. The crystals here may differ, and other pockets can set the Hall sign.

**Alternatives.** Particle-hole symmetry makes the transition energies independent of the choice.

**Standard practice.** Show the Hall data (P-3).

**Strongest reading.** The choice does not affect the energies.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-001
- **Would settle it:** The Hall data of the measured crystal.
- **Summary:** The Hall data are in the missing supplement; the cited study of this growth reports electron-dominated Hall response.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05, D-07
- Registry changes made in this phase: none
