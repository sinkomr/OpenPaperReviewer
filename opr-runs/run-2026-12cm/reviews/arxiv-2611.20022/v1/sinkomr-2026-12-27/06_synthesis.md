# Review of "The microscopic origin of the hysteretic hydrogen adsorption in Double Wall Carbon Nanotubes bundles"

| | |
|---|---|
| Paper | arXiv:2611.20022v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports neutron diffraction on double-wall nanotube bundles under hydrogen load, finds a fitted inter-tube gap that grows with pressure, and uses two-dimensional disk simulations to propose two mechanisms for the adsorption hysteresis reported earlier. The load dependence of the fitted gap is clear, and the disk model does show loops. Neither step is yet tied firmly to the material. The diffraction model has no term for the adsorbed hydrogen, whose position can shift the fitted gap by as much as the reported change (B-04). The simulated mechanisms use a molecular size tuned to produce loops and a barrier that, by a rate estimate, would not hold hydrogen for laboratory times at 77 K or, if it applied there, 150 K (E-08). No finding is rated Critical: in each case a narrower statement stands.

**In plain language.** Under hydrogen pressure the diffraction fit says the tubes move slightly apart, but the fit ignores the hydrogen itself, so the size of that movement is uncertain. A simple computer model shows how gates between the tubes could trap gas. It has not been shown that this is what happens in the real sample.

## 2. What the paper establishes

- The pristine bundle is described well by a real-space paracrystal model (A-02, A-05); the holder adds no peaks (A-01).
- A carbon-only fit needs a larger gap at higher load, on both ramps, with adsorption and desorption agreeing (B-04 in its narrower form, B-09). The paper also states plainly that its error bars cannot resolve a structural hysteresis (B-09).
- The reported atomistic runs let no hydrogen into the bundle (C-02).
- In the disk model, loops occur at 50 and 77 K with rigid disks and a small one at 150 K with flexible disks (D-02, D-04), equilibrium points lie on or near the desorption branch (D-05, E-09), and the rigid barrier is 105 meV (E-01).
- The earlier study's abstract supports the hysteresis and the exclusion of chemisorption (F-01, F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The fitted gap is not yet a measured expansion (B-01, B-04, B-05, B-10)

Eq. 12 contains carbon, Porod, exponential and constant terms. Adsorbed H2 scatters coherently and strongly. A calculation on the paper's geometry with the lattice held fixed (05_methods.md, Topic 2) shows a carbon-only fit returning a gap too small by 0.2–0.3 Å at 1 wt% for interstitial H2, and too large by about 0.2 Å for H2 inside the tubes. The interstitial case, which the paper favours, would not create a false expansion but would make its size unreliable; the intratube case could create it. A published argon-isotope experiment found apparent bundle expansion caused by adsorbate position [C-002], and one study saw no significant dilation of single-wall bundles on gas uptake [C-003]. Separately, the quoted 7 % and 10 % are changes of the gap g; the tube spacing changes by about 1.0 % and 1.6 %. The model also cannot by itself show that interstitials are the main sites. Resolution: D2/H2 contrast, or adsorbate terms in the fit, and Δd/d with systematic errors.

#### I-2: The mechanisms are candidates in a model, not an established cause (C-03, E-03, E-06, E-08)

The rigid loop appears at σ = 1.72 Å, stated to vanish within ±0.01 Å; the flexible loop uses 2.26 Å. The 3D runs saw no entry. With ΔE = 0.105 eV and an attempt rate of 10¹²–10¹³ s⁻¹ (my assumption), hops occur at 10⁵–10⁶ s⁻¹ at 77 K and above 10⁸ s⁻¹ at 150 K; holding gas for about 100 s would need roughly 0.2 and 0.4 eV. The 0.105 eV is the rigid-disk value; no barrier is reported for the flexible case, the only one with a loop at 150 K. This assumes independent hops; long single-file paths or collective blocking would lengthen the times and none is computed. The load-dependent mechanism compares particle energies with a lone-molecule barrier. The gate mechanism is sound geometry in the model but has not been computed for the measured gaps. Resolution: barriers and uptake relaxation times for the real geometry.

#### I-3: The 150 K comparison does not isolate deformation (E-05)

Rigid and flexible runs differ in σ as well as flexibility, and thermal motion is mixed with load-induced deformation. Matched runs that report the disk gap against load would settle it.

#### I-4: The video evidence is missing (E-07)

The "fluidized" high-load motion rests on a video that is not available, so it could not be evaluated.

## 4. Minor and cosmetic points

- B-02: the weakening of the peak is put down to inelasticity, but coherent interstitial H2 also lowers it (4.0 to 3.0 at 1 wt% in the review's calculation). The expansion result does not rest on this attribution.
- A-03: the lattice-constant bracket is misprinted; as written the peak would sit at 0.266 Å⁻¹.
- A-04: "5.29 Å" is 5.29 lattice constants, about 128 Å.
- A-06: text gives σp = 0.2, g = 3.2; Table 1 gives 0.17 and 3.07.
- A-07: h is fixed, not fitted; g from [47] unchecked.
- A-09: water uptake is inferred only from the background.
- B-03: ortho–para conversion is not demonstrated.
- B-06: 77 K saturation is near 3.25–3.30 Å, not 3.1 Å; no data between 0 and 1.3 MPa.
- B-07: saturation does not show the interstitials are full.
- B-08: residual H2 before the 50 K run is not measured.
- C-01: graphene comparison not checked.
- D-01: the stated cell mass is about 1200 Da, not 1800 Da.
- D-03: the ±0.01 Å window is not shown.
- E-02: Fig. 7 lacks conditions and error bars.
- E-04: holds for the model only.
- F-02: uptake value not checked. F-04: "unique" is unsupported. F-05: coalescence is not demonstrated.
- Also: Eq. 11 omits h; σg is never given; x1w = 0.4 and xfn = 0.75 are both described as the single-wall fraction and differ, and imply a substantial single-wall share in a material called double-wall.

## 6. References

[14] supports the hysteresis and chemisorption statements at abstract level. [47] supports h; its g was not seen. [27] and [12] support their use at abstract level. [23] supports its use at abstract level. [46] was read at abstract level only, without the value the paper compares with; [28] could not be read. Bibliographic records of all references with a DOI match.

## 7. Methods

Sound: the real-space bundle model for the pristine material; equilibrium checks and a stated timescale in the disk simulations. Gaps: no adsorbate in the diffraction model; a heuristic background that floats with g; one sample with no concurrent uptake or per-temperature zero; tuned disk parameters; unexplained atomistic null; no data or code statement.

## 8. What would settle the open questions

Most decisive first; 1 and 2 are the smallest set for the headline findings.

1. Refit the existing patterns with adsorbate density at each candidate site, and test background forms; or repeat with D2.
2. Measure uptake relaxation times against temperature on the same material, and compute barriers at the measured gap.
3. Zero-load patterns at each temperature and after each loop; uptake on the same sachet.
4. Matched rigid and flexible runs, with loop width against run length.
5. Deposit data, code, inputs and the video.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: hysteresis reported earlier | established |
| B-04: bundles expand with load | established in part |
| B-10: interstitials are the main sites | established in part |
| C-03: 2D analogue clarifies the origin | established in part |
| E-03: load-dependent barrier mechanism | established in part |
| E-06: expansion-driven gate mechanism | established in part |
| E-08: two mechanisms cause the hysteresis | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Holder adds no Bragg peaks | 1 | Supported | none | Medium |
| A-02 | Paracrystalline disorder broadens peaks | 1 | Supported | none | Medium |
| A-03 | Lattice-constant expression | 1 | Contradicted | Minor | High |
| A-04 | Bundle size | 1 | Contradicted | Minor | High |
| A-05 | Pristine fit quality | 1 | Supported | none | Medium |
| A-06 | Agreement with the earlier reciprocal-space fit | 1 | Partially Supported | Minor | Medium |
| A-07 | Wall spacing agrees with literature | 1 | Partially Supported | Minor | Medium |
| A-08 | Few multiwall impurities | 1 | Supported | none | Low |
| A-09 | Water uptake during loading | 1 | Unsupported | Minor | Medium |
| B-01 | Model fits the loaded data | 2 | Partially Supported | Major | Medium |
| B-02 | Peak weakening from inelasticity | 2 | Unsupported | Minor | Medium |
| B-03 | Ortho–para conversion | 2 | Unsupported | Minor | Medium |
| B-04 | Bundles expand with load | 2 | Partially Supported | Major | Medium |
| B-05 | Size of the expansion | 2 | Partially Supported | Major | Medium |
| B-06 | 77 K trend and saturation value | 1 | Contradicted | Minor | High |
| B-07 | Saturation means interstitials are full | 2 | Unsupported | Minor | Medium |
| B-08 | Residual hydrogen offsets the 50 K run | 1 | Unsupported | Minor | Low |
| B-09 | Structural hysteresis not resolvable | 1 | Supported | none | High |
| B-10 | Interstitials are the main adsorption regions | 2 | Partially Supported | Major | Medium |
| C-01 | Displacement amplitude | 1 | Cannot Evaluate | Minor | Low |
| C-02 | No H2 enters the atomistic bundle | 1 | Supported | none | Low |
| C-03 | 2D analogue as a model | 2 | Partially Supported | Major | Medium |
| D-01 | Disk mass | 1 | Contradicted | Minor | High |
| D-02 | Rigid-bundle hysteresis at 50 and 77 K | 2 | Supported | none | Medium |
| D-03 | Window of hysteresis | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | 150 K loop in the flexible bundle | 2 | Supported | none | Medium |
| D-05 | Equilibrium points lie on desorption | 2 | Supported | none | Medium |
| E-01 | Barrier height in the rigid model | 1 | Supported | none | High |
| E-02 | Activation turns on at three molecules | 2 | Partially Supported | Minor | Medium |
| E-03 | Load-dependent barrier mechanism | 2 | Partially Supported | Major | Medium |
| E-04 | Expansion not needed for hysteresis | 2 | Partially Supported | Minor | Medium |
| E-05 | 150 K contrast implicates deformation | 2 | Unsupported | Major | High |
| E-06 | Expansion gates the channels | 2 | Partially Supported | Major | Medium |
| E-07 | Supplementary video shows fluidised motion | 2 | Cannot Evaluate | Major | High |
| E-08 | Two mechanisms cause the measured hysteresis | 3 | Partially Supported | Major | Medium |
| E-09 | Branch asymmetry from initial conditions | 2 | Supported | none | Medium |
| F-01 | Earlier finding of hysteresis | 1 | Supported | none | Medium |
| F-02 | Uptake at 77 K | 1 | Cannot Evaluate | Minor | Low |
| F-03 | Chemisorption excluded | 1 | Supported | none | Medium |
| F-04 | Uniqueness among carbons | 2 | Unsupported | Minor | Medium |
| F-05 | Compaction through bundle coalescence | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cabrillo et al., Carbon (2024) | abstract | confirmed |
| C-002 | Bienfait et al., PRL (2003) | abstract | confirmed |
| C-003 | Bienfait et al., PRB (2004) | abstract | confirmed |
| C-004 | Calbi et al., arXiv:cond-mat/0406521 | full text | confirmed |
| C-005 | Calbi et al., arXiv:cond-mat/0011509 | full text | confirmed |
| C-006 | Kang et al., JACS (2010) | abstract | confirmed |
| C-007 | Abe et al., PRB (2003) | abstract | confirmed |
| C-008 | Miyamoto et al., JACS (2006) | abstract | confirmed |
| C-009 | Barghi et al., IJHE (2014) | metadata | unverified |
| C-010 | Sircar et al., Langmuir (2011) | abstract | confirmed |
| C-011 | Shevitski et al., PRB (2013) | abstract | unverified |
| C-012 | Soper, Mol. Phys. (2009) | abstract | confirmed |

## Appendix C: Limits of this review

- Full text of [14] and [47] was not reached (hosts blocked by the network policy); findings that use them rest on abstracts.
- [28] not read; only the abstract of [46] was read.
- The supplementary video was not available.
- No raw data: the Topic 2 calculation uses synthetic patterns from the paper's equations and does not refit the measurements.
- The H2 molecular diameter of about 3 Å and the attempt frequency are recalled values, not checked against a source in this run.
