# Review of "Spectroscopic Signatures of Polaronic Density Wave Fluctuations in Superconducting Bismuthates"

| | |
|---|---|
| Paper | arXiv:2611.33422v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on Ba1−xKxBiO3 and BaPb1−yBiyO3 films: intensity and momentum-width modulations around the Fermi contour, described as "hot spots" from scattering off short-range (π,π,π) breathing fluctuations. The modulations of intensity and of momentum width are visible. The step from width to scattering rate is not made: the width of a momentum distribution curve is 2|Σ''| divided by the band velocity, and the paper's own tight-binding bands make that velocity vary by about 1.5 times around the contour. For BKBO, width × velocity is the same along ΓX and ΓM; for BPBO its anisotropy has the opposite sign to the width's. The size of this effect depends on the accuracy of the fitted bands (a published fit to calculated bands gives about half the velocity anisotropy for BKBO), but the paper never applies the correction. The density-wave model is compared by eye, with no zero-coupling comparison, and an independent evaluation of its equations gives a nearly uniform scattering rate (its angle dependence sits in the real part of the self-energy). The intensity modulation could itself signal a modulated scattering rate, but only if matrix elements are excluded, which is shown in part. Some statements about Fig. 4 and about one cited study are stronger than, or differ from, what is shown or reported.

**In plain language.** The authors shine light on two superconducting oxides and see that the electron signal is stronger and sharper in some directions than others. They say electrons are being scattered more strongly in particular directions by ripples in the crystal lattice. But part or all of the change in sharpness is expected simply because electrons move at different speeds in different directions. The data may still hide such scattering, but they do not yet show it.

## 2. What the paper establishes

- Fermi-contour maps of in-situ films of both compounds, showing one closed sheet around Γ (A-06), for a material family where good ARPES surfaces are hard to make.
- Periodic intensity variation around that contour in both samples (B-01).
- Momentum widths that vary with angle, anticorrelated with intensity over much of the BKBO arc away from ΓX (B-04), with common maxima at 0°, 90° and 180° (B-05).
- From the stated tight-binding parameters, a static susceptibility largest at R, higher for the BKBO set (E-03, E-04). I reproduced the shape of both curves.
- The simulation reproduces the BKBO positive correlation when neighbouring sheets are present (D-05).
- A density-wave simulation with tuned Δ and Q reproduces the angular patterns qualitatively (D-01, D-03, D-04).
- The descriptions of the overdoped study, of short-range breathing distortions in doped BKBO and of cuprate hot spots are fair (F-07, F-08, F-09).

## 3. Main problems

### 3.1 Critical

#### I-1: Momentum widths are treated as scattering rates (B-02, B-03, C-03)

The paper says the FWHM "is proportional to the quasiparticle scattering rate". That holds only at fixed velocity: FWHM = 2|Σ''|/v [C-001]. Using Table II at 50 meV binding energy, |v| is 4.5 (ΓX) and 6.7 (ΓM) eV Å for BKBO, and 11.8 and 8.1 eV Å for BPBO. With widths digitized from Fig. 3:

| Quantity | BKBO | BPBO |
|---|---|---|
| Width ratio ΓX/ΓM | 1.48 | 0.79 |
| Ratio predicted by 1/v alone | 1.48 | 0.68 |
| (Width × v) ratio ΓX/ΓM | 1.00 | about 1.15 |
| Correlation of intensity with width | +0.05 (−0.60 away from ΓX) | −0.50 |
| Correlation of intensity with width × v | −0.29 | +0.40 |

Sensitivity: scaling the velocity anisotropy to one half gives a BKBO ratio of about 1.2 and a BPBO correlation of about −0.09. A published fit to calculated bands [C-006] gives a BKBO velocity ratio of 1.23. The BPBO fitted contour is squarer than the circle of points in Fig. 3e, so its velocities are the less secure. The remaining widths × v (1.3 and 2.8 eV) are too large to be lifetime broadening at 50 meV without first removing resolution and k⊥ broadening [C-002].

**The authors' best reply** is that the MDC peak height, 1/(π|Σ''|) for a Lorentzian, does not depend on velocity, so the intensity modulation alone implies a modulated Σ''. It requires constant matrix elements (not established, I-4) and lifetime-dominated widths; for BPBO it disagrees in sign with width × v at the Table II velocities, though not at half their anisotropy.

**Resolution:** Σ''(φ) from velocities measured on the same cuts, with resolution and k_z broadening assessed.

![Widths against inverse band velocity](figures/fig3_widths_vs_velocity.png)

*What to look at: the orange 1/v curve against the points, and how little of the ΓX/ΓM difference remains in the lower-left panel. From Fig. 3b, 3f of Pudelko et al., arXiv:2611.33422; widths digitized and redrawn by the reviewer, with a velocity curve computed from their Table II.*

#### I-2: A many-body origin is not separated from single-particle effects (C-02)

Robustness across geometries cannot tell many-body scattering from band velocity, k⊥ broadening or one-electron matrix elements. **Resolution:** as I-1, plus photon-energy and polarization dependence.

### 3.2 Major

#### I-3: The density-wave model and its wavevectors are only qualitatively supported (D-01, D-03, D-04, D-06)

Fig. 3 shows a resemblance in angular pattern. No simulation at zero coupling, no measure of agreement and no other Q are shown. BPBO simulated widths (0.064–0.112 Å⁻¹) are three to four times smaller than measured (0.23–0.40). In my evaluation of Eqs. 6–8 with Tables II and III, |Im Σ| varies by only about 3% around the contour in both samples, because a coherence length of one lattice constant makes it almost momentum-independent. The coupling does produce the intensity modulation (flat at zero coupling), and the angle-dependent real part of Σ reshapes the dispersion, but the sense of the width anisotropy already follows from the bands. I did not reproduce the deep intensity minima of Fig. 3d, so my implementation may differ from the authors'; the normalization of Eq. 8 had to be chosen (D-02).

**Resolution:** release the code; plot Σ(φ) apart from v(φ); show agreement against Q and against Δ = 0.

#### I-4: The matrix-element test is thin and the two samples' patterns differ (C-01)

One photon energy and polarization per sample. BKBO has intensity maxima along ΓM where BPBO has minima, so "consistent appearance" needs qualification. Only BPBO's two slit orientations are shown in the main text.

#### I-5: Statements about the susceptibility overstate Fig. 4 (E-06, E-07)

The ΓR shoulders sit near 0.79 and 0.75 Q0 (recalculated: 0.77 and 0.73), not at 0.667 and 0.575. A maximum at R shows a tendency of the bands, not the cause of the observed modulations.

#### I-6: The tight-binding input is not shown, and BPBO's filling disagrees with its doping (E-01)

Table II gives 0.24 electrons for BPBO against y = 0.13; BKBO gives 0.63 against 0.63. No fit to data is shown.

#### I-7: The interpretive links to bipolarons (F-01, F-02)

The data are compatible with a two-component picture but do not prefer it to a one-component band metal; no direction of scattering is shown to be preferred. Independent evidence for breathing distortions [C-005] does not show that they cause these ARPES features.

## 4. Minor and cosmetic points

- The BKBO peak at R is "more prominent" measured from Γ, but as a local peak stands only about 4% above its surroundings, against 28% for BPBO (E-05).
- Ref. [18] (preprint) reports a true gap above Tc in a phase-separated component, the opposite of what it is cited for (C-05), and its ARPES is at x = 0.34, not 0.39 (F-06).
- BPBO is not "strictly" anticorrelated: Fig. 3f has a common maximum near 180° (B-07).
- Overlap with neighbouring sheets is plausible but not separated from the velocity minimum (B-06).
- Eq. 8 is not normalized as printed and Δ has units of eV^1/2; Table III does not reproduce the BPBO widths (D-02).
- Doping levels have no uncertainty (A-01). Transport, RHEED, k_z and gap data are in supplementary material that is not posted (A-02, A-03, A-04, C-04).
- "Just above Tc" is loose for BPBO at 15 K against 3.5 K (A-05).
- The weaker contrast in BPBO and the overdoped coherence trend are not tested (F-04, F-05). "Natural implications" for pairing are not named (F-10).
- Fig. 4 plots −Re χ0 while the text says Re χ0, and its magnitude is about ten times smaller than my recalculation (E-03, E-04).

## 6. References

Reference [7] supports the nesting statement; [25] the breathing distortions; [36] the hot-spot comparison; [39] the band parametrization (a fit to calculations, not to ARPES); [21] its description; [41], [42] the pair gap as model results; [47], [48] the form of the simulation, with much longer correlation lengths in [47]; [49] is closely related and uses Q = Q0. [18] does not support the no-gap sentence. [19] could not be read. All 49 reference records match; [27] carries a correction whose content was not read.

## 7. Methods

In-situ film ARPES with two BPBO slit orientations is a real strength. The gaps: no velocity correction of the widths; resolution, k_z and fit details not given; the tight-binding fit not shown; the simulation not normalized as printed and without a null model; data, code and supplementary material not yet available.

## 8. What would settle the open questions

Items 1 and 3 form the smallest set that addresses the Critical findings.

1. Σ''(φ) = v(φ)·FWHM/2 with v(φ) measured from the same spectra, resolution removed.
2. The simulation at Δ = 0 and at several Q, with a goodness of fit, and Σ(φ) plotted.
3. k_z broadening estimate, and maps at a second photon energy and polarization.
4. Temperature dependence of the modulation: density-wave fluctuation scattering and band velocity behave differently.
5. Fit overlays for Table II; a composition measurement for BPBO.
6. Post the Supplementary Information, data and notebook.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: periodic intensity modulations | established |
| B-02: periodic scattering-rate modulations | not established |
| B-03: intensity anticorrelated with scattering rate | not established |
| C-01: not matrix-element effects | established in part |
| C-02: intrinsic many-body origin | not established |
| D-01: density-wave model describes the features | established in part |
| D-03: Q = 0.667 (BKBO) | established in part |
| D-04: Q = 0.575 (BPBO) | established in part |
| E-07: susceptibility supports breathing origin | established in part |
| F-01: consistent with two-component fluid | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Doping estimates | 1 | Partially Supported | Minor | Medium |
| A-02 | Tc values | 1 | Cannot Evaluate | Minor | High |
| A-03 | RHEED order | 1 | Cannot Evaluate | Minor | High |
| A-04 | Photon energies and k_z | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Just above Tc | 1 | Partially Supported | Cosmetic | High |
| A-06 | Single sheet at Γ | 1 | Supported | none | Medium |
| B-01 | Intensity modulations | 2 | Supported | none | High |
| B-02 | Scattering-rate modulations | 2 | Unsupported | Critical | Medium |
| B-03 | Anticorrelation with rates | 2 | Unsupported | Critical | Medium |
| B-04 | BKBO widths anticorrelated | 1 | Supported | none | Medium |
| B-05 | Positive at 0, 90, 180 | 1 | Supported | none | High |
| B-06 | Overlap artifact | 2 | Partially Supported | Minor | Medium |
| B-07 | BPBO strictly anticorrelated | 1 | Contradicted | Minor | High |
| C-01 | Not matrix elements | 2 | Partially Supported | Major | Medium |
| C-02 | Many-body origin | 2 | Unsupported | Critical | Medium |
| C-03 | Width proportional to rate | 1 | Contradicted | Major | High |
| C-04 | No gap in own data | 1 | Cannot Evaluate | Minor | High |
| C-05 | No gap per Ref. [18] | 1 | Contradicted | Minor | High |
| D-01 | Model describes features | 2 | Partially Supported | Major | Medium |
| D-02 | P(q) definition | 1 | Partially Supported | Minor | Medium |
| D-03 | Q = 0.667 | 2 | Partially Supported | Major | Medium |
| D-04 | Q = 0.575 | 2 | Partially Supported | Major | Medium |
| D-05 | Neighbour sheets | 1 | Supported | none | Medium |
| D-06 | Hot spots from Q scattering | 2 | Partially Supported | Major | Medium |
| E-01 | TB from ARPES | 1 | Partially Supported | Major | Medium |
| E-02 | Nesting citation | 1 | Supported | none | Medium |
| E-03 | Maximum at R | 1 | Supported | none | High |
| E-04 | BKBO peak higher | 1 | Supported | none | High |
| E-05 | BKBO peak more prominent | 1 | Partially Supported | Minor | Medium |
| E-06 | Shoulders match Q | 2 | Partially Supported | Major | Medium |
| E-07 | Lindhard supports origin | 2 | Partially Supported | Major | Medium |
| F-01 | Two-component fluid | 3 | Partially Supported | Major | Medium |
| F-02 | Link to bipolarons | 2 | Unsupported | Major | Medium |
| F-03 | Pairs invisible at EF | 1 | Supported | none | Medium |
| F-04 | Doping explains contrast | 2 | Unsupported | Minor | Medium |
| F-05 | Coherence trend explained | 2 | Unsupported | Minor | Medium |
| F-06 | Ref. [18] description | 1 | Partially Supported | Minor | Medium |
| F-07 | Ref. [21] description | 1 | Supported | none | High |
| F-08 | Breathing distortions | 1 | Supported | none | Medium |
| F-09 | Cuprate resemblance | 1 | Supported | none | Medium |
| F-10 | Pairing implications | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Damascelli et al., Rev. Mod. Phys. 75, 473 (2003) | full text (preprint) | confirmed |
| C-002 | Strocov, J. Electron Spectrosc. 130, 65 (2003) | full text (preprint) | confirmed |
| C-003 | Naamneh et al., arXiv:1808.06135 | full text | confirmed |
| C-004 | Wen et al., PRL 121, 117002 (2018) | full text (preprint) | confirmed |
| C-005 | Naamneh et al., PRResearch 7, 043082 (2025) | full text (preprint) | confirmed |
| C-006 | Sahrakorpi et al., PRB 61, 7388 (2000) | full text (preprint) | confirmed |
| C-007 | Armitage et al., PRL 87, 147003 (2001) | full text (preprint) | confirmed |
| C-008 | Foyevtsova et al., PRB 91, 121114 (2015) | full text (preprint) | confirmed |
| C-009 | Kovač et al., PRL 134, 096502 (2025) | full text (preprint) | confirmed |
| C-010 | Neuhaus et al., arXiv:2608.23379 | full text | confirmed |
| C-011 | Hashimoto et al., Nat. Phys. 6, 414 (2010) | full text (preprint) | confirmed |
| C-012 | Hashimoto et al., Nat. Mater. 14, 37 (2015) | full text (preprint) | confirmed |
| C-013 | Wan and Savrasov, arXiv:2611.28879 | full text | confirmed |
| C-014 | Menushenkov et al., J. Supercond. Nov. Magn. 29, 701 (2016) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information was not available (none on arXiv; no published version). The data behind it, including further geometries, k_z maps and gap spectra, could change A-02 to A-04, C-01 and C-04.
- Widths and intensities were digitized from the figure images; data and code were not available.
- The simulation was re-implemented from the printed equations with a chosen normalization and no neighbour weighting. It did not reproduce Fig. 3d's intensity minima.
- The velocity analysis uses the paper's tight-binding fit at k_z = 0.
- Sources read as preprints where a finding rests on them: C-001 (B-02, C-03), C-003 (C-05, F-06).
- References [19] (not reached), [37], [38], [43]–[45] and [26]–[35] were not read; the content of the correction on [27] was not read. Crossref content lookups failed in this run.
