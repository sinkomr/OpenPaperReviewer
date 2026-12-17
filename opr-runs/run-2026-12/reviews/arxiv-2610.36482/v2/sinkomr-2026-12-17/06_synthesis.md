# Review of "Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties"

| | |
|---|---|
| Paper | arXiv:2610.36482, version v2 (2 Nov 2026) |
| Notices on the paper | none found on the arXiv landing page (opened 2026-12-17) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial: 7 sources opened (C-001 to C-007); 6 sources known by their record only (C-008 to C-013) and left unverified; see Appendix B |
| Verification (Phase 7) | done by a separate agent that had the files and not the reasoning behind them (Sonnet 5.5, claude-sonnet-5-5, effort: high); log in 07_verification.md |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Two limits of the material come first. In v2, the plot of the critical current against field, the H-T phase diagram of Cu20wt%Nb and all SEM images are replaced by "Ref. [XX]" or by captions that point to a fuel-cell paper; they are present in v1 of the same preprint, which this review used for those items and marks as "v1". Most outside references (the theory of Ref. [23], the books and the Cu-Nb microstructure paper) could not be opened; the sources that were opened are listed in Appendix B.

## 1. Summary

The paper reports magnetization, ac susceptibility, resistance and critical-current data for Cu-Nb alloys (nominally 10 and 20 wt% Nb) and concludes that Nb grains form a three-dimensional array of Josephson junctions in Cu whose critical current oscillates with a period of 24 Oe because of quantum interference. What holds: two-step magnetization curves, a resistive transition with zero resistance below about 6.6 K, and a critical current of order 0.1-0.2 A that falls with field at 2 K and 4 K. What does not: the oscillation is a few-point structure at the scale of the scatter, shown without repeats and absent from v2; the loop area behind it is compared with microstructure numbers that contradict one another; the model fit is adjusted and off the data in v1; and no measurement distinguishes Josephson links through copper from a connected niobium network or the niobium surface film that the paper itself describes. The single most important reason is the last: the paper has no measurement that tells Josephson links through copper from a connected Nb path. Coupling through about 1 μm of Cu is also weak at these temperatures (by a factor between about 10⁻² and 10⁻¹⁰, depending on a Cu purity the paper does not state), and a Cu-Nb study opened in this run attributes superconductivity at these concentrations to continuous Nb paths.

**In plain language.** The authors cooled small pieces of copper containing niobium and saw two stages of superconductivity, which is common in samples made of many grains. They then say that the supercurrent at different magnetic fields wiggles with a regular period, like light in an interference experiment, and that this proves the niobium grains are linked by tiny Josephson junctions through the copper. The wiggle is small, based on a few data points, and missing from the posted version; the claimed junctions are about a micrometre apart, a long way for copper to link them at these temperatures. The measurements do show a superconducting material with a strong, field-dependent current, but not what carries that current.

## 2. What the paper establishes

- **B-01:** the dc magnetization of Cu10wt%Nb has a high-temperature onset near 7.5 K and a lower step at 6.5-7.0 K that moves down with field (Figs. 1-2).
- **C-02:** the normal-state resistance of the Cu20wt%Nb strip is 1.56 × 10⁻⁴ Ω, and the resistance falls to zero within about 3 × 10⁻⁷ Ω below about 6.6 K at low field (Figs. 14-15). The zero-field resistive transition starts near 8.0-8.2 K.
- In narrower forms: **B-02** (the lower step of the magnetization moves down with field in both compositions; transport shows one broadened transition); **E-01** (at 2 K and 4 K the critical current of Cu20wt%Nb is largest at zero field and falls to a tenth by 200 Oe in Figs. 16, 18 and v1 Fig. 26); **B-06** (features of the M(H) loops near 0.1, 0.2 and 0.4 kOe and closure near 15 kOe, to within tens of Oe); **A-03** (Nb particles of sub-micrometre to several micrometres); **F-01** (a lower collective step exists).
- Practices done well: ZFC and FCC curves are shown; resistance was taken at three field orientations (C-01); the raw V(I) curves behind Ic are shown, which allows the checks of this review; a Hall sensor was used to check the field at the sample (C-06); the paper states the coarse field step of M(T) and the absence of a χ″ maximum (p. 12, p. 27), and describes the Nb surface film that forms in RF melting (A-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The critical-current oscillation is not established and its interference attribution is untested (E-02, E-03, E-04, E-06)

The headline observation is "small oscillations of period ΔH ≈ 24 Oe". In v2 no data are shown for it (Eq. 56 and "figure26" on pp. 29-32). In v1 Fig. 26 (Ic/Ic0 at 4 K, 5 Oe steps) the structure beyond 55 Oe is a set of maxima near 65, 85-90, 110 and 135 Oe, of amplitude 0.04-0.08 Ic0, against point scatter of 0.02-0.03 Ic0, each resting on one or two points, with an abrupt fall from 0.29 to 0.02 between 50 and 55 Oe, no error bars, repeat or reverse sweep, and the 24 Oe spacing drawn as guide lines. The criterion (10⁻⁷ V) is about five times the noise of Fig. 18, the field calibration was done at nominal zero field with the field history before it not stated, and remnant fields up to 25 Oe have been reported for such magnets (C-006). Periodic structure in granular samples also arises from flux entry and geometry (C-007). The attribution (E-03) rests on a loop area Φ0/ΔH = 8.6 × 10⁻⁹ cm² (a circle of diameter 1.05 μm) said to agree with an SEM spacing of 1.20 μm (E-06); these are different quantities, 14-18 Oe would follow from the SEM number, the SEM numbers of p. 6 are inconsistent (I-5) and the v1 images show spacings of 5-15 μm, which would give a period near 0.1-1 Oe. The mechanism for the loss of oscillations at higher field (E-04) is asserted and the structure fades into the scatter at the same fields. What would resolve it: Ic(H) on a 1-2 Oe grid in both sweep directions, repeated across runs and cooldowns, with error bars, a spectrum, and the period measured against temperature and against spacing.

#### I-2: The effective-medium description is adjusted, off the data in v1, and not shown in v2 (E-05, E-07)

The abstract says the results are "described by an effective-medium theory"; p. 29 says "without any change or mathematical adjustment". The fit has a prefactor of 0.82, H1 taken from one M(H) curve (15 Oe at 4 K, against 99.93 Oe at 2 K in the abstract, a difference that the usual temperature law explains only in part), ζ, R/λ_c with R half the strip width and λ_j = 600 μm, and an exponent changed from 1/2 to 2 to enlarge the oscillations (Eq. 55). In v1 Fig. 26 both curves lie below the data near 40 Oe and neither reproduces the drop between 50 and 55 Oe, and the dotted (exponent 2) curve lies 0.05-0.12 above the data from 60 to 200 Oe, which is not "excellent agreement". Ref. [23] was not accessible. What would resolve it: the fit with the exponent of the theory, independent parameters, uncertainties and residuals.

#### I-3: No evidence of Josephson junctions through copper; a connected Nb network or surface film is not excluded (F-02, F-01, A-07)

The paper shows no junction-specific measurement (no Shapiro steps, no SNS-type Ic(T), no reproducible interference). The two-step magnetization curve is generic to granular and inhomogeneous superconductors, and the intergranular step is identified by its dependence on ac amplitude and frequency (C-003), which was not measured. Coupling through the stated 1.2 μm of Cu is weak at 4 K: in the diffusive Cu of the Nb-Cu-Nb weak links of C-004 (measured D ≈ 0.01 m²/s; supercurrent measured only below about 0.8 K, with Thouless energies of 2-9 μeV against kBT = 345 μeV at 4 K) the normal-metal length is about 55 nm and exp(-L/ξ_N) is of order 10⁻¹⁰, and in clean Cu the length would be about 0.5 μm and the factor of order 10⁻¹-10⁻² (both my estimates; the paper states no Cu mean free path, so the length argument is a flag, not a refutation); the paper calls the superconductivity induced in Cu "very weak" (p. 25) and reports 0.1-0.2 A in a strip of 0.002 cm². A study of Cu-rich Nb alloys that the paper cites ([24]; abstract opened, C-005) reports superconductivity from continuous Nb chains by percolation, a critical concentration of 10-12 wt% Nb, and little proximity contribution. The paper's own Nb surface film (the "cocoon effect", pp. 4-5, 9), asserted to be decisive and not tested (the paper does not say whether any of it remained on the measured strips), is another possible connected path. The strongest reading is that the samples carry current through a superconducting Nb path whose nature is not known. What would resolve it: microwave-induced steps, Ic(T) against an SNS expression, serial sectioning or tomography for Nb-Nb contacts, and transport before and after removing the outer layer.

#### I-4: The title promises quantum fluctuations; none are studied (F-03)

No charging energy, E_J/E_C, phase-slip behaviour or quantum-regime resistance is measured or analysed; E_J is set equal to k_BT (D-07) and the paper says Coulomb effects matter only for very small grains (pp. 25-26), which its grains are not. The term should be removed or supported by a measurement.

### 3.2 Major

#### I-5: The microstructure is not nanometric and the numbers contradict one another (A-03, A-04, A-02)

D_m > 2.2 μm, d_m 1.2 μm and ρ 1.785 μm⁻² (p. 6) cannot all hold (that density gives a centre spacing of 0.75 μm and a coverage of about 680 % at 2.2 μm); the conclusion reports 1.0475 μm, which is the loop-derived size (A-05). v1 images show grains of 3-7 μm at spacings of 5-15 μm with clustering, so "nanometric" and "very good regularity" are not supported. What would resolve it: calibrated size and spacing histograms of the measured strips.

#### I-6: The double transition is not shown in transport or with current, and the intergranular nature is not tested (B-02, B-07)

Resistance shows one broadened transition and the authors say it was not taken to show a double one (p. 20); no transition temperature versus current is shown; the regime assignments of the M(H) loops are labels. What would resolve it: R(T) at several currents, χ(T) at several ac amplitudes and frequencies, M(H) at several sweep rates.

#### I-7: The characteristic fields are quoted to five figures for an unclear sample (B-06)

The M(H) features are read to tens of Oe, no definition or uncertainty is given, the values are assigned to Cu20wt%Nb in the text and to Cu10wt%Nb in the caption of Fig. 12, the Cu10wt%Nb loop at 3 K gives Hc1J = 3.61 Oe against 99.93 Oe at 2 K, and Hc2 = 15 kOe is three to five times the 3-5 kOe reported for pure Nb (C-002) without comment. What would resolve it: loop data with a field step of about 5 Oe, defined and bounded fields, and one named sample.

#### I-8: Two 4 K datasets of one sample disagree, and Ic(H,T) is shown at two temperatures only (E-01)

In Fig. 17 the curves for 1.9-20 Oe superpose with the voltage onset near 40 mA; in Fig. 18 Ic falls from about 0.16 A to 0.095 A over 0-16 Oe, and the 22 Oe curve crosses the criterion near 0.25 A. What would resolve it: the Ic(H) plot at several temperatures from one cooldown, with the V(I) curves.

## 4. Minor and cosmetic points

- A-01: the cooling rate is a spatial-gradient formula with unshown algebra.
- A-05: the conclusion reports an inferred junction size as a grain size.
- A-06: anneal time of 1-2 h in Sec. II.I and 48 h in the Conclusion, above the Cu melting point; "ideal dispersion" is not shown.
- A-08: the Tc suppression by dissolved Cu is asserted; the "± 2.02 K" on Tc of pure Nb, cited to [1], is unexplained.
- A-09: "completely reproducible" with two samples reported out of more than 50.
- B-03: χ′ does not decrease monotonically with field (Figs. 3-6) and is not normalized to -1. B-04: Tc(0) = 8.2 K is a resistive onset, 0.6-0.9 K above the magnetic ones. B-05: the Tc(H) label of the χ curves moves 0.33 K for 4 Oe. B-08: "second order exactly in HC2 = 1.5 T" is not tested.
- C-01: the 90° curves differ by 20-35 % at fixed field. C-03: ρ ≈ 10⁻²⁴ Ω·cm is a literature value in an equation with an arithmetic and geometry error; the data bound ρ at about 10⁻⁹ Ω·cm. C-04: the cubic-temperature explanation does not address a 15-order gap; Eq. 25 is a small-f limit used at f = 0.2. C-05: Jc of 406 A/cm² cannot be reproduced (about 85 A/cm² from Fig. 16 and Table 1). C-06: the Hall-sensor description stops at zero-field calibration. C-07: transport is shown to 10 kOe, not 90 kOe.
- D-01: "no impact whatsoever" of defects conflicts with the weak-link picture. D-02, D-03, D-04, D-05, D-06, D-07, D-08: ξ of 1220 Å is three times the ξ0 of Nb (C-001); the "21 Å" is 210-349 Å by the paper's numbers; 187.5 Å is not reproducible from Φ0/2πHc2 (148 Å); κ = 2.86 is four times that of clean Nb (C-001), not a "very small difference"; E_J uses the wrong transition temperatures and is set equal to k_BT.
- E-08: R/λ_c ≈ 1.5 "typical" without a source. E-09: Hc1J takes the values 15, 100 and about 300 Oe for one sample.
- F-04: "bulk Nb" fits loosely; F-05: "unprecedented" has no literature search.
- Presentation: the figure and equation references of the text do not match the figure numbers (for example "graphs 9,10,11 and 12" for Figs. 3-6), several equations are garbled, the unit of Eq. 61 reads "m" for cm, Ref. [22] is not cited, and the Supplementary Material section contains a note between co-authors (p. 34).

## 5. Concerns raised at intake

Not applicable: this was a standard review and no concerns were given.

## 6. References

- Opened and read (full text or abstract): none of the paper's references beyond the Crossref abstract of [24] (C-005, "Supports in part": consistent with the cooling-rate and microstructure statements, and its main finding of percolating Nb chains is not discussed).
- Records found and not read: [16] (an SSRN preprint record with a venue differing from the citation), [18] (a fuel-cell paper cited for the intrinsic Josephson effect and as the source of all SEM images), [34], [35] (cuprate papers cited for the double-transition interpretation; [34] is also cited for the exponential critical-state model, which by title is the subject of [46], record only, C-013), [47] (the surface-barrier paper cited as the Bean model). All "Could not access".
- Not reached: [1] (the number for Tc of Nb), [23] (the theory of the Ic(H) model), [36] (the book chapter behind several numbers).
- Cited incorrectly or incompletely: "Ref. [XX]" for missing figures, "Shown in Ref. [18]" for images, [16] with a truncated DOI, [22] listed and not cited.
- Relevant work not cited: C-001 and C-002 for the Nb parameters, C-003 for the amplitude dependence of the intergranular step, C-004 for proximity decay in Cu, C-006 for magnet remnant fields, C-007 for oscillations in granular niobium nitride.

## 7. Methods

Sound: the choice of complementary techniques (magnetization, ac susceptibility, resistance, V(I)), ZFC and FCC curves, three field orientations, raw V(I) curves shown, a Hall-sensor field check. Gaps: the composition and Nb connectivity of the measured strips; definitions and uncertainties of every transition temperature and field; the resistive criterion, tap spacing and heating; reproducibility; the model fit; and availability of the data and of the figures the text depends on. Details are in 05_methods.md.

## 8. What would settle the open questions

Smallest set that would resolve the Critical findings (marked *):

1. * Ic(H) on a fine grid in both sweep directions, repeated across runs and cooldowns, with error bars and a spectrum (I-1).
2. * Serial sectioning or tomography of the measured strips with EDS: do Nb grains touch, and what is the Nb surface film (I-3).
3. * Ic(T) fitted with an SNS expression and microwave-induced steps (I-3).
4. * A spacing and size histogram and a period measured against spacing (I-1, I-5).
5. The fit of the Ref. [23] model with independent parameters, residuals and the original exponent (I-2).
6. R(T) at several currents, χ(T) at several ac amplitudes and frequencies (I-6).
7. M(H) at a fine field step with defined, bounded characteristic fields on one named sample (I-7).
8. The reconciliation of Figs. 17 and 18 and Ic(H) at several temperatures (I-8).
9. The removal or support of the "quantum fluctuations" claim (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: nanometric Nb precipitates | established in part (micrometre-scale grains) |
| B-02: double transition in magnetization and transport depending on field and current | established in part (magnetization only) |
| B-06: Hc1, Hc2, Hc1J, Hc2J determined | established in part (features near these fields; precision and sample not established) |
| E-01: central maximum and long tail of Ic(H,T) | established in part (at 4 K and 2 K; inconsistent datasets) |
| E-02: oscillations of period 24 Oe | not established |
| E-03: quantum interference between coupled grains | not established |
| E-04: flux gradients destroy phase coherence | established in part (the structure fades; mechanism asserted) |
| E-05: effective-medium description | not established |
| F-01: lower transition is Josephson coupling through Cu | established in part (a collective lower step; nature untested) |
| F-02: 3D Josephson junction array in Cu | not established |
| F-03: quantum fluctuation properties | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cooling-rate estimate | 1 | Partially Supported | Minor | Medium |
| A-02 | Regular grain spacing | 2 | Unsupported | Major | Medium |
| A-03 | Nanometric Nb grains | 2 | Partially Supported | Major | High |
| A-04 | Microstructure numbers | 2 | Contradicted | Major | Medium |
| A-05 | Sizes restated in the conclusion | 1 | Contradicted | Minor | High |
| A-06 | Annealing and "ideal dispersion" | 2 | Unsupported | Minor | High |
| A-07 | The "cocoon effect" determines the properties | 2 | Partially Supported | Major | Medium |
| A-08 | Cu dissolved in Nb as the reason for Tc = 8.2 K | 1 | Unsupported | Minor | Medium |
| A-09 | Simple, reproducible route | 2 | Unsupported | Minor | High |
| B-01 | Two transitions in M(T) of Cu10wt%Nb | 1 | Supported | none | Medium |
| B-02 | Double transition in magnetization and transport, depending on field and current | 2 | Partially Supported | Major | High |
| B-03 | χ′ decreases with dc field | 1 | Contradicted | Minor | Medium |
| B-04 | Tc(0) = 8.2 K | 1 | Partially Supported | Minor | Medium |
| B-05 | The upper step is the intragranular response of Nb grains | 2 | Partially Supported | Minor | Medium |
| B-06 | Characteristic fields | 2 | Partially Supported | Major | Medium |
| B-07 | Fields delimit "exclusively granular" and "exclusively volumetric" regions | 2 | Unsupported | Major | Medium |
| B-08 | Second-order transition "exactly" at 1.5 T | 1 | Unsupported | Minor | Medium |
| C-01 | No granular anisotropy | 1 | Partially Supported | Minor | Medium |
| C-02 | Normal-state resistance | 1 | Supported | none | High |
| C-03 | Resistivity ≈ 10⁻²⁴ Ω·cm | 3 | Unsupported | Minor | High |
| C-04 | The mismatch is explained by a cubic temperature dependence | 1 | Unsupported | Minor | High |
| C-05 | Critical current density | 2 | Unsupported | Minor | Medium |
| C-06 | Hall-sensor calibration of the applied field | 1 | Partially Supported | Minor | Medium |
| C-07 | Measured fields up to 90 kOe | 1 | Partially Supported | Minor | High |
| D-01 | Defects have "no impact whatsoever" on superconductivity | 2 | Contradicted | Minor | High |
| D-02 | ξ ≈ 1220 Å | 1 | Contradicted | Minor | Medium |
| D-03 | ξ(TcJ) and the difference from pure Nb | 1 | Contradicted | Minor | High |
| D-04 | ξ(2 K) = 187.5 Å | 1 | Partially Supported | Minor | Medium |
| D-05 | ξJ(2 K) = 1248 Å | 2 | Unsupported | Minor | Medium |
| D-06 | Differences from pure Nb are "very small" | 2 | Contradicted | Minor | High |
| D-07 | Coupling energies E_J ≈ k_B TcJ | 2 | Contradicted | Minor | High |
| D-08 | λ0 = 535 Å | 1 | Partially Supported | Minor | Medium |
| E-01 | Central maximum and a long tail | 2 | Partially Supported | Major | Medium |
| E-02 | Oscillations of period ΔH ≈ 24 Oe | 3 | Unsupported | Critical | Medium |
| E-03 | Quantum interference between coupled grains | 3 | Unsupported | Critical | Medium |
| E-04 | Flux gradients destroy phase coherence | 2 | Partially Supported | Major | Medium |
| E-05 | Effective-medium theory describes the results | 3 | Unsupported | Critical | Medium |
| E-06 | Junction diameter "in excellent agreement" with SEM | 2 | Unsupported | Major | Medium |
| E-07 | Agreement of the exponent-2 curve | 2 | Unsupported | Major | Medium |
| E-08 | R/λ_c ≈ 1.5 is typical | 1 | Unsupported | Minor | Medium |
| E-09 | H1 = Hc1J = 15 Oe at 4 K | 2 | Unsupported | Minor | Medium |
| F-01 | The lower transition is Josephson coupling between grains through Cu | 3 | Partially Supported | Major | Medium |
| F-02 | A three-dimensional Josephson junction array in a Cu matrix | 3 | Unsupported | Critical | Medium |
| F-03 | Quantum fluctuation properties | 3 | Unsupported | Critical | High |
| F-04 | Bulk-Nb response combined with weakly coupled grains | 2 | Partially Supported | Minor | Medium |
| F-05 | Unprecedented result | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

Statuses are those of Phase 7 (07_verification.md and citations.json). Confirmed: opened in this run and supports the statement the review attaches to it. Corrected: the statement attached to it was wrong or too loose and has been fixed. Unverified: only the record was reached, or nothing.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McFadden et al., Niobium's intrinsic coherence length and penetration depth revisited, arXiv:2511.02913 | full_text | confirmed |
| C-002 | Prozorov, Zarea, Sauls, Niobium in clean limit: an intrinsic type-I superconductor, arXiv:2207.11829 | full_text | confirmed |
| C-003 | Bonsignore et al., Intergrain effects in the AC susceptibility of polycrystalline LaFeAsO0.94F0.06, arXiv:1005.3965 | full_text | confirmed |
| C-004 | Jabdaraghi et al., Low-temperature characterization of Nb-Cu-Nb weak links, arXiv:1510.04138 | full_text | corrected (the statement about the length scale of coupling through Cu was imprecise and has been fixed) |
| C-005 | Roberge and Fihey, Origin of superconductivity in copper niobium alloys, J. Appl. Phys. 48, 1327 (1977) (paper's Ref. [24]) | abstract | confirmed |
| C-006 | Bud'ko et al., Trapped flux in a small crystal of CaKFe4As4, arXiv:2405.08189 | full_text | confirmed |
| C-007 | Patel et al., Magnetoresistance oscillations in granular superconducting niobium nitride nanowires, arXiv:0907.2468 | full_text | confirmed |
| C-008 | Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) (paper's Ref. [18]) | metadata | unverified (record only) |
| C-009 | Bean and Livingston, Phys. Rev. Lett. 12, 14 (1964) (paper's Ref. [47]) | metadata | unverified (record only) |
| C-010 | Wen et al., Phys. Rev. Lett. 82, 410 (1999) (paper's Ref. [34]) | metadata | unverified (record only) |
| C-011 | de Lima et al., Europhys. Lett. 51, 174 (2000) (paper's Ref. [35]) | metadata | unverified (record only) |
| C-012 | de Almeida, Aguiar, Passos, Investigating the Cocoon Effect (SSRN record; paper's Ref. [16]) | metadata | unverified (record only) |
| C-013 | Araujo-Moreira, Ortiz, de Lima, J. Appl. Phys. 80, 3390 (1996), doi:10.1063/1.363204 (paper's Ref. [46]) | metadata | unverified (record only) |
| C-014 | Kamerlingh Onnes, Commun. Phys. Lab. Univ. Leiden Nos. 120b, 124c (1911), 159 (1922) (paper's Ref. [1]) | none | unverified (not reached) |
| C-015 | Rosenblatt et al., AIP Conf. Proc. 58, 33 (1980) and items (a)-(f) (paper's Ref. [23]) | none | unverified (not reached) |
| C-016 | Deutscher and de Gennes, Proximity Effects, in Superconductivity, ed. Parks (1969) (paper's Ref. [36]) | none | unverified (not reached) |

Statements that rest on an unverified source: what Refs. [16], [18], [34], [35], [46], [47] are about rests on their records only (title, authors, venue, year); nothing is said here about what their texts contain beyond that. The review's verdicts do not depend on them. No Contradicted verdict or Critical severity rests on an unverified source.

## Appendix C: Limits of this review

- v2 lacks the Ic(H) plot, the Cu20wt%Nb phase diagram and the SEM images. The first two and the images are used from v1 of the same preprint, read from embedded rasters of 736 × 583 pixels or smaller, to about ± 0.01 in Ic/Ic0 and ± 2 Oe; a reviewer with the original data may read them differently. Verdicts E-02, E-05 and E-07 that depend on v1 Fig. 26 carry Medium confidence for that reason.
- The theory of Ref. [23], the book chapters ([1], [36]), the SEM source [16], and the publisher text of [18], [34], [35], [47] could not be opened (the publisher and SSRN hosts were not reachable); [24] was read as an abstract.
- Estimates that are the reviewer's own and not in a source: the normal-metal length and the exp(-L/ξ_N) factor in Cu (using the Cu diffusion constant of C-004), the loop-area periods, the resistivity bound from the scatter of Fig. 14b, and the area-coverage arithmetic of A-04. They are order-of-magnitude checks written out in the claim blocks.
- Supplementary EDS/EDX and the magnet calibration data are not available; no data or code were available for re-analysis.
- Figure values are read from embedded raster images of 100-175 ppi; the uncertainties given are those of that reading.
- Phase 7 (verification of every citation and a check of the files) was done by a separate agent; its log is 07_verification.md. The publisher pages of the records behind C-008 to C-013 could not be opened from the verification environment either (HTTP 403 or no abstract), so those six stay at record level.
