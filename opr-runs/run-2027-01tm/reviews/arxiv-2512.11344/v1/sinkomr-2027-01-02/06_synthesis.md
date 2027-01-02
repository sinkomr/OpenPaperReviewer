# Review of "Altermagnetic bulk and topological surface magnetizations for CrSb single crystals"

| | |
|---|---|
| Paper | arXiv:2512.11344, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the magnetization of CrSb crystals against field and angle and concludes that several magnetic phases are present: an altermagnetic bulk and topological surface states that make the high-field slope negative and cause a low-field hysteresis. The raw observations are largely as shown: a twofold angle dependence, linear high-field branches, and a sign change with angle for the 1.39 mg mounting. The interpretation is not established. The paper does not separate the sample signal (tens of µemu) from the holder, grease and instrument. The paper's own zero-field curves show a constant offset that does not rotate with the sample. One holder reading by the same group on the same magnetometer model, for a larger mounting, exceeds the whole CrSb signal; other data of theirs suggest a much smaller one. A sign change with angle also does not require a second magnetic phase.

**In plain language.** The authors see a very weak magnetic signal that is sometimes negative, and attribute the negative part to special electrons on the crystal surface. The same negative signal could come from the glue and holder that carry the crystal, and the paper shows no measurement that rules this out. The surface explanation was not tested, and a rough estimate says it is far too weak.

## 2. What the paper establishes

- The crystals show the CrSb structure by powder XRD (A-01, in part).
- The angle dependence is dominated by a twofold term, resolved well above the noise (A-03, B-01). It can be read as field-induced bulk anisotropy of about the size published CrSb crystals show (D-03, in part).
- M(H) has linear high-field branches and a small low-field hysteretic step (B-07); for the 1.39 mg mounting both slopes rise together from 100 to 180 K (B-10), and the mean of M(α) rises at nearly constant amplitude (B-06).
- A sub-µemu remanence turns with the sample and fades with temperature (B-11). Its sign indicates it is antiparallel to the magnetizing field.
- A second crystal shows the same kind of angle dependence and loops (B-15).
- Two Hall configurations of one flake give traces of opposite slope (C-01).
- The cited background on CrSb's structure, band splitting and surface Fermi arcs holds (E-01, E-02, E-05).

Done well: as-grown crystals with no substrate, a stated magnetic history, full loops in two mount positions, and vector figures from which the traces can be re-read exactly.

## 3. Main problems

Numbers marked "extracted" in this review were read from the vector paths of the paper's figures.

### 3.1 Critical

#### I-1: The mount background is not shown, and the available evidence on its size conflicts (A-02)

The text states that holder plus grease is below 10% of the CrSb signal and cites ref. 37. The preprint of ref. 37 has no such measurement; it says the grease response is "negligible" for GeTe [C-002]. A preprint by the same group on the same magnetometer model reports −100 µemu at 10 kOe for holder plus grease without a sample, for a 5.04 mg MnTe mounting [C-003]. If all of it scales with sample mass (an assumption), a 1.39 mg mounting would give about −41 µemu at 15 kOe, against a CrSb signal of about ±35 µemu. In the authors' favour, the smallest GeTe flake (0.82 mg) reads only about −8 µemu at 10 kOe including its mount [C-002], which would limit a similar mount to about 12 µemu at 15 kOe. The actual background of the CrSb mountings is unknown. An empty-mount measurement would settle it.

#### I-2: A sign change with angle does not show several magnetic phases (D-01, D-02)

The argument is that one phase cannot give positive slope at some angles and negative at others. It can: the principal susceptibilities of a single material are sums of diamagnetic and anisotropic paramagnetic terms and may differ in sign, and any mount background adds a further isotropic term. Published CrSb crystals have positive χ in both directions [C-005][C-006], so bulk CrSb alone does not give the negative values: 1.39 mg at 15 kOe should read between about +5 and +73 µemu, while the minima at 100 K are near −34 µemu after removing the offset. That gap of about 40 µemu is the size of the background estimated from the MnTe reading in I-1; the smaller value suggested by the GeTe data would not close it, and then a further negative contribution would be needed. The paper does not decide between the two. The 2.75 mg crystal (+21 to +84 µemu) is compatible with ordinary CrSb.

#### I-3: The surface-state attribution has no test and fails an order-of-magnitude estimate (D-04, D-05, D-06, D-07, D-08, E-04)

No measurement isolates a surface contribution, and no calculation is given. Refs. 40–42 do not report a diamagnetic response of topological surface states [C-011][C-012][C-013]. Estimate (this review): for about 2×10⁻⁶ m² of surface at 1.5 T, two-dimensional Landau diamagnetism gives about 2×10⁻¹² emu, and a Dirac band tuned to its node about 2×10⁻¹⁰ emu per cone at 100 K; the term to be explained is about 3×10⁻⁵ emu. Two crystals cannot show surface scaling, and a surface moment should grow, not vanish, on the larger one. Orientation independence is equally what a mount background gives. The low-field step does not grow with crystal size. An inverted loop of similar size appears in the group's data on diamagnetic GeTe, where it grows with flake mass and which its authors attribute to GeTe surface states [C-002].

### 3.2 Major

#### I-4: The anisotropy is not shown to be altermagnetic spin compensation (D-03)

A modulation proportional to field, with a twofold period, is ordinary susceptibility anisotropy of a collinear antiferromagnet, and its size fits published CrSb crystals [C-005][C-006]. In that sense the induced bulk moment is larger at maxima than at minima. Exact compensation at the minima is not shown (they are negative in one mounting and positive in the other), the CrSb magnetic point group does not allow a net ferromagnetic moment [C-005], and neutron data find a compensated structure [C-007]. The crystal orientation is not given, so minima cannot be assigned to any crystal direction.

#### I-5: Several statements are broader than the figures (B-03, B-08, B-09)

- M(α) oscillates about zero only near 100 K. The means are −20, −6, +18 and +30 µemu at 80, 100, 150 and 180 K, and the 2.75 mg crystal is positive at every angle at 100 K.
- The high-field slope is negative at minima only for the 1.39 mg crystal near 100 K; at 180 K it is +0.75 µemu/kOe, and for 2.75 mg +1.9 and +0.4.
- The low-field slope is not "always" negative: the maximum-angle curves rise through the hysteresis region at 180 K (+1.4) and for the larger crystal (+3.3, +1.9 µemu/kOe), visible in Fig. 5b.

#### I-6: The loops' origin and the temperature dependence are not tied to the sample (B-12, B-16)

Opposite temperature trends in two mountings do not separate sample from mount, and bulk CrSb χ changes by only about 5% from 100 to 180 K [C-006]. The loop step is not shown to be ferromagnetic order in the sample.

#### I-7: The Hall traces do not confirm a magnetization sign change (C-02)

The antisymmetric in-plane Hall resistance does not change under a rotation of the current in the plane. A sign reversal on a 20° turn points to inhomogeneity, contact mixing or a wiring or field difference. The data are at 1.2 K on an undocumented flake, and CrSb's symmetry does not allow a spontaneous anomalous Hall effect [C-005].

## 4. Minor and cosmetic points

- XRD shows the phase, not the stoichiometry (A-01).
- A hexagonal crystal in the linear regime cannot show π/3 periodicity, so its absence is expected (B-02).
- The crystal orientation is not given for either mounting (B-04).
- The 100 K curve of Fig. 3a (captioned top mount) is the same trace as Fig. 2a (captioned side mount); they differ by under 0.2 µemu rms against about 1.5 µemu noise (B-05).

![Overlay of the Fig. 2a, Fig. 3a (100 K) and Fig. 2d traces with their differences](figures/fig3a_vs_fig2a.png)

*What to look at: the red line follows the grey one point for point (difference near zero), unlike the separate top-mount sweep in blue. Redrawn from the vector data of Figs. 2a, 2d and 3a of Orlova et al., arXiv:2512.11344v1; overlaid and differenced for this review.*

- Most of the negative low-field level is an offset (B-13). Every zero-field angle sweep, for both crystals and both temperatures, is centred at −3.4 to −3.5 µemu, and the loops are displaced by about −2.7 µemu on average. A moment fixed in the sample averages to zero over a full turn. After removing the offset, a residual of about −1 µemu at 180 K remains at 0.8–1 kOe for the 1.39 mg minima (Fig. 4d), and none for the 2.75 mg crystal at 100 K (Fig. 5d).
- The Fig. 5 caption says minima are always negative; they are positive at high field (B-14).
- The (100)-surface ARPES result belongs to ref. 35, not ref. 34 (E-03).

## 6. References

Supports: refs. 26 and 35. In part: ref. 34 (surface), ref. 21 (MnTe symmetry differs). Do not support the use made of them: ref. 37 (holder control, preprint version), refs. 40–42 (diamagnetic surface response). Ref. 20 supports the MnTe comparison, and its holder reading bears against the background claim here. Refs. 27, 28, 29 and the background references were not opened.

## 7. Methods

The angular modulation is measured with good resolution. The gaps are the missing empty-mount data, no offset correction, unknown crystal orientation, no absolute comparison with published CrSb, an undocumented Hall device, two crystals for a size argument, and no data statement.

## 8. What would settle the open questions

The first three are the smallest set that addresses the Critical findings.

1. Empty mount with the same grease mass: M(H) to ±15 kOe and M(α) at 80–180 K, in µemu, and background-subtracted data for both crystals.
2. Remount the same crystal, and repeat on an independent magnetometer (SQUID).
3. Orient the crystals and compare χ∥ and χ⊥ in emu/mol with published values.
4. If a negative term survives: measure it against surface area on five or more pieces of one crystal.
5. Zero-field offset and magnet remanent field calibration.
6. Antisymmetrized, reciprocity-checked Hall data on a documented device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: M(α) oscillates about zero with sign change | established in part |
| B-07: non-linear loops with linear high-field branches | established |
| B-08: high-field slope follows M(α), negative at minima | established in part |
| D-02: several magnetic phases in CrSb | not established |
| D-03: minima are full compensation, maxima uncompensated spins | established in part |
| D-04: topological surface states cause the negative slope | not established |
| D-05: surface spin polarization causes the hysteresis | not established |
| D-06: bulk and surface magnetizations demonstrated | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase and composition | 1 | Partially Supported | Minor | High |
| A-02 | Holder and grease background | 2 | Unsupported | Critical | High |
| A-03 | Resolution of the angle dependence | 1 | Supported | none | High |
| B-01 | π periodicity | 1 | Supported | none | High |
| B-02 | Expectation of π/3 periodicity | 1 | Contradicted | Minor | High |
| B-03 | Oscillation about zero with sign change | 2 | Partially Supported | Major | High |
| B-04 | Reproduced for the top mount | 2 | Partially Supported | Minor | Medium |
| B-05 | Mount of the Fig. 3a curves | 1 | Contradicted | Minor | High |
| B-06 | Temperature shift at nearly constant amplitude | 2 | Supported | none | High |
| B-07 | Loop shape | 1 | Supported | none | High |
| B-08 | Slope sign follows M(α) | 2 | Partially Supported | Major | High |
| B-09 | Negative slope in the hysteresis region | 2 | Contradicted | Major | High |
| B-10 | High-field slopes at 180 K | 1 | Supported | none | High |
| B-11 | Rotating remanence | 2 | Supported | none | High |
| B-12 | Ferromagnetic-like ordering in the sample | 2 | Unsupported | Major | Medium |
| B-13 | Negative magnetization in low fields | 2 | Partially Supported | Minor | High |
| B-14 | Minima always negative for the larger crystal | 1 | Contradicted | Minor | High |
| B-15 | Second crystal | 2 | Supported | none | High |
| B-16 | Temperature dependence belongs to the sample | 2 | Unsupported | Major | High |
| C-01 | Hall loops and slope reversal | 2 | Supported | none | Medium |
| C-02 | Hall data as independent confirmation | 2 | Unsupported | Major | High |
| D-01 | Sign change needs more than one phase | 3 | Unsupported | Critical | High |
| D-02 | Several magnetic phases | 3 | Unsupported | Critical | Medium |
| D-03 | Minima as full compensation | 3 | Partially Supported | Major | Medium |
| D-04 | Surface states cause the negative slope | 3 | Unsupported | Critical | High |
| D-05 | Surface spin polarization causes the hysteresis | 3 | Unsupported | Critical | High |
| D-06 | Both magnetizations demonstrated | 3 | Unsupported | Critical | High |
| D-07 | Stronger effect in the smaller sample | 2 | Unsupported | Major | High |
| D-08 | Orientation independence points to the surface | 2 | Unsupported | Major | High |
| E-01 | Topological surface states in CrSb | 1 | Supported | none | High |
| E-02 | Size of altermagnetic splitting | 1 | Supported | none | High |
| E-03 | Which work measured the (100) surface | 1 | Partially Supported | Cosmetic | Medium |
| E-04 | Surface states give diamagnetism | 3 | Unsupported | Major | High |
| E-05 | Crystal and magnetic structure | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-002 | A. A. Avakyants, N. N. Orlova, A. V. Timonina, N. N. Kolesnikov, E. V. Deviatov, Surface Spin Polarization in the Magnetic Response of GeTe Rashba Ferroelectric, JETP Letters 119, 625 (2024) | full_text | confirmed |
| C-003 | N. N. Orlova, A. A. Avakyants, A. V. Timonina, N. N. Kolesnikov, E. V. Deviatov, Crossover from relativistic to non-relativistic net magnetization for MnTe altermagnet candidate, JETP Letters 120, 360 (2024) | full_text | confirmed |
| C-004 | N. N. Orlova, V. D. Esin, A. V. Timonina, N. N. Kolesnikov, E. V. Deviatov, Magnetization symmetry for the altermagnetic candidate MnTe, Physical Review B 111, 224414 (2025) | full_text | confirmed |
| C-005 | T. Urata, W. Hattori, H. Ikuta, High mobility charge transport in a multicarrier altermagnet CrSb (2024) | full_text | confirmed |
| C-006 | S. Paul, A. Ikeda, G. Mattoni, S. Yonezawa, C. Sow, Thermodynamic and transport properties of high-quality single crystals of the altermagnet CrSb (2026) | full_text | confirmed |
| C-007 | S. N. Thadathil et al., Electrical and thermal magnetotransport in altermagnetic CrSb (2026) | full_text | confirmed |
| C-008 | Cong Li et al., Topological Weyl altermagnetism in CrSb, Communications Physics 8, 311 (2025) | full_text | confirmed |
| C-009 | Wenlong Lu et al., Signature of Topological Surface Bands in Altermagnetic Weyl Semimetal CrSb, Nano Letters 25, 7343 (2025) | full_text | confirmed |
| C-010 | G. Yang et al., Three-dimensional mapping of the altermagnetic spin splitting in CrSb, Nature Communications 16, 1442 (2025) | full_text | confirmed |
| C-011 | Junren Shi, G. Vignale, Di Xiao, Qian Niu, Quantum Theory of Orbital Magnetization and Its Generalization to Interacting Systems, Physical Review Letters 99, 197202 (2007) | full_text | confirmed |
| C-012 | Di Xiao, Ming-Che Chang, Qian Niu, Berry Phase Effects on Electronic Properties, Reviews of Modern Physics 82, 1959 (2010) | full_text | confirmed |
| C-013 | L. E. Golub, Edge spin galvanic effect in altermagnets (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or supplement exists; values were extracted from the figure vectors, with about 0.5 µemu calibration uncertainty.
- The actual holder and grease signal of these mountings is unknown; the estimate in I-1 rests on an assumed scaling with sample mass and on a different mounting.
- Published versions of the cited works were not opened; preprints were read. Refs. 27–29 and background references were not opened.
- The CrSb susceptibilities come from preprints, read partly from plots; one of them (Paul et al.) shows magnetization and susceptibility panels that differ by a factor of about 2.7 at 100 K, so a range is used.
- The estimate for surface-state diamagnetism uses a smooth geometric area and the CrSb density 7.11 g/cm³ from general knowledge.
