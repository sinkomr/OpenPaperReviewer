# Group B: Chirped-pulse method and calibration

### B-01: Few-femtosecond time encoding

**Claim (verbatim).** "using broadband, energy-chirped X-ray pulses to encode time with few-femtosecond resolution." (abstract, p. 1)

**Internal evidence.** No resolution measurement, instrument response function or resolution number is given. Fig. 3 is the only picture of the energy-time relation: at a fixed photon energy between 6.11 and 6.19 keV the streaked trace is about 20-33 fs wide at half maximum (±5 fs, a colour-scale reading of a 300 dpi render). That width includes the deflector's own resolution and beam size, so it is an upper bound on the true spread, but nothing shows that the true spread is a few femtoseconds. The 2 fs in Table S1 and p. 23 is the uncertainty of the time origin, not a resolution. The Bragg window (σ about 0.7 eV, Fig. S3) divided by the chirp (about 1-3 eV/fs read from Fig. 3) would give under 1 fs only if each instant emitted one photon energy.

**Literature.** The bandwidth method [23] was not opened.

**Alternatives.** A response of 20-30 fs would by itself smooth a fast step into a curve resembling the fitted G(t, τ).

**Standard practice.** A time-resolved claim is normally backed by a measured or computed cross-correlation that is folded into the fit (P-13); a published X-ray transient-grating fit on Si includes a resolution width [C-006].

**Strongest reading.** The chirp orders probe delays monotonically over 0-125 fs; the nominal delay steps are about 6-13 fs. The resolution is not established and may be tens of femtoseconds. The paper states "few-femtosecond resolution" and a time-origin and scale uncertainty (p. 22), but no width that would answer this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 22; C-006
- **Would settle it:** a measurement or lasing-slice reconstruction of the photon arrival-time spread within the Bragg window.
- **Summary:** No resolution is measured; the streaked trace is 20-33 fs wide at fixed energy.

### B-02: Spectrum confirms the energy correlation

**Claim (verbatim).** "This scaled electron energy matches the X-ray spectrum from a monochromator scan at ≈ 6 keV, confirming the correlation between the two quantities." (p. 4)

**Internal evidence.** The "two quantities" are the scaled electron energy and the photon energy. In Fig. 3 the extent and main peaks of the two spectra agree. Above 6.075 keV the photon curve falls to roughly a third to a half of the electron projection; the caption (p. 11) attributes this to lasing efficiency.

**Literature.** Not opened [23].

**Alternatives.** A spectrum integrates over time, so the match says nothing about which time emits which energy. The claim as written does not say it does; the time map is judged in B-01 and B-04.

**Standard practice.** A comparison of this kind is the usual check of an energy scale (P-3).

**Strongest reading.** As written: it fixes the photon-energy scale of the electron image.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3
- **Summary:** Spectral extent and peaks agree, fixing the energy scale; this does not test the time map.

### B-03: Simultaneous detection removes jitter ambiguities

**Check.** Both reflections see the same shot, so common intensity fluctuations largely cancel (Fig. 2A). The two rocking curves differ in width (about 0.019° and 0.010°) and are offset by 0.4 eV (Fig. S1), and R is formed as a ratio of means (p. 23), so jitter in energy or pointing need not cancel exactly (P-6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1, p. 23
- **Would settle it:** R binned by shot energy and pointing.
- **Summary:** Common-mode noise cancels, but the two reflections accept beams differently.

### B-04: Intensity rises linearly, fluence as t squared

**Claim (verbatim).** "the instantaneous intensity increasing linearly with time during the pulse, so F(t) ∝ t^2 . This approximation is justified in the investigated delay time window up to t = 125 fs" (p. 26)

**Internal evidence.** Fig. 3 shows otherwise. The time projection of the electron beam reads about 0.03, 0.09, 0.2, 0.45 and 0.98 (±0.03) at 25, 50, 75, 100 and 125 fs: a ratio of roughly 30 between the last and first, where a linear ramp gives 5 (from 50 to 125 fs: about 11 against 2.5). The energy-time ridge is also curved (about 1 eV/fs near 6.17 keV, about 2.5 eV/fs near 6.09 keV). The two observations offered do not test the claim. I220 at a given setting is the photon number inside a fixed energy window, dN/dE; the arrival rate is dN/dE times |dE/dt|, which is linear in t only for a linear chirp. The red trace in Fig. 3 is also dN/dE. The lower lasing efficiency at early times (caption) would make the rise steeper still.

**Alternatives.** The electron current need not equal the photon rate, but the paper offers no measurement that restores linearity.

**Standard practice.** The fluence-time profile would be integrated from the measured spectrum with the measured t(E) (P-12).

**Strongest reading.** The photon number per unit energy grows roughly in proportion to the nominal delay (Fig. 4A, with the last points above the line).

**Effect.** F(50 fs)/F(125 fs) is probably well below the 0.16 implied by t², so early doses are lower than stated; G(t, τ) and the phonon drive use the wrong weighting, which can move τ, t0, F_s and f. The paper says a measured profile gives the same τ (p. 27), without showing it (C-05).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 11
- **Would settle it:** refit with F(t) computed from the measured time profile, with the result shown.
- **Summary:** Fig. 3 shows a strongly convex time profile and a curved chirp.

### B-05: No accumulated damage

**Check.** Up and down scans agree after a 0.29 MeV hysteresis correction chosen to make them match (p. 23); a progressive change of the spot would probably still show, and the dose per shot is well below the damage threshold the paper quotes. The differences between directions are not plotted as such (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both scan directions agree and single-shot doses are far below damage.

### B-06: Multiple scattering is negligible

**Check.** Fig. S2 shows (222) fluctuations mostly above (220), as counting noise would give. This test is weak for a static multiple-beam contribution; because the diffracting energy and crystal angle are the same at every delay setting, such a contribution would shift R0 rather than create the time dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, p. 24
- **Would settle it:** an azimuthal scan of the (222) intensity.
- **Summary:** The fluctuation test cannot exclude a static multiple-beam term.

### B-07: Data are openly available

**Check.** Ref. [49] gives a Zenodo DOI. zenodo.org and DataCite are blocked by this session's network and Crossref does not hold DataCite DOIs, so the deposit was not seen. No code statement is made (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 19, ref. 49
- **Would settle it:** opening the Zenodo record and checking it holds shot-level data and analysis code.
- **Summary:** The data deposit could not be reached from this run.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
