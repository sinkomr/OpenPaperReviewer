# Review of "Dimensional and compositional control of coherent transport in direct-bandgap GeSn"

| | |
|---|---|
| Paper | arXiv:2612.05900, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports low-temperature magnetotransport in P-doped GeSn: thinned Hall bars (12 and 14 at.% Sn), 200-300 nm wires (12 at.%) and 1 um Hall bars (8.5 at.%). It establishes that Shubnikov-de Haas (SdH) oscillations survive thinning, that weak localization (WL) appears in every device class, and that aperiodic conductance fluctuations (UCF) appear in the 8.5 at.% bars. It does not establish its explanation of why the fluctuations are seen in one material and not the other: no experiment or estimate shows that the p-type buffer hides them, and the two device families differ in composition, geometry and resistance at once. The 3D Fermi-surface and nanowire SdH results hold only in weaker forms, several derived numbers do not follow from the paper's own data, and the two coherence-length methods agree less well than stated.

**In plain language.** The authors made very small devices from a germanium-tin semiconductor and measured how electrons behave as waves. The wave effects are there. The paper's explanation of why one effect shows up only in one version of the material has not been tested. Several numbers in the text do not match the paper's own graphs or formulas.

## 2. What the paper establishes

- SdH oscillations, periodic in 1/B and damped with temperature, persist in the thinned 14 and 12 at.% bars (B-02, B-06).
- Their frequency shows no 1/cos(angle) rise up to 45 degrees, so the channel is not a single strictly 2D sheet (C-02).
- A zero-field WL signature appears in thinned bars, wires and nano-Hall bars (H-01), and the 2D regime condition holds for the 1 um bars (G-01).
- Aperiodic fluctuations, mirrored in B and fading on warming, appear in two 8.5 at.% Hall bars (F-02).
- UCF analysis gives coherence lengths of about 100-200 nm at 1.6 K in the two bars (G-08).
- Etched-buffer measurements show that buffer conductivity rises with Sn content and is lowest at 8.5 at.% (E-01, F-01). This direct measurement is a useful control.

## 3. Main problems

### 3.1 Critical

#### I-1: The parallel-buffer explanation is not tested (E-05, F-05, E-03, H-02)

The abstract says buffer conduction, not loss of coherence, limits UCF in the high-Sn wires, and that less buffer conduction at 8.5 at.% enables UCF. No control changes the buffer alone: the wires are 200-300 nm on 12 at.%, the bars 1 um on 8.5 at.%, with different resistance, mobility, Γ occupation and probes (Figs. 3, 4). No expected fluctuation or noise floor is given. On the review's own circuit estimate (not from a cited source), dR = R^2 dG with the measured wire resistance, which already includes any parallel buffer; for a coherent wire segment this gives some 30-200 ohm before thermal averaging. A shunt scales SdH and UCF features by the same R^2, so visible SdH does not show that UCF should be hidden. The paper's SI also says the 12 at.% buffer conducts less than the wires below about 2 K. An untested alternative fits the data: wire resistance barely grows with contact spacing (3.0 against 2.95 kohm for 500 and 2500 nm at 200 nm width, Fig. SI-2d; 3.4 against 4.3 kohm at 300 nm, Figs. 3a, SI-2b), so most of it may be series resistance, which would hide fluctuations with or without a buffer. The raised apparent mass (0.157 m0) offered as extra evidence has no shunt model behind it (E-03), and the paper's overall lesson (H-02) rests on these attributions. **Would resolve it:** the same nanowire and nano-Hall geometry with the buffer removed or isolated, measured four-probe.

### 3.2 Major

#### I-2: Nanowire SdH is not reproducible within one wire (D-01, D-02, D-07)

The 500 nm segment of the 300 nm wire has a maximum at 1/B = 0.089 and a minimum at 0.116 T^-1 (Fig. 3c). The 2500 nm segment of the same wire has a minimum at 0.095 and a maximum at 0.120 (Fig. SI-2c), inverted, with the next minimum near 0.175. SdH phase and period are fixed by carrier density. A reversed sign in processing would not align the third extremum. The 200 nm wire does agree with the 500 nm data over the first periods. The 500 nm record holds only about one and a half periods after an unstated background subtraction. What stands: temperature-damped modulations compatible with SdH in devices containing 200-300 nm wires; whether they arise in the confined section is open. **Would resolve it:** four-probe data on several segments to higher field, processed identically, with Landau-fan plots.

#### I-3: Nanowire mobility and coherence length do not follow from the plots (D-04, D-05)

The quoted tau of 0.25-0.28 ps gives the quoted mobility only with m = 0.157 m0, the mass the paper itself treats as spurious. The Dingle amplitudes plotted in Fig. 3d imply about 7600-9300 cm^2/Vs for either mass, not 3000. The HLN expression printed (SI Eq. 4), with l_phi = 325 nm, predicts 0.61 (2e^2/h) at 0.5 T; the data show 0.027 (Fig. SI-3a), so the fit carries an unreported factor, and the length exceeds the wire width, outside the 2D regime. **Would resolve it:** all fit expressions and parameters, the mass used, and four-probe conductance.

#### I-4: Three-dimensional Fermi surface is shown only in part (C-03)

The angle data exclude a strict 2D sheet. They do not identify a 3D ellipsoid: only 0-45 degrees, about two periods at 45 degrees, a frequency change (24.8 to 19.2 T) that no model is fitted to, and a layer about 20-25 nm thick where k_F t/pi is about 1.8-2.2. One of the two references cited for the inference reports a quasi-2D surface [C-026]. **Would resolve it:** rotation to in-plane field and a subband calculation.

#### I-5: The two coherence-length methods do not agree as stated (G-09)

Fig. 4e shows UCF lengths from 112 nm (1.6 K) to 28 nm (10 K) and WL lengths of 110-345 nm. At 1.6-2 K the methods differ by a factor of 2-3.5 in the main device (about 1.5 in the second at 1.6 K). Sec. 3.6 says both give 100-200 nm; WL does not at those temperatures. "Consistent" holds as order of magnitude. **Would resolve it:** reanalysis with the finite-temperature expression and stated uncertainties.

## 4. Minor and cosmetic points

- tau_q is 0.11 ps (Fig. 2c), not 11 ps (B-05).
- Carrier densities use a 2D formula without spin degeneracy for a surface argued to be 3D: 24.8 T gives 7.0e17 cm^-3 (stated 3e17) and 16.2 T gives 3.7e17 (stated 8e16). Correct them; the light, low-density channel remains (B-03, D-03).
- The vacancy explanation of the Sn trend is not shown: ref 19 [C-019] reports positron lifetimes falling with Sn, ref 6 [C-006] does not address it, and the 14 at.% buffer has half the hole density of the 12 at.% one (A-04).
- A shunt leaves the coherent channel's conductance fluctuation unchanged; only relative and resistance fluctuations shrink (E-04).
- The WL-UCF difference is attributed to sample specificity without support; refs 38 [C-038] and 42 [C-042] report agreement (G-04).
- Quote the temperature with the 100-200 nm range: UCF lengths fall to about 30 nm at 10 K (G-08).
- The thinned-layer mass ±0.01 m0 is too tight; single peaks give about 0.05-0.085 m0 (B-04).
- No unthinned trace is shown for "essentially unchanged" (B-01); thickness is given as 25 and 20 nm, and 56 and 50 nm.
- Single-channel picture at 8.5 at.% conflicts with a Hall slope that changes with temperature; density is given as 1e19, 2-4e19 and 4e19 cm^-3 (F-03).
- Boundary scattering cannot matter with a 2-3 nm mean free path in a 1 um bar (F-04).
- The Larmor radius of 15 nm does not follow from the SI inputs (E-02).
- The 1D WL result is outside its regime and SI Eq. 6 is dimensionally wrong (D-06).
- UCF amplitude formula, ACF agreement, electron-phonon attribution and second-device text need correction (G-02, G-03, G-05, G-06, G-07); SI Eq. 8 lacks a square root; "Fig. SI-3c" means SI-4c.
- Two-carrier fit inputs, coherence length after thinning, extrema-versus-FFT wording (B-07, B-08, C-01).
- Single TEM image does not show layer quality (A-05); refs 1-2 do not address the point they are cited for (A-01).
- Not judged: the Γ-L separations (A-02, A-03), prior-work values (A-06), comparison with other systems (G-10). A Γ density of 7e17 cm^-3 implies E_F near 47 meV, below the quoted 80-100 meV separation, which deserves a band-structure check.

## 6. References

Ref 19 does not report the Sn trend it is cited for, and the ref 6 preprint does not mention it. Ref 26 reports a quasi-2D surface where a 3D one is argued. Refs 25 and 27 support the method in other materials. Ref 31 gives the 1D WL form that differs from SI Eq. 6. Refs 38 and 42 report agreement of WL- and UCF-derived results. Refs 5 and 18 could not be read beyond record or abstract.

## 7. Methods

SdH: oscillations in thinned bars are convincing; densities use the wrong formula and masses depend on analysis choices. Angle study: excludes 2D, does not model 3D. Wires: probe arrangement and contact resistance are not addressed. WL: signature clear, fit normalisation not stated. UCF: recurrence in B and a second device are good; the amplitude formula is too simple. Parallel channel: buffers measured directly, but no single-variable control. No data or code availability statement.

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) Four-probe wires and nano-Hall bars of one geometry with the buffer present and removed or isolated, with a noise floor and expected UCF amplitude.
2. Length series on the wires to separate contact from channel resistance, and identical processing of all segments.
3. Recomputed densities and a Poisson-Schroedinger subband model; rotation to 90 degrees.
4. Refit WL and UCF with stated formulas, amplitudes, thermal length and errors.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: Three-dimensional origin of the quantization | established in part |
| D-02: SdH persists under lateral confinement | established in part |
| E-05: Buffer conduction, not dephasing, hides UCF | not established |
| F-02: Fluctuations identified as UCF | established |
| F-05: Reduced buffer conduction enables UCF | not established |
| G-08: Coherence lengths of 100-200 nm | established |
| G-09: WL and UCF consistent | established in part |
| H-01: WL shows coherence in all structures | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cited basis for multichannel decoherence | 1 | Unsupported | Cosmetic | Medium |
| A-02 | Gamma-L separation in the 12-14 at.% layers | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Direct gap of the 8.5 at.% layer | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Vacancy acceptors as the Sn-dependent cause | 2 | Unsupported | Minor | Medium |
| A-05 | Crystal quality from TEM | 1 | Partially Supported | Minor | High |
| A-06 | Prior-work transport parameters | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Resistances unchanged by thinning | 1 | Unsupported | Minor | High |
| B-02 | SdH persists after thinning | 2 | Supported | none | Medium |
| B-03 | Gamma density from the 24.8 T frequency | 2 | Contradicted | Minor | High |
| B-04 | Effective mass unchanged and below L | 2 | Partially Supported | Minor | Medium |
| B-05 | Quantum scattering time and mobility | 1 | Contradicted | Minor | High |
| B-06 | Second wafer shows the same | 1 | Supported | none | Medium |
| B-07 | Two-channel Hall analysis | 1 | Partially Supported | Minor | Medium |
| B-08 | Longer coherence length after thinning | 2 | Partially Supported | Minor | Medium |
| C-01 | Extrema and frequency against angle | 2 | Partially Supported | Minor | Medium |
| C-02 | Not an interface-confined 2D channel | 2 | Supported | none | Medium |
| C-03 | Three-dimensional origin of the quantization | 2 | Partially Supported | Major | Medium |
| D-01 | Nanowire oscillations are SdH, not UCF | 2 | Partially Supported | Major | Medium |
| D-02 | SdH persists under lateral confinement | 2 | Partially Supported | Major | Medium |
| D-03 | Nanowire Gamma density | 2 | Contradicted | Minor | High |
| D-04 | Nanowire scattering time and mobility | 2 | Unsupported | Major | Medium |
| D-05 | Nanowire coherence length from HLN | 2 | Unsupported | Major | Medium |
| D-06 | One-dimensional fit and crossover | 2 | Unsupported | Minor | Medium |
| D-07 | Reproducibility across spacings and widths | 2 | Contradicted | Major | High |
| E-01 | Buffer conduction rises with Sn | 1 | Supported | none | Medium |
| E-02 | Mass rise is not lateral confinement | 1 | Partially Supported | Minor | Medium |
| E-03 | Buffer damping explains the apparent mass | 2 | Unsupported | Major | Medium |
| E-04 | Why the buffer would hide UCF | 2 | Partially Supported | Minor | Medium |
| E-05 | Buffer conduction, not dephasing, hides UCF | 2 | Unsupported | Critical | Medium |
| F-01 | Lower buffer conduction at 8.5 at.% | 1 | Supported | none | High |
| F-02 | Fluctuations identified as UCF | 2 | Supported | none | Medium |
| F-03 | Single electron channel in the 8.5 at.% device | 1 | Partially Supported | Minor | Medium |
| F-04 | Why the mobility is low | 1 | Partially Supported | Minor | Medium |
| F-05 | Reduced buffer conduction enables UCF | 2 | Unsupported | Critical | Medium |
| G-01 | Choice of the 2D weak-localization formula | 1 | Supported | none | Medium |
| G-02 | WL coherence length and e-e dephasing | 2 | Partially Supported | Minor | Medium |
| G-03 | UCF coherence length | 2 | Partially Supported | Minor | Medium |
| G-04 | Why UCF and WL lengths differ | 2 | Unsupported | Minor | Medium |
| G-05 | Autocorrelation method agrees | 1 | Partially Supported | Minor | High |
| G-06 | Electron-phonon contribution | 2 | Unsupported | Minor | Medium |
| G-07 | Second device reproduces | 1 | Partially Supported | Minor | High |
| G-08 | Coherence lengths of 100-200 nm | 2 | Supported | none | Medium |
| G-09 | WL and UCF consistent | 2 | Partially Supported | Major | High |
| G-10 | Comparable to other mesoscopic systems | 1 | Cannot Evaluate | Minor | Low |
| H-01 | WL shows coherence in all structures | 1 | Supported | none | High |
| H-02 | Accessibility depends on isolating the channel | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Büttiker, Scattering theory of current and intensity noise correlations in conductors and wave guides, Phys. Rev. B 46, 12485 (1992) | abstract | confirmed |
| C-002 | Martin and Landauer, Wave-packet approach to noise in multichannel mesoscopic systems, Phys. Rev. B 45, 1742 (1992) | abstract | confirmed |
| C-005 | Wirths et al., Lasing in direct-bandgap GeSn alloy grown on Si, Nature Photonics 9, 88 (2015) | metadata | unverified |
| C-006 | Elbaz et al., Ultra-low-threshold continuous-wave and pulsed lasing in tensile-strained GeSn alloys, Nature Photonics 14, 375 (2020) | full_text (preprint) | confirmed |
| C-014 | Blömers et al., Electronic phase coherence in InAs nanowires, Nano Lett. 11, 3550 (2011) | abstract | confirmed |
| C-018 | Kaul et al., Phase-coherent transport in GeSn alloys on Si, Adv. Electron. Mater., 2400565 (2024) | abstract | confirmed |
| C-019 | Assali et al., Vacancy complexes in nonequilibrium germanium-tin semiconductors, Appl. Phys. Lett. 114, 251907 (2019) | full_text | confirmed |
| C-025 | Zhao et al., Quantum oscillations of robust topological surface states up to 50 K in thick bulk-insulating topological insulator, npj Quantum Materials 4, 56 (2019) | abstract | confirmed |
| C-026 | Pan et al., Three-dimensional anisotropic magnetoresistance in the Dirac node-line material ZrSiSe, Sci. Rep. 8, 9340 (2018) | full_text | confirmed |
| C-027 | Zhao et al., Anisotropic Fermi surface and quantum limit transport in high mobility three-dimensional Dirac semimetal Cd3As2, Phys. Rev. X 5, 031037 (2015) | full_text | confirmed |
| C-028 | Lee and Stone, Universal conductance fluctuations in metals, Phys. Rev. Lett. 55, 1622 (1985) | abstract | confirmed |
| C-029 | Lee, Stone and Fukuyama, Universal conductance fluctuations in metals: effects of finite temperature, interactions, and magnetic field, Phys. Rev. B 35, 1039 (1987) | abstract | confirmed |
| C-030 | Beenakker and van Houten, Flux-cancellation effect on narrow-channel magnetoresistance fluctuations, Phys. Rev. B 37, 6544 (1988) | metadata | unverified |
| C-031 | Beenakker and van Houten, Quantum transport in semiconductor nanostructures, Solid State Physics 44, 1 (1991) | full_text | confirmed |
| C-033 | Tanaka et al., Quantum-confinement effects on conduction band structure of rectangular cross-sectional GaAs nanowires, J. Appl. Phys. 115, 053713 (2014) | abstract | confirmed |
| C-034 | Heremans et al., Transport properties of antimony nanowires, Phys. Rev. B 63, 085406 (2001) | abstract | confirmed |
| C-035 | Ford et al., Diameter-dependent electron mobility of InAs nanowires, Nano Lett. 9, 360 (2009) | abstract | confirmed |
| C-036 | Li et al., Two-dimensional universal conductance fluctuations and the electron-phonon interaction of surface states in Bi2Te2Se microflakes, Sci. Rep. 2, 595 (2012) | abstract | confirmed |
| C-037 | Altshuler, Aronov and Khmelnitsky, Effects of electron-electron collisions with small energy transfers on quantum localisation, J. Phys. C 15, 7367 (1982) | metadata | unverified |
| C-038 | Yang et al., Universal conductance fluctuations in indium tin oxide nanowires, Phys. Rev. B 85, 085423 (2012) | full_text | confirmed |
| C-039 | Alagha et al., Universal conductance fluctuations and localization effects in InN nanowires connected in parallel, J. Appl. Phys. 108, 113704 (2010) | abstract | confirmed |
| C-040 | Chuang et al., Weak localization and universal conductance fluctuations in multi-layer graphene, Current Applied Physics 14, 108 (2014) | metadata | unverified |
| C-042 | Shamim et al., Dephasing rates for weak localization and universal conductance fluctuations in two dimensional Si:P and Ge:P delta-layers, Sci. Rep. 7, 46670 (2017) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs 5 and 18 were not readable in full: repository hosts are blocked by the session's network policy. Comparisons with their values are unchecked.
- Several other sources were read as abstracts only, and four only as records (C-005, C-030, C-037, C-040); what rests on them is unverified: the 80-100 meV source (A-02), the fluctuation theory of ref 30 (part of F-02's literature note), the dephasing theory of ref 37 (G-02) and the graphene comparison (G-10). No Critical or Major finding rests on them.
- Numbers read from figures carry reading errors of a few percent (more on log axes); no raw data are available.
- The circuit and scaling estimates (shunt factor, expected fluctuation amplitude, series-parallel UCF formula) are the review's own and are order-of-magnitude.
- No person has checked this review.
