# Review of "Non-monotonic Superconducting Transition in YBCO Thin Films under Laser Irradiation"

| | |
|---|---|
| Paper | arXiv:2612.06949, v1 |
| Notices on the paper | none found (arXiv abstract page opened, 2026-12-14) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified: technique cards removed for an ablation test) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: ten outside sources are cited (Appendix B); five were opened at abstract level and five were reached by bibliographic record only. The supplementary material (Note 1, Figs. S1-S7) was not supplied.

## 1. Summary

The paper reports four-probe resistance measurements of one 300 nm and one 15 nm YBCO film on MgO under continuous visible laser light in a PPMS. It claims that Tc varies non-monotonically with laser power (a "double dome"), attributes this to a synergy of oxygen rearrangement, nonequilibrium carriers and lattice dynamics, and claims that heating is excluded. The measurements show that resistive Tc depends on laser power in a non-monotonic way in these two runs, with a dip near 156 mW cm-2 and a partial recovery. The interpretation is not established: no film-temperature measurement or dark heating control is shown, the paper itself says heating cannot be quantitatively excluded, the small low-power rise ('Dome I', 0.4-1 K) is not distinguished from the baseline variation of the same film between figures, and no oxygen, carrier or lattice measurement is made. Of 45 claims, 8 are Supported, 14 Partially Supported, 16 Unsupported, 1 Contradicted and 6 Cannot Evaluate.

**In plain language.** The authors shone laser light on thin superconducting films while measuring the temperature at which electrical resistance vanishes, and saw that this apparent temperature changed in a wavy way as the laser got stronger. That the readings change is plausible and is shown. What is not shown is why: a stronger laser also warms the sample, and the paper does not measure the sample's real temperature. Until that is checked, the explanations in terms of oxygen, electrons and lattice motion are guesses.

## 2. What the paper establishes

- Predominantly c-axis oriented YBCO films with Tc onset about 87 K (300 nm) were grown (A-02, A-06), with the 15 nm film of lower quality (A-07).
- Under 532 nm light the resistive transition of the 300 nm film shifts down with increasing power, shows a dip near 156 mW cm-2 and a recovery by 181 mW cm-2 in the plotted run (C-03), and the 15 nm film shows a qualitatively similar dip and partial recovery near 156 and 242 mW cm-2 (C-04, in part).
- Rn at 90 K varies non-monotonically with power (C-09), and all visible wavelengths lower Tc slightly relative to the dark (B-03).
- A 9 T field broadens the transition under illumination (D-01) and the 15 nm film's normal-state resistance is unchanged by the field (D-03).
- The paper is open about limits: it calls the 900 nm explanation a conjecture and states that heating cannot be quantitatively excluded and that the mechanism remains unclear.

## 3. Main problems

### 3.1 Critical

**E-04 (with E-01, F-01): no thermal control, and the paper's own statements point the other way.** The claim that the double dome "reflects genuine nonequilibrium dynamics rather than thermal artifacts" (p.10) is asserted without a film-temperature measurement or a dark heating control. Page 11 says localized heating or hot spots "cannot be quantitatively excluded"; page 7 attributes I-V hysteresis to hot spots; Rn at 90 K rises with power in both films (Figs. 2f, 3d); the beam is up to about 0.91 W on a 5.9 mm radius spot (A-08). Tc shifts of up to about 15 K are equivalent to a film running some kelvin warmer than the sensor. The ramp-rate control (B-01, Fig. S5) addresses sensor lag, not this. Resolution: a thermometer on the film or substrate, a dark control at matched temperature, pulsed illumination.

**E-01 and F-01: mechanism and significance outrun the data.** Only resistance is measured. The abstract's attribution to oxygen stoichiometry, nonequilibrium carriers and lattice dynamics has no measurement behind any of the three parts, and the paper says the interplay remains unclear. Claims of "key insights into the competing interactions governing high-temperature superconductivity" have no support. Resolution: independent oxygen, carrier and lattice measurements under illumination (annealing recovery, Raman, time-resolved optics).

### 3.2 Major

- **C-07, C-01, C-04 (reproducibility).** The dip-and-recovery is shown once per film, without error bars. The same 300 nm film's dark Tc onset is 86.57 K (Fig. 1g) and about 87.1 K (Fig. 2d), equal to the value called the Dome I maximum, and its Tc zero and Rn at 90 K differ by 3-4 K and by a factor of 2-3 between figures; the 15 nm film's resistance differs by 4-5 times between Fig. 1 and Fig. 3. The first dome (0.4 K in the 15 nm film, about 1 K in the 300 nm film) is within this variation.
- **C-08 (phase diagram).** Fig. 5 is a smooth drawn curve with no data, its caption and text disagree about which films it covers, its minimum (about 74.7 K) differs from the text value, and the 833 mW cm-2 data are not in it. An apparent Tc against power for a possibly heated sample is not a phase diagram.
- **C-06 (substrate).** Both films are on MgO, so two thicknesses cannot exclude substrate or thermal-contact effects.
- **B-02, B-04 (wavelength).** Wavelength differences are 0.1-0.4 K without error bars, at an unstated power, and absorbed power per wavelength is not controlled. The argument that shorter wavelength breaks more pairs is not applicable at photon energies far above the gap.
- **D-05 (two bumps).** No dark 9 T control; the shoulder at 72-75 K is not clearly a second bump (D-02); the cited vortex-pair work concerns two-dimensional films.
- **E-02, E-06, E-10, F-02 (mechanistic claims).** Oxygen migration at 80 K is not tested (no persistence test, Rn increases rather than decreases in Dome I); formation energy is conflated with photon excitation; steady-state data are called "dynamics".

## 4. Minor and cosmetic points

- The text gives the Tc onset minimum as 71.2 K; Fig. 2g shows about 74 K for onset and 71.2 K for Tc zero (C-02, Contradicted, Minor).
- Dark baselines of the same films differ across figures (see above); the wavelength series power is not given.
- Typographical: "Optimial" (p.2), "PDF card PDF card" (p.3); Fig. S6 cited for the 9 T data where S7 seems intended; Fig. 4 caption labels (a) twice.
- A-03, A-04, A-05, A-08: values and calibration depend on supplementary material not supplied; no uncertainties are given on lattice parameters; the strain inference is not isolated from oxygen content.
- The null-photovoltage inference about oxygen defects (C-10) is not supported; ref. 20 is a ceramic interface photovoltage study.
- Data are available only on request; no uncertainties or sample counts appear in the paper.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Deep-dives are in `04_references/`. Refs. 7, 9 and 14 could be reached only at record level, so the statements resting on them are unverified (B-06, E-10, E-11, C-01 prior-work remark). Ref. 21's abstract does not give the penetration depth (D-04, Cannot Evaluate). Ref. 10 supports an oxygen-vacancy defect model of photoinduced conductivity in oxygen-deficient YBCO but not directly the migration-plus-charge-transfer wording (E-08). Ref. 19 supports self-heating as a source of hysteresis in thin superconducting films (C-11, E-04). Ref. 20 does not appear to support the defect-concentration inference (C-10). The paper does not cite El Hage et al. [C-002], who report that photoinduced conductivity and superconductivity effects in YBCO have distinct wavelength dependence and relaxation, bearing on Dome I and wavelength claims.

## 7. Methods

The methods topics are in `05_methods.md`. Sound practice: Tc definitions are stated and match the figures; orientation and thickness characterization (XRD, TEM) are adequate for the c-axis claim; the I-V and R-T raw curves are shown for several powers (Figs. 2e, 2h, 3b). Gaps: no film thermometry or dark thermal control; no repeats, error bars or run-order information; absorbed power uncontrolled across wavelengths; no dark 9 T control; no oxygen, carrier or lattice measurement; supplementary material not available.

## 8. What would settle the open questions

Smallest set resolving the Critical findings (marked *):
1. * A thermometer on the film or substrate during illumination, and a dark control heated to the same film temperature (settles E-04, partly E-01).
2. * Repeats of the full power series in at least three cooldowns, randomized order, with error bars (settles C-07, C-01, C-04).
3. * Dark 9 T curves, and several fields (D-05).
4. Oxygen-content or annealing-recovery measurement, and a persistence test after switching the light off (E-02, E-01).
5. Wavelength series at equal absorbed power (B-02, B-04).
6. Films on a second substrate and more thicknesses (C-06, C-12).
7. The supplementary figures (A-03, A-04, A-08, B-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-07: Tc shows two dome-shaped regions as a function of laser power | established in part |
| C-08: a two-dome superconducting phase diagram is established | established in part |
| E-01: attributed to synergistic oxygen, nonequilibrium carrier and lattice effects | not established |
| E-04: genuine nonequilibrium dynamics, not thermal artifacts | not established |
| F-01: key insights into competing interactions governing high-Tc superconductivity in YBCO | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The YBCO films are optimally doped, as evidenced by the linear tempera... | 1 | Partially Supported | Minor | Medium |
| A-02 | Well-defined (00l) diffraction peaks of YBCO and the (002) peak of the... | 1 | Supported |  | High |
| A-03 | The volume fraction of c-axis orientation is estimated to be 99.95% (S... | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Using Bragg's law, the c-axis lattice parameters were determined to be... | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | The slightly smaller c-axis length of the 15 nm film, compared with th... | 1 | Unsupported | Minor | Medium |
| A-06 | In Fig. 1(g), the superconducting transition temperatures are extracte... | 1 | Supported |  | Medium |
| A-07 | we fabricated high-quality YBCO thin films via pulsed laser deposition | 1 | Partially Supported | Minor | Medium |
| A-08 | For illumination experiments, the system was coupled with visible-wave... | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Control experiments with different ramping rates can eliminate the iss... | 2 | Cannot Evaluate | Major | Medium |
| B-02 | with increasing incident laser wavelength, the superconducting Tc firs... | 2 | Partially Supported | Major | Medium |
| B-03 | Notably, the variation trend of Tc (Fig. 2(d)) is opposite to that obs... | 1 | Supported |  | Medium |
| B-04 | A shorter laser wavelength corresponds to higher photon energy, which... | 2 | Unsupported | Major | Medium |
| B-05 | However, an anomalous behavior emerges at λ = 900 nm | 1 | Partially Supported | Minor | Medium |
| B-06 | A preliminary conjecture for this anomaly is that the photon energy of... | 2 | Unsupported | Minor | Medium |
| C-01 | Tconset first undergoes a slight enhancement from 86.1 K to 87.1 K at... | 2 | Partially Supported | Major | Medium |
| C-02 | Further increasing the laser intensity suppresses Tconset to a minimum... | 2 | Contradicted | Minor | High |
| C-03 | Subsequently, upon increasing the intensity to 181.4 mWcm-2, Tconset r... | 2 | Supported |  | Medium |
| C-04 | Tconset first increases slightly from 81.7 K to 82.1 K, then decreases... | 2 | Partially Supported | Major | Medium |
| C-05 | The 15 nm-thick YBCO film exhibits a similar evolution with incident l... | 2 | Partially Supported | Minor | Medium |
| C-06 | This behavior points to the intrinsic complex carrier dynamics in YBCO... | 2 | Unsupported | Major | High |
| C-07 | Notably, the superconducting transition temperature (Tc) of the YBCO f... | 2 | Partially Supported | Major | Medium |
| C-08 | We systematically investigate the photoresponse of YBCO films under la... | 2 | Partially Supported | Major | Medium |
| C-09 | As shown in Fig. 2(f), the Rn at 90 K reveals distinct nonmonotonic be... | 1 | Supported |  | High |
| C-10 | In our experiments, the photovoltaic effect is negligible, as no varia... | 1 | Unsupported | Minor | Medium |
| C-11 | Near the superconducting transition temperature, the I–V curves exhibi... | 1 | Partially Supported | Minor | Medium |
| C-12 | a thickness-tunable double-dome Tc evolution with laser power | 2 | Partially Supported | Minor | High |
| D-01 | applying a magnetic field of H = 9 T significantly broadens the superc... | 1 | Supported |  | High |
| D-02 | Analysis of the first derivative of the R-T curves (dR/dT) reveal a si... | 2 | Partially Supported | Minor | Medium |
| D-03 | In contrast to the 300 nm-thick counterpart, the application of a 9 T... | 1 | Supported |  | Medium |
| D-04 | The penetration depth of the 532 nm laser in YBCO has been reported to... | 1 | Cannot Evaluate | Minor | Low |
| D-05 | the appearance of two humps in the 300 nm YBCO film likely arises from... | 2 | Unsupported | Major | Medium |
| E-01 | The observed non-monotonic superconducting behavior is attributed to t... | 3 | Unsupported | Critical | High |
| E-02 | The initial Tc enhancement in Dome Ⅰ is likely attributed to laser-ind... | 2 | Unsupported | Major | Medium |
| E-03 | Concurrently, laser excitation induces Cooper pair breaking and electr... | 1 | Partially Supported | Minor | Medium |
| E-04 | The fast energy relaxation within the YBCO electronic system further m... | 3 | Unsupported | Critical | High |
| E-05 | Notably, the inverse trend between Tc (Fig. 2(d)) and normal-state res... | 2 | Unsupported | Minor | Medium |
| E-06 | With further increases in laser intensity, the subsequent Tc recovery... | 3 | Unsupported | Major | High |
| E-07 | In contrast, the 15 nm film retains a single bump in dR/dT under magne... | 2 | Unsupported | Minor | Medium |
| E-08 | This enhancement process involves light-activated migration of oxygen... | 1 | Partially Supported | Minor | Medium |
| E-09 | Optimial doping at δ=0.07, gives a maximum Tc of 92 K, while δ>0.55, s... | 1 | Supported |  | Low |
| E-10 | Notably, these formation energies fall into the visible light energy r... | 2 | Unsupported | Major | Medium |
| E-11 | photon-induced quasiparticle excitations and oxygen vacancy formation... | 2 | Cannot Evaluate | Minor | Low |
| F-01 | provide key insights into the competing interactions governing high-te... | 3 | Unsupported | Critical | High |
| F-02 | Our findings reveal rich nonequilibrium superconducting dynamics | 2 | Unsupported | Major | High |
| F-03 | are essential for the development of next-generation high-performance... | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Federici et al., Defect mechanism of photoinduced superconductivity in YBa2Cu3O6+x, Phys. Rev. B 52, 15592 (1995) | abstract | confirmed |
| C-002 | El Hage et al., Disentangling Photodoping, Photoconductivity, and Photosuperconductivity in the Cuprates, Phys. Rev. Lett. 132, 066001 (2024) | abstract | confirmed |
| C-003 | Stockhausen et al., Adjustment of self-heating in long superconducting thin film NbN microbridges, Supercond. Sci. Technol. 25, 035012 (2012) | abstract | confirmed |
| C-004 | Li et al., Raman studies of laser-written patterns in YBa2Cu3Ox films, J. Appl. Phys. 80, 2929 (1996) | abstract | confirmed |
| C-005 | Markowitsch et al., Persistent photoconductivity in YBa2Cu3Ox by visible and UV excitation below Tc, Physica C 405, 173 (2004) | metadata | unverified |
| C-006 | Hartman et al., Direct observation of apical oxygen vacancies in the high-temperature superconductor YBa2Cu3O7-x, Phys. Rev. Mater. 3, 114806 (2019) | metadata | unverified |
| C-007 | Tolpygo, Effect of oxygen defects on transport properties and Tc of YBa2Cu3O6+x, Phys. Rev. B 53, 12462 (1996) | metadata | unverified |
| C-008 | Cava et al., Structural anomalies at the disappearance of superconductivity in Ba2YCu3O7-delta, Physica C 156, 523 (1988) | metadata | unverified |
| C-009 | Markowitsch et al., Persistent photoconductivity in oxygen-deficient and ion-irradiated YBa2Cu3Ox, Supercond. Sci. Technol. 22, 034011 (2009) | metadata | unverified |
| C-010 | Yang et al., Origin of photovoltaic effect in superconducting YBa2Cu3O6.96 ceramics, Sci. Rep. 5, 11504 (2015) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Note 1 and Figs. S1-S7 were not supplied (arXiv listed no ancillary files); claims resting on them are Cannot Evaluate (A-03, A-04, A-08, B-01).
- Refs. 7, 9, 14, 3 and 11 were reached by record only; ref. 21 by abstract only. Other paper references were matched by record with `scripts/verify_citations.py` and not read (ref. 6 was not found in the search and is not checked).
- Values read from plots are approximate (Figs. 2d, 2g, 3c, 4a).
- No sub-agent tool was available; the whole method, including Phase 7, was run in one agent in one context (see 07_verification.md).
