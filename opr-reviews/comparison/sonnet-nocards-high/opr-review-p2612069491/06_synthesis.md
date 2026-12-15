# Review of "Non-monotonic Superconducting Transition in YBCO Thin Films under Laser Irradiation"

| | |
|---|---|
| Paper | arXiv:2612.06949, v1 |
| Notices on the paper | none found on the arXiv landing page (opened in this run); the related journal DOI listed there, 10.1063/5.0326529, could not be resolved |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique cards removed for an ablation test |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Sources that remain unverified: ref 9 and ref 3 of the paper (bibliographic record only), and two checklist benchmarks (JCGM 100:2008 and Hussey 2008). Statements resting on them are marked as unverified in the claim blocks (F-12, F-14).

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Eight supplementary items (Supplementary Note 1 and Figs. S1-S7) are cited by the paper but were not supplied, and several references were read only at abstract level (Appendix C).

## 1. Summary

The paper reports resistance-versus-temperature curves of a 300 nm and a 15 nm YBCO film on MgO under visible laser illumination in a cryostat. In the 300 nm film, Tc-onset rises by about 1 K at low 532 nm power, falls to about 74 K, recovers to 81.6 K between 155.9 and 181.4 mW/cm2, and then falls again; the 15 nm film shows a milder version. The authors call this a double dome, attribute it to oxygen redistribution, nonequilibrium carriers and lattice dynamics, and say thermal artifacts are excluded. What holds: the sample characterization is reasonable for the 300 nm film, and the plotted Tc(P) curve of the 300 nm film has a clear fall-recovery-fall shape in a single series. What does not: the paper never measures the film temperature under up to about 0.9 W of incident light, concedes elsewhere that heating cannot be excluded, shows no probe of oxygen, carriers or lattice, has no repeats or uncertainties (its own dark baselines differ by about 1 K in Tc-onset), and the second dome in the 15 nm film is a single point. The most important reason is that the mechanism and the exclusion of heating are asserted, not measured.

**In plain language.** The authors shone laser light on thin films of a high-temperature superconductor and watched the temperature at which they lose electrical resistance. That temperature went up slightly, down, back up, and down again as the light got stronger. They explain this with several physical processes, but they did not measure the film's actual temperature under the light, so simple heating by the laser could produce similar effects. They also admit they cannot rule it out. The pattern itself may be real, but its explanation is not shown.

## 2. What the paper establishes

- Films of good crystalline quality were grown, at least for the 300 nm film: strong c-axis (00l) XRD peaks, a-axis grains and Y2O3 present but weak, TEM thickness and sharp interfaces (A-01, A-06, A-07; A-08 in part).
- In one 300 nm series under 532 nm light, Tc-onset recovers from about 74 K to 81.6 K between 155.9 and 181.4 mW/cm2 through several intermediate points, and Tc-zero and Tc-0.5Rn follow the same shape (C-03, C-04); Rn(90 K) varies non-monotonically with power (C-05).
- A 15 nm film shows a dip in Tc with power and a weaker, one-point recovery (D-03 in part).
- Rn and Tc change in opposite senses across wavelengths, by about 1 percent and 0.3 K (B-02).
- At 9 T under light both films show broadened transitions; the 15 nm film has a single dR/dT bump (E-01, E-05).
- Background literature on light-induced persistent Tc increases in oxygen-deficient YBCO is correctly invoked (F-15).
- Methods done well: raw R-T curves are shown (Fig. 2e, 3b); Tc-onset, Tc-0.5Rn and Tc-zero show the same pattern, so the shape does not depend on the Tc definition; photon-energy arithmetic is correct (1.378 eV at 900 nm).

## 3. Main problems

### 3.1 Critical

**Film temperature under illumination is not established (C-06, F-04, F-05; Cannot Evaluate, Unsupported).** The plotted temperature is the PPMS thermometer reading. The spot has radius 5.9 mm (area 1.09 cm2), so 833.0 mW/cm2 is about 0.91 W incident and 172.9 mW/cm2 about 0.19 W. The only control mentioned is a ramp-rate comparison in Fig. S5 (not supplied), which tests thermal lag and not a steady offset between film and thermometer. The paper describes its I-V loops as hot-spot behavior (pp. 6-7) and concedes that localized heating 'cannot be quantitatively excluded' (p. 11), yet claims thermal artifacts are excluded (p. 10) on the basis of 'fast energy relaxation' in the electron system, which is irrelevant to steady-state heating under continuous light. A rough check of Rn against Tc shifts gives a mixed picture (about 20 K equivalent against a 13 K shift in the 15 nm film at 833 mW/cm2; about 36 K against 6 K in the 300 nm film at 240 mW/cm2) that neither shows nor excludes uniform heating. Resolved by: an on-sample or film-resistance thermometer under illumination and a thermal model with absorbed power.

**The three-part mechanism is asserted, not measured (F-03, G-03; Unsupported).** No data probe oxygen content, carrier dynamics or lattice dynamics. The paper itself says the interplay 'remains unclear'. 'Key insights into the competing interactions' (G-03) therefore is not delivered. Resolved by: a persistence test, in situ Raman or XRD under light, and Hall or time-resolved data.

### 3.2 Major

- **Dome I is not distinguished from run-to-run variation (C-01, D-01, F-01).** The rise is 1.0 K (300 nm) and 0.4 K (15 nm); the paper's own dark Tc-onset for the 300 nm film is 86.57 K, 86.1 K and about 87.1 K in three figures, and the 15 nm 'peak' of 82.1 K equals the dark value in Fig. 1g. No uncertainty, repeat or reversed sweep.
- **Dome II in the 15 nm film is one point (D-02).** Tc-onset at 241.8 mW/cm2 is about 3 K above its neighbors, with none between 172.9 and 241.8 mW/cm2.
- **Substrate effects are not excluded (D-04, Partially Supported).** The same pattern at 15 and 300 nm argues against interface-confined effects, but two films on one MgO substrate cannot exclude heat sinking or other substrate roles, nor show the cause is intrinsic.
- **The Fig. 4 two-bump argument has no dark control and does not fit the zero-field data (E-03, F-08).** The second dR/dT feature is a shoulder (E-02); no dark 9 T curve or field orientation is given; a top-layer-only picture would give zero resistance near the dark Tc-zero at 0 T, but Fig. 4a shows it near 77-78 K.
- **The oxygen mechanism for Dome I is in tension with the paper's own statements (F-06, A-05, C-09).** The films are said to be optimally doped with a low oxygen-defect concentration, in which case oxygen optimization cannot raise Tc; the 15 nm film has Tc-zero of 67.75 K against a stated 92 K optimum.
- **Power calibration is not available (C-11)** and the phase-diagram graphic omits the 833 mW/cm2 point and is a drawn curve (F-02). G-02: 'nonequilibrium dynamics' is inferred and 'tunable' is not shown.
- **Heat dissipation is asserted to sustain the non-monotonicity (F-05)** with no thermal data.

## 4. Minor and cosmetic points

- C-02 (Contradicted, Cosmetic): the text gives 71.2 K as the Tc-onset minimum; Fig. 2g and Fig. 5 show about 74-75 K, and 71.2 K is the Tc-zero.
- B-05 (Contradicted, Cosmetic): 532 nm is not among the six wavelengths measured, and Fig. 2d shows at most 0.4 K suppression, not a large one.
- Wavelength series (B-01, B-03, B-04): a 0.3 K spread at an unstated power; the 900 nm 'anomaly' is 0.15 K; the quoted 1.35-1.91 eV range spans 649-918 nm, so 900 nm is not special.
- Rn differs between figures by factors of about 2.3 (300 nm) and about 4 (15 nm) (Methods topic 4); dark Tc-zero differs by about 4 K.
- C-09: the absence of a photovoltage does not indicate a low oxygen-defect concentration; ref 20 ties the photovoltage to metal contacts.
- Fig. 1e labels the first peak '(100)', probably (001); Fig. S6 cited for field data but listed as the I-V figure; Fig. S7 not cited; the Fig. 5 caption and text disagree on which films it uses.
- Citations: ref 14 does not support the phonon-mode statement or photon-induced vacancy formation (F-10, F-13); refs 18 and 19 describe current-driven, not light-driven, hot spots (C-08); refs 22 and 23 concern two-dimensional films (E-03).
- G-01: 'thickness-dependent (15-300 nm)' is two films; 'systematically' overstates one field value and one wavelength series on one film.

## 5. Concerns raised at intake

None (standard review). The request stated a standard review and asked for no waiting for answers.

## 6. References

Seven high-priority references and four medium-priority ones were read (Phase 4). Supported in their use: refs 10 and 11 (abstracts: persistent light-induced conductivity and Tc increase in oxygen-deficient YBCO). Supported in part: refs 7, 19, 22 and 23 (abstracts). Not supporting: ref 14 (electron irradiation, not phonon modes or photon-induced vacancy formation) and ref 20 (full text: photovoltage arises at metal contacts and is not linked to oxygen defects). Could not be judged: ref 9 (metadata only), ref 18 and ref 21 (abstracts do not address the cited point; full texts not reached). Ref 3 was not opened. All 23 reference records match in Crossref and none carries a notice.

## 7. Methods

Nine topics (`05_methods.md`): film temperature under illumination (gap), illumination metrology (gap, calibration unseen), reproducibility and history (gap), consistency between figures (gap), data processing (raw curves shown; derivative method and the omitted point are gaps), sample preparation (largely sound for the 300 nm film), magnetotransport control (gap), probes of mechanism (gap), availability (gap). No verdict changed in Phase 5.

## 8. What would settle the open questions

Smallest set that would resolve the Critical findings, most decisive first:

1. Film temperature under illumination: a thermometer on the sample or the film's own calibrated resistance, plus a thermal model with absorbed power (C-06, F-04).
2. Repeat power series on several films, in randomized and reversed order, with an uncertainty on Tc (F-01, C-01, D-02).
3. A persistence test and in situ Raman or XRD under light (F-03, F-06).
4. Fig. S2 and S5, with beam profile and uncertainty (C-11, C-06).
5. A dark 9 T R-T curve with field orientation, and field series on several thicknesses (E-03).
6. The same power series on a different substrate (D-04).
7. A dense wavelength scan at equal absorbed power with uncertainties (B-01, B-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: A non-monotonic Tc(P) is plotted in two films | established in part |
| F-03: No measurement probes oxygen, carriers or lattice | not established |
| F-04: No film-temperature measurement | not established |
| G-02: A non-monotonic steady-state Tc(P) is shown in two films | established in part |
| G-03: The paper itself says the interplay of the proposed mechanisms remains unclear | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | c-axis epitaxial texture from XRD | 1 | Supported | none | Medium |
| A-02 | 99.95 percent c-axis fraction | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | c-axis lattice parameters | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | strain interpretation of the c-axis difference | 1 | Partially Supported | Minor | Medium |
| A-05 | films are optimally doped | 2 | Partially Supported | Major | Medium |
| A-06 | pseudogap temperature T* | 1 | Supported | none | Medium |
| A-07 | baseline Tc values | 1 | Supported | none | Medium |
| A-08 | high-quality films | 1 | Partially Supported | Minor | Medium |
| B-01 | Tc versus wavelength | 2 | Partially Supported | Minor | Medium |
| B-02 | Tc and Rn anticorrelated across wavelengths | 1 | Supported | none | Medium |
| B-03 | shorter wavelength breaks Cooper pairs more effectively | 2 | Unsupported | Minor | Low |
| B-04 | 900 nm photon energy matches a vacancy level | 2 | Unsupported | Minor | Medium |
| B-05 | 532 nm chosen where Tc is largely suppressed | 1 | Contradicted | Cosmetic | High |
| C-01 | Dome I rise of Tc-onset | 2 | Partially Supported | Major | Medium |
| C-02 | Tc-onset minimum of 71.2 K | 2 | Contradicted | Cosmetic | High |
| C-03 | Tc-onset recovery to 81.6 K | 2 | Supported | none | Medium |
| C-04 | Tc-zero and Tc-0.5Rn follow the same trend | 1 | Supported | none | High |
| C-05 | Rn(90 K) is non-monotonic | 1 | Supported | none | Medium |
| C-06 | ramp-rate control removes thermometry error | 2 | Cannot Evaluate | Critical | Medium |
| C-07 | hysteretic I-V curves and weak links | 1 | Partially Supported | Minor | Medium |
| C-08 | hot spots under light in wires (refs 18, 19) | 1 | Partially Supported | Minor | Medium |
| C-09 | negligible photovoltaic effect implies few oxygen defects | 2 | Unsupported | Minor | High |
| C-10 | 532 nm penetration depth of 70-80 nm | 2 | Cannot Evaluate | Minor | Low |
| C-11 | laser spot size and intensity calibration | 2 | Cannot Evaluate | Major | Medium |
| D-01 | 15 nm Tc-onset rise and fall | 2 | Partially Supported | Minor | Medium |
| D-02 | 15 nm second peak at 241.8 mW/cm2 | 2 | Partially Supported | Major | Medium |
| D-03 | 15 nm and 300 nm evolve similarly | 2 | Partially Supported | Minor | Medium |
| D-04 | intrinsic rather than substrate effects | 2 | Partially Supported | Major | Medium |
| D-05 | dimensionality explains thickness differences | 2 | Unsupported | Minor | Medium |
| E-01 | 9 T broadens the transition | 2 | Supported | none | Medium |
| E-02 | one bump at 0 T, two at 9 T | 2 | Partially Supported | Minor | Medium |
| E-03 | two humps from irradiated and unirradiated regions | 2 | Unsupported | Major | Medium |
| E-04 | 9 T does not change Rn in the 15 nm film | 1 | Partially Supported | Minor | Medium |
| E-05 | single dR/dT bump in the 15 nm film | 1 | Supported | none | Medium |
| F-01 | double-dome Tc versus laser power | 3 | Partially Supported | Major | Medium |
| F-02 | two-dome phase diagram | 2 | Partially Supported | Major | Medium |
| F-03 | attribution to oxygen, carriers and lattice | 3 | Unsupported | Critical | High |
| F-04 | genuine nonequilibrium dynamics, not thermal artifacts | 3 | Unsupported | Critical | High |
| F-05 | heat dissipation sustains the nonmonotonicity | 2 | Unsupported | Major | High |
| F-06 | Dome I from oxygen diffusion and optimization | 2 | Unsupported | Major | Medium |
| F-07 | pair breaking and thermalization balance in Dome I | 2 | Unsupported | Minor | Medium |
| F-08 | Dome II from carriers competing with lattice dynamics | 3 | Unsupported | Major | High |
| F-09 | 15 nm film: carrier-lattice coupling | 2 | Unsupported | Minor | Medium |
| F-10 | inverse Tc and Rn trend corroborates the mechanism | 2 | Unsupported | Minor | Medium |
| F-11 | formation energies in the visible range | 2 | Unsupported | Minor | Medium |
| F-12 | previous work confirms the Dome I rise (ref 9) | 1 | Cannot Evaluate | Minor | Low |
| F-13 | phonon-mode statement and ref 14 | 1 | Partially Supported | Cosmetic | Medium |
| F-14 | optimal doping and oxygen threshold (ref 3) | 1 | Cannot Evaluate | Cosmetic | Low |
| F-15 | light-induced Tc enhancement in YBCO (refs 9-11) | 1 | Supported | none | Medium |
| G-01 | scope of the investigation | 1 | Partially Supported | Minor | High |
| G-02 | rich nonequilibrium dynamics, tunable double dome | 3 | Partially Supported | Major | Medium |
| G-03 | key insights into competing interactions | 3 | Unsupported | Critical | High |
| G-04 | motivation sentence | 1 | Unsupported | Cosmetic | Medium |

Totals: 53 claims: 10 Supported, 18 Partially Supported, 16 Unsupported, 2 Contradicted, 7 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Yang, M. Y. Han, F. G. Chang, Origin of photovoltaic effect in superconducting YBa2Cu3O6.96 ceramics, Sci. Rep. 5, 11504 (2015) | full_text | confirmed |
| C-002 | S. T. Hartman et al., Direct observation of apical oxygen vacancies in the high-temperature superconductor YBa2Cu3O7-x, Phys. Rev. Mater. 3, 114806 (2019) | abstract | confirmed |
| C-003 | S. K. Tolpygo, Effect of oxygen defects on transport properties and Tc of YBa2Cu3O6+x, Phys. Rev. B 53, 12462 (1996) | abstract | confirmed |
| C-004 | Y. B. Li et al., Raman studies of laser-written patterns in YBa2Cu3Ox films, J. Appl. Phys. 80, 2929 (1996) | abstract | confirmed |
| C-005 | A. M. Kadin, M. Leung, A. D. Smith, Photon-assisted vortex depairing in two-dimensional superconductors, Phys. Rev. Lett. 65, 3193 (1990) | abstract | confirmed |
| C-006 | J. P. Walko, S. V. Rao, D. J. Van Harlingen, Photon-induced vortex-antivortex pair creation in superconducting films, Supercond. Sci. Technol. 7, 246 (1994) | abstract | confirmed |
| C-007 | A. Stockhausen et al., Adjustment of self-heating in long superconducting thin film NbN microbridges, Supercond. Sci. Technol. 25, 035012 (2012) | abstract | confirmed |
| C-008 | K. Il'in et al., Critical current of Nb and NbN thin-film structures: The cross-section dependence, Phys. Status Solidi C 2, 1680 (2005) | abstract | confirmed |
| C-009 | W. Markowitsch et al., Persistent photoconductivity in oxygen-deficient and ion-irradiated YBa2Cu3Ox, Supercond. Sci. Technol. 22, 034011 (2009) | abstract | confirmed |
| C-010 | W. Markowitsch et al., Persistent photoconductivity in YBa2Cu3Ox by visible and UV excitation below Tc, Physica C 405, 173-178 (2004) | metadata | unverified |
| C-011 | R. J. Cava et al., Structural anomalies at the disappearance of superconductivity in Ba2YCu3O7-d: Evidence for charge transfer from chains to planes, Physica C 156, 523-527 (1988) | metadata | unverified |
| C-012 | A. Bozbey, M. Fardmanesh, I. N. Askerzade, M. Banzet, J. Schubert, Effects of the superconductivity transition on the response of YBCO edge transition bolometers, Supercond. Sci. Technol. 16, 1554-1558 (2003) | abstract | confirmed |
| C-013 | R. H. Koch et al., Experimental evidence for vortex-glass superconductivity in Y-Ba-Cu-O, Phys. Rev. Lett. 63, 1511 (1989) | abstract | confirmed |
| C-014 | J. F. Federici et al., Defect mechanism of photoinduced superconductivity in YBa2Cu3O6+x, Phys. Rev. B 52, 15592-15597 (1995) | abstract | confirmed |
| C-015 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) | metadata | unverified |
| C-016 | N. E. Hussey, Phenomenology of the normal state in-plane transport properties of high-Tc cuprates, J. Phys.: Condens. Matter 20, 123201 (2008) | abstract | unverified |

## Appendix C: Limits of this review

- Supplementary Note 1 and Figs. S1 to S7 are cited but were not supplied (the PDF holds none and the arXiv page lists no ancillary files). Claims that rest on them are Cannot Evaluate (A-02, A-03, C-06, C-11).
- The journal DOI listed on the arXiv page (10.1063/5.0326529) could not be resolved, so a published version, if any, was not compared.
- Reference texts were read in full only for ref 20; refs 7, 10, 11, 14, 18, 19, 21, 22, 23 and two benchmark papers were read at abstract level, and ref 9 and ref 3 only as records. Several 'Does not support' and 'Supports in part' judgements therefore rest on abstracts that settle the point; where they do not, 'Could not access' is used.
- Values read from plots (Tc, Rn, dR/dT, c-axis intensities) are approximate; the review's derived numbers (spot area and power, photon energies, Rn-to-temperature equivalents) are shown in `07_verification.md`.
- Statements about the standard picture of quasiparticle generation at fixed power (B-03) and the negligible thermally activated oxygen diffusion at 80-90 K (F-06) are the reviewer's recollection and were not checked against an opened source; they carry Low or Medium confidence and no verdict rests on them alone.
- No sub-agents were available; the whole method was run in one agent, including Phase 7 (not in a fresh context).
- Images of figures were viewed at 100 to 250 dpi; pixel-level comparison of panels for duplication was not done.
