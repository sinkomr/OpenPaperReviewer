# Review of "Collision-Limited Exciton Coherence in Germanium"

| | |
|---|---|
| Paper | arXiv:2612.25363v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the Lorentzian width of free-exciton photoluminescence in high-purity Ge against excitation power and temperature, and concludes that collisions with free carriers limit the exciton coherence time. The measured width laws largely hold: the width rises as about the 0.53 power of laser power over 2.65 decades, a Lorentzian fits much better than a Gaussian, and above 0.8 mW the PL intensity goes roughly as the width squared. The identification of the colliding particle is weaker than stated. The temperature evidence does not work: the fitted 3.4 meV depends on an unstated total pair density, and for that energy the density must be several hundred to a thousand times below the paper's own estimate. The power argument assumes that exciton density follows total PL at a fixed temperature, which is not shown.

**In plain language.** The authors shine a laser on very pure germanium and measure how blurred the emitted colour is; more blur means the quantum state loses its rhythm sooner. The blur clearly grows with laser power. That loose electrons and holes are the main cause is plausible but not proven, and the temperature analysis offered as a second proof does not determine what it is said to determine.

## 2. What the paper establishes

- The width-to-coherence-time relation and the impact-theory scaling are standard and correctly applied (A-01, A-02).
- ΓL rises as P^0.534 ± 0.008 from 0.34 to 151 mW (C-02), with mild curvature.
- A Lorentzian describes the excess broadening much better than a Gaussian; the TO/TA temperature test is a good internal check (B-09, in narrowed form). The fits reproduce the spectra over about three decades (B-10).
- In the strongly nonlinear regime the width follows the PL intensity rather than the laser power (C-06, C-07).
- ΓL(T) rises between 7 and 11 K and saturates above (D-01).
- Sample doping, instrumental width and phonon-replica separations are consistent (B-01, B-08, B-11).

## 3. Main problems

### 3.1 Critical

#### I-1: The activation energy is not determined by the data (D-02, D-04)

With free carriers nFC and excitons nX summing to N, the Saha relation gives nFC/N = [−K + √(K² + 4KN)]/(2N), with K(T) ∝ T^(3/2) exp(−Ex/kBT). The curve depends on K/N, so N is a second shape parameter, contrary to the statement that Ex is the only one besides a scale factor. Refitting the six points of Fig. 7 (my density-of-states prefactor, 8×10^13 T^(3/2) cm^-3, uncertain by perhaps 10 times), the best Ex moves from 4.0 meV at N = 10^12 cm^-3 to 1.2 meV at 10^14, all acceptable fits. Ex = 3.4 meV needs N ≈ 3×10^12 cm^-3, while Sec. VII gives 10^15 to 3×10^16 cm^-3. At 10^15 and Ex = 3.4 meV the model does not saturate at all. The curve drawn in Fig. 7 is itself reproduced by N = 2.5×10^12 cm^-3 on this prefactor, whereas the plateau width corresponds, by the Sec. VII conversion, to about 3×10^15 cm^-3; so the unstated excitation power does not remove the conflict. There is no point below 6.9 K. The same ambiguity applies to the unshown re-fit of Thomas et al.'s data (D-06).

![Saha model against the Fig. 7 data](figures/saha_density.png)

*Ex fixed at 3.4 meV; only N and a scale factor differ. Data points read from the vector graphics of Fig. 7 of Wajs et al., arXiv:2612.25363v1, and redrawn by this review with its own model curves.*

Resolution: state N, the prefactor and the power; measure below 6.9 K; fix N independently.

### 3.2 Major

#### I-2: The power-law argument for carriers is conditional (C-01, C-03, E-01, E-07, E-08)

The exponent near one half excludes exciton-exciton collisions only if the exciton density is proportional to the PL and the mass-action constant does not change along the sweep. The PL is proportional to power only above about 0.8 mW (Fig. 5; slope 2.4 from 0.3 to 0.8 mW), so six of the Fig. 4 points lie where the premise fails. PL counts excitons, not their density: a density and a volume each growing as P^(1/2) would give the same exponent from exciton-exciton collisions. The electronic temperature along the sweep is not given, although the constant K depends on it exponentially. The large carrier-to-exciton efficiency ratio (A-04, minor, since the exponent argument does not use it) is a GaAs result (10 in bulk [C-002], 8 in a quantum well [C-003]); with the paper's own potential and a hydrogen-like exciton-exciton interaction I estimate only 1.3 to 1.7 in Ge, and Thomas et al. report an exciton-exciton collision radius of 220 ± 80 Å [C-001], as large as the paper's exciton-carrier radius. So carrier dominance over 5-30 K, and the advice built on it, is a plausible hypothesis.

Resolution: exciton density (calibrated emitting volume) and temperature at each power, an independent carrier probe, or resonant excitation.

#### I-3: The quadratic intensity-width law is range-dependent (C-04, C-05, C-09)

The exponent of Fig. 6 is less certain than 1.9 ± 0.1: a log-log fit to all plotted points gives 1.70 ± 0.04 and a linear-unit fit 2.16; in log-log it is 1.87 above 1 meV, 1.33 below 1.25 meV and 2.25 above 3 meV. All are well above 1. Twelve of the 49 nonlinear-regime points in Fig. 5 are not in Fig. 6. In the linear regime the same law holds above 0.8 mW (exponent 2.0) and fails below it (about 5). It is therefore not established as independent of regime, and ΓL has not been calibrated against any independent carrier density.

![Intensity against width in the two regimes](figures/quadratic_law.png)

*Points read from the vector graphics of Figs. 4, 5 and 6 of Wajs et al., arXiv:2612.25363v1; redrawn with fits by this review. Panel (b) pairs Fig. 4 widths with Fig. 5 linear-regime intensities at matching powers.*

#### I-4: The longest coherence time is not in the plotted data (E-02, E-03)

The smallest width in any figure is about 0.44 meV, giving 3.0 ps. The 0.35 meV behind 3.8 ps is not shown, and the two lowest-power points of Fig. 4 lie above the fit line. A spectrum below the 0.34 mW start of Fig. 4 could give 0.35 meV, but none is shown. Resolution: show that spectrum with an uncertainty, or quote 3 ps.

## 4. Minor and cosmetic points

- Inferred densities scale as αv^(-2/3) (A-03).
- The "far more efficient" carrier collisions are a GaAs result; for Ge my estimate gives 1.3 to 1.7 (A-04).
- The millimetre diffusion length is not visible in the cited abstracts and refers to room temperature (A-05).
- The lens/objective comparison is not shown (B-02).
- LO is a shoulder separated by the fit (B-03).
- TO is fitted as purely allowed, although Ref. [29] reports a forbidden part (B-04).
- ∆X = 0.77 meV is model-dependent and the intensity-ratio estimate is not shown (B-05, B-06).
- The disagreement with 1.01 meV is not shown: no residuals, and Frova et al. report strongly nonparabolic exciton bands [C-007] that the present parabolic model lacks (B-07).
- Table III intensity ratios have no temperature, although forbidden/allowed ratios should grow with T; their LO < TA order reverses Ref. [29] (B-12).
- Thomas et al. report a density dependence, so "not tested" overstates (D-05).
- The re-fit of the data of Thomas et al. is not shown and shares the degeneracy of I-1 (D-06).
- The lifetime compensation is assumed from a silicon model (D-03).
- The threshold temperature sensitivity and unchanged lineshapes are not shown (C-08).
- T2 ≪ T1 does not by itself make these pure-dephasing times (E-04).
- The impact limit fails once ΓL exceeds roughly 2 to 7 meV (E-05).
- No bound or confined exciton was studied; their collision cross sections may differ, so "the same collisional contribution" is not shown (E-09).
- "Fig. 6" in the last sentence on continuity should be Fig. 5 (E-06).
- Ref. [12] is Z. Phys. volume 75, not 77, according to the Crossref record [C-014].
- "1059 nm" is given for a Nd:YAG laser, whose usual line is 1064 nm; please check (recollection, not a verified source).
- Kamerman and Feldman's Ge free-exciton lineshape study with nonparabolicity and collision broadening is not cited [C-010].

## 6. References

The GaAs efficiency ratios are correctly quoted [C-002, C-003]. Ref. [9] supports the exciton-exciton attribution but its abstract reports a density dependence [C-001]. Ref. [25] supports the 1.01 meV value, with nonparabolicity the paper does not carry over [C-007]. Ref. [29] supports the priority statement but differs on the TO line and the LO/TA order [C-008]. Refs. [17], [18] and [19] could not be judged from their abstracts for the statements they carry. All deep-dives are from abstracts; no paywalled full text was reached.

## 7. Methods

Sound: the impact-theory algebra, stated resolution and calibration, shared-parameter lineshape fits and the replica temperature test. Gaps: no measured excitation volume or temperature along the power series; no fit ranges or width uncertainties; an incompletely specified thermal fit; no deposited data (available on request).

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical finding and the main identification.

1. ΓL(T) from 3 K upward at a stated power, with N and the density-of-states prefactor given and N fixed independently.
2. Temperature and emitting volume (imaging) at every power of Figs. 4 to 6, or resonant excitation at known exciton density.
3. An independent free-carrier probe (THz or free-carrier absorption) against ΓL.
4. Fit ranges, residuals and all nonlinear-regime points for Fig. 6.
5. The spectrum giving 0.35 meV.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Lorentzian width gives T2 | established |
| C-02: ΓL ∝ P^0.53 | established |
| C-03: exciton-exciton collisions ruled out | established in part |
| C-05: IPL ∝ ΓL^1.9 | established in part |
| D-04: activation energy 3.4 meV | not established |
| E-01: free carriers set coherence from 5 to 30 K | established in part |
| E-02: T2 from 3.8 to 0.1 ps | established in part |
| E-08: resonant excitation will be required, also elsewhere | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | width gives T2 | 1 | Supported | none | High |
| A-02 | width ∝ density | 1 | Supported | none | High |
| A-03 | weak αv dependence | 1 | Partially Supported | Minor | High |
| A-04 | carriers far more efficient | 2 | Partially Supported | Minor | Medium |
| A-05 | mm diffusion length | 1 | Cannot Evaluate | Minor | Low |
| B-01 | doping | 1 | Supported | none | Medium |
| B-02 | area test | 2 | Unsupported | Minor | High |
| B-03 | LO displayed | 2 | Partially Supported | Minor | Medium |
| B-04 | selection rules | 1 | Partially Supported | Minor | Medium |
| B-05 | ∆X from lineshape | 2 | Partially Supported | Minor | Medium |
| B-06 | ∆X from ratio | 2 | Unsupported | Minor | High |
| B-07 | incompatible with 1.01 meV | 2 | Unsupported | Minor | Medium |
| B-08 | instrumental σ | 1 | Supported | none | High |
| B-09 | broadening is Lorentzian | 2 | Partially Supported | Minor | Medium |
| B-10 | model reproduces spectra | 1 | Supported | none | High |
| B-11 | phonon separations | 1 | Supported | none | Medium |
| B-12 | replica intensities | 2 | Partially Supported | Minor | Medium |
| C-01 | PL linear in P | 2 | Partially Supported | Major | High |
| C-02 | exponent 0.53 | 2 | Supported | none | High |
| C-03 | excitons ruled out | 2 | Partially Supported | Major | Medium |
| C-04 | general quadratic law | 2 | Contradicted | Major | Medium |
| C-05 | exponent 1.9 | 2 | Partially Supported | Major | High |
| C-06 | not common P dependence | 2 | Supported | none | Medium |
| C-07 | enhanced yield | 2 | Supported | none | High |
| C-08 | threshold, lineshapes | 2 | Unsupported | Minor | High |
| C-09 | optical density measure | 2 | Unsupported | Major | High |
| D-01 | rise and plateau | 1 | Supported | none | High |
| D-02 | Ex only parameter | 1 | Contradicted | Major | High |
| D-03 | compensation assumed | 2 | Unsupported | Minor | Medium |
| D-04 | Ex = 3.4 meV | 2 | Unsupported | Critical | High |
| D-05 | Thomas not tested | 2 | Partially Supported | Minor | Medium |
| D-06 | Thomas data refit | 2 | Unsupported | Minor | Medium |
| E-01 | carriers set coherence | 2 | Partially Supported | Major | Medium |
| E-02 | T2 range | 2 | Partially Supported | Major | High |
| E-03 | intrinsic T2 > 3.8 ps | 2 | Partially Supported | Major | High |
| E-04 | pure dephasing | 1 | Partially Supported | Minor | Medium |
| E-05 | carrier densities | 2 | Partially Supported | Minor | Medium |
| E-06 | continuity across Ex | 2 | Partially Supported | Cosmetic | High |
| E-07 | control carriers | 2 | Partially Supported | Major | Medium |
| E-08 | other semiconductors | 2 | Partially Supported | Major | Medium |
| E-09 | bound excitons | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Thomas et al. 1976 | abstract | confirmed |
| C-002 | Schultheis et al. 1986 | abstract | confirmed |
| C-003 | Honold et al. 1989 | abstract | confirmed |
| C-004 | Jacoboni et al. 1981 | abstract | confirmed |
| C-005 | Smirl et al. 1982 | abstract | confirmed |
| C-006 | Lieten et al. 2012 | abstract | confirmed |
| C-007 | Frova et al. 1975 | abstract | confirmed |
| C-008 | Thomas, Blount, Capizzi 1979 | abstract | confirmed |
| C-009 | Schmidt et al. 1992 | abstract | confirmed |
| C-010 | Kamerman and Feldman 1977 | abstract | confirmed |
| C-011 | Foley 1946 | metadata | unverified |
| C-012 | Palleti et al. 2024 | abstract | confirmed |
| C-014 | Weisskopf 1932 | metadata | unverified |
| C-015 | Schenk 1992 | metadata | unverified |

## Appendix C: Limits of this review

- No paywalled full text was reached; sources were read as abstracts or checked as records only.
- The impact-theory benchmark [C-011] and the content of [C-015] rest on metadata; no finding of Major or Critical severity rests on them.
- The exciton-exciton interaction strength, the densities of states and the exciton radius used in my estimates are my assumptions, not taken from the paper or an opened source.
- Data points were read from the PDF's vector graphics; underlying spectra and fit outputs are not available.
- The neutron phonon energies were taken as the paper quotes them.
- No supplementary material exists.
