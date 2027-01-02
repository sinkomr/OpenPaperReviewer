# Review of "Low Temperature Two Fluid State in SmB6"

| | |
|---|---|
| Paper | arXiv:2511.07000v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport, specific heat, magnetization and two-coil mutual-inductance (TCMI) measurements on SmB6 and argues for a disorder-driven two-fluid surface state of heavy quasiparticles and light, high-mobility carriers, with a surface Kondo temperature near 7 K, a 2.2 meV gap feeding Dirac-like carriers, and a length that almost diverges at low temperature. The measured features near 62 K and 23 K, and the sublinear frequency response below 23 K, stand. The interpretation does not: none of the measurements identifies a surface carrier, its mass or mobility, and the quantitative steps that lead there fail on the paper's own numbers. The single most important reason is that the inductance taken to signal the light carriers has a negligible effect on the circuit that is said to require it, and that circuit is applied to coil voltages and not to a sample impedance.

**In plain language.** The authors measured how a crystal of samarium hexaboride responds to heat, electric current and oscillating magnetic fields. The response changes at certain temperatures, and that part is convincing. The explanation, two kinds of electrons moving on the surface, is not shown by these measurements. Several numbers also disagree with each other.

## 2. What the paper establishes

- A maximum near 62 K and a minimum near 23 K in the TCMI signal of sII, matching the three-regime pattern of the earlier crystal (B-01).
- V′ follows a sublinear power of frequency below Tg in both crystals (D-01), and above Tg V″ changes sign and V′ flattens near a temperature-dependent ν0 (D-02).
- The crystals are SmB6 by XRD and WDS (A-01).
- The length computed from ν0 grows on cooling from about 90 to 13 K (part of D-09).
- A linear specific-heat term near 40 mJ K⁻² mol⁻¹ at low temperature (C-04).
- A susceptibility maximum near 62 K without ZFC/FC splitting (part of C-06).
- I-V nonlinearity at 5–11 K (part of B-06), and an activation scale near 2 meV in R(T) between 5 and 18 K (B-08, E-03, both in part).

## 3. Main problems

### 3.1 Critical

#### I-1: The capacitive-to-inductive crossover and the two fluids are not shown (D-05, D-04, D-06, E-04, E-05, E-06, E-07, E-08)

The circuit is matched to pickup voltages with separately scaled axes. With the paper's Table II values, removing L changes the simulated impedance by at most 0.002 Ω of 3.3 Ω at 45 K, and by at most 4% at any temperature (D-04). The parameters miss the plotted Z′ by 17–22 Ω at 2 and 5 K, and the plotted voltages differ from the spectra of Fig. 3 (D-06). R1 and R2 are incompatible with the DC resistance (E-05). The heavy fluid's second support, γ, would need 10² J K⁻² mol⁻¹ or more in a 10 nm surface layer (E-06). No mass, mobility or density is measured (E-04, E-07, E-08). Resolution: fit the coil response directly and measure two carrier populations by magnetotransport.

#### I-2: Kondo breakdown, revived screening and split Kondo temperatures are not measured (B-05, E-01, E-02)

The surface temperature of 7 K is a fit to total resistivity at 62–200 K (B-04); 116 K is a literature gap divided by kB. No probe sees local moments, screening or a surface state. The muon study the paper cites finds fluctuations appearing below about 15 K and persisting to 19 mK [C-003], the reverse of subsiding. The theory cited allows a suppressed surface Kondo temperature [C-006, C-007] but does not show it here.

### 3.2 Major

#### I-3: The 2.2 meV scale carries no information on Dirac carriers (E-03)

An activation scale near 2 meV is shown; the Dirac-like carriers said to be excited across it are not. It is the activation slope of the resistance (B-08). At 13–18 K, where I-V are nearly linear, the "saturation current" reduces to kBT/(eR).

#### I-4: The nearly diverging length has no data where it is said to diverge (D-09)

The length grows on cooling to 13 K. Fig. 4(f) ends there, SI Fig. 7(b) says ν0 does not exist at 2–9 K, and the "divergence" below Tks = 7 K is the extrapolation of a fit with Tc = 5 ± 2 K. The length is ν0^(-1/2) with an assumed constant diffusivity.

#### I-5: The diode-law analysis does not fit the I-V data (B-07)

A rectifying diode law is fitted to antisymmetric curves, and the quoted Is = 1.8 mA does not reproduce the plotted fit (about 0.6 mA does; 1.8 mA is where the data leave it). The 2.2 meV value is extracted through this law.

#### I-6: The meV-scale comparisons do not support the gap (B-08, B-09, B-10)

2.22 meV (4.20 meV in sI) is compared with a −5 ± 1 meV Dirac point of heavy states [C-004] and with a 0.28 meV "Schottky" value that assumes one two-level system per formula unit.

#### I-7: The Hamann temperature is undetermined (B-04)

Any Teff between 0.5 and 60 K reproduces the fitted curve over its fit range to better than 0.01%, so 7.31 ± 0.11 K carries no information.

#### I-8: The specific-heat decomposition does not hold together (C-01, C-02, C-03)

The tabulated parameters give about 2×10³ J/K/mol at 100 K against a plotted 45. The Schottky coefficient in its stated units is about 70 times the whole measured C at 2 K; in mJ it is negligible. The "magnetic fluctuation" bump can contain a large lattice (Sm Einstein mode) part [C-009] that is not modelled.

#### I-9: Reading V′ as σ(ν), and the explanations built on it (A-03, D-03, D-08)

Induction adds frequency factors (V ∝ ν²σ in weak screening [C-002]). A surface location does not follow from an exponent alone, and the localization correction offered is about 10⁻⁴ of σ, too small to give ν^0.5.

## 4. Minor and cosmetic points

- ρ near 2×10⁻⁷ Ω·cm is about a ninth of copper's room-temperature value and 10⁴ times below the same group's SmB6 values [C-001]; the units or geometry factor need correcting (B-03). The temperature dependence and fits are unaffected.
- The above-Tg I-V inset has no unit. Read in the mV of the host axis it contradicts ρ(T); in µV it does not. The 13–18 K curves are nearly linear (B-06).
- The abstract quotes Tg ≈ 40 K (sI) alongside sII quantities; sII has 23 K (B-02).
- Joule heating is probably small (4 µW) but the sample temperature rise is not measured (A-02); SI Fig. 6(a) "noise" falls to zero and below.
- The text says the Schottky term is suppressed by field; Table I shows no change (C-05).
- The susceptibility hump is shown; its tie to fluctuations is not (C-06).
- The phase values of SI Fig. 9 do not follow from V′ and V″ (D-07).
- The Fig. 1(d) axis does not match the plotted quantity (C-02); SI Fig. 6(b) has an axis labelled ×10³ mV.
- SI X refers to a "revised main manuscript" (editing remnant).
- The review article cited as [2] explains the µF capacitance by an insulating bulk inside a conducting surface, not by "insulating inclusions".

## 6. References

[38] supports the sI statements and gives a far larger resistivity scale [C-001]. [37] supports ν² bulk behaviour, not V′ ∝ σ [C-002]. [45] reports fluctuations appearing below 15 K [C-003]. [16] gives the −5 meV value but for heavy states [C-004]. [2] supports in part [C-005]. [55] and [56] are theory that supports only a reduced surface Kondo temperature and lighter surface states [C-006, C-007]. [43] fits its C(T) form at 2–10 K only [C-008]. [51] supports the use of a constant-phase element and reports a direct inductive response below 4 K [C-010]. Two uncited works bear on the analysis: LaBarre et al. [C-009] and Stern et al. [C-011]. All were read as preprints.

## 7. Methods

The TCMI hardware, background subtraction and crystal characterization are reasonable, and the main temperature features recur in two crystals and in susceptibility. The gaps are: no calibration from coil voltage to conductivity; a circuit analogy without a transfer function; no geometry or lead description for transport; specific-heat fits without a lattice reference or stated ranges; disorder not varied; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical issues: (1) invert the complex mutual inductance to sheet conductance with a calibrated coil model, with uncertainties; (2) two-carrier magnetotransport, with Hall data, on crystals of different surface preparation; (3) a surface-sensitive probe of Kondo screening and moments across Tg.

Also: release V′, V″, R(T) and C(T) data; correct ρ units and the I-V inset; refit C(T) with a LaB6 reference; test Lν0 against non-divergent forms; pulsed I-V.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: three temperature regimes | established |
| B-05: split bulk and surface Kondo temperatures | not established |
| E-01: Kondo breakdown releases fluctuations | not established |
| E-02: screening revives and stabilizes the surface state | not established |
| E-03: 2.2 meV gap with Dirac-like carriers | partly established: a 2 meV activation scale only |
| D-05: capacitive to capacitive-inductive crossover | not established |
| E-04: two-fluid phase | not established |
| D-09: almost divergent length | partly established: growth down to 13 K, no divergence shown |
| E-08: disorder-driven two-fluid surface | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stoichiometry | 1 | Supported | none | High |
| A-02 | Joule heating | 2 | Partially Supported | Minor | Medium |
| A-03 | V′ taken as proportional to σ | 2 | Contradicted | Major | High |
| B-01 | Three regimes in the TCMI signal | 1 | Supported | none | High |
| B-02 | Tg quoted as 40 K | 2 | Partially Supported | Minor | High |
| B-03 | Resistivity scale | 2 | Contradicted | Minor | High |
| B-04 | Teff from the Hamann fit | 3 | Unsupported | Major | High |
| B-05 | Split bulk and surface Kondo temperatures | 3 | Unsupported | Critical | High |
| B-06 | I-V curves and their magnitudes | 2 | Partially Supported | Minor | Medium |
| B-07 | Diode-law fit | 2 | Contradicted | Major | High |
| B-08 | The 2.22 meV slope | 3 | Partially Supported | Major | High |
| B-09 | Comparison with the Dirac point | 3 | Unsupported | Major | High |
| B-10 | Gap from the Schottky coefficient | 3 | Unsupported | Major | High |
| C-01 | One expression over the whole range | 2 | Contradicted | Major | High |
| C-02 | Magnetic-fluctuation term | 3 | Unsupported | Major | High |
| C-03 | Schottky term | 3 | Contradicted | Major | High |
| C-04 | Linear term | 2 | Supported | none | Medium |
| C-05 | Field suppression | 2 | Contradicted | Minor | High |
| C-06 | Susceptibility hump | 2 | Partially Supported | Minor | Medium |
| D-01 | Sublinear V′(ν) | 2 | Supported | none | High |
| D-02 | Crossover at ν0 | 2 | Supported | none | Medium |
| D-03 | Surface screening at 17 K | 3 | Unsupported | Major | Medium |
| D-04 | Need for an inductance | 3 | Contradicted | Major | High |
| D-05 | Capacitive to capacitive-inductive crossover | 3 | Unsupported | Critical | High |
| D-06 | Circuit parameters against the plotted curves | 2 | Contradicted | Major | High |
| D-07 | Phase sign change | 2 | Partially Supported | Minor | Medium |
| D-08 | Localization correction as the origin of ν^0.5 | 3 | Contradicted | Major | High |
| D-09 | Diverging length below Tks | 3 | Partially Supported | Major | High |
| E-01 | Kondo breakdown releases fluctuations | 3 | Unsupported | Critical | High |
| E-02 | Revival of surface screening | 3 | Unsupported | Critical | High |
| E-03 | Gap with Dirac-like carriers | 3 | Partially Supported | Major | High |
| E-04 | Two-fluid phase | 3 | Unsupported | Critical | High |
| E-05 | Meaning of R1 and R2 | 3 | Contradicted | Major | High |
| E-06 | γ assigned to surface carriers | 3 | Contradicted | Major | High |
| E-07 | Kinetic inductance | 3 | Unsupported | Major | High |
| E-08 | Conclusion: disorder-driven two-fluid surface | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ghosh et al., PRB 108, 205101 (2023) | full_text | confirmed |
| C-002 | Jash et al., Phys. Rev. Applied 12, 014056 (2019) | full_text | confirmed |
| C-003 | Biswas et al., PRB 89, 161107 (2014) | full_text | confirmed |
| C-004 | Pirie et al., Nature Physics 16, 52 (2020) | full_text | confirmed |
| C-005 | Dzero et al., Annu. Rev. Condens. Matter Phys. 7, 249 (2016) | full_text | confirmed |
| C-006 | Alexandrov et al., PRL 114, 177202 (2015) | full_text | confirmed |
| C-007 | Erten et al., PRL 116, 046403 (2016) | full_text | confirmed |
| C-008 | Phelan et al., PRX 4, 031012 (2014) | full_text | confirmed |
| C-009 | LaBarre et al., arXiv:2111.03758 | full_text | confirmed |
| C-010 | Stankiewicz et al., Mater. Res. Bull. 159, 112105 (2023) | full_text | confirmed |
| C-011 | Stern et al., PRL 116, 166603 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv preprints; published versions and the correction to [16] were not opened. One repository host was refused by the session's network settings.
- Recomputations use values printed in the paper or read from its figures; the raw data are not available. Values read from plots carry roughly 10–20% reading uncertainty.
- The circuit check assumes the topology drawn in Fig. 4 and ω = 2πν.
- The room-temperature resistivity of copper (1.7×10⁻⁶ Ω·cm), the Dulong–Petit limit and induction are textbook knowledge, not looked up.
- References outside the reading list were checked for record only or not at all (Phase 1).
- No person has checked this review.
