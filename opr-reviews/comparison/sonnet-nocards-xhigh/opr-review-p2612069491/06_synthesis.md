# Review of "Non-monotonic Superconducting Transition in YBCO Thin Films under Laser Irradiation"

| | |
|---|---|
| Paper | arXiv:2612.06949, version v1 (13 pages; supplementary material not supplied) |
| Notices on the paper | none found. The arXiv listing names a related published record (doi:10.1063/5.0326529, Applied Physics Letters per Crossref) with no correction notice; that version was not read |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0, commit e9d91da, modified: the technique and claim checklist cards were removed for an ablation test and only the seven core cards were used |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was run by one agent in one context: no sub-agents were available, and Phase 7 was not done in a fresh context (see `07_verification.md`).

## 1. Summary

The paper reports that illuminating 300 nm and 15 nm YBCO films on MgO with a continuous visible laser changes the resistive transition non-monotonically with power: Tc(onset) rises slightly at low power, falls to a minimum near 156 mW cm-2, recovers partly, and falls again, which the authors call a "double-dome" phase diagram. They attribute it to a combination of oxygen stoichiometry, nonequilibrium carriers and lattice dynamics, and say heating is excluded. The transport observations are real as plotted: a clear recovery of about 7.5 K in the 300 nm film between 155.9 and 181.4 mW cm-2 (D-03), about half the suppression in the thinner film (E-01), and a broadened transition at 9 T (F-01). What does not hold is the interpretation. The film's temperature is never measured, the one control offered cannot test a steady temperature offset (C-02), and the paper's own normal-state resistance data are consistent with an offset in the 15 nm film and over part of the 300 nm series (G-01). The low-power maximum (0.4-0.9 K) is within the run-to-run spread of the dark values; none of the three proposed mechanisms is measured; and several citations do not support the steps they are attached to. The single most important reason is that a heating explanation is neither excluded nor tested (H-04), while the abstract and the discussion present the structure as a genuine nonequilibrium effect.

**In plain language.** The authors shone a laser on two thin superconducting films and recorded the temperature at which the electrical resistance drops. The transition temperature moved up and down as they raised the laser power. They say this shows exotic light-driven physics. But a laser also warms the sample, and they never measured how warm the film itself got, so the up-and-down pattern may be a measurement effect. The data are real; the explanation is not yet shown.

## 2. What the paper establishes

- **Power dependence as plotted (D-01, D-03, D-04, E-01).** In the 300 nm film, Tc(onset) rises from 86.1 to 87.1 K up to 27.7 mW cm-2, falls to about 74 K at 155.9 mW cm-2, recovers to 81.6 K at 181.4 mW cm-2 and falls again; the recovery appears in all three Tc definitions. Rn at 90 K is non-monotonic with power. The 15 nm film follows the same sequence with about half the suppression. In narrower form, Tc under 532 nm light in both films falls to a minimum near 156 mW cm-2 and partly recovers (G-01, in part).
- **Magnetic field (F-01).** At 9 T the transition of the 300 nm film broadens and Tc(zero) falls by about 16 K.
- **Sample basics and background (A-03, A-06, B-07).** The vacancy sites near optimal doping and the persistent photoconductivity in oxygen-deficient YBCO agree with the abstracts read; the Tc values of the two films agree with Fig. 1g.
- **Wavelength correlation (C-03).** Rn and Tc move in opposite senses across the wavelength series, at the 1 % level in Rn and 0.3-0.4 K in Tc.
- **Statement of limits (H-06).** The Discussion states that localized heating cannot be quantitatively excluded and that the interplay of mechanisms is unclear.
- **Methods done well.** Three Tc definitions are shown for each series, so the second maximum is not an artefact of one criterion; complete R-T and I-V curves are displayed; the film thicknesses are measured directly by cross-sectional TEM, and the a-axis grains and the Y2O3 phase are disclosed; the Discussion carries the limitation above.

## 3. Main problems

### 3.1 Critical

**3.1.1 The film temperature is not known, so heating is not excluded (H-04, C-02, G-01).** The Discussion asserts that rapid heat dissipation and fast electronic relaxation ensure the double dome "reflects genuine nonequilibrium dynamics rather than thermal artifacts" (H-04). No data, calculation or reference support this. The film temperature is not measured; the absorbed power and the sample size are not given; the only control cited (Fig. S5, ramp rates, not supplied) tests sensor lag and not a steady offset (C-02). The electronic relaxation time, a picosecond quantity, does not set the temperature of a film under continuous light. The paper's own numbers keep the thermal reading open: in the 15 nm film Rn at 90 K, 8-14 K above the onset, shows the same maximum at 155.9 mW cm-2 and dip at 241.8 mW cm-2 as Tc, at about 1.7 times the offset that the Tc shift implies; in the 300 nm film Rn matches a temperature offset from 88 to 156 mW cm-2 but not from 173 mW cm-2 up. The I-V loops of Fig. 2h are the usual sign of self-heating (D-05, C-009, C-010). The next page of the paper itself says heating "cannot be quantitatively excluded" (H-06). What would resolve it: a measurement of the film's own temperature under light, or a reference superconductor mounted alongside (Section 8).

**3.1.2 The three-factor mechanism is not measured (H-07; H-01, H-02).** No oxygen content, carrier density or lifetime, or lattice measurement is made, and nothing is measured after the light is off. "Synergistic" is not tested, and the hedged wording in the Discussion ("likely", "presumably", "preliminary conjecture") does not reach the abstract. The oxygen route also conflicts with the paper's own doping statement: the films are called optimally doped (B-06), yet Dome I is attributed to oxygen "optimization", and the photodoping literature opened here reports that such effects vanish at optimum oxygen content (C-020, full text) and are persistent (C-019). What would resolve it: a direct measurement of at least the oxygen content or c-axis parameter under illumination, persistence tests, and a probe of carrier and lattice dynamics over the same powers.

**3.1.3 "Rich nonequilibrium superconducting dynamics" (H-08, blocked by H-04).** All data are time-averaged resistance under continuous light; nothing probes dynamics, and a steady shift of Tc from heating is an equilibrium effect at a different temperature. The claim stands or falls with 3.1.1.

### 3.2 Major

- **The "double dome" is only partly established (G-01).** The second maximum is well measured in the 300 nm film; in the 15 nm film it is one point. The first maximum (0.4-0.9 K) is of the size of the spread of the dark Tc(onset) of the same film between figures (0.97 K) and has no uncertainty. The same nominal condition (300 nm, 532 nm, 172.9 mW cm-2) gives Tc(0.5Rn) of 76.4 K (Fig. 2g) and about 80 K (Fig. 4a); Fig. 2e holds an R-T curve with Tc near 47 K that is absent from Fig. 2g; the series is one sweep per film.
- **"A two-dome superconducting phase diagram" (G-02).** Fig. 5 is a smooth curve through one film's Tc(onset) values, without data points or identified phases, with the second maximum drawn at about 200 mW cm-2 where the data show 181.4.
- **Visible-light vacancy excitation (A-05).** A formation energy of 1.35-1.91 eV is a thermodynamic cost, not an optical level, and the quoted range is red to near-infrared. Ref. 14, cited for vacancy formation "in the visible laser range" (H-05), is an electron-irradiation study (C-008); laser writing that changes oxygen content in ref. 21 needs about 2.3 x 10^5 W cm-2, a factor of 2.8 x 10^5 above the paper's maximum (C-012).
- **Ramp-rate control (C-02)** and **thickness comparison (E-02).** Two films on the same MgO substrate cannot test substrate effects, and a heating offset also predicts a smaller effect in a thinner film that absorbs about 5 times less.
- **Two-layer reading of the field data (F-05).** The shift of 9-13 K in the 0 T Tc(zero) means the whole thickness is affected, which a top-quarter-only picture does not give; no dark 9 T curve is shown.
- **Dome I and Dome II mechanisms (H-01, H-02) and the significance claim (H-09).** Untested, as above; H-09 is blocked by H-07 and H-08 and the paper itself says the interplay "remains unclear".

## 4. Minor and cosmetic points

- D-02: the text gives 71.2 K as the minimum Tc(onset) at 155.9 mW cm-2; that is the Tc(zero) value, and Fig. 2g and Fig. 5 show about 74 K.
- B-02, B-03, B-04, B-05: Fig. 1e labels the first peak (100); the 99.95 % c-axis fraction and the lattice parameters rest on the missing Note 1 and Fig. S4, and a 0.017 A difference (about 0.06 degrees in 2-theta) is read as strain without uncertainty.
- B-06: "optimally doped" rests on linear R(T) while Tc(zero) is 81 and 68 K.
- C-01, C-05, C-04, C-06: the wavelength effect is at most 0.4 K at an unstated power, with no uncertainty; the 900 nm point is single; the 1.38 eV-defect match is offered next to a second explanation for the same point.
- D-05, D-06, D-07: hot-spot references concern dark current-driven self-heating (C-009, C-010); no data show the absence of a photovoltage; ref. 20 does not relate it to defects (C-011).
- E-03, F-02, F-03, H-03, H-05: thickness "tunability" rests on two thicknesses; the 9 T dR/dT is a peak with a shoulder and not two distinct bumps; no dark reference is given; a single broad peak is expected in a wide transition.
- A-01, A-07, G-03: cosmetic and scope points ("non-destructively", mis-citation of ref. 14, "systematically", "visible" for 800 and 900 nm).
- A-02, A-04, B-08, F-04, G-04: could not be evaluated, for the sources and supplement listed in Appendix C.

## 5. Concerns raised at intake

None. This was a standard review and no concerns were given.

## 6. References

Of 23 references, 14 were read in Phase 4 (`04_references/`) and two uncited relevant works were opened (Kudinov 1993, C-019; El Hage 2024, C-020). All 23 records match Crossref, and no correction or retraction was found. Ref. 20 (C-011, full text) does not support the inference from a missing photovoltage to low oxygen-defect content. Ref. 14 (C-008) does not support either of its uses (electron irradiation, not phonon modes or visible-light vacancy formation). Refs. 7, 10, 12, 18, 19, 22 and 23 support their sentences in part: the cited works exist and bear on the topic but not on the specific step (refs. 18 and 19 concern dark critical current and current-driven self-heating, refs. 22 and 23 single-photon vortex pairs in 2D films). Ref. 11 supports its sentence as written, which is limited to underdoped films. Refs. 3, 9, 13 (C-001, C-003, C-007) could be reached as records only, and ref. 21 (C-012) could not be checked for the 70-80 nm penetration depth because its abstract does not give it.

## 7. Methods

Eight topics (`05_methods.md`). Sample preparation is documented but the structural numbers lack uncertainties and the c-axis fraction rests on the missing Note 1 (Topic 1). The illumination dose is under-specified: the calibration is in Fig. S2, the sample size is not given, and the wavelength series has no stated power (Topic 2). Film temperature under light is the central gap (Topic 3). Tc is extracted with three definitions, which is sound, but Rn at 90 K is only 3-4 K above the dark onset and the text and figures disagree in places (Topic 4). Replication is absent and the dark values of the same films differ between figures by 0.97 K in Tc(onset) and about 4 K in Tc(zero) (Topic 5). The field and I-V controls lack a dark reference (Topic 6). The mechanism rests on correlations that a small temperature offset also produces (Topic 7). Data are available "upon reasonable request" and the supplement was not supplied (Topic 8). Of the 28 checklist items, 24 are answered "departs", 2 "complies" (P-11, P-17) and 2 "not enough detail to tell" (P-7, P-15).

## 8. What would settle the open questions

Most decisive first. The first three are the smallest set that would resolve the Critical findings.

1. A measurement of the film's own temperature under illumination at each power (sensor on or anchored to the film), or a reference superconductor of known Tc mounted alongside, with dark and illuminated R-T curves compared at fixed film temperature (H-04, C-02).
2. The power series repeated in random order on at least two cool-downs, with error bars, all powers (including the 833.0 mW cm-2 point of the 300 nm film) in one figure, and the dark Tc measured after illumination (G-01, G-02, D-01).
3. At least one direct probe of a proposed mechanism over the same powers: c-axis parameter or Raman O(4) mode for oxygen content, pump-probe or similar for carrier and lattice dynamics (H-01, H-02, H-07, H-08).
4. A dark 9 T curve for both films, several fields and angles, and the field series at several powers including one in Dome II (F-02, F-05, H-02, H-03).
5. The supplement (Note 1, Figs. S1-S7), the raw R-T and I-V files, and the beam profile, sample size and power-meter uncertainty (B-03, B-04, B-08, C-02, D-05).
6. A second substrate, and a thickness series with at least three thicknesses (E-02, E-03).
7. Optical constants of the films at the wavelengths used and a wavelength series at fixed absorbed power or photon flux (C-01, C-04, F-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: Tc has two distinct dome-shaped regions with dual maxima as a function of laser power | established in part |
| G-02: a two-dome superconducting phase diagram is established | established in part |
| H-04: heat dissipation ensures the double dome reflects genuine nonequilibrium dynamics and not thermal artefacts | not established |
| H-07: the behaviour is attributed to oxygen stoichiometry, nonequilibrium carriers and lattice dynamics | not established |
| H-08: rich nonequilibrium superconducting dynamics, a tunable double-dome Tc evolution | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Opening statement on laser-induced nonequilibrium dynamics | 1 | Partially Supported | Cosmetic | Medium |
| A-02 | Oxygen-content numbers attributed to ref. 3 | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Oxygen-vacancy sites and ordering | 1 | Supported | none | Medium |
| A-04 | Formation energies of 1.35 to 1.91 eV attributed to ref. 7 | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Formation energies "fall into the visible light energy range", so illumination can "induce the excitation of oxy... | 2 | Unsupported | Major | Medium |
| A-06 | Light enhances Tc in underdoped YBCO through oxygen migration and chain-to-plane charge transfer | 1 | Supported | none | Medium |
| A-07 | Transient photoinduced superconductivity linked to phonon modes | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | "High-quality" YBCO films | 1 | Partially Supported | Minor | Medium |
| B-02 | XRD "confirms" c-axis epitaxial growth | 1 | Partially Supported | Minor | High |
| B-03 | c-axis volume fraction of 99.95 % | 1 | Cannot Evaluate | Minor | Low |
| B-04 | c-axis lattice parameters 11.714 A and 11.697 A | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Smaller c-axis in the 15 nm film "indicates" stronger in-plane tensile strain | 1 | Unsupported | Minor | Medium |
| B-06 | "The YBCO films are optimally doped" | 2 | Partially Supported | Minor | Medium |
| B-07 | Tc values of the two films | 1 | Supported | none | High |
| B-08 | Laser spot size and calibration | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Tc rises with wavelength to a maximum at 800 nm, then falls | 2 | Partially Supported | Minor | Medium |
| C-02 | Ramp-rate controls "eliminate" the thermocouple-accuracy problem | 2 | Unsupported | Major | Medium |
| C-03 | Tc and Rn vary in opposite directions with wavelength | 1 | Supported | none | Medium |
| C-04 | Shorter wavelengths "more effectively" break Cooper pairs | 2 | Unsupported | Minor | Medium |
| C-05 | An "anomalous behavior" at 900 nm | 1 | Partially Supported | Minor | Medium |
| C-06 | The 900 nm anomaly is a match to an oxygen-vacancy energy level | 2 | Unsupported | Minor | Medium |
| D-01 | Initial slight enhancement of Tc(onset) up to 27.7 mW cm-2 | 2 | Supported | none | Medium |
| D-02 | Minimum of Tc(onset) "of 71.2 K at 155.9 mW cm-2" | 1 | Partially Supported | Minor | High |
| D-03 | Rapid recovery of Tc(onset) to 81.6 K at 181.4 mW cm-2 and a second suppression | 2 | Supported | none | Medium |
| D-04 | Rn at 90 K is non-monotonic with power | 1 | Supported | none | High |
| D-05 | I-V hysteresis as weak links or competition between regions, and as hot spots "under light illumination" | 1 | Unsupported | Minor | Medium |
| D-06 | "No variation of I-V curves or open circuit voltage" under illumination | 1 | Unsupported | Minor | Medium |
| D-07 | Absence of a photovoltaic effect "indicates a relatively low concentration of oxygen defects" | 1 | Unsupported | Minor | High |
| E-01 | The 15 nm film shows a similar evolution of Tc with power, with a less pronounced suppression | 2 | Supported | none | Medium |
| E-02 | The similarity shows intrinsic carrier dynamics "rather than effects originating from substrate interactions" | 2 | Partially Supported | Major | Medium |
| E-03 | Peak position and suppression "varying with film thickness, reflecting the influence of dimensionality" | 2 | Unsupported | Minor | Medium |
| F-01 | 9 T broadens the transition and suppresses Tc(onset) and Tc(zero) | 1 | Supported | none | High |
| F-02 | One bump in dR/dT at 0 T, "two distinct bumps" at 9 T | 2 | Partially Supported | Minor | Medium |
| F-03 | In the 15 nm film 9 T does not change the normal-state resistance "relative to the dark condition" and dR/dT kee... | 1 | Partially Supported | Minor | Medium |
| F-04 | Penetration depth of 532 nm light in YBCO is 70-80 nm, so the 15 nm film is "fully penetrated" and one-fourth of... | 1 | Cannot Evaluate | Minor | Low |
| F-05 | The two humps arise from the intrinsic film and the laser-penetrated region | 2 | Unsupported | Major | Medium |
| G-01 | Tc has two distinct dome-shaped regions with dual maxima as a function of laser power (headline) | 3 | Partially Supported | Major | Medium |
| G-02 | The paper establishes "a two-dome superconducting phase diagram" (headline) | 2 | Partially Supported | Major | Medium |
| G-03 | A systematic investigation across thickness (15-300 nm), wavelength (400-900 nm) and field | 1 | Partially Supported | Minor | High |
| G-04 | Ref. 9 found a slight increase of Tc with 1-4 mW of laser power in a (100) YBCO/SrTiO3 film | 1 | Cannot Evaluate | Minor | Low |
| H-01 | Dome I from laser-induced oxygen diffusion and optimization of oxygen content, with Cooper-pair breaking | 2 | Unsupported | Major | Medium |
| H-02 | Dome II from competition between nonequilibrium carriers and lattice dynamics, "insights gleaned from magnetic f... | 3 | Unsupported | Major | Medium |
| H-03 | The 15 nm film's single dR/dT bump suggests weaker vortex effects and more dominant carrier-lattice coupling | 2 | Unsupported | Minor | Medium |
| H-04 | Heat dissipation is rapid, so the double-dome reflects genuine nonequilibrium dynamics and not thermal artefacts... | 3 | Unsupported | Critical | High |
| H-05 | The inverse trend of Tc and Rn "corroborates" photon-induced quasiparticle excitations and oxygen vacancy formation | 2 | Unsupported | Minor | Medium |
| H-06 | Localized heating "cannot be quantitatively excluded" and the interplay "remains unclear" | 1 | Supported | none | High |
| H-07 | The non-monotonic behaviour is attributed to oxygen stoichiometry, nonequilibrium carrier dynamics and lattice d... | 3 | Unsupported | Critical | High |
| H-08 | "Rich nonequilibrium superconducting dynamics, manifested as a tunable double-dome Tc evolution with laser power... | 3 | Unsupported | Critical | Medium |
| H-09 | The work provides "key insights into the competing interactions governing high-temperature superconductivity in... | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R.J. Cava et al., Structural anomalies at the disappearance of superconductivity in Ba2YCu3O7-d: Evidence for charge transfer from chains to planes..., doi:10.1016/0921-4534(88)90015-9 | metadata | unverified |
| C-002 | S.T. Hartman et al., Direct observation of apical oxygen vacancies in the high-temperature superconductor YBa2Cu3O7-x, Phys. Rev. Materials 3, 1148..., doi:10.1103/PhysRevMaterials.3.114806 | abstract | confirmed |
| C-003 | W. Markowitsch et al., Persistent photoconductivity in YBa2Cu3Ox by visible and UV excitation below Tc, Physica C 405, 173-178 (2004), doi:10.1016/j.physc.2004.01.023 | metadata | unverified |
| C-004 | J.F. Federici et al., Defect mechanism of photoinduced superconductivity in YBa2Cu3O6+x, Phys. Rev. B 52, 15592-15597 (1995), doi:10.1103/PhysRevB.52.15592 | abstract | confirmed |
| C-005 | W. Markowitsch et al., Persistent photoconductivity in oxygen-deficient and ion-irradiated YBa2Cu3Ox, Supercond. Sci. Technol. 22, 034011 (2009), doi:10.1088/0953-2048/22/3/034011 | abstract | confirmed |
| C-006 | S. Kaiser et al., Optically induced coherent transport far above Tc in underdoped YBa2Cu3O6+d, Phys. Rev. B 89, 184516 (2014), doi:10.1103/PhysRevB.89.184516 | abstract | confirmed |
| C-007 | W. Hu et al., Optically enhanced coherent transport in YBa2Cu3O6.5 by ultrafast redistribution of interlayer coupling, Nat. Mater. 13, 705-711 (2014), doi:10.1038/nmat3963 | metadata | unverified |
| C-008 | S.K. Tolpygo et al., Effect of oxygen defects on transport properties and Tc of YBa2Cu3O6+x: Displacement energy for plane and chain oxygen and imp..., doi:10.1103/PhysRevB.53.12462 | abstract | confirmed |
| C-009 | K. Il'in et al., Critical current of Nb and NbN thin-film structures: The cross-section dependence, Phys. Status Solidi C 2, 1680-1687 (2005), doi:10.1002/pssc.200460811 | abstract | confirmed |
| C-010 | A. Stockhausen et al., Adjustment of self-heating in long superconducting thin film NbN microbridges, Supercond. Sci. Technol. 25, 035012 (2012), doi:10.1088/0953-2048/25/3/035012 | abstract | confirmed |
| C-011 | F. Yang, M.Y. Han, F.G. Chang, Origin of photovoltaic effect in superconducting YBa2Cu3O6.96 ceramics, Sci. Rep. 5, 11504 (2015), doi:10.1038/srep11504 | full_text | corrected |
| C-012 | Y.B. Li et al., Raman studies of laser-written patterns in YBa2Cu3Ox films, J. Appl. Phys. 80, 2929-2934 (1996), doi:10.1063/1.363148 | abstract | confirmed |
| C-013 | A.M. Kadin, M. Leung, A.D. Smith, Photon-assisted vortex depairing in two-dimensional superconductors, Phys. Rev. Lett. 65, 3193-3196 (1990), doi:10.1103/PhysRevLett.65.3193 | abstract | confirmed |
| C-014 | J.P. Walko, S.V. Rao, D.J. Van Harlingen, Photon-induced vortex-antivortex pair creation in superconducting films, Supercond. Sci. Technol. 7, 246..., doi:10.1088/0953-2048/7/5/004 | abstract | confirmed |
| C-015 | J.D. Jorgensen et al., Oxygen ordering and the orthorhombic-to-tetragonal phase transition in YBa2Cu3O7-x, Phys. Rev. B 36, 3608-3616 (1987), doi:10.1103/PhysRevB.36.3608 | abstract | confirmed |
| C-016 | A. Filippetti et al., Chain metallicity and competition between paramagnetism and antiferromagnetism in underdoped YBa2Cu3O6+x, Phys. Rev. B 78, 23..., doi:10.1103/PhysRevB.78.233103 | abstract | confirmed |
| C-017 | R. Arpaia et al., Transport properties of ultrathin YBa2Cu3O7-d nanowires: A route to single-photon detection, Phys. Rev. B 96, 064525 (2017), doi:10.1103/PhysRevB.96.064525 | abstract | confirmed |
| C-018 | G. Tafuri, J.R. Kirtley, Weak links in high critical temperature superconductors, Rep. Prog. Phys. 68, 2573 (2005), doi:10.1088/0034-4885/68/11/R03 | abstract | confirmed |
| C-019 | V.I. Kudinov et al., Persistent photoconductivity in YBa2Cu3O6+x films as a method of photodoping toward metallic and superconducting phases, Phys...., doi:10.1103/PhysRevB.47.9017 | abstract | confirmed |
| C-020 | R. El Hage et al., Disentangling photodoping, photoconductivity, and photosuperconductivity in the cuprates, Phys. Rev. Lett. 132, 066001 (2024), doi:10.1103/PhysRevLett.132.066001 | full_text | confirmed |
| C-021 | E.F. Talantsev et al., Hole doping dependence of critical current density in YBa2Cu3O7-d conductors, Appl. Phys. Lett. 104, 242601 (2014), doi:10.1063/1.4883483 | abstract | unverified |
| C-022 | G. Deutscher, Impact of pseudo-gap states on the pinning energy and irreversibility field of high temperature superconductors, APL Mater. 2, 096108..., doi:10.1063/1.4894781 | abstract | unverified |
| C-023 | N.E. Hussey, Phenomenology of the normal state in-plane transport properties of high-Tc cuprates, J. Phys.: Condens. Matter 20, 123201 (2008), doi:10.1088/0953-8984/20/12/123201 | abstract | unverified |
| C-024 | A.L. Solovjov et al., Effect of annealing on a pseudogap state in untwinned YBa2Cu3O7-d single crystals, Sci. Rep. 9, 9274 (2019), doi:10.1038/s41598-019-45286-w | abstract | unverified |
| C-025 | R. Arpaia et al., High-temperature superconducting nanowires for photon detection, Physica C 509, 16-21 (2015), doi:10.1016/j.physc.2014.09.017 | metadata | unverified |

## Appendix C: Limits of this review

- **Supplementary material.** Supplementary Note 1 and Figs. S1-S7 were not supplied and no ancillary files exist on the arXiv page. Claims that rest on them (B-03, B-04, B-08, C-02, D-05) were judged from the main text and the figure titles only.
- **Published version.** The arXiv listing names a related published record (doi:10.1063/5.0326529, Applied Physics Letters per Crossref). It was not read; the review concerns arXiv version v1.
- **References not read in full.** Abstract-level access only for refs. 7, 10, 11, 12, 14, 18, 19, 21, 22 and 23 (publisher pages of APS, AIP and Elsevier and the OSTI and DESY copies were refused by the network proxy or by bot checks); metadata only for refs. 1, 3, 9 and 13. Full text was read for ref. 20 and for El Hage et al. (C-020). Refs. 1, 2, 4, 5, 6, 8, 15, 16, 17 were not deep-dived; C-021 to C-025 are marked unverified because their use by the paper was not judged.
- **Figure readings.** All numbers read from plots (Tc, Rn, dR/dT) are visual readings of renderings at 100-400 dpi, accurate to about 0.3 K and 0.01 ohm; no data files were available.
- **Recollection.** The only statement made from recollection is that the doping values attributed to ref. 3 are the ones usually quoted for YBCO (`04_references/ref_3.md`); no verdict rests on it.
- **Method.** One agent, one context, no sub-agents, so the verification phase was not done in a fresh context. The technique and claim checklist cards were removed for this run (ablation test); only the seven core cards and ad hoc items P-24 to P-28 were used, so technique-specific checks that a card might have contributed were not made.
- **Interruption.** The run was interrupted by a usage limit after Phase 3 had been written for Groups A to E and was resumed; see `07_verification.md`.
