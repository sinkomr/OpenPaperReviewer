# Review of "Generation and spectroscopic characterization of continuous-wave 148.4-nm light in strontium tetraborate"

| | |
|---|---|
| Paper | arXiv:2610.42055v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports continuous-wave 148.4 nm light made by single-pass frequency doubling in a 1 mm strontium tetraborate (SBO) plate, measured with a prism spectrometer. Generation is well established by the power law and the disappearance in air, and the strong dependence on position and temperature is visible in the data. The quantitative headline numbers are weaker. The 4.8 nW figure is an extrapolation that was not tested. The 1.9 nW is a power inferred inside the crystal through an unmeasured transmission of 0.2; the same numbers give about 0.4 nW leaving it. The 0.6 nm width is about half of what the paper's own wavelength calibration gives (about 1.1 nm).

**In plain language.** The authors did make the ultraviolet light they say they made. How much light comes out of the crystal is overstated as written, and the larger "best temperature" number is an untested estimate, not a measurement. The stated sharpness of the measured colour is about twice too good.

## 2. What the paper establishes

- A second-harmonic line, identified by its PMT angle (A-03), quadratic in pump power and removed by air (A-01, B-01).
- A compact prism instrument that detects a line of order 1 pW (A-02); angular line width 0.36° (B-05).
- Output varies by more than a factor of 10 over the plate (C-01) and passes through several maxima with temperature, seen on both heating and cooling (D-01, D-02), so a clock source would need to sit on a maximum (D-07).
- Prior SBO powers are reported correctly (F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 4.8 nW figure is an untested extrapolation (E-03)

Sec. 3.5 multiplies 1.9 nW by 2.5. The 2.5 is the best rate of one temperature scan over its rate near 32 °C, where the scan starts (Sec. 3.4, Fig. 6). The temperature and spot of the 1.9 nW measurement are not given beyond "room temperature", and Fig. 6 was taken at count rates over 100 times lower. The gain may carry over, but this is not shown, and Sec. 4 states 4.8 nW without the word "inferred". Like 1.9 nW it is an inside-crystal value. Resolution: measure the absolute rate at the optimum.

#### I-2: Power and efficiency budget (E-01, E-02)

Eq. (4) includes a crystal transmission of 0.2 with no source or measurement, so 1.9 nW is a power inside the crystal (Sec. 3.5 says "generated"). Sec. 4 calls it delivered output. At the exit face the same numbers give 0.38 nW. Other SBO reports quote exit power [C-002, C-003]. A 5 mm specimen from another study transmits 25% at 148.4 nm [C-003], which suggests 0.2 for 1 mm may be low, but the crystals differ. No uncertainty is given. Resolution: measure the plate transmission and the exit power.

#### I-3: Dispersion and spectral width (A-04, B-06)

Eq. (2) with CaF2 index data [C-010] gives 2.9 and 60 nm/°, not 1.7 and 30. The calibration axis itself gives about 3.2 nm/° at the harmonic. So 0.36° corresponds to about 1.0 to 1.15 nm. The statement that the width is instrumental, not the linewidth, stands.

#### I-4: Loss and darkening in vacuum (C-04, C-05)

No output-against-time data are shown. Pump heating, which the paper shows changes the output strongly, explains a fast loss as well as damage does; another group saw a fast fall of SBO output in vacuum at high UV power, ascribed it to local heating, and compensated it by retuning [C-001]. The photographs differ in tint over the mount as well as the crystal. Resolution: blocked-pump recovery test, time series, transmission spectra.

## 4. Minor and cosmetic points

- The angle-to-wavelength scale works for identifying the lines, but has no stated residuals or uncertainty, and the pump end is extrapolated (A-03, supported).
- Calibration agreement is about 2°, not 1.5°, at 140 nm (A-05). Six-orders pump rejection is not measured (A-06).
- Fig. 3 shows the pump near 4e6 cps, not 1.5e6 (A-07); pump leakage at the harmonic is nearer 9 to 14% than 7% (A-08); the pump trace is about 30% lower in air, not unchanged (B-03).
- The fit coefficient should be about 8.1e-7 Mcps/mW² to match Fig. 4 (B-02).
- The "few tens of micrometres" O2 length could not be checked; from recollection it fits pure O2 rather than air (B-04).
- Low-signal area contrast is about 3, not 10, for the region named (C-02); the hot region is about 1.7 by 4 mm (C-03). N2 protection and pump-made colour centres are not tested (C-06, C-07).
- Fig. 6(c) shows no hysteresis loop (D-03); the 46 and 47 °C features are marginal (D-04); a cited preprint already shows secondary temperature maxima (D-05); the domain-period explanation is untested against etalon interference (D-06).
- Integral/peak should be about 10 from the stated geometry, and 13 Mcps are detected counts (E-04). Linewidth is needed before the source can be judged for absorption spectroscopy (E-05).
- Introduction: 10 µW comes from [16], not [15, 28] (F-01); one BaMgF4 result used 170 mW (F-02); dichroic coatings are used to reject the pump (F-04); "high-quality" has no measure (F-05).
- Ref. [21] omits its first author, P. G. Thirolf.

## 6. References

[18], [20], [25] support the prior powers. [15] and [28] do not support 10 µW (preprint versions read). [27] supports the power but not the pump level. [32] index data were read through a database tabulation and lead to different dispersion values from those stated. [29], [33], [34] were confirmed as records only.

## 7. Methods

The null and power-law tests are sound. The position map and temperature excursion show large effects. The gaps are: no uncertainty budget for power, extrapolated wavelength calibration, a single plate and single runs, a transient temperature scan whose two branches are merged in Fig. 6(c), no time series for damage, data only on request.

## 8. What would settle the open questions

1. Absolute power at the exit face at the optimum temperature and stated pump power (resolves I-1).
2. Transmission of the plate at 148.4 nm, and the efficiency of each element (I-2).
3. Recomputed dispersion (I-3) and calibration residuals (A-03).
4. Vacuum time trace with pump blocking, and transmission spectra (I-4).
5. Temperature scan with a wedged or coated plate, stepped and settled (D-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: CW 148.4 nm by RQPM in SBO | established |
| A-02: pW sensitivity without filters or grating | established |
| A-03: wavelength read from PMT angle | established |
| B-05: angular FWHM 0.36° | established |
| B-06: width about 0.6 nm | established in part |
| C-01: order-of-magnitude spatial variation | established |
| C-05: vacuum irradiation colours crystal, reduces output | established in part |
| D-01: several temperature maxima | established |
| D-07: stabilize on a maximum | established |
| E-02: 1.9 nW output | established in part |
| E-03: 4.8 nW at best temperature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CW 148.4 nm generated by RQPM | 2 | Supported | none | High |
| A-02 | picowatt sensitivity without filters or grating | 2 | Supported | none | Medium |
| A-03 | wavelength read from PMT angle | 1 | Supported | none | Medium |
| A-04 | dispersion values from Eq. (2) | 1 | Contradicted | Major | High |
| A-05 | calibration agreement within 1.5° | 1 | Partially Supported | Minor | Medium |
| A-06 | six orders of pump rejection | 1 | Unsupported | Minor | Medium |
| A-07 | pump count rate and ratio | 1 | Contradicted | Minor | High |
| A-08 | pump contributes at most 7% | 1 | Partially Supported | Minor | Medium |
| B-01 | quadratic power dependence | 1 | Supported | none | High |
| B-02 | fit coefficient a | 1 | Contradicted | Minor | High |
| B-03 | line disappears in air, pump unchanged | 1 | Partially Supported | Minor | High |
| B-04 | O2 absorption length | 1 | Cannot Evaluate | Minor | Low |
| B-05 | angular FWHM 0.36° | 1 | Supported | none | High |
| B-06 | spectral width about 0.6 nm | 1 | Partially Supported | Major | High |
| C-01 | order-of-magnitude spatial variation | 1 | Supported | none | Medium |
| C-02 | contrast between stated areas | 1 | Partially Supported | Minor | High |
| C-03 | region about a millimetre across | 1 | Partially Supported | Minor | High |
| C-04 | rapid loss is radiation-induced | 2 | Unsupported | Major | Medium |
| C-05 | vacuum irradiation colours crystal and reduces output | 2 | Partially Supported | Major | Medium |
| C-06 | N2 cools and protects | 1 | Partially Supported | Minor | Medium |
| C-07 | pump-created colour centres | 2 | Partially Supported | Minor | Low |
| D-01 | several maxima a few degrees apart | 2 | Supported | none | Medium |
| D-02 | 2.5 times variation | 1 | Supported | none | Medium |
| D-03 | hysteresis-like loop in Fig. 6(c) | 1 | Contradicted | Minor | High |
| D-04 | three maxima and three minima | 2 | Partially Supported | Minor | Medium |
| D-05 | not previously reported | 2 | Partially Supported | Minor | Medium |
| D-06 | distribution of QPM periods | 2 | Unsupported | Minor | Medium |
| D-07 | stabilize on a chosen maximum | 1 | Supported | none | High |
| E-01 | detection efficiency 0.9% | 2 | Unsupported | Major | High |
| E-02 | 1.9 nW output | 2 | Partially Supported | Major | High |
| E-03 | 4.8 nW at the best temperature | 2 | Partially Supported | Major | Medium |
| E-04 | integral over peak and photon rate | 1 | Partially Supported | Minor | Medium |
| E-05 | power in range for absorption spectroscopy | 2 | Partially Supported | Minor | Medium |
| F-01 | Cd vapour power and linewidth | 1 | Partially Supported | Minor | Medium |
| F-02 | BaMgF4 powers at about 1 W | 1 | Partially Supported | Minor | High |
| F-03 | prior SBO powers | 1 | Supported | none | High |
| F-04 | no coatings used to reject pump | 1 | Partially Supported | Minor | High |
| F-05 | valuable information, high-quality source | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | V. Lal et al., Continuous-wave laser source at the 148 nm nuclear transition of Th-229, Optica 12, 1971 (2025) | full_text | confirmed |
| C-002 | Y. Wu et al., Continuous-wave 148.4-nm generation in top-seeded solution-grown strontium tetraborate (2026) | full_text | confirmed |
| C-003 | H. Wang et al., Continuous-wave 148.4-nm generation in strontium tetraborate for nuclear absorption spectroscopy (2026) | full_text | corrected |
| C-004 | P. Wang et al., A solid-state nuclear clock based on VUV absorption spectroscopy of 229Th (2026) | full_text | confirmed |
| C-005 | Q. Xiao et al., Continuous-wave narrow-linewidth vacuum ultraviolet laser source, Nature 650, 852 (2026) | full_text | confirmed |
| C-006 | B. Huang et al., A nuclear clock synchronized to 229Th, Nature 658, 903 (2026) | full_text | confirmed |
| C-007 | K. Subramanian et al., Generation of continuous-wave laser light at 148.4 nm using cavity-enhanced second-harmonic generation in BaMgF4, Optica 13, 2089 (2026) | full_text | confirmed |
| C-008 | Y. Bu et al., Continuous-wave 148.4 nm generation in quasi-phase matched BaMgF4 (2026) | full_text | confirmed |
| C-009 | Q. Xiao et al., Proposal for the generation of continuous-wave vacuum-ultraviolet laser light for Th-229 isomer precision spectroscopy, Phys. Rev. Applied 25, 024034 (2026) | full_text | confirmed |
| C-010 | M. Daimon and A. Masumura, High-accuracy measurements of the refractive index and its temperature coefficient of calcium fluoride in a wide wavelength range from 138 to 2326 nm, Appl. Opt. 41, 5275 (2002) | full_text | confirmed |
| C-011 | K. Watanabe, E. C. Y. Inn and M. Zelikoff, Absorption coefficients of oxygen in the vacuum ultraviolet, J. Chem. Phys. 21, 1026 (1953) | metadata | unverified |
| C-012 | A. Breskin, CsI UV photocathodes: history and mystery, Nucl. Instrum. Methods A 371, 116 (1996) | metadata | unverified |
| C-013 | R. Yang et al., Experimental and ab initio study on the origin of ultraviolet absorption in SrB4O7 crystal, Physica B 740, 419035 (2026) | metadata | unverified |
| C-014 | P. G. Thirolf, B. Seiferle and L. von der Wense, The 229-thorium isomer: doorway to the road from the atomic clock to the nuclear clock, J. Phys. B 52, 203001 (2019) | metadata | unverified |

## Appendix C: Limits of this review

- [29], [33], [34] not opened; hosts for the Hamamatsu datasheet and the MPI-Mainz O2 tables were blocked. [22]-[24] and background references were checked as records only.
- For [15], [16], [18], [26], [28] preprint versions were read, not the published articles.
- The CaF2 index was taken from a database tabulation.
- Figure values are read by eye from rendered panels.
- Raw data were not available. No supplementary material exists.
