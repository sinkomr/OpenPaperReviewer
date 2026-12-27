# Group B: structure

### B-01: fcc Bragg peaks

**Claim (verbatim).** "Bragg peaks correspond to the (111), (200), and (220) planes of space group Fm-3m." (Results, p. 5; Fig. 1a)

**Internal evidence.** Listed q = 25.9, 29.9, 42.3 nm^-1 give a = 4.202, 4.203, 4.201 Å with a = 2π√(h²+k²+l²)/q.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** Three peaks index to one cubic cell.

### B-02: lattice parameter

**Claim (verbatim).** "The unit cell size is estimated to be 4.197 Å based on a structural refinement (using Le Bail method), which is ~1% smaller compared to that of bulk TiN (4.241 Å)" (Results, p. 5)

**Internal evidence.** q values give 4.202 Å, within their three-figure rounding (±0.007 Å) of 4.197 Å. (4.241−4.197)/4.241 = 1.0%. No uncertainty given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** Agrees with the peak positions; 1% contraction follows.

### B-03: twinned domains

**Claim (verbatim).** "TiN exhibits Bragg (220) peaks with a period of 60° (Figure 1b), indicating a twinned structure" (Results, p. 5; abstract "discrete crystallographic domains")

**Internal evidence.** The observed (220) spot lies about 31° from the normal (Fig. 1c), i.e. the 35.3° family of a (111) film, which is threefold for a single domain. Spots 60° apart (φ ≈ 22° and 82°) therefore indicate two twin variants. Only 0-90° is shown.

**Alternatives.** A sixfold in-plane family would not show twinning; the inclination of the spot rules that out.

**Standard practice.** A full 360° scan would be good to have.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 1c
- **Summary:** Inclined (220) reflections of a (111) film repeat every 120° per domain, so 60° implies twins.

### B-04: probing the full thickness

**Claim (verbatim).** "incident angle α = 0.28°, which is above the critical scattering angle and probes the entire thickness of the TiN film (Figure S2)" (Results, pp. 5-6)

**Internal evidence.** Figure S2 is not supplied. δ and β for TiN at 9.25 keV (λ = 1.34 Å) from XrayDB [C-014], with the density that follows from a = 4.197 Å (5.56 g/cm³), are 1.28e-5 and 6.2e-7, so αc = √(2δ) = 0.290° (0.283° at 4.7% lower density). The stated 0.28° is therefore at or slightly below the critical angle, not above it. The 1/e intensity depth, λ/(4π Im√(α² − 2δ + 2iβ)), is about 8-11 nm at 0.28° for these two densities and 25-32 nm at 0.30°, against a 42.9 nm film. Methods (p. 14) writes "αc = 0.28°" for the incidence angle and calls it above the critical angle.

**Alternatives.** An actual angle 0.02-0.04° higher than stated (alignment, sample bow) would probe the film; nothing shown establishes it.

**Standard practice.** A stated critical angle, measured or calculated, and an angle clearly above it (P-13).

**Strongest reading.** The GIWAXS data sample at least the upper part of the film; full-depth and interface sensitivity are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5-6, 14; C-014
- **Would settle it:** Figure S2 with the actual αc, or an incidence-angle series up to about 0.35° or more.
- **Summary:** At 0.28° the angle is at or just below the computed critical angle of TiN, giving roughly 10 nm probe depth for a 43 nm film.

### B-05: discrete spots, coherent epitaxy

**Claim (verbatim).** "The Bragg peaks of the twinned structure appear as discrete spots without an azimuthal dispersion, indicating a highly coherent epitaxial structure" (Results, p. 6; Fig. 1c)

**Internal evidence.** Fig. 1c shows three compact spots and no powder arcs. No mosaic spread is quantified, so "highly" is qualitative.

**Alternatives.** Fibre or powder texture would give arcs or rings; absent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** Compact spots show a well-oriented film in the probed depth.

### B-06: minimal long-range disorder

**Claim (verbatim).** "Synchrotron X-ray scattering reveals semi-coherent epitaxy of TiN on c-plane sapphire, with discrete crystallographic domains and minimal long-range structural disorder." (Abstract; p. 6; conclusion)

**Internal evidence.** Discrete spots show long-range orientational registry. No rocking curve, mosaic width, strain analysis or instrumental resolution is given, and the plotted radial widths imply an apparent coherence length of order 7 nm (B-09). Depth reach is in doubt (B-04).

**Literature.** Smilgies (C-012) addresses resolution limits in grazing-incidence Scherrer analysis; abstract only.

**Alternatives.** Defects that broaden peaks without destroying orientation are not excluded.

**Standard practice.** Rocking curve, cross-section TEM (P-6, P-12).

**Strongest reading.** The probed part of the film is a single-orientation (111) fcc TiN with two twin variants and no misoriented powder component visible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1a-c, pp. 5-6
- **Would settle it:** Cross-sectional TEM and a rocking curve with stated resolution.
- **Summary:** Orientational order is shown; the full-depth reach and the degree of disorder are not.

### B-07: interface order

**Claim (verbatim).** "including at the interface between TiN and sapphire" (Results, p. 6; conclusion "specifically at the TiN-sapphire interface")

**Internal evidence.** GIWAXS averages over the probed volume; no TEM, no reported interface roughness from reflectometry, no substrate reflections. The conclusion says disorder is minimal "specifically at the TiN-sapphire interface".

**Alternatives.** A thin disordered interfacial layer would not remove the film's discrete spots.

**Standard practice.** Cross-section TEM or fitted interface roughness (P-6).

**Strongest reading.** The film is oriented; the interface is uncharacterised.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6, 12
- **Would settle it:** Cross-sectional STEM of the interface.
- **Summary:** No interface-sensitive measurement is reported and the stated geometry may not reach the interface.

### B-08: orientation relationship

**Claim (verbatim).** "gives a cube-on-hexagon orientation relationship TiN [1 1 2̄] ‖ Al2O3 [2 1̄ 1̄ 0] and Al2O3 [1 1 2̄ 0] planes" (Results, p. 6)

**Internal evidence.** For a cubic (111) film the three reflections should sit at 19.5°, 35.3°, 54.7° from the film plane; the text gives 21.1°, 38.5°, 59.1° (1.6-4.4° high), unexplained. Fig. 1c positions read as about 19°, 36°, 59°. No sapphire reflections or sapphire azimuth are shown, and the sentence names one direction "and planes" of Al2O3 without a matching film plane.

**Literature.** Ref. 33 is cited (not opened, C-005).

**Alternatives.** Refraction is too small to give these offsets (about 0.2 nm^-1 in q_z); calibration or strain are open.

**Strongest reading.** TiN grows with [111] normal to the substrate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 1c
- **Would settle it:** Substrate reflections in the same φ scan.
- **Summary:** Out-of-plane (111) follows from the spots; in-plane registry to sapphire is not shown, and the quoted angles deviate from cubic values.

### B-09: crystal coherence length values

**Claim (verbatim).** "The CCL value is estimated to be 14.9, 15.8 and 19.5 nm for (200), (111) and (220) peaks respectively." (Results, p. 6)

**Internal evidence.** D = 2πK/Δq with K = 0.9 gives D = 5.655 nm·(nm^-1)/Δq. The quoted values need Δq = 0.38, 0.36, 0.29 nm^-1 for (200), (111), (220). The Fig. 1a fit curve, measured at half height on the embedded figure image, has FWHM about 0.90, 0.89, 0.70 nm^-1 (±0.15), giving D ≈ 6.3, 6.4, 8.1 nm (range about 5-10 nm), 2.4 to 2.5 times below the quoted values. The paper does not say how Δq was obtained; widths from unshown cuts could be narrower.

**Alternatives.** Instrumental and footprint broadening would make the true size larger than the apparent one. A 25 μm beam at 0.28° has a footprint of about 5 mm, which at 229.4 mm detector distance adds of order 0.5 nm^-1 (own estimate). Removing that in quadrature still leaves D near 7-10 nm; reaching the quoted values would need about 0.8 nm^-1 of broadening to be removed, and no correction is stated.

**Standard practice.** Listed FWHM, resolution function and uncertainties (P-2, P-12).

**Strongest reading.** The apparent (uncorrected) coherence length from Fig. 1a is of order 6-8 nm; the true value may be larger.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; p. 6
- **Would settle it:** Tabulated FWHM per peak with the instrumental resolution from the Cr2O3 standard.
- **Summary:** Plotted peak widths give about 6-8 nm with the stated formula, not 15-20 nm.

### B-10: CCL as size limit

**Claim (verbatim).** "Conservatively, due to the presence of twinned domains in the TiN film, we take the lower limit of ~15 nm." (Results, p. 6)

**Internal evidence.** The previous sentence calls the CCL an upper limit on domain size; the next takes ~15 nm as a lower limit. A Scherrer size from an uncorrected width is normally a lower bound on size, and the values themselves conflict with Fig. 1a (B-09).

**Strongest reading.** No domain size is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Plan-view TEM or a Williamson-Hall analysis with resolution correction.
- **Summary:** The logic for a lower limit of 15 nm is not given and conflicts with the preceding "upper limit".

### B-11: film thickness

**Claim (verbatim).** "The fit result shows a thickness of 42.9 nm" (Results, p. 7; Fig. 1d)

**Internal evidence.** Minima in Fig. 1d near Q = 0.025, 0.038, 0.052 Å^-1, refraction-corrected with Qc² = 16π·SLD, are spaced by 0.0142-0.0146 Å^-1, giving t = 2π/ΔQ ≈ 43-44 nm. The fit misses fringe depths and no uncertainty or model is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** Fringe spacing independently gives about 43-44 nm.

### B-12: stoichiometry from SLD

**Claim (verbatim).** "suggesting a stoichiometric TiN" (Results, p. 7)

**Internal evidence.** Theory: 4(b_Ti+b_N)/a³ = 3.204e-6 Å^-2 (b = −3.44, 9.36 fm), reproduced. The measured 3.053e-6 is 4.7% low. That deficit equals about 7% H per formula unit (3.6 at.%), or about 5% N vacancies (0.047×5.92/9.36 = 3%), or about 8% O on N sites (b_O = 5.80 fm), or 4.7% lower density.

**Alternatives.** All of the above; none is excluded.

**Standard practice.** An independent composition measurement (P-14, P-15).

**Strongest reading.** The SLD is within 5% of that of dense stoichiometric TiN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** RBS/ERDA or SIMS with standards.
- **Summary:** A single SLD cannot separate H uptake from N vacancies, O substitution or porosity.

### B-13: no substantial hydrogen

**Claim (verbatim).** "no substantial hydrogen incorporation" (Abstract; p. 7; conclusion)

**Internal evidence.** If the whole 4.7% SLD deficit were H, H/(Ti+N+H) ≈ 3.6 at.%, matching the quoted 3.7%. Species that raise the SLD (excess N) or a denser-than-assumed film could hide H; no uncertainty on the SLD; the model visibly misses the data above 0.035 Å^-1 (Fig. 1d); Supplementary Section 3 is missing.

**Literature.** Ref. 28 reports about 2% H in ALD TiN by SIMS [C-001], a comparable level. Refs. 38, 39 concern H diffusion (DFT) and resonant NR on Nb [C-010, C-011]; neither calibrates this estimate.

**Alternatives.** Compensation by excess N is not excluded.

**Standard practice.** Direct H measurement or D-labelled growth with contrast (P-14).

**Strongest reading.** Reflectometry is consistent with at most a few atomic percent H, assuming dense stoichiometric TiN otherwise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 1d
- **Would settle it:** ERDA or calibrated SIMS for H.
- **Summary:** H ≲ 4 at.% holds only if nothing else shifts the SLD and the unreported fit uncertainty is small.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09, B-12
- Registry changes made in this phase: none
