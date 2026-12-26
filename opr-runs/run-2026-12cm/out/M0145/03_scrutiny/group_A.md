# Group A

### A-01: TDD after annealing

**Check.** The density is given without etch-pit images, counted area or uncertainty, and the paper does not say the measured piece was etched or counted; [16] is cited for the method only (not opened beyond its record, C-021). A value of 9×10⁶ cm⁻² is ordinary for annealed Ge/Si, but the paper does not show it for this sample.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2
- **Would settle it:** Etch-pit or ECCI images of the measured wafer with the counted area and uncertainty.
- **Summary:** No etch-pit data are shown or supplied.

### A-02: Complete structural relaxation

**Check.** No XRD or Raman data are shown. The only citation [13] is a paper on silicon epitaxy by LEPECVD (record only, C-020). Ge films on Si are known to be left in tensile strain on cooling because the thermal expansion of Ge and Si differ (C-012, abstract), so 'complete structural relaxation' holds at most for the misfit strain at growth temperature. The residual strain is a difference from the bulk reference besides dislocations (P-7).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2; C-012
- **Would settle it:** XRD reciprocal-space maps or Raman of the measured film.
- **Summary:** Misfit relaxation is plausible, but annealed Ge on Si keeps thermal tensile strain.

### A-03: AES atomic ratios

**Claim (verbatim).** "The relative atomic ratios of Ge:O:C, derived from AES measurements after element-specific relative sensitivity-factor(RSF) correction, were 1:0.11:0.28 and 1:0.09:0.19" (§3.1)

**Internal evidence.** S1.1 names the sensitivity factor 0.140 as belonging to Ge-MVV. Peak-to-peak heights read from Fig. S1 (±5 %) are, for Ge-ref: Ge-MVV 47, Ge-LMM 820, C 275, O 223; for Ge-disl: 83, 868, 196, 185. Dividing by the stated factors, the printed ratios are reproduced only with the Ge-LMM height: ref C/Ge = (275/0.165)/(820/0.140) = 0.28, O/Ge = 0.11; disl 0.19, 0.09. With the Ge-MVV height and the same 0.140 they would be C/Ge ≈ 5.0 and 2.0, O/Ge ≈ 2.0 and 0.9.

**Literature.** No outside source for the sensitivity factors was opened; [18] is a textbook (not checked).

**Alternatives.** Either 0.140 is in fact the LMM factor and the label is wrong, or the factor is the MVV one and was applied to the LMM line. The paper does not let a reader decide.

**Standard practice.** Quantification states the line, factor and matrix assumption used (P-18). The LMM electrons come from several times deeper than the MVV ones (Table S1: EAL 29 against 3.4 Å in the overlayer), so the choice decides how large the contamination looks.

**Strongest reading.** The numbers equal Ge-LMM-referenced ratios with a factor of 0.140.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1, S1.1
- **Would settle it:** State which Ge line and factor enter the ratios, with the peak-to-peak values.
- **Summary:** The ratios reproduce from the Ge-LMM line, not from the Ge-MVV line the factor is assigned to.

### A-04: Oxygen is surface-confined

**Check.** Fig. S3 shows the O KLL feature on both samples before sputtering and a flat trace afterwards.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S3 shows the oxygen signal vanishing on sputtering.

### A-05: Carbon comes from air exposure

**Check.** Fig. S3 shows no C signal after sputtering and the same dose. The sputtered surface and the pumping history differ from those of the as-loaded one, and only an upper bound on post-sputter readsorption follows. Hydrocarbons from air exposure are the likely source, but the test does not exclude beam-assisted deposition onto the as-loaded surface from species already in the chamber.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1, Fig. S3
- **Would settle it:** C signal against dose and time on the as-loaded surface.
- **Summary:** The sputter test makes adsorbed carbon likely but does not exclude chamber sources.

### A-06: Overlayer thickness 0.45 and 0.22 nm

**Claim (verbatim).** "the estimated overlayer thickness for Ge-ref. and Ge-disl. samples are 0.45 nm and 0.22 nm, respectively" (§3.1; S1.2)

**Internal evidence.** For Ge-ref the MVV peak-to-peak rises ×3.83 on sputtering (Fig. S2a), and 3.4 Å × ln 3.83 = 4.6 Å reproduces 4.5 Å. (1) Eq. 1 has no cos θ for emission at θ = 42.3°; in the Beer–Lambert form I = I₀ exp[−t/(EAL cos θ)] the same data give 3.4 Å. (2) The same 4.5 Å film should attenuate the 1157 eV LMM line by exp[−4.5/(29.1 × 0.74)], so sputtering should raise it by about 23 % (17 % without cos θ); Fig. S2b shows no rise (≈0.99). (3) For Ge-disl no before/after MVV data are shown, so 0.22 nm cannot be recomputed.

**Literature.** The EAL values are attributed to the NIST database [19] (record only). The cos θ point is the reviewer's use of the standard overlayer equation; the NIST users' guide could not be opened (host blocked), and Powell and Jablonski note that an EAL depends on its defining equation (C-013, abstract).

**Alternatives.** Sputtering also removes Ge, changes the surface structure and can change the escape yield of the MVV line, so a before/after ratio is not a pure attenuation measurement.

**Standard practice.** State the defining equation with its geometry, show the data for both samples and check against the second Ge line (P-18).

**Strongest reading.** A sub-nanometre contaminant film of uncertain thickness is present, probably thinner on Ge-disl.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Table S1, Figs. S1, S2
- **Would settle it:** Angle-resolved XPS or ellipsometry on both as-loaded samples.
- **Summary:** Sub-nm film is plausible; the values rest on an equation without emission angle and disagree with the LMM line.

### A-07: Electron dose ratio

**Check.** The AES charge is 12 nA × 708 s = 8.5 µC, but no REELS dwell, step count or acquisition time is given, and the areas differ between energies, so the 1/740 cannot be recomputed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2, §3.1
- **Would settle it:** Dwell time, number of points, sweeps and area for each spectrum.
- **Summary:** REELS acquisition time is not stated.

### A-08: Energy resolution

**Check.** The ZLP widths marked in Fig. 2a–c are 1.36, 2.1 and 6 eV (0.6–0.7 % of the PE energy, consistent with the stated CMA ΔE/E). The values describe one curve; Fig. 3 shows the two samples' widths differ by a few per cent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Widths are shown on the spectra and consistent with the analyser.

### A-09: RSD below 5 %

**Check.** Fig. 2d shows RSD below 5 % everywhere, typically ≲ 2–3 % at 190 eV and ≲ 1 % at the higher energies. This is area-to-area scatter within one mounting and says nothing about remounting.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2d shows the stated scatter.

### A-10: Low RSD shows Ge origin

**Check.** A spatially uniform overlayer would give equally reproducible spectra over 20–55 µm areas, so reproducibility cannot separate Ge from contaminant signal. The Ge origin of the plasmon is supported by its energy (claim B-02), not by the RSD.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Spectra of the same area before and after removing the overlayer.
- **Summary:** Reproducibility does not identify where the signal comes from.

### A-11: Penetration depths

**Check.** The values are CASINO outputs; the overlayer input, number of trajectories, energy cut-off and depth criterion are not given. The sizes are plausible against the quoted mean free paths, but cannot be reproduced, and empirical stopping power at 190 eV is at the edge of its range.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2
- **Would settle it:** CASINO input file and the definition of the depth quoted.
- **Summary:** Simulation settings needed to check the depths are missing.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: A-03, A-06
- Registry changes made in this phase: none
