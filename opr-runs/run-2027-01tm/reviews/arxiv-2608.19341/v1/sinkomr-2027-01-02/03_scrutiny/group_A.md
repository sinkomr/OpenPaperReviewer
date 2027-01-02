# Group A

### A-01: Per-pulse TXM and XRD over 27,000 pulses

**Check.** Fig. 5a plots XRD to about 27,000 shots and Fig. 5d-h pairs TXM and XRD frames up to shot 10,500. The TXM curves of Fig. 3 end near 2,000 shots, so the full TXM series is not plotted. 27,000/30 Hz = 900 s, matching the quoted 15 minutes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a,d-h; Fig. 4b
- **Summary:** Paired TXM and XRD data are shown; TXM curves are plotted only to about 2,000 shots.

### A-02: Gap in simultaneous measurement

**Claim (verbatim).** "it is either possible to quantify bulk dynamics or resolve microscale effects of ablation but a simultaneous measurement across length scales has not yet been achieved." (Sec. 1, p. 3)

**Internal evidence.** Asserted. The same paper says it builds on ref. 18 (p. 3).

**Literature.** Ref. 18 [C-001], read in full as a preprint, reports simultaneous TXM and XRD on single-crystal Bi2Se3 under XFEL irradiation at the European XFEL, with grain-boundary formation, grain rotation, a puncture hole, temperature simulation and post-mortem SEM/EDS.

**Alternatives.** 'Across length scales' might mean a narrower combination, but the paper does not say what ref. 18 lacks.

**Standard practice.** A novelty claim should state how it differs from the closest prior work (P-14).

**Strongest reading.** This work extends the combination used in ref. 18 to another facility, single pulses at 30 Hz and longer exposures, with a Williamson-Hall analysis.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: p. 3
- **Would settle it:** A stated difference from ref. 18 in what is measured.
- **Summary:** The paper's own ref. 18 already did simultaneous TXM and XRD on this material at an XFEL.

### A-03: XRD angular coverage

**Check.** With the detector normal to the beam at L = 444 mm, radius r = L tan 2θ is 179 mm at 22° and 444 mm at 45°, a radial span of 265 mm. The stated array of 4096 × 15 µm is 61 mm across (123 mm if 15 µm were the unbinned pixel and 2x binned), which from r = 179 mm reaches only about 28° (34°). The text also gives 20-50° for the integration (p. 9) while Fig. 4b,c span about 23.5-43.5°.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 7-9; Fig. 4b,c
- **Would settle it:** The true pixel size, array size, detector position and tilt.
- **Summary:** The stated detector size and distance cannot give the stated angular range.

### A-04: Spot size on the sample

**Check.** Sec. 2 gives a 15-µm diameter oval as the field of view; Methods gives a 50-µm field of view equal to the spot, and the model uses radius 25 µm (0.5 mJ / π(25 µm)² = 0.255 µJ/µm², matching the quoted 0.25). A 15-µm circle would give 2.8 µJ/µm², 11 times more. The bright region in Fig. 2 is about 40 × 15 µm (read, ±5 µm), which is neither, though 15 µm may be the short axis of an oval (fluence then about 4 times the model's). CRL radius (300 vs 200 µm) and source distance (23.3 vs 24.8 m) also differ between Methods and Fig. 6a.

**Defence (Phase 7).** Methods (p. 8-9) and the flux on p. 5 consistently use 50 µm; a smaller true spot would only raise the temperatures. Correcting the sizes leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; p. 8; p. 5; Figs. 2, 6a
- **Would settle it:** A measured beam profile at the sample and the fluence derived from it.
- **Summary:** The paper gives incompatible spot sizes; Methods and models use 50 µm, and a smaller spot would not overturn the heating conclusion.

### A-05: Quoted spatial resolution

**Check.** Manta pixels of 8.3 µm at 70.5x total magnification give 118 nm per pixel at the sample. Sampling two pixels per resolution element limits resolution to about 0.24 µm, before scintillator and lens aberrations. No resolution measurement is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 8; Fig. 6a
- **Would settle it:** A resolution target or edge-response measurement.
- **Summary:** The pixel size alone rules out 100 nm resolution.

## Group A summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
