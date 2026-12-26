# Group B: Zero-energy peak and its temperature dependence

Re-read for this group: p. 2–4, Fig. 3 (rendered and viewed), Fig. 4a–c, Methods Eq. 2, SI III A–B, Supp. Fig. S4 caption; reference files ref_20.md, ref_33.md.

### B-01: A peak in the 8.5 K two-electron map

**Claim (verbatim).** "Figure 3a reveals a striking feature at 8.5 K, with a sharp, well-defined peak in the two-electron energy distribution." (p. 3)

**Internal evidence.** Fig. 3a shows the brightest spot of the map at the origin, among weaker blobs; the map is displayed smoothed or interpolated (not described). Fig. 3c (diagonal cut) is the quantitative evidence: one point at E+ = 0 reaches P(2) ≈ 7.5 with a 68% bootstrap band of roughly 5.5–9.5; the neighbours at ±15 meV are about 3; off-peak values are about 1 with bands reaching about 2. On these bands the peak stands several band-widths above the off-peak level. Fig. 4a–c show the same feature at 8.5, 30 and 70 K. What is missing: the number of same-pulse and excess coincidences in the peak, the acquisition time, the bin size and ε (P-14, P-18, P-38). Because P(2) squares the excess, noise alone gives positive values, and a bootstrap of a squared quantity is biased upward; the off-peak level of about 1 is therefore a noise floor, not zero correlation. The peak is essentially one bin wide (about 15 meV).

**Literature.** True-to-random ratio is the key figure of merit for such data [C-008]; it is not given.

**Alternatives.** A statistical fluctuation: made unlikely by the bootstrap band at the peak, though not excluded without counts. A smoothing artefact: excluded for Fig. 3c only if the cut is from unsmoothed bins, which is not stated.

**Standard practice.** Report counts, the signed excess with Poisson errors, and the significance of the peak (P-15, P-18). These would strengthen, not decide, the observation.

**Strongest reading.** In this 8.5 K dataset, the excess-coincidence measure has a one-bin maximum at the origin clearly above the bootstrap band of its surroundings.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: Peak at zero pair binding energy

**Claim (verbatim).** "The peak is centered at E1 = E2 = 0, corresponding to zero pair-binding energy as established by conventional ARPES" (p. 3)

**Internal evidence.** The peak is in the bin at the origin of the energy axes (Fig. 3a,c; Fig. 4a). The origin is set by the single-ARPES calibration whose transfer and uncertainty are not shown (A-03). The bin is about 15 meV. The distinction that matters physically, between zero pair binding energy and the pair-breaking onset near 2Δ ≈ 60–70 meV at the antinode ([C-002]; Supp. Fig. S1), is large compared with one bin, so only a large calibration error would change the identification.

**Literature.** [33] predicts the condensate peak at Δω = 0 [C-002].

**Alternatives.** A calibration offset; nothing in the paper bounds it numerically.

**Standard practice.** Give the uncertainty of the energy zero (P-22).

**Strongest reading.** The peak sits at the origin of the paper's energy axes to within one bin; that this origin is zero pair binding energy rests on a calibration whose uncertainty is not given.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: p. 3; Fig. 3c; Supp. Table 1
- **Would settle it:** the uncertainty of E1 = E2 = 0 from a Fermi-edge measurement at the 2e-ARPES analyzer settings.

### B-03: No peak at 200 K

**Claim (verbatim).** "measurements performed at 200 K (Fig.3b) show a pronounced suppression of the correlated signal and no discernible peak is observed at zero binding energy." (p. 3)

**Internal evidence.** Fig. 3b shows only weak, scattered blobs; the 200 K curve in Fig. 3c is about 1 everywhere, within its band, with at most a slight rise near E+ = 0. This is what the claim says. Acquisition time and counts at 200 K are not stated, so the sensitivity of the 200 K dataset relative to 8.5 K cannot be compared (P-38).

**Strongest reading.** As stated, for this 200 K dataset.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: The peak disappears in the normal state

**Claim (verbatim).** "we observe a distinct two-electron emission peak at zero pair binding energy and zero pair momentum that disappears in the normal state" (Abstract)

**Internal evidence.** The peak is present at 8.5, 30 and 70 K (Figs. 3–4) and absent at 200 K (B-03). There is no measurement between 70 K and 200 K, and none just above Tc = 93 K. Fig. 4 normalizes each cut to its peak, so how the peak amplitude changes with temperature is not shown. The p. 3 text says the whole "correlated signal" is suppressed at 200 K, not just the peak. Whether the 200 K data come from the same cleave, in which order the temperatures were measured and at what surface age, is not stated; SI III B models the correlated signal as decaying with acquisition time (Eq. S16).

**Literature.** [33] predicts that the condensate term vanishes in the normal state [C-002], so a disappearance at Tc is the expected behaviour; the paper has not measured where it disappears.

**Alternatives.** (1) Thermal broadening at 200 K: kBT ≈ 17 meV, so Fermi-edge smearing (≈ 4kBT ≈ 70 meV) spreads any feature at EF over several bins and lowers its peak in a squared measure. (2) Pairing without long-range coherence: at optimal doping the pseudogap and pairing-fluctuation regime extends above Tc; 200 K lies above it, so the data cannot separate loss of coherence at Tc from loss of pairing correlations at higher temperature. (3) Surface ageing or a different cleave for the 200 K data. None is excluded by a measurement.

**Standard practice.** A control in which the effect should be absent should be as close as possible to the regime where it is present: here, data just above Tc and on re-cooling, on the same cleave, with amplitudes on a common scale (P-7, P-40, P-44).

**Strongest reading.** The feature is present at 8.5–70 K and absent at 200 K, in one temperature series of unstated order; that it vanishes at the superconducting transition is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; Fig. 4; p. 3; SI III B Eq. S16
- **Would settle it:** the un-normalized peak amplitude at several temperatures across Tc (for example 80, 90, 100, 120 K) on one cleave, including re-cooling to 8.5 K.

### B-05: Observation of Cooper-pair emission

**Claim (verbatim).** "Here we report the observation of Cooper-pair emission from an optimally doped cuprate superconductor using two-electron angle-resolved photoemission (2e-ARPES)." (Abstract)

**Internal evidence.** The argument combines: a one-bin excess-coincidence peak at the calibrated origin at 8.5 K (B-01, B-02); its absence at 200 K (B-03, B-04); its concentration at K = 0 (C-01, C-02); and agreement with theory (B-07). Each element is shown, but each is weaker than the text states: no counts or significance; one temperature far above Tc as the control; a K map whose maximum at K = 0 coincides with the centre of the acceptance (C-02); an energy zero with no stated uncertainty (A-03). The number of samples and cleaves is not stated, and no repeat measurement is shown (P-17, P-42, P-43).

**Literature.** The predicted signature (zero-energy, K = 0, only below Tc) is the one described in [33] [C-002]; [20] could be read only at abstract level [C-001]. [33] also predicts a pair-breaking continuum in the superconducting state with onset ≈ 2Δ and a normal-state onset at Δω = 0; the paper does not show or discuss either (Fig. 3c spans about ±80 meV), so a second predicted fingerprint is untested.

**Alternatives.** As for B-04, plus within-pulse flux fluctuations adding same-pulse excess (A-07), which would follow the single-electron spectra rather than form a one-bin peak, so they are unlikely to create the peak but affect its background.

**Standard practice.** For a first observation of a new kind of signal, a careful paper shows the raw counts, reproduction on a second sample or cleave, a temperature series through Tc, and a test that the signal is true coincidence (flux dependence, [C-008]) (P-10, P-11, P-38).

**Strongest reading.** In one dataset series, 2e-ARPES detects an excess of same-pulse electron pairs at the calibrated E1 = E2 = 0, near K = 0, at 8.5–70 K, absent at 200 K: the signature predicted for Cooper-pair emission. Attribution to Cooper-pair emission from the condensate is plausible but rests on a single control temperature and unquantified statistics.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–d; Fig. 4; Methods; C-002
- **Would settle it:** a temperature series through Tc on one cleave with absolute excess counts, reproduced on a second crystal.

### B-06: Clear signature of the condensate

**Claim (verbatim).** "The presence of a zero-energy peak in P(2)(E1, E2) below Tc is a clear signature of Cooper-pair photoemission from the superconducting condensate" (p. 3)

**Internal evidence.** As B-05. "Below Tc" is supported only by 8.5–70 K versus 200 K (B-04). "Condensate" (phase-coherent pairs) specifically requires a change at Tc, which is not measured.

**Literature.** In [33] the zero-energy term is proportional to the condensate (anomalous) amplitude and vanishes in the normal state [C-002]; a mean-field theory does not address pairs without phase coherence above Tc. The paper itself cites two-photon pair-ARPES work on preformed pairs ([28]), showing that pair correlations above Tc are an expected regime to distinguish.

**Alternatives.** Pairing correlations above Tc; thermal smearing at 200 K; surface or acquisition differences (see B-04).

**Standard practice.** P-7, P-9: a control just above Tc.

**Strongest reading.** A zero-energy, near-K = 0 coincidence peak at 8.5–70 K and absent at 200 K, consistent with the predicted condensate contribution; "clear signature of the condensate" is not established against pairing without coherence.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 3; Fig. 4; C-002
- **Would settle it:** peak amplitude versus temperature tracking the superfluid density or gap through Tc.

### B-07: Predicted by earlier theory

**Check.** [33], read in full (arXiv v1), predicts a zero-energy peak from the condensate term that vanishes in the normal state [C-002]. [20] could be read only at abstract level and its abstract is consistent but does not show the peak [C-001]. One of the two cited sources, read in full, supports the statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Why the peak is at zero energy

**Check.** In [33] the condensate term arises from removing both electrons of a pair with zero center-of-mass momentum, with the energy balance δ(ωq − 2εk) so the excess energy Δω is zero, while breaking pairs needs ≈ 2Δ [C-002]. The paper's plain-language explanation matches this model result.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05 (F-01, F-03), B-04 (B-06)
- Registry changes made in this phase: none
