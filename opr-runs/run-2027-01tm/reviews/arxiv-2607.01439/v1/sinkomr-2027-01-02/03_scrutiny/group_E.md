# Group E: Nanowire

### E-01: Quantum interference oscillations in the nanowire

**Claim (verbatim).** "The nanowire exhibits signatures of coherent mesoscopic transport, including weak antilocalization and quantum interference oscillations" (Sec. V, p. 6; Abstract)

**Internal evidence.** Fig. S8a: reproducible-looking structure of order 0.1–0.3% of R on one nanowire. Fig. 3d and S8b are symmetrized, so their ±B agreement is by construction. Digitizing S8a, the detrended +B and −B branches (2–13 T) correlate at only 0.38, and their spectra differ. No single period is evident (E-04). No temperature or gate dependence.

**Literature.** Periodic axial-field oscillations with gate-dependent phase are reported in TI nanowires [C-006, C-009].

**Alternatives.** Universal conductance fluctuations are phase-coherent but not tied to flux through the cross-section; multi-terminal asymmetry; noise.

**Standard practice.** Gate map, temperature dependence, repeat sweeps (P-15, P-26).

**Strongest reading.** The nanowire resistance shows small field-dependent fluctuations and a low-field dip, consistent with phase-coherent transport; periodic interference oscillations are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, S8
- **Would settle it:** Repeat sweeps and a gate-field map showing a fixed period with alternating phase.
- **Summary:** Fluctuations are seen in one wire; periodic oscillation is not established.

### E-02: Low-field dip as antilocalization

**Check.** Figs. 3d, S8a show a resistance minimum at zero field about 1% deep in raw and symmetrized data, the form expected for antilocalization. The paper words it as the usual reading. No temperature dependence or fit, and antilocalization alone does not single out surface states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, S8a
- **Summary:** A clear zero-field resistance dip is present in the raw data.

### E-03: Surface-transport-dominated nanowire

**Claim (verbatim).** "the strong gate tunability (Fig. 3c), similar to that of the Hall bars, provides first evidence that the device can be operated in the surface-transport–dominated regime." (Sec. IV, p. 5)

**Internal evidence.** Fig. 3c: R rises from about 425 to 810 Ω under negative gate, no peak. No density, mobility or thickness for the wire.

**Literature.** Gate dependence with an ambipolar peak is how Hong et al. showed the level crossing the Dirac point [C-002].

**Alternatives.** Depletion of a bulk or accumulation layer gives the same monotonic curve.

**Standard practice.** An independent measure separating surface from bulk (P-10).

**Reply from the paper.** The sentence claims only "first evidence", and the nanowire paragraph of the conclusion (Sec. V, p. 6) draws no surface-transport conclusion; the conclusion's surface-dominance sentence concerns the Hall bars (F-01). Every conclusion stands without this claim.

**Strongest reading.** The nanowire is gate-tunable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Thickness or length scaling, or gate-dependent sub-band features.
- **Summary:** A monotonic gate curve does not separate surface from bulk conduction.

### E-04: Dominant 1.73 T^-1 frequency

**Claim (verbatim).** "we find a dominant oscillation with a frequency of 1.73 T−1 , corresponding to the most prominent oscillation with a period of 0.58 T" (Sec. IV, p. 5, Fig. 3d)

**Internal evidence.** I digitized the plotted symmetrized trace (Fig. S8b, 805 columns) and Fourier-transformed it from 2 to 13 T after a numerical or Savitzky–Golay derivative (windows 0.05–0.8 T, rectangular or Hann). The largest peak is at 0.63–0.65 T^-1 in every variant; 1.73 is at most about half of it. The derivative also multiplies amplitude by frequency: in the paper's inset, dividing by f makes the 1.0 T^-1 component (1.7/1.0) larger than the 1.73 one (2.3/1.73).

**Sensitivity (Phase 7).** A second sweep of processing choices (first-order Savitzky–Golay windows 0.03–1.0 T, four tapers, with and without median-filter outlier removal at 2, 3 and 5 deviations, three treatments of the excluded low-field range, upper limit 12.4 or 13 T) gave 960 spectra from the symmetrized data (digitized from Fig. S8b, or rebuilt from S8a) and 480 from single raw branches. In none is 1.73 T^-1 the largest peak; on the symmetrized data it reaches at most 0.47 of the largest. With windows of 0.05–0.5 T the 1.04 T^-1 peak exceeds it too, so setting aside everything below 1 T^-1 does not restore the claim. One chain outside the caption's description does put 1.72 T^-1 first: a second derivative of the raw −B branch. The peaks in the paper's inset (near 0.5, 0.7, 1.0 and 1.73 T^-1) also sit where that raw branch has peaks, so the input or derivative actually used may differ from the one described.

**Literature.** Not a literature question.

**Alternatives.** The authors' outlier removal and window, not given, may differ; digitization loses fine detail, though 0.58 T spans about 18 pixels.

**Standard practice.** Window, outlier rule and robustness should be shown (P-13, P-15).

**Strongest reading.** The trace contains several comparable frequency components; 1.73 T^-1 is not shown to dominate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S8b, Fig. 3d inset
- **Would settle it:** Numerical data and code; spectra for several windows and for the raw ±B branches.
- **Summary:** Re-analysis of the plotted data does not give 1.73 T^-1 as the dominant peak.

### E-05: AB area matches the geometric area

**Claim (verbatim).** "yields an effective cross-sectional area Aeff = 7.16 × 103 nm2 , consistent with the geometric area Ageom = t · w ≈ 7.2 × 103 nm2" (Sec. IV, p. 5)

**Internal evidence.** (h/e)/0.58 T = 7.1e-15 m², which matches 120 nm × 60 nm. The 60 nm thickness is assumed, not measured; flakes are taken as 10–30 nm on p. 2. With 120 nm width, 10 nm gives a period 3.4 T and 30 nm 1.15 T (h/e); h/2e with 30 nm gives 0.57 T. The strongest component in my re-analysis (0.65 T^-1) would correspond to 22 nm. SI V gives width 130 nm.

**Literature.** Cho et al. compare the AB period with a measured cross-section [C-006].

**Alternatives.** Any period could be matched by choosing the thickness or the harmonic.

**Standard practice.** Measured cross-section (P-27, P-4).

**Reply from the paper.** Sec. IV states that the thickness is assumed and that an h/2e reading cannot be excluded. The section nevertheless concludes that the trajectories encircle the wire perimeter, which rests on this match and on the 1.73 T^-1 frequency (E-04), so the stated caveat does not reduce the finding to Minor.

**Strongest reading.** A 0.58 T period would be compatible with an assumed 60 nm thickness.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, p. 2, SI V
- **Would settle it:** AFM or cross-section of the measured wire.
- **Summary:** The agreement depends on an unmeasured thickness.

### E-06: Dirac sub-bands and preserved topology

**Claim (verbatim).** "We interpret them as an indication of the topological nature of the parent SBS that is preserved upon etching into nanowires. Further, the oscillations are consistent with the contribution of surface transport via Dirac subbands." (Sec. IV, p. 5)

**Internal evidence.** One field sweep; gate voltage and phase are not studied.

**Literature.** Sub-band physics is identified by gate-dependent phase alternation [C-006, C-009] or resistance maxima against gate [C-008].

**Alternatives.** Trivial accumulation-layer states on the perimeter also give flux-periodic oscillations; conductance fluctuations give irregular structure.

**Standard practice.** Phase alternation or sub-band features (P-26).

**Strongest reading.** Nothing specific to Dirac sub-bands is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-006; C-008
- **Would settle it:** Axial-field MR as a function of gate voltage.
- **Summary:** No measurement distinguishes Dirac sub-bands from other causes.

### E-07: No significant added disorder or dephasing

**Claim (verbatim).** "It maintains high electronic transport quality and does not introduce significant additional disorder or dephasing." (Sec. IV, p. 5)

**Internal evidence.** No mobility, phase-coherence length, or comparison with a baked or unetched wire is given. Not marked headline: the title and abstract do not depend on this sentence; the conclusion's preservation statement is judged under C-01.

**Literature.** Published TI-nanowire AB data show clear periodic oscillations and gate-phase alternation [C-006, C-009].

**Alternatives.** Ar milling and sputtered SiO2 may add disorder that this dataset cannot reveal.

**Standard practice.** A reference device and a coherence length (P-6, P-10).

**Strongest reading.** The etched wire conducts, is gate-tunable and shows a coherent-transport dip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, Fig. 3
- **Would settle it:** Phase-coherence length from WAL fits for etched, unetched and baked wires.
- **Summary:** No quantity measuring added disorder or dephasing is reported.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04, E-07
- Registry changes made in this phase: none
