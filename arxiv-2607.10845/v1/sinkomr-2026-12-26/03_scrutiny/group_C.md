# Group C: Moon observations and optical loading

### C-01: Low-illumination Moon fit

**Claim (verbatim).** "R0 = 50.0 ± 3.5 mrad/K and α = −1.6 ± 1.0 mrad/K/mm for fillum < 0.5." (Sect. 4.1)

**Internal evidence.** Unweighted fit of the plotted points gives 49.8 and −1.6; weighted 49.3 ± 2.1 and −1.9 ± 0.7. Reduced χ² is about 2.6, so a single line does not absorb the scatter within this subset.

**Literature.** Ref. 28 not opened [C-008].

**Alternatives.** Scatter may follow illumination within the subset.

**Standard practice.** Say how errors in both axes enter.

**Strongest reading.** The quoted line is a fair summary of the plotted points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Reproduced from the nine plotted points, though one line fits them poorly.

### C-02: High-illumination Moon fit

**Claim (verbatim).** "The corresponding linear fits yield R0 = 84.4 ± 3.5 mrad/K and α = −4.2 ± 0.9 mrad/K/mm for fillum ≥ 0.5" (Sect. 4.1)

**Internal evidence.** Points (PWV, R): (0, 84.8), (0.5, 87.0), (0.6, 94.4), (1.6, 76.2), (1.8, 70.0), (2.2, 65.2), (2.4, 69.8). Unweighted: 91.4, −10.2. Weighted by the plotted R errors: 89.8 ± 5.6, −9.2 ± 3.0. Adding 0.5 mm PWV errors (effective variance): slope −10.4. Under the plotted line, all four points at 1.6–2.4 mm lie below it and both near 0.5 mm above. The line is also drawn to 5 mm although no high-illumination point exceeds 2.4 mm.

**Literature.** Ref. 28 not opened [C-008].

**Alternatives.** A constrained fit, a different weighting or other data may have been used; none is described.

**Standard practice.** State the fitting method, weights and data range (P-5).

**Strongest reading.** High-illumination responsivities fall with PWV and lie above the low-illumination ones; the quoted slope and its uncertainty are not reproduced. The higher branch remains under either fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** The fit code, or the tabulated points and weights.
- **Summary:** Least squares on the seven plotted points gives a slope near −9 to −10 ± 3, not −4.2 ± 0.9.

### C-03: Moon above Jupiter

**Claim (verbatim).** "the Moon-derived responsivities remain systematically higher than those obtained from Jupiter at comparable PWV" (Sect. 4.1)

**Internal evidence.** As plotted in Fig. 5 the Moon points (37–94 mrad/K) lie above Jupiter (25–35). By Eq. 1 the phase amplitude is R × T_A. At the paper’s own Moon source temperatures (Fig. 6 abscissa minus atmosphere, about 110–225 K), R × T_A is 3–18 rad; with the geometric coupling of C-05 it is still about 2–10 rad. A resonator phase measured about the circle centre spans at most 2π = 6.3 rad. So the brighter Moon points cannot be peak phase divided by the peak antenna temperature as defined for Jupiter. How they were obtained is not described. In Fig. 6 the lowest Moon values (31–33) overlap Jupiter’s range (C-06).

**Literature.** Lunar T_B at 150 GHz from the table used by Ref. 30: 208 ± 80 K [C-002]. Ref. 28 not opened [C-008].

**Alternatives.** The thesis may define responsivity differently (a small-signal slope, frequency units converted, unwrapped or saturated signal, or a different T_A), or use a different KID set. Each would change the meaning of the comparison.

**Standard practice.** A comparison of two calibrators needs one definition, one detector set and one pipeline (P-10).

**Strongest reading.** Moon-derived numbers differ from Jupiter-derived ones; their level cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; Eq. 1; C-002
- **Would settle it:** Show a raw Moon phase time stream or map with the fitted amplitude, the KIDs used, and the T_A used for each point.
- **Summary:** The Moon values come from an unavailable thesis and, read with Eq. 1, imply phase amplitudes above 2π for the brighter scans.

### C-04: Sigma offsets

**Claim (verbatim).** "whose fitted responsivities exceed the Jupiter relation by more than 10σ, whereas the low-illumination subset differs at ∼ 2.5σ level." (Sect. 4.1)

**Internal evidence.** Intercepts: (84.4 − 40.8)/sqrt(3.5² + 2.4²) = 10.3; (50.0 − 40.8)/4.24 = 2.2. These are extrapolations to 0 mm, outside the Jupiter data, and ignore slopes. Using weighted fits of the plotted points at 3 mm the offsets are about 7σ (high) and 8σ (low).

**Literature.** None needed.

**Alternatives.** Fit uncertainties exclude the lunar model, which dominates (C-05).

**Standard practice.** Compare at a PWV inside both data sets and include systematics.

**Strongest reading.** Both Moon subsets lie above Jupiter by several statistical sigma at 2–3 mm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. 4.1, Figs. 3, 5
- **Would settle it:** Quote offsets at a measured PWV with a lunar-model uncertainty.
- **Summary:** The figures compare only the PWV = 0 intercepts; at observed PWV they differ.

### C-05: Moon loading against atmosphere

**Claim (verbatim).** "the observed contribution from the Moon exceeds the atmospheric loading by a factor of > 5 during the observation" (Sect. 4.3; footnote)

**Internal evidence.** Sect. 4.2 integrates a Gaussian beam over a uniform disk. The beam fraction inside a disk of diameter D is 1 − exp(−ln2 (D/θ)²) = 0.49–0.55 for D = 29.6–32.1 arcmin and θ = 30.1. With transmission ≈ 0.92, T_source = 0.52 × T_B × 0.92: about 61 K (T_B = 128 K), 100 K (208 K), 138 K (288 K). The ratio to 29.5 K is then 2.1–4.7, about 3.4 at mean illumination. The quoted median 163.8 K needs T_B ≈ 340 K, and the 242 K point of Fig. 6 (16 K atmosphere) needs about 470 K. The dotted line of Fig. 6 (181 K at PWV = 0, f = 0.5) implies T_B × coupling ≈ 175 K, which matches a coupling near 0.8–0.9, not 0.52.

**Literature.** The lunar harmonic model at 150 GHz has T0 = 208 K, T1 = 80 K, lag 14 deg (Krotikov & Pelyushenko values as tabulated by Ref. 30) [C-002].

**Alternatives.** Sidelobes pick-up cannot raise the antenna temperature above T_B. A narrower Moon-scan beam than 30 arcmin would raise the coupling but is not reported. A much hotter lunar model would not be physical for the disk mean at this wavelength.

**Standard practice.** Check extended-source antenna temperatures against the beam coupling (P-15).

**Strongest reading.** The Moon is still the dominant variable load, by roughly 2–5 times the atmosphere. The quoted K values appear too high by a factor of about 1.6–1.8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sect. 4.2, Fig. 4; C-002
- **Would settle it:** Publish the beam integral and T_B per observation.
- **Summary:** A 30 arcmin beam and the cited lunar model give typically about 100 K (at most about 150 K) and a ratio near 3.4, below 5.

### C-06: Common scale in Fig. 6

**Claim (verbatim).** "is subsequently employed to compare the Moon and Jupiter responsivities on a common scale." (Sect. 4.2; Fig. 6)

**Internal evidence.** Matching points by relative error bar pairs 14 points. Fig. 6 / Fig. 5 falls smoothly from 0.94 at 0 mm to 0.85 at 5 mm, and agrees within 0.01 with the transmission 1 − T_atm(PWV)/283 K implied by the Jupiter abscissae of Fig. 6 (16.4 K + 4.9 K/mm). Examples: 46.0 ± 8.6 → 39.2 ± 7.4; 84.8 ± 8.2 → 79.9 ± 7.7. Fig. 5 is said to be opacity-corrected, so Fig. 6 appears to plot Moon values without the correction, while its Jupiter ordinates equal the corrected Fig. 3 values. Two Fig. 5 points (87; 94) have no counterpart, possibly beyond the plotted range, and one Fig. 6 point (208 K, 37.4) has none in Fig. 5.

**Literature.** None needed.

**Alternatives.** A second, deliberate rescaling is not described anywhere; the lunar model does not enter as a smooth function of PWV.

**Standard practice.** The same quantity should have one value across figures (P-4).

**Strongest reading.** Fig. 6 puts opacity-corrected Jupiter values beside Moon values that appear uncorrected. The Moon–Jupiter separation in load survives; Moon values and slope would rise by up to about 18%. Restoring the factor widens the Moon–Jupiter offset and leaves the Moon slope at 0.21 (C-07), so the conclusions of Sect. 4.2 stand after replotting.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 against Fig. 6
- **Would settle it:** Replot Fig. 6 with the Fig. 5 values and all 16 points, and refit.
- **Summary:** Moon ordinates in Fig. 6 are not those of Fig. 5: they are lower by a factor that grows with PWV.

### C-07: Opposite slopes

**Claim (verbatim).** "The inferred slopes are −0.4±0.1 mrad/K2 for Jupiter and 0.3±0.1 mrad/K2 for the Moon" (Sect. 4.2)

**Internal evidence.** Jupiter refit: −0.40 ± 0.07, 44.1, χ²ν = 0.7, as quoted. Moon refit of the 15 visible points: weighted 0.21 ± 0.03, 5.5 with χ²ν = 8.6 (±0.09 after scaling by the scatter); unweighted 0.37, −19. The quoted 0.3 ± 0.1 is positive in every variant, but points at similar load differ by many error bars (37.4 ± 2.1 at 208 K; 62.7 ± 3.6 at 212 K). Restoring the Fig. 5 opacity correction (C-06) leaves the slope at 0.21 ± 0.03 (intercept 10.9); without the unmatched 37.4 point it is 0.36. Abscissae appear too high (C-05), which would change the slope’s size, not its sign.

**Literature.** None needed.

**Alternatives.** The positive Moon slope follows lunar illumination, so a lunar-model amplitude error would produce it (C-10).

**Standard practice.** Report goodness of fit.

**Strongest reading.** Jupiter values fall with load; Moon-derived values tend to rise with illumination.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Refit after correcting the ordinates and abscissae, with scatter-scaled errors.
- **Summary:** The signs hold; the Moon value and its uncertainty rest on an inconsistent data set and a poor fit; the opposite signs stand.

### C-08: Two operating regimes

**Claim (verbatim).** "A comparison with observations of the Moon reveals the existence of distinct detector operating regimes associated with different optical loading conditions." (Abstract; Sects. 1, 4, 5)

**Internal evidence.** The Moon loads the detectors far more than the atmosphere (C-05, about 2–5 times), and Moon- and Jupiter-derived values differ. The level and trend of the Moon values cannot be checked (C-03), and Fig. 6 is inconsistent with Fig. 5 (C-06).

**Literature.** Fixed-tone phase response is nonlinear for large background changes [C-004].

**Alternatives.** Differences could also come from the lunar brightness model, extended-source beam coupling and sidelobes (which raise the apparent response to an extended source relative to a Gaussian-beam estimate), a different KID set or tuning state, or a different signal definition. None is tested.

**Standard practice.** Show the operating point (detuning, Q) for both kinds of scan (P-14).

**Strongest reading.** Moon observations put the KIDs under much higher load than Jupiter observations, and the Moon-derived numbers do not follow the Jupiter relation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; C-004
- **Would settle it:** Resonance sweeps with the beam on and off the Moon, giving detuning in linewidths.
- **Summary:** A high-load regime for Moon scans is physically expected, but the responsivity evidence for it is not reliable as presented.

### C-09: Resonator model

**Claim (verbatim).** "This behavior is qualitatively reproduced by a simple resonator model" (Sect. 4.2)

**Internal evidence.** One sentence; no equation, figure or reference.

**Literature.** For a tone at fixed frequency the phase slope is largest on resonance and falls as detuning grows, and a lower Q under load also reduces it [C-004]. A responsivity that rises with load therefore needs a specific starting detuning (for example tones set with the source in the beam).

**Alternatives.** The rise may instead track the lunar model (C-10).

**Standard practice.** A model used to support an interpretation is shown with its parameters.

**Strongest reading.** Off-resonance operation can change the sign of dR/dload for some tone placements; whether it does here is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sect. 4.2
- **Would settle it:** Show the model curve on Fig. 6 with measured f_r, Q and tone frequency.
- **Summary:** No model, parameters or result is shown.

### C-10: Total load governs responsivity

**Claim (verbatim).** "This analysis demonstrates that the detector responsivity is governed by the total optical load, rather than exclusively by the atmospheric contribution to the optical load." (Abstract; Sects. 4.2, 5)

**Internal evidence.** If total load set R, points at equal T_tot would agree and one relation would join the two sources. Instead Moon points at 208 and 212 K give 37.4 ± 2.1 and 62.7 ± 3.6 (6σ apart); the Moon scatter gives χ²ν ≈ 9 about its line, and still about 4 without the 37.4 point, which has no Fig. 5 counterpart; Jupiter and Moon slopes have opposite signs with a 90 K gap between them. The Moon values split by illumination (Fig. 5).

**Literature.** Lunar T_B at 150 GHz varies from about 128 to 288 K over a lunation [C-002].

**Alternatives.** An error in the lunar phase model used for R would make R follow illumination, with the right sign for a too-small assumed amplitude and a range large enough (factor about 2) to matter against the observed factor 1.7 between branches. The paper uses one lunar model for R (Ref. 29) and another for T_A (Ref. 30). This is a hypothesis; it would be falsified if R recomputed with both models kept the split.

**Standard practice.** Separate source-model from detector effects, for example by observing the Moon and Jupiter with the same tuning (P-7).

**Strongest reading.** PWV alone does not describe the Moon-derived responsivities. That total load is the governing variable is a reasonable hypothesis, not a demonstration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-002
- **Would settle it:** Skydips and a single lunar model, plotting R against measured detuning.
- **Summary:** Load beyond the atmosphere plausibly matters, but Fig. 6 does not show responsivity to be a function of total load.

### C-11: Alternatives excluded

**Claim (verbatim).** "Alternative explanations, including beam-size variations (Sect. 3.4) and focal-plane temperature fluctuations, cannot account for the amplitude of the observed offset." (Sect. 4.2)

**Internal evidence.** Jupiter beam width varies 1.7% (A-12). Sect. 4 does not discuss lunar-model error, extended-source coupling and sidelobes, the signal definition, the KID set, or the missing opacity correction in Fig. 6.

**Literature.** Ref. 16 finds thermal effects more than two orders of magnitude below PWV effects [C-001].

**Alternatives.** As listed above.

**Standard practice.** Test the alternatives of comparable size (P-7).

**Strongest reading.** Neither beam-width nor focal-plane temperature variation explains a factor near 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sect. 4; C-001
- **Would settle it:** An error budget for the Moon calibration.
- **Summary:** Beam width and focal-plane temperature are excluded; the larger alternatives are not addressed.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
