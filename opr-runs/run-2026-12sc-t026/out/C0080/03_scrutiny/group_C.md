# Group C: Position-resolved detector properties

Values read from Fig. 4 at 300 dpi (±0.05 eV, ±0.005), seven radial bins from r ≈ 0.5 to 6.3 mm.

- Resolution (eV): 5.98, 5.83, 5.68, 5.61, 5.70, 6.09, 5.78
- P_ct: 0.17, 0.24, 0.28, 0.29, 0.30, 0.33, 0.36
- P_st: 0.21, 0.25, 0.26, 0.29, 0.31, 0.31, 0.32
- P_ii: 0.050, 0.052, 0.049, 0.050, 0.053, 0.057, 0.065

### C-01: uniform resolution in the bulk

**Claim (verbatim).** "We demonstrate spatially uniform energy resolution … across the detector bulk." (Abstract)

**Internal evidence.** Out to r ≈ 4.5 mm the bins lie at 5.61-5.98 eV, about ±3% about the middle (all seven bins: 5.61-6.09 eV, ±4%). The variation is larger than the plotted bars (central bin 5.98 ± 0.1 against 5.61 ± 0.04 eV), so the profile is not statistically flat.

**Literature.** None needed.

**Alternatives.** The central rise may be the bright optical spot (B-02) or the reference-pixel revisits (C-09).

**Standard practice.** A stated tolerance for "uniform" and a 2D resolution map (P-2).

**Strongest reading.** Radially averaged resolution inside r ≈ 4.5 mm is uniform to about ±3%, which is the claim at the precision a design study needs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Radial bins out to r ≈ 4.5 mm agree to about ±3%, though not within their error bars.

### C-02: resolution degrades near the edges

**Claim (verbatim).** "Near the detector edges, however, energy resolution degrades" (Abstract; V.A.1)

**Internal evidence.** The text says resolution degrades "towards the detector edges relative to the interior". Fig. 4 does not show this. The outermost bin (r ≈ 6.3 mm, 5.78 ± 0.16 eV) agrees with the interior (5.61-5.83 eV) and is below the central bin (5.98 eV). One bin, at r ≈ 5.3 mm (6.09 ± 0.09 eV), is higher than its neighbours, by 0.11 eV over the central value. There is no monotonic rise toward the edge. For a 10 mm square, r > 5 mm occurs only toward the corners, so these two bins are the ones nearest the corner contacts.

**Literature.** None.

**Defence (Phase 7).** The two bins beyond r ≈ 5 mm (6.09 ± 0.09 and 5.78 ± 0.16 eV; inverse-variance mean 6.02 ± 0.08) lie above the three mid-radius bins (5.61-5.70 eV; mean 5.65 ± 0.02), by about 6% or 4σ of the plotted bars (Fig. 4 middle). A weaker form of the claim therefore stands.

**Alternatives.** Bin-to-bin scatter from pixel selection (more than 500 pixels are removed by the fit-quality cut) or from time-dependent noise in a sequential scan.

**Standard practice.** A resolution map, or bins in distance to the nearest edge or clamp, with the excluded pixels shown (P-10, P-12).

**Strongest reading.** Radially averaged resolution beyond r ≈ 5 mm is about 6% worse than at mid-radius (r ≈ 2.4-4.4 mm). This is not a steady degradation toward the edge: the outermost bin (5.78 eV) is below both the next bin (6.09) and the central one (5.98).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 middle, V.A.1
- **Would settle it:** Resolution against distance to the nearest edge and to the nearest clamp, with uncertainties from repeated scans.
- **Summary:** Resolution beyond r ≈ 5 mm is about 6% worse than at mid-radius, but the outermost bin is not the worst and the center is nearly as high.

### C-03: clamping vibration as the cause

**Claim (verbatim).** "We attribute this to increased mechanical coupling to the housing at the clamping points, which introduces excess vibrational noise relative to the unconstrained central region of the detector." (V.A.1)

**Internal evidence.** No measurement of noise against position is given. Fig. 11 compares runs, not positions.

**Literature.** Ref. 25 is cited for the corner-contact holder; no open copy was found, so it was not read. It is not cited for a vibration measurement.

**Defence (Phase 7).** The abstract says only "consistent with", and the raised bins are the corner-side ones, where the holder touches. Neither is a measurement of vibration against position, and the bin nearest the clamps is lower than the one inside it.

**Alternatives.** Readout noise from vibration is present whatever point the LED illuminates, so a dependence of fitted resolution on beam position needs either a position-dependent signal response or noise that changed while the beam was at different places (scan time). The paper tests neither (P-4, P-5). The corner-most bin, nearest the clamps, is not the worst (C-02).

**Standard practice.** Zero-peak width of noise-only triggers against scan position and time.

**Strongest reading.** A speculation with no test; the effect it explains holds only as a modest, non-monotonic excess (C-02).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: V.A.1, Fig. 4
- **Would settle it:** Random-trigger baseline width versus beam position and time, and a repeat with a different mounting.
- **Summary:** No measurement links position to vibrational noise, and the clamp-nearest bin is not the worst.

### C-04: mean resolution of 5.33 eV

**Check.** All seven radial bins of Fig. 4 lie between 5.61 and 6.09 eV, so no weighted mean of them can be 5.33 eV. Either the number or the plot uses a different selection or definition (P-10).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 middle against V.A.1
- **Would settle it:** The definition and pixel set behind 5.33 eV.
- **Summary:** The quoted mean lies below every plotted bin.

### C-05: worse resolution from pulse-tube vibration

**Claim (verbatim).** "The worsening of the resolution is related to vibrational coupling from the pulse-tube coolers of the dilution fridge." (V.A.1)

**Internal evidence.** Fig. 11 shows about an order of magnitude more low-frequency noise than the earlier run. The predicted per-channel 3.54 and 3.57 eV add in quadrature to 5.0 eV for the summed signal, near the fitted 5.3-6 eV (reviewer calculation, assuming independent channel noise). The text quotes the earlier value as 0.6 eV in V.A.1 and 0.90 ± 0.02 eV in App. A3.

**Literature.** Ref. 1 reports fitted (LED-calibration) resolutions of 589 ± 5 meV at CUTE and 900 +22/−2 meV at SLAC, where the SLAC payload sat on a vibration-isolation platform [C-001]. The paper's two earlier values are these, but neither passage says which facility.

**Alternatives.** Electrical pickup or a changed TES bias point can also raise the noise.

**Standard practice.** A pulse-tube-off spectrum in this run (P-14).

**Strongest reading.** Noise is far higher in this run; missing vibration isolation is a likely contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: V.A.1, App. A3, Fig. 11; C-001
- **Would settle it:** A noise spectrum with the pulse tube off.
- **Summary:** Higher noise is shown; its pulse-tube origin is likely but not isolated.

### C-06: uniform charge transport in the bulk

**Claim (verbatim).** "We demonstrate spatially uniform … charge transport probabilities across the detector bulk." (Abstract)

**Internal evidence.** Fig. 4 shows the opposite for trapping. P_ct rises monotonically from 0.17 at r ≈ 0.5 mm to 0.36 at 6.3 mm, and P_st from 0.21 to 0.32. Even within r ≤ 4.5 mm, P_ct goes from 0.17 to 0.30 and P_st from 0.21 to 0.31, against error bars of 0.005-0.012. V.A.1 says the distributions are "largely uniform near the center" and describes a central reduction, which does not match a steady rise over the whole radius.

**Defence (Phase 7).** The authors could answer that the central dip is a heating artefact (V.A.1) and that "bulk" means the region outside it and inside the edge. The heating is untested (C-09), and from r ≈ 1.5 to 4.4 mm P_ct still rises from 0.24 to 0.30 and P_st from 0.25 to 0.31, many times the plotted bars. Only P_ct between about 2.4 and 3.4 mm is level.

**Literature.** The model is that of ref. 38 [C-004]; it does not bear on uniformity.

**Alternatives.** The trend could be a fit artefact (bright central spot changing the photon-number mixture, correlated P_ct-P_st-photon-number parameters, or scan-time drift); any of these would also remove support for uniformity.

**Standard practice.** A uniformity statement with a tolerance, compared with the errors (P-10, P-15).

**Strongest reading.** Only impact ionisation is roughly flat (C-10).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4 middle
- **Would settle it:** Nothing further is needed for the statement as plotted; a corrected figure would be needed to sustain it.
- **Summary:** Both trapping probabilities rise steadily with radius, by factors of about 2.1 and 1.5.

### C-07: trapping increases near the edges

**Claim (verbatim).** "charge transport measurements reveal increased trapping near the edges" (Abstract)

**Internal evidence.** Fitted P_ct and P_st are higher at large radius than at the center. The rise starts at the center, however, and is not an edge-localized step: P_ct gains 0.12 between 0.5 and 2.5 mm and 0.06 between 4.5 and 6.3 mm.

**Defence (Phase 7).** The sentence is literally true of the fitted values (P_ct 0.33-0.36 beyond r ≈ 5 mm). It is narrowed because the paper reads it as an edge effect (V.A.1, VII), while the rise runs through the whole radius.

**Literature.** Ref. 1 fits the same model to HVeV data and finds P_ct of 10% (SLAC) and 27% (CUTE), so the parameter varies strongly between data sets [C-001].

**Alternatives.** Space charge built up during a 15-day run with sequential scans ties time to position (A-04); the central bright spot changes the photon statistics there; fit parameters may be correlated. None is tested (P-4, P-15). The App. A2 correction rescales amplitudes; its effect on fitted trapping is not shown.

**Standard practice.** A randomized-order repeat and parameter covariances.

**Strongest reading.** In this data set the fitted trapping probabilities rise with radius from the center outward.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 middle, App. A2; C-001
- **Would settle it:** The same radial profile from a randomized scan taken in a short time, with fit covariances.
- **Summary:** Fitted trapping rises over the whole radius, not only near the edges, and time or fit effects are not excluded.

### C-08: defects and dicing damage as the cause

**Claim (verbatim).** "which we attribute to crystallographic defects and inhomogeneities at the detector boundaries." (Abstract)

**Internal evidence.** No microscopy, resistivity map or second device. Section VII calls it damage from wafer dicing.

**Literature.** No source is cited for dicing damage.

**Alternatives.** The rise extends from the center over several mm (C-07). Dicing damage is normally confined to a layer far thinner than that (general knowledge, not checked in this run), and a 100 µm spot several mm from the edge would not sample it, unless charges drift laterally that far. Space charge, electric-field non-uniformity and fit correlations are not examined (P-5).

**Standard practice.** An independent probe of the edge, or comparison of devices with different edge treatment.

**Strongest reading.** A hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract, V.A.1, VII, Fig. 4
- **Would settle it:** Edge-distance profiles on devices with etched versus diced edges, or field and transport simulation that reproduces the profile.
- **Summary:** No evidence bears on defects, and the radial rise is not confined to the boundary.

### C-09: central reduction from local heating

**Claim (verbatim).** "An apparent reduction in charge trapping probability is observed near the detector center, likely attributable to localized heating from repeated returns to the central control point on the device during scans" (V.A.1)

**Internal evidence.** No temperature or revisit-rate test. The "reduction" is the low end of a monotonic trend (C-06).

**Alternatives.** The central bright spot (B-02) is at the same place.

**Standard practice.** Move the control point and repeat (P-5).

**Strongest reading.** A guess.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: V.A.1, Fig. 4
- **Would settle it:** A scan with the reference point moved off-center.
- **Summary:** No test of heating, and the optical bright spot sits at the same place.

### C-10: impact ionisation roughly constant

**Check.** P_ii is 0.049-0.053 out to r ≈ 4.5 mm and rises to 0.065 ± 0.005 in the outermost bin, about 30% higher. "Approximately constant" holds for the bulk, not the outermost bins. The physical explanation that follows in the text is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 middle
- **Would settle it:** A statement of the radius range over which it is constant.
- **Summary:** Flat in the bulk, about 30% higher at the outermost radius.

### C-11: uniform collection efficiency

**Check.** Both radial profiles in Fig. 4 right are flat at 0.19 to about 1%. The large bars (±0.08 and ±0.04) are per-event spread. This is a radial average; Fig. 3 left supports it in two dimensions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Radial means are flat to about 1%.

### C-12: 20 ± 6% consistent with 61 ± 20%

**Claim (verbatim).** "Though smaller than our previously reported results 1 for this detector with ϵ = 61 ± 20% for SLAC, this measurement is consistent to within experimental uncertainties" (V.A.2)

**Internal evidence.** Difference 41 points; combined uncertainty √(6² + 20²) = 20.9 points, so 2.0σ, and the 1σ intervals (14-26, 41-81) are far apart. The introduction quotes "∼45%" for the earlier SLAC work.

**Literature.** Ref. 1 gives 61 ± 20% for SLAC and 45 ± 7% for CUTE; 45% is the headline CUTE value [C-001]. Against CUTE the difference is 25/√(6² + 7²) = 2.7σ.

**Alternatives.** A real difference in TES operating point or parasitic power between runs.

**Standard practice.** State the tension (P-9, P-13).

**Strongest reading.** The two values differ at about 2σ; the difference may be real.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: V.A.2, I; C-001
- **Would settle it:** Efficiency remeasured in this run with a shared systematic budget.
- **Summary:** A 2σ difference (2.7σ against the CUTE value) is called consistency.

### C-13: parasitic loads lower the efficiency

**Check.** No parasitic power or effective bias voltage is reported for this run, and V_bias, R_L and I_0 in Eq. 3 are not given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: V.A.2
- **Would settle it:** Bias power and parasitic resistance for this run against ref. 1.
- **Summary:** The attribution is asserted without any measured load.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
