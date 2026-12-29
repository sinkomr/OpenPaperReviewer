# Group D: Tomography experiment

### D-01: Linear and circular selectivity of the two geometries

**Check.** Fig. 3c shows a 90° HWP-periodic dependence (visibility 0.27) and Fig. 3d a strong 2θ dependence behind a QWP (≈3:1 between extremes). The claim states selectivity, not high extinction, and is met. One pixel of each kind is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Summary:** Photon-count data show a linear-angle dependence for the U pixel and a helicity dependence for the S pixel.

### D-02: Four-pixel simultaneous projection

**Claim (verbatim).** "By arranging them into a four-pixel array we realize simultaneous projection onto four polarizations" (Abstract; Polarization state tomography; Fig. 4a)

**Internal evidence.** Fig. 4a shows four differently patterned pixels. The V and D pixel responses and the calibrated instrument matrix are not shown. The two shown pixels are not projectors onto the named states (visibility 0.27; tilted axis, C-09). The text states that counts are accumulated in all four pixels simultaneously (tomography section); the readout electronics are not described.

**Literature.** A four-pixel nanowire array with rotated pixels measuring polarization at once had been reported for linear states [C-001].

**Alternatives.** None needed for simultaneity, which the paper states; the open question is what each pixel measures.

**Standard practice.** The instrument matrix and its uncertainty (P-9), pixel cross-talk and beam-position dependence (P-10).

**Strongest reading.** A four-pattern array was fabricated, and the authors report counting on all four pixels with a calibrated, informationally complete set of non-projective responses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d; Fig. 4a
- **Would settle it:** The measured 4×4 instrument matrix, the D and V pixel responses and the simultaneous readout chain.
- **Summary:** An array of four geometries exists; only two pixel responses are shown, both weak or tilted, not projections onto H, V, D, L.

### D-03: Condition number of the measurement basis

**Claim (verbatim).** "whose measurement axes are distributed across the Poincaré sphere with a condition number κ ≈ 3.23" (Polarization state tomography, first paragraph; Fig. 5d)

**Internal evidence.** For rows (1, V n_i) with n = +S1, −S1, +S2, −S3, V = 1 gives κ = 3.226, the quoted number. With the measured V = 0.27 for the linear pixel (assumed also for V and D) and 0.49 for the S pixel, κ = 9.4. The factor depends on the two unmeasured visibilities, but any V ≪ 1 raises κ well above 3.23.

**Literature.** Condition number of the instrument matrix is the standard noise-amplification measure [C-011].

**Alternatives.** The sentence opens "Each pixel targets one of the states", so κ can be read as that of the four target axes, for which it is correct. Fig. 5d likewise treats κ as a geometry label and varies visibility separately, and reconstruction uses the calibrated matrix.

**Standard practice.** κ from calibration.

**Strongest reading.** The ideal four-axis target geometry has κ = 3.23; the fabricated array's κ is not reported and is larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c (visibility 0.27), Fig. 3d; recomputation
- **Would settle it:** κ computed from the calibrated instrument matrix.
- **Summary:** 3.23 holds for the ideal H, V, D, L target axes; with the measured visibilities the realized array's value is about 9.

### D-04: Ensemble fidelity above 98%

**Claim (verbatim).** "demonstrate continuous polarization state tomography with an ensemble average fidelity exceeding 98%" (Abstract; Fig. 4b)

**Internal evidence.** The dark trace in Fig. 4b passes 98% near 30 ms and ends near 98.5–99%. 'True' states are those set by waveplates; their uncertainty is not given. Six states calibrate the matrix; whether any of the 19 test states repeat them or whether calibration and test data are separate is not stated. No list of the 19 states. The photon-number axis is inconsistent (D-07). The four-detector trace of Fig. 5c reaches 98% only after ≈60 ms and is not identified as the same data.

**Literature.** Fidelity of maximum-likelihood tomography depends on count statistics and waveplate-setting errors, which should be propagated [C-011].

**Alternatives.** Fidelity between single-qubit states is forgiving: 98% allows a Bloch-vector angle error of ≈16°. Overlap of calibration and test states would raise it.

**Standard practice.** P-7, P-8, P-9.

**Strongest reading.** On 19 prepared (pure) states the reconstruction from the array reaches about 98% mean fidelity at long integration, under calibration conditions that are not fully described.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Methods text
- **Would settle it:** Per-state table of prepared and reconstructed Stokes vectors with counts, the calibration set held apart from the test set, and prepared-state uncertainty.
- **Summary:** Fig. 4b reaches ≈98–98.5% for 19 states, but calibration/test independence, state list, reference-state uncertainty and the photon axis are missing or wrong.

### D-05: All reconstructions converge

**Check.** All visible light traces end at about 96–99.5% at 125 ms. Because the traces are cumulative, their late-time smoothness carries no independent repeat information.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Visible traces end between about 96 and 100%.

### D-06: Early fluctuations are photon statistics

**Claim (verbatim).** "At short integration times, the individual fidelity traces (light blue) fluctuate widely, reflecting the broad likelihood landscape when few photons have been detected." (Polarization state tomography; Fig. 4b)

**Internal evidence.** Traces dip to ≈15–30% at 2–23 ms. At 20 ms the top axis implies at least 3×10⁴ photons (1.5×10³ per ms, the smallest rate it allows), and the paper's Fig. 5d says ≈2×10⁴ photons suffice for 99% at visibility 0.3. A fidelity of 20% means a reconstruction ≈127° from the true state. Estimate: per-component Stokes noise ≈ 1/(V√(N/4)) = 1/(0.27·87) = 0.04 at N = 3×10⁴, about 2.5°. Even at the ≈4×10³ photons that Fig. 3 rates (~2×10⁵ Hz over four pixels, assumed) would give, the noise is ≈0.12, not of order 2.

**Literature.** Shot-noise error propagation for qubit tomography [C-011].

**Alternatives.** The photon axis is itself wrong (D-07); if the first label is 1.5×10⁴, the counts at 20 ms are about 3×10⁵ and shot noise is smaller still. Source power steps with flux normalization, dropped or latched channels, or a time-dependent offset in dark-count subtraction would give such jumps.

**Standard practice.** Compare observed scatter with a Poisson simulation (P-1).

**Strongest reading.** Fidelities are unstable below ≈25 ms and stable later; the cause is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b axes; Fig. 5d
- **Would settle it:** Counts per pixel per window for one dipping trace, and a Poisson simulation with the calibrated matrix.
- **Summary:** At the photon numbers on the axes, shot noise cannot give fidelity dips to 20% at 20 ms.

### D-07: Photon-number axis of Fig. 4b

**Claim (verbatim).** "Average number of detected photons" (Fig. 4b, top axis (1.5×10³, 1.5×10⁶, 2.6×10⁶))

**Internal evidence.** The first tick is at ≈1 ms (1.5×10³), the middle at ≈75 ms (1.5×10⁶), the end at ≈123 ms (2.6×10⁶). Cumulative counts at constant flux scale with time: 1.5×10³ × 75 = 1.1×10⁵, ten times less than 1.5×10⁶; the last two ticks imply ≈2×10⁷ s⁻¹. Fig. 3c,d show ≤6.5×10⁴ s⁻¹ per pixel, ≤2.6×10⁵ s⁻¹ for four, i.e. ≈3×10⁴ photons in 123 ms. The flux used for tomography is not stated, so the absolute level could differ, but the internal non-linearity remains.

**Literature.** Not applicable.

**Alternatives.** A one-digit slip in the first label would remove the internal conflict: 1.5×10⁴ near 1 ms is consistent with 1.5×10⁶ near 75 ms (about 2×10⁷ s⁻¹). That rate is still far above the per-pixel rates of Fig. 3, which need not apply to the tomography run. No text conclusion is stated in photon numbers from this axis.

**Standard practice.** P-5.

**Strongest reading.** More photons accumulate with time; the absolute numbers are unreliable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b axes; Fig. 3c,d rates
- **Would settle it:** Counts per pixel against time for the tomography run.
- **Summary:** Counts that grow with time cannot be 1.5×10³ near 1 ms and 1.5×10⁶ at 75 ms; the totals also far exceed the count rates shown elsewhere.

### D-08: Faster convergence along informative axes

**Claim (verbatim).** "Convergence is faster for states aligned with the more informative pixel axes and slower for states that fall near the weakest measurement direction" (Polarization state tomography; Fig. 4b)

**Internal evidence.** The traces are unlabelled.

**Literature.** The dependence of reconstruction error on state direction is expected for an anisotropic POVM [C-011].

**Alternatives.** Not applicable.

**Standard practice.** Per-state plot.

**Strongest reading.** The behaviour is expected in principle but not demonstrated here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Photons to 98% per state against Fisher information.
- **Summary:** No trace is labelled by state and no Fisher information per direction is shown.

### D-09: Reconstructed density matrix matches input

**Claim (verbatim).** "The real and imaginary parts of the reconstructed density matrix ρout closely match those of the input state ρin in both amplitude and phase" (Polarization state tomography; Fig. 4c)

**Internal evidence.** For a pure state S = (cos2χ cos2ψ, cos2χ sin2ψ, sin2χ). ψ = 52.6°, χ = 24.7° gives S = (−0.17, 0.63, 0.76), so ρ_HH = (1+S1)/2 = 0.41, ρ_VV = 0.59, Re ρ_HV = 0.31, |Im ρ_HV| = 0.38. Bar heights measured from the 600 dpi render (±0.05, unit ≈ 207 px): Re diagonals ≈0.83 and ≈0.15, Re off-diagonals ≈0.3, |Im| ≈0.1–0.14. No assignment of bars to matrix elements gives 0.41/0.59 with |Im| 0.38. Both ρin and ρout panels show the same discrepancy. The stated angles themselves give F = (1 + S_in·S_out)/2 = 0.9955, matching the printed 99.57%.

**Literature.** Not applicable.

**Alternatives.** A different basis or convention for the plot than the labelled H/V. Exchanging S1 and S3 in the stated input state gives diagonals 0.88/0.12, real off-diagonal 0.31 and |Im| 0.09, close to the input bars; for the output it predicts |Im| 0.02 against bars of about 0.1, so this is a lead, not an explanation. In any basis the two plotted matrices look alike and the stated angles agree (F = 0.9955), so the match itself holds.

**Standard practice.** Figure and numbers from the same data (P-3).

**Strongest reading.** The input and reconstructed states match (printed angles, fidelity 0.996); the figure does not display the H/V density matrices of those angles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c labels and bars
- **Would settle it:** The numerical ρin and ρout for this state, with the figure replotted.
- **Summary:** Input and output agree, but the bars (diagonals ≈0.83/0.15, |Im| ≈0.1) are not the matrices of the stated angles (0.41/0.59, 0.38).

### D-10: 99.57% shows millisecond near-unity tomography

**Claim (verbatim).** "The resulting fidelity of 99.57% confirms that near-unity polarization-state tomography is achievable at the millisecond timescale without any external polarizing optics." (Polarization state tomography; Fig. 4c)

**Internal evidence.** At 15 ms the dark ensemble trace in Fig. 4b reads ≈92–93% (±1) with individual traces down to ≈60%. A state at 99.57% is near the top, not representative. How it was chosen is not stated.

**Literature.** Not applicable.

**Alternatives.** Chance agreement of one trace at one time, given large early fluctuations.

**Standard practice.** Report the distribution (P-7).

**Strongest reading.** At least one state was reconstructed to 99.6% (by its printed angles) at 15 ms; the typical state was not. Fig. 4b shows the mean above 98% from about 30 ms, still a millisecond timescale, so the conclusion stands once 'representative' is replaced by the distribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, 4c
- **Would settle it:** Distribution of fidelity over all states at 15 ms.
- **Summary:** One state called representative; the 19-state mean at 15 ms in Fig. 4b is about 92%.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
