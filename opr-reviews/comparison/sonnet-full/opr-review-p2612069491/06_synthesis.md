# Review of "Non-monotonic Superconducting Transition in YBCO Thin Films under Laser Irradiation"

| | |
|---|---|
| Paper | arXiv:2612.06949, version v1 (4 Dec 2026) |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-14); the related DOI listed there was not opened |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: 15 of 17 outside sources the review relies on were opened (14 only at the level of abstracts, one in full), and two (refs 9 and 3 of the paper) could be checked only as bibliographic records. The supplementary material (Note 1, Figs. S1-S7) was not supplied.

## 1. Summary

The paper reports four-probe resistance against temperature of a 300 nm and a 15 nm YBCO film on MgO under continuous visible light, and presents a "two-dome" dependence of the apparent Tc on laser power, which it attributes to a combination of oxygen redistribution, nonequilibrium carriers and lattice dynamics. What holds: the films are c-axis oriented and superconduct near 82-87 K, light shifts the transition, and in one run on the 300 nm film the apparent Tc onset shows a deep, well-sampled dip (about 13 K) near 156 mW/cm2 with a recovery at 181 mW/cm2. What does not: no measurement of oxygen content, carrier dynamics or lattice is presented, the film temperature under light is neither measured nor estimated although the paper both asserts and concedes that heating is not excluded, the first "dome" is about 1 K and within the paper's own baseline spread, and no repeat, order control or error bar is shown. The mechanism claims and the "phase diagram" are therefore not established; the single most important reason is that the apparent Tc is read against the instrument thermometer while the film is illuminated.

**In plain language.** The authors shone laser light on thin superconducting films while cooling them and saw that the temperature at which the films lose their resistance moves around in a bumpy way as the light gets stronger. They suggest this reveals several microscopic effects at work. But the light also warms the film, and the paper never measures or calculates how much, so a simple heating or instrument effect has not been ruled out. The bumps were seen once, without repeats, and the small ones are no bigger than the differences between runs.

## 2. What the paper establishes

- The films are predominantly c-axis oriented (A-02, narrower than the epitaxy claimed), have a zero-resistance state (A-07, A-08 in part) and respond to a 9 T field as a superconducting transition does (D-01, D-03).
- Light at 400-900 nm shifts the resistance curves of the 300 nm film slightly toward lower temperature, and the Rn at 90 K moves oppositely (B-02, B-05); the two quantities are partly mechanically linked.
- Under 532 nm light of increasing power, the three Tc criteria of the 300 nm film move together (C-04) with a deep dip and a recovery (C-02, C-03, partly), and the I-V curves show the expected three classes (C-05).
- The authors state accurately that heating or hot spots cannot be quantitatively excluded (F-08).
- Background statements about apical vacancies near optimal doping and light-induced Tc increases in oxygen-deficient YBCO agree with the abstracts read (G-03, G-05).

Done well: the Tc criteria are defined; the transitions are shown in full (R(T) curves, not only extracted values); the same light and field protocols were applied to two thicknesses; and the paper states its own limits on heating.

## 3. Main problems

### 3.1 Critical

**Thermal artefacts are asserted away, not excluded (F-04, with F-01; also C-03, C-12, B-03).** The paper says fast electronic relaxation ensures the double-dome "reflects genuine nonequilibrium dynamics rather than thermal artifacts" (pp. 10-11) and one page later that heating or hotspots "cannot be quantitatively excluded". No absorbed power, thermal path, film temperature or heater control is given. Rn at 90 K rises with power in both films (Figs. 2f, 3d), the I-V curves show hysteretic loops the paper itself attributes to hot spots (Fig. 2h), and the quoted power density corresponds to up to 0.9 W in the beam (spot area 1.09 cm2). The ramp-rate control (Fig. S5, not supplied) tests thermal lag only. Open-access abstracts show that continuous optical and thermal stimulation of YBCO films can give the same response (C-006) and that 15-50 nm films have a bolometric optical response (C-007). A smooth heating law alone would not give a dip and recovery, so the dip needs one more ingredient, instrumental or physical; the review does not say which. Resolving it needs a measurement of the film temperature under light (for example, the film's own normal-state R(T) used as a thermometer, or a second sensor on the film) and a heater-for-light substitution test.

**The mechanism is a list of candidates (F-01).** The abstract attributes the behaviour to oxygen stoichiometry modulation, nonequilibrium carriers and lattice dynamics. The data are R(T), I-V and dR/dT only; the discussion says the interplay "remains unclear". Resolving it needs a probe of each proposed degree of freedom under light and a persistence test.

### 3.2 Major

- **The double-dome is one run per film, without error bars (E-01, C-03, C-10, E-02).** The dip in the 300 nm film is well sampled, but no repeat, power-order control or independent calibration is shown; the same nominal power marks the dip in films of different thickness, which an instrument setting would also produce. The 15 nm "second peak" is one point. Fig. 5 is a drawn curve with extrema that differ from the plotted data and omits the 833 mW/cm2 point shown in Fig. 2e. The phase-diagram wording is stronger than an apparent-Tc-against-nominal-power plot allows.
- **Dome I is about 1 K (0.4 K in the 15 nm film) against a baseline spread of about 1 K (C-01, A-08, F-02).** The dark Tc onset of the 300 nm film is 86.57 K (Fig. 1g), about 87.1 K (Fig. 2d) and about 86.1 K (Fig. 2g); Tc zero differs by 3-4 K between Fig. 1g and Figs. 2d and 2g, and by about 5 K for the 15 nm film (Fig. 1g against Fig. 3c).
- **"Optimally doped" is not established and conflicts with the oxygen mechanism (A-06, F-02).** Tc zero is 67.75 K for the 15 nm film, c = 11.714 A is given for the 300 nm film, and a pseudogap temperature of 130 K is quoted. If the films were at optimum, "optimisation of oxygen content" could not raise Tc. No oxygen content is measured; no persistence of the effect is tested (C-005 shows that established photodoping is persistent).
- **Intrinsic versus substrate (C-12).** Similar behaviour on one substrate at two thicknesses does not separate carrier dynamics from heating or instrument effects.
- **Two-bump derivative at 9 T (D-06).** No dark 9 T curve is shown; multi-step transitions in field occur in films without light, and the cited vortex-pair work concerns two-dimensional films (C-008, C-009). The plotted second feature is a shoulder (D-02).
- **Missing supplement (B-01, B-03).** The laser calibration and thermometry control are in Figs. S2 and S5, which were not supplied.
- **Mechanism sentences without tests (F-03, F-06).** Balance of pair breaking and thermalisation, and the Dome II attribution to carriers and lattice, are stated as a story, and the paper itself calls the Dome II origin unclear.
- **Wavelength interpretation (B-06).** The trend is 0.1-0.3 K, equal-power or equal-flux conditions are not stated, and photon energy cannot be separated from absorbed power.

## 4. Minor and cosmetic points

- Text says Tc onset minimum is 71.2 K at 155.9 mW/cm2; the plotted onset is about 74 K and 71.2 K matches Tc zero (C-02).
- The "anomaly" at 900 nm is 0.1-0.2 K from the 800 nm point (B-07); the 1.38 eV photon-energy arithmetic is right but a formation energy is not an excitation level (B-08, F-09).
- "Fully penetrated" versus "one-fourth penetrated" ignores exponential absorption (D-05); the 70-80 nm depth could not be checked (D-04).
- The photovoltage claim shows no data and its inference to oxygen-defect concentration is not supported by ref. 20, which was read in full (C-08, C-09).
- Refs 18 and 19 concern current-driven self-heating, not illumination (C-07); ref. 14 concerns electron-irradiation damage, not visible-light vacancy formation or phonon modes (F-05, G-06).
- Tc-Rn anticorrelation is largely mechanical because Rn is read 3 K above the onset (B-05, F-05).
- Cosmetic: "Optimial" (G-02); Fig. 4 text cites Fig. S6 where S7 is probably meant (D-01); "dark condition" in the 15 nm paragraph while the comparison is 0 T and 9 T under light (D-03); HAADF versus ADF in Fig. 1d (A-09); the abstract's "thickness-dependent (15-300 nm)" covers two thicknesses; ref. 7 lacks its article number; Fig. 5 caption (300 nm) versus text (both films) (E-02).
- Not treated as claims but noted: no text addressed to a reviewer or an AI system was found.

## 5. Concerns raised at intake

None: this was a standard review.

## 6. References

All 23 reference records match their citations. Read in this run: ref. 20 in full (does not support the oxygen-defect inference); refs 7, 11, 14, 18, 19, 21, 22, 23, 10, 12, 13 and 17 at abstract level. Ref. 14 does not support the use made of it on abstract evidence (electron irradiation, 8.4 eV displacement energy); refs 18 and 19 support current-driven self-heating only; refs 22 and 23 concern two-dimensional films; ref. 7 supports the apical-vacancy statement but its energies could not be checked; the penetration depth of ref. 21 could not be checked. Refs 9 and 3 could not be read beyond their records. Two uncited sources (C-006, C-007) were used as benchmarks only.

## 7. Methods

Sound in part: Tc criteria defined, full R(T) curves shown, field response consistent with a superconducting transition, TEM thicknesses. Gaps: film temperature and absorbed power (Topic 1, 2), reproducibility and baselines (Topic 3), oxygen content, epitaxy and XRD of the 15 nm film (Topic 4), measurement current and Rn reference (Topic 5), dark 9 T control (Topic 6), cross-figure consistency (Topic 7), supplement and data availability (Topic 8). See `05_methods.md`.

## 8. What would settle the open questions

Smallest set for the Critical findings, first:

1. Measure the film temperature under light: use the film's own calibrated normal-state R(T) or a second sensor, and compare with a resistive-heater substitution at equal power (F-04, F-01).
2. Repeat the 532 nm power series with reversed and randomised order, on at least two films, with an independent power calibration, and show every run (E-01, C-03, C-01).
3. Report absorbed power for both films and wavelengths, and run the wavelength series at equal absorbed power with error bars (B-01, B-04, B-06).
4. Oxygen content, in-plane epitaxy and XRD of the 15 nm film, and a persistence test after illumination (A-06, F-02).
5. A dark 9 T R(T) of the 300 nm film and a power dependence of the second derivative feature (D-06).
6. Supply the supplement and the raw data behind Figs. 2g and 3c.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: two dome-shaped regions of Tc against power | established in part (a dip with recovery in one run; first dome within baseline spread) |
| E-02: two-dome superconducting phase diagram | established in part (a schematic of apparent Tc against nominal power) |
| F-01: synergistic oxygen, carrier and lattice mechanism | not established |
| F-04: structure reflects nonequilibrium dynamics, not thermal artifacts | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-quality films | 1 | Partially Supported | Minor | Medium |
| A-02 | c-axis epitaxial growth | 1 | Partially Supported | Minor | High |
| A-03 | 99.95% c-axis fraction | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | c-axis lattice parameters | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Strain from c-axis shift | 1 | Partially Supported | Minor | Medium |
| A-06 | Optimally doped | 1 | Unsupported | Major | Medium |
| A-07 | Pseudogap temperature | 1 | Supported | none | Medium |
| A-08 | Baseline Tc values | 1 | Partially Supported | Major | Medium |
| A-09 | STEM shows crystalline quality | 1 | Partially Supported | Minor | High |
| B-01 | Spot size and laser calibration | 1 | Cannot Evaluate | Major | Medium |
| B-02 | Curves separate under light | 1 | Supported | none | Medium |
| B-03 | Ramp-rate control | 2 | Cannot Evaluate | Major | Medium |
| B-04 | Tc versus wavelength | 2 | Partially Supported | Minor | Medium |
| B-05 | Tc opposite to Rn | 1 | Supported | none | Medium |
| B-06 | Pair breaking by photon energy | 2 | Unsupported | Minor | Medium |
| B-07 | Anomaly at 900 nm | 1 | Unsupported | Minor | Medium |
| B-08 | 1.38 eV matches vacancy level | 2 | Unsupported | Minor | Medium |
| C-01 | Slight Tc enhancement (Dome I) | 2 | Partially Supported | Major | Medium |
| C-02 | Suppression to a minimum | 1 | Partially Supported | Minor | Medium |
| C-03 | Sharp recovery and second suppression | 2 | Partially Supported | Major | Medium |
| C-04 | Tc zero and half-Rn follow | 1 | Supported | none | Medium |
| C-05 | Three classes of I-V curve | 1 | Supported | none | Medium |
| C-06 | Meaning of hysteretic I-V loops | 1 | Unsupported | Minor | Medium |
| C-07 | Hot spots under illumination | 1 | Partially Supported | Minor | Medium |
| C-08 | No photovoltage observed | 1 | Unsupported | Minor | Medium |
| C-09 | Low oxygen-defect concentration | 1 | Unsupported | Minor | High |
| C-10 | 15 nm film: two features | 2 | Partially Supported | Major | Medium |
| C-11 | 15 nm similar, less suppressed | 2 | Partially Supported | Major | Medium |
| C-12 | Intrinsic, not substrate | 2 | Unsupported | Major | Medium |
| D-01 | 9 T broadens the transition | 1 | Supported | none | High |
| D-02 | Two bumps at 9 T | 2 | Partially Supported | Minor | Medium |
| D-03 | 15 nm film: single bump | 1 | Supported | none | Medium |
| D-04 | 70-80 nm penetration depth | 1 | Cannot Evaluate | Minor | Low |
| D-05 | Fully versus one-fourth penetrated | 1 | Partially Supported | Minor | Medium |
| D-06 | Two humps from irradiated and deeper film | 2 | Unsupported | Major | Medium |
| E-01 | Two dome-shaped regions in Tc against power | 2 | Partially Supported | Major | Medium |
| E-02 | Two-dome phase diagram | 3 | Partially Supported | Major | High |
| E-03 | Prior support for Dome I | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Dimensionality | 2 | Unsupported | Minor | Medium |
| F-01 | Synergistic mechanism | 3 | Unsupported | Critical | High |
| F-02 | Dome I from oxygen optimisation | 2 | Unsupported | Major | Medium |
| F-03 | Pair breaking and thermalisation balance | 2 | Unsupported | Major | Medium |
| F-04 | Thermal artifacts excluded | 3 | Unsupported | Critical | High |
| F-05 | Tc-Rn inverse trend corroborates mechanism | 2 | Unsupported | Minor | Medium |
| F-06 | Dome II origin | 2 | Unsupported | Major | High |
| F-07 | 15 nm: weaker vortex effects | 2 | Unsupported | Minor | Medium |
| F-08 | Heating cannot be excluded | 1 | Supported | none | High |
| F-09 | Formation energy equals visible photon energy | 2 | Unsupported | Minor | Medium |
| G-01 | Nondestructive and essential for devices | 1 | Unsupported | Minor | Medium |
| G-02 | Doping values | 1 | Supported | none | Low |
| G-03 | Apical vacancies near optimum | 1 | Supported | none | Medium |
| G-04 | Formation energies 1.35-1.91 eV | 1 | Cannot Evaluate | Minor | Low |
| G-05 | Light can raise Tc in underdoped YBCO | 1 | Supported | none | Medium |
| G-06 | Phonon-mode link for transient superconductivity | 1 | Partially Supported | Minor | Medium |
| G-07 | Key insights | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S.T. Hartman et al., Direct observation of apical oxygen vacancies in the high-temperature superconductor YBa2Cu3O7-x, Phys. Rev. Mater. 3, 114806 (2019) | abstract | confirmed |
| C-002 | Y.B. Li et al., Raman studies of laser-written patterns in YBa2Cu3Ox films, J. Appl. Phys. 80, 2929-2934 (1996) | abstract | confirmed |
| C-003 | S.K. Tolpygo, Effect of oxygen defects on transport properties and Tc of YBa2Cu3O6+x: displacement energy for plane and chain oxygen, Phys. Rev. B 53, 12462-12474 (1996) | abstract | confirmed |
| C-004 | F. Yang, M.Y. Han, F.G. Chang, Origin of photovoltaic effect in superconducting YBa2Cu3O6.96 ceramics, Sci. Rep. 5, 11504 (2015) | full_text | confirmed |
| C-005 | W. Markowitsch et al., Persistent photoconductivity in oxygen-deficient and ion-irradiated YBa2Cu3Ox, Supercond. Sci. Technol. 22, 034011 (2009) | abstract | confirmed |
| C-006 | Y. Liu, J.F. Whitaker, C. Uher, S.Y. Hou, Pulsed terahertz-beam spectroscopy as a probe of the thermal and quantum response of YBa2Cu3O7-d superfluid, Appl. Phys. Lett. 67, 3022-3024 (1995) | abstract | confirmed |
| C-007 | P. Probst, A.D. Semenov, M. Ries, A. Hoehl et al., Nonthermal response of YBa2Cu3O7-d thin films to picosecond THz pulses, Phys. Rev. B 85, 174511 (2012) | abstract | confirmed |
| C-008 | J.P. Walko, S.V. Rao, D.J.V. Harlingen, Photon-induced vortex-antivortex pair creation in superconducting films, Supercond. Sci. Technol. 7, 246 (1994) | abstract | confirmed |
| C-009 | A.M. Kadin, M. Leung, A.D. Smith, Photon-assisted vortex depairing in two-dimensional superconductors, Phys. Rev. Lett. 65, 3193-3196 (1990) | abstract | confirmed |
| C-010 | K. Il'in et al., Critical current of Nb and NbN thin-film structures: The cross-section dependence, Phys. Status Solidi C 2, 1680-1687 (2005) | abstract | confirmed |
| C-011 | A. Stockhausen et al., Adjustment of self-heating in long superconducting thin film NbN microbridges, Supercond. Sci. Technol. 25, 035012 (2012) | abstract | confirmed |
| C-012 | J.F. Federici et al., Defect mechanism of photoinduced superconductivity in YBa2Cu3O6+x, Phys. Rev. B 52, 15592-15597 (1995) | abstract | confirmed |
| C-013 | S. Kaiser et al., Optically induced coherent transport far above Tc in underdoped YBa2Cu3O6+d, Phys. Rev. B 89, 184516 (2014) | abstract | confirmed |
| C-014 | W. Hu et al., Optically enhanced coherent transport in YBa2Cu3O6.5 by ultrafast redistribution of interlayer coupling, Nat. Mater. 13, 705-711 (2014) | abstract | confirmed |
| C-015 | W. Markowitsch et al., Persistent photoconductivity in YBa2Cu3Ox by visible and UV excitation below Tc, Physica C 405, 173-178 (2004) | metadata | unverified |
| C-016 | R.J. Cava et al., Structural anomalies at the disappearance of superconductivity in Ba2YCu3O7-d: Evidence for charge transfer from chains to planes, Physica C 156, 523-527 (1988) | metadata | unverified |
| C-017 | F. Tafuri, J.R. Kirtley, Weak links in high critical temperature superconductors, Rep. Prog. Phys. 68, 2573 (2005) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Note 1 and Figs. S1-S7 were not supplied and the arXiv page shows no ancillary files; claims A-03, A-04, B-01 and B-03 rest on them and received Cannot Evaluate.
- Figure values were read from rendered pages at 100-220 dpi and are approximate to about 0.2 K; the paper gives no table of plotted values. Statements that depend on them (C-01, C-02, C-03, C-10, E-02) carry Medium confidence.
- Outside sources were mostly opened at abstract level because publisher full texts returned 403 or were blocked by the network settings: refs 7, 11, 14, 18, 19, 21, 22, 23, 10, 12, 13 and 17. Refs 9 and 3 were confirmed as records only; claims E-03 and G-04 stay Cannot Evaluate and G-02 carries Low confidence.
- The review's literature on bolometric and thermal response of YBCO films (C-006, C-007) is two abstracts; a fuller review of the optical response of YBCO films was not undertaken.
- The thermal estimate in F-04 uses assumptions of the reviewer (sample area, absorbed fraction, thermal resistance) and shows only that heating cannot be dismissed. It is not a result.
- The related DOI shown on the arXiv page (10.1063/5.0326529) was not opened.
- One agent ran all phases; no sub-agent was used.
