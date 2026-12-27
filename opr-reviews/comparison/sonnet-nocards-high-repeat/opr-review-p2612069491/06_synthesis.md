# Review of "Non-monotonic Superconducting Transition in YBCO Thin Films under Laser Irradiation"

| | |
|---|---|
| Paper | arXiv:2612.06949, version v1 |
| Notices on the paper | none found on the arXiv landing page; the related journal DOI 10.1063/5.0326529 has no correction or retraction recorded in Crossref (the journal version was not reviewed) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim checklist cards removed for an ablation test; only the seven core cards used |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: seven of the seventeen outside sources were opened only as bibliographic records and are marked unverified; no Critical finding rests on them. The supplementary material (Note 1 and Figs. S1-S7) was not available, and eight claims are Cannot Evaluate. Claim ids are written A-01 (two digits); sources are written C-001 (three digits).

## 1. Summary

The paper measures the resistive superconducting transition of 15 nm and 300 nm YBCO films on MgO under visible laser light in a cryostat, and reports that Tc depends non-monotonically on 532 nm power (a "double dome"), weakly on wavelength, and differently at 9 T. What holds: both films show Tc(onset) falling with power overall (about 15 K at 417 mWcm-2 for the 300 nm film) with a dip near 155.9 mWcm-2 and a partial recovery (7.5 K in the 300 nm film, 3.2 K in the 15 nm film), and the normal-state resistance changes by up to 32%. What does not: the paper does not measure the film temperature under up to about 0.9 W of incident light, so the Tc shifts cannot be separated from a thermal offset; none of the three mechanisms named in the abstract (oxygen stoichiometry, carrier dynamics, lattice dynamics) is measured, and the paper itself says their interplay "remains unclear"; the first "dome" is 0.4-1 K, the size of the dark-baseline differences between the paper's own figures; and each result is one film, one sweep. The single most important reason is the missing film-temperature measurement (E-07).

**In plain language.** The authors shone laser light on thin superconducting films while measuring where their electrical resistance drops to zero. The temperature of this drop moved as the light got stronger, in a wavy rather than a steady way. The authors say this reflects interesting non-equilibrium physics, but they did not measure how hot the films actually became, and a laser delivering a large fraction of a watt can simply warm a sample. They also did not repeat the runs or measure the mechanisms they propose, so the wavy pattern is an interesting observation but its cause is open.

## 2. What the paper establishes

- **Samples (A-01, A-06).** Epitaxial, predominantly c-axis YBCO films on MgO with a-axis grains and a Y2O3 inclusion phase are shown by TEM and XRD; Tc(onset) values are 82-87 K, with Tc(zero) of about 81 K (300 nm) and 68 K (15 nm) in Fig. 1g. Thickness, structure and the transition are directly displayed.
- **Power dependence as plotted (C-03, C-04, C-05, C-06).** At 532 nm the 300 nm film's Tc(onset) falls from about 86-87 K to about 74 K at 155.9 mWcm-2, recovers to 81.6 K at 181.4 mWcm-2 and falls to 71.4 K at about 417 mWcm-2; Rn at 90 K rises by up to 32% and is non-monotonic. The 15 nm film shows a dip at the same power, a 3.2 K recovery at 241.8 mWcm-2 and smaller overall suppression. The raw R-T curves are shown for every power in both films, and three different Tc criteria agree in pattern.
- **Wavelength and Rn (B-02).** Across 400-900 nm, Tc and Rn at 90 K move in opposite directions in the plotted data, though by only 0.3 K and 1%.
- **Field (D-05, D-09, D-10).** 9 T broadens and shifts the illuminated transition as expected; the 15 nm film shows a single bump in dR/dT at 0 T and at 9 T.
- **Arithmetic (E-05, D-07).** 1.38 eV for 900 nm and 75/300 = 1/4 recompute.
- **The paper's own caveats.** It states that local heating "cannot be quantitatively excluded" and that the interplay of mechanisms "remains unclear" (p. 11).

## 3. Main problems

### 3.1 Critical

**3.1.1 A thermal origin is not excluded (E-07; bears on C-07, E-08, E-10, F-02, B-03, A-07).** The paper asserts that fast relaxation and heat dissipation make the double dome "genuine nonequilibrium dynamics rather than thermal artifacts" (p. 10). No film temperature is measured. The beam is up to 833.0 mWcm-2 over a spot of radius 5.9 mm (about 1.09 cm2), about 0.17 W at 155.9 mWcm-2 and about 0.9 W at 833.0 mWcm-2 if uniform. The normal-state resistance at nominal 90 K rises by 15% (155.9 mWcm-2) to 32% (242 mWcm-2) in the 300 nm film (Fig. 2f), 4-8% in the 15 nm film (Fig. 3d); with the roughly 0.6-0.8% per kelvin slope of the film's R(T) in Fig. 1f, the same order as the Tc suppression would follow from a temperature rise of order 10-40 K (an order-of-magnitude comparison, not a measurement). The 300 nm film, which absorbs more of the light, is suppressed more (about 15 K against about 6 K at about 417 mWcm-2). The I-V curves are hysteretic and the authors name hot spots (D-01, D-02). The inverse Tc-Rn trend across wavelengths (B-02) is what a small temperature offset gives. A ramp-rate control (Fig. S5, not supplied) addresses thermal lag, not a steady offset (A-07). The authors' best argument is that Tc recovers as power rises, which a monotonic temperature rise would not give; but the film-thermometer offset need not be monotonic in power, and Rn(P) is itself non-monotonic. A benchmark study found that in laser-illuminated Pb films thicker than the penetration depth only the thermal effect was observed [C-007]. **Would resolve it:** a film-temperature calibration under illumination (the film's own resistance can serve), intensity-modulated or time-resolved response, and return-to-dark checks.

**3.1.2 The attribution to oxygen, carriers and lattice is not tested (E-10; E-02, E-03, E-04, E-06).** The abstract attributes the behavior to "synergistic effects of oxygen stoichiometry modulation, nonequilibrium carrier dynamics, and lattice dynamics". The paper measures none of them: no oxygen content, no time-resolved or carrier measurement and no lattice probe; Figs. 2-4 are resistive. The body text hedges every link ("likely", "presumably", "preliminary conjecture") and ends with the interplay "remains unclear", whereas the abstract states the attribution. The supporting arguments fail individually: a formation energy of 1.35-1.91 eV is not an optical excitation energy and covers 650-920 nm, not only 900 nm (E-02, E-05); oxygen "optimization" in a film described as optimally doped with low oxygen-defect concentration is inconsistent (A-05, D-04, E-03); the second dome is assigned to carrier-lattice competition on the strength of a resistive field measurement (E-06). **Would resolve it:** a direct measurement of at least one mechanism under the same illumination, correlated with the Tc structure.

### 3.2 Major

- **The double dome is established only in part (C-08, C-01, C-05).** The dip and recovery near 155-240 mWcm-2 are plotted for two films; the first dome is 1.0 K (300 nm) or 0.4 K (15 nm), no larger than the 1 K difference between the dark Tc(onset) of the same nominal film in Fig. 2d (87.08 K) and Fig. 2g (about 86.1 K). There are no error bars, no repeats, no stated order of power steps and no return-to-dark check, although photoinduced Tc changes in YBCO films are known to persist for days [C-008]. Fig. 5 is a drawn curve, not data.
- **Figures do not describe one consistent sample (A-06; Topic 6 of 05_methods.md).** Dark Tc(zero) of the 300 nm film is 81.34 K (Fig. 1g), 85.3 K (Fig. 2d) and about 84.2 K (Fig. 2g); the 15 nm film's R is about 183 ohm at 100 K in Fig. 1g and about 40 ohm in Fig. 3b; Rn of the 300 nm film at about 90 K is 0.61 ohm (Fig. 2c) and 1.43 ohm (Fig. 2f). The paper does not say whether these are different films, contacts or cooldowns.
- **Thickness dependence rests on two films (C-11, C-07, F-01).** The abstract speaks of "thickness-dependent (15-300 nm)" experiments and the summary of a "thickness-tunable" dome, but only 15 nm and 300 nm are shown, and they differ in absorbed light, heat capacity, strain and possibly sample. Similar behavior on two films on one substrate type cannot exclude substrate or thermal effects.
- **Doping (A-05).** Linear R(T) above T* is a near-optimal signature but holds by construction; no oxygen content is given, and the later oxygen-optimization argument conflicts with "optimally doped".
- **Magnetic-field interpretation (D-08).** No dark 9 T curve is shown; the 0 T illuminated curve already shows the whole film thickness suppressed, against the layered "top quarter illuminated" picture; refs. 22 and 23 concern two-dimensional films [C-005, C-006].
- **Inverse Tc-Rn trend as corroboration (E-08).** It does not discriminate against heating; ref. 14, cited for visible-light vacancy formation, studies keV electron irradiation [C-002].
- **Supplement (A-07, A-02, A-03, A-08).** Four claims depend on material not supplied.

## 4. Minor and cosmetic points

- C-02 (Cosmetic): the text gives a Tc(onset) minimum of 71.2 K at 155.9 mWcm-2, but Fig. 2g and Fig. 5 show about 74 K; 71.2 K is the Tc(zero) value.
- B-04: no 532 nm point is in the wavelength series, whose neighbouring wavelengths show only 0.2-0.4 K suppression, not a "largely suppressed" Tc.
- B-05, B-03: a 0.14 K change at one point is called anomalous; the pair-breaking explanation has no absorbed-power control.
- A-04: one out-of-plane lattice parameter cannot separate strain from oxygen content.
- D-04: ref. 20 attributes photovoltage to the YBCO-electrode interface and does not link its absence to low oxygen-defect concentration [C-001].
- D-06, D-09: the "two distinct bumps" at 9 T in Fig. 4a are a peak and a shoulder; the 300 nm film's Rn is within about 2% at 0 and 9 T, so "in contrast" is slight.
- C-09: Fig. 5 omits data points and the 833.0 mWcm-2 curve; "phase diagram" implies an equilibrium mapping.
- E-09: ref. 14 is not a source for phonon-driven transient superconductivity; Mankowsky et al. (2014) is [C-010].
- F-03: an introductory statement too vague to test.
- Labelling: Fig. 1e labels the first peak "(100)" in the c-axis colour (probably (001)); the Fig. 2 axis reads "Wavelenghth"; Fig. 4's caption says "(a) ... (a) and (b)"; Fig. S6 is cited for both I-V classification and the 9 T data, and Fig. S7 is never cited.
- Reference 7 lacks its article number (114806).

## 5. Concerns raised at intake

None (standard review). No concerns were given.

## 6. References

Seven references were read and compared with their use (Phase 4):

- **Does not support:** ref. 20 (Yang 2015) for the inference that no photovoltage means few oxygen defects [C-001]; ref. 14 (Tolpygo 1996) for the phonon-mode statement, and in part for visible-light vacancy formation [C-002].
- **Supports in part:** refs. 22 and 23 (Kadin 1990; Walko 1994) for photon-induced vortex-antivortex pairs, which they study in two-dimensional systems [C-005, C-006].
- **Could not access (abstract or record only):** ref. 7 (Hartman 2019), for the formation energies [C-003]; ref. 9 (Markowitsch 2004), for the Tc increase with laser power [C-011]; ref. 21 (Li 1996), for the penetration depth [C-004]. Refs. 3, 18, 19, 12, 13 and 11 were confirmed as records only [C-012 to C-017].
- All 23 reference records match their citations (Crossref; no correction or retraction notices found).
- **Relevant work not cited, abstracts opened:** Testardi 1971 (thermal versus non-thermal effects of laser light in films) [C-007]; Nieva 1992 (persistent photoinduced Tc increase in YBCO films) [C-008]; Mankowsky 2014 [C-010].

## 7. Methods

Sound: TEM thickness and a long (00l) series in XRD; raw R-T curves for all powers in both films; three Tc criteria that move together; I-V curves at 21 temperatures; candid labelling of a-axis grains and Y2O3. Gaps: no film-temperature calibration under illumination, no absorbed-power or power value for the wavelength series, no replicates or uncertainties, no return-to-dark or sweep-order control, no dark 9 T curve, inconsistent dark Tc and Rn across figures, oxygen content not measured, supplement and data not available ("upon reasonable request"). Details are in 05_methods.md.

## 8. What would settle the open questions

Smallest set that would resolve the Critical findings, most decisive first:

1. **Film temperature under illumination** at the powers used (the film's own resistance versus temperature, or an on-film sensor), and R-T replotted against it. Resolves 3.1.1.
2. **Intensity-modulated or time-resolved photoresponse** across Tc, to separate bolometric from non-bolometric response. Resolves 3.1.1.
3. **Replicated, order-controlled power sweeps** (up and down, with dark re-measurement after illumination) on more than one film, with uncertainties. Resolves the double-dome status (C-08).
4. **One direct mechanism probe** (oxygen content, Raman or diffraction, or a carrier measurement) under the same illumination. Resolves 3.1.2.
5. Further: a thickness series; a film on a second substrate; a dark 9 T dR/dT curve and a field series; the supplementary figures; a statement of the sample, contacts and cooldown for each figure; the power used for the wavelength series and absorbed fractions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-08: "two distinct dome-shaped regions with dual maxima" in Tc versus power | established in part (dip and recovery shown for two films; the first dome is not separated from noise) |
| E-10: attribution to oxygen, carriers and lattice | not established |
| E-07: "genuine nonequilibrium dynamics rather than thermal artifacts" | not established |
| F-02: "rich nonequilibrium dynamics", "tunable double-dome", "key insights" | established in part |
| C-07 and C-11 (not headline in the registry): intrinsic, not substrate; thickness-tunable | not established |
| A-01, A-05 (not headline): high-quality, optimally doped films | established in part |
| B-01, B-03 (not headline): wavelength dependence from pair breaking | established in part (0.3 K trend); interpretation not established |

## Appendix A: Verdict for every claim

Verdict counts: 8 Supported, 15 Partially Supported, 17 Unsupported, 1 Contradicted, 8 Cannot Evaluate (49 claims).

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we fabricated high-quality YBCO thin films via pulsed laser deposition | 1 | Partially Supported | Minor | Medium |
| A-02 | The volume fraction of c-axis orientation is estimated to be 99.95% (Supplementary… | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Using Bragg's law, the c-axis lattice parameters were determined to be 11.714… | 1 | Cannot Evaluate | Minor | Low |
| A-04 | The slightly smaller caxis length of the 15 nm film, compared with… | 1 | Unsupported | Minor | Medium |
| A-05 | The YBCO films are optimally doped, as evidenced by the linear temperature… | 2 | Partially Supported | Major | Medium |
| A-06 | In Fig. 1(g), the superconducting transition temperatures are extracted as Tconset=86.57 K,… | 1 | Supported | none | Medium |
| A-07 | Control experiments with different ramping rates can eliminate the issue of inaccurate… | 2 | Cannot Evaluate | Major | Medium |
| A-08 | with a laser spot size of 5.9 mm in radius and laser… | 1 | Cannot Evaluate | Minor | Low |
| B-01 | with increasing incident laser wavelength, the superconducting Tc first increases, reaches a… | 2 | Partially Supported | Minor | Medium |
| B-02 | Notably, the variation trend of Tc (Fig. 2(d)) is opposite to that… | 1 | Supported | none | High |
| B-03 | A shorter laser wavelength corresponds to higher photon energy, which more effectively… | 2 | Unsupported | Minor | Medium |
| B-04 | We further fixed the laser wavelength at 532 nm where a largely… | 1 | Unsupported | Minor | Medium |
| B-05 | However, an anomalous behavior emerges at λ = 900 nm, with possible… | 1 | Unsupported | Minor | Medium |
| C-01 | Tconset first undergoes a slight enhancement from 86.1 K to 87.1 K… | 2 | Partially Supported | Major | Medium |
| C-02 | Further increasing the laser intensity suppresses Tconset to a minimum of 71.2… | 1 | Contradicted | Cosmetic | Medium |
| C-03 | Subsequently, upon increasing the intensity to 181.4 mWcm-2, Tconset rapidly recovers to… | 2 | Supported | none | Medium |
| C-04 | As shown in Fig. 2(f), the Rn at 90 K reveals distinct… | 1 | Supported | none | High |
| C-05 | Tconset first increases slightly from 81.7 K to 82.1 K, then decreases… | 2 | Partially Supported | Major | Medium |
| C-06 | The 15 nm-thick YBCO film exhibits a similar evolution with incident laser… | 1 | Supported | none | Medium |
| C-07 | This behavior points to the intrinsic complex carrier dynamics in YBCO films… | 2 | Unsupported | Major | High |
| C-08 | the superconducting transition temperature (Tc) of the YBCO films exhibits two distinct… | 2 | Partially Supported | Major | Medium |
| C-09 | Superconducting phase diagram of YBCO films under laser irradiation as a function… | 1 | Partially Supported | Minor | Medium |
| C-10 | This is also confirmed in previous work where a slight increase of… | 1 | Cannot Evaluate | Minor | Low |
| C-11 | with the peak position and suppression degree varying with film thickness, reflecting… | 2 | Unsupported | Major | High |
| D-01 | the I–V curves exhibit hysteretic loops and nonlinear behavior, reflecting the competition… | 1 | Partially Supported | Minor | Medium |
| D-02 | These phenomena are also commonly observed in superconducting wires due to the… | 1 | Cannot Evaluate | Minor | Low |
| D-03 | In our experiments, the photovoltaic effect is negligible, as no variation of… | 1 | Partially Supported | Minor | Medium |
| D-04 | This indicates a relatively low concentration of oxygen defects in the YBCO… | 1 | Unsupported | Minor | Medium |
| D-05 | applying a magnetic field of H = 9 T significantly broadens the… | 1 | Supported | none | High |
| D-06 | Analysis of the first derivative of the R-T curves (dR/dT) reveal a… | 1 | Partially Supported | Minor | Medium |
| D-07 | The penetration depth of the 532 nm laser in YBCO has been… | 1 | Cannot Evaluate | Minor | Low |
| D-08 | the appearance of two humps in the 300 nm YBCO film likely… | 2 | Unsupported | Major | Medium |
| D-09 | In contrast to the 300 nm-thick counterpart, the application of a 9… | 1 | Supported | none | Medium |
| D-10 | The dR/dT curves exhibit only one bump-like feature, regardless of the magnetic… | 1 | Supported | none | High |
| E-01 | The formation energy of these vacancies, which dictates their concentration and stability,… | 1 | Cannot Evaluate | Minor | Low |
| E-02 | Notably, these formation energies fall into the visible light energy range, meaning… | 2 | Unsupported | Major | Medium |
| E-03 | The initial Tc enhancement in Dome Ⅰ is likely attributed to laser-induced… | 2 | Unsupported | Major | Medium |
| E-04 | Concurrently, laser excitation induces Cooper pair breaking and electron thermalization, leading to… | 2 | Unsupported | Minor | Medium |
| E-05 | A preliminary conjecture for this anomaly is that the photon energy of… | 1 | Unsupported | Minor | Medium |
| E-06 | With further increases in laser intensity, the subsequent Tc recovery and re-suppression… | 2 | Unsupported | Major | High |
| E-07 | ensuring the observed double-dome structure reflects genuine nonequilibrium dynamics rather than thermal… | 3 | Unsupported | Critical | High |
| E-08 | Notably, the inverse trend between Tc (Fig. 2(d)) and normal-state resistance (Rn,… | 2 | Unsupported | Major | Medium |
| E-09 | photoinduced transient superconductivity12,13 is frequently linked to the resonant excitation of specific… | 1 | Partially Supported | Minor | Medium |
| E-10 | The observed non-monotonic superconducting behavior is attributed to the synergistic effects of… | 2 | Unsupported | Critical | High |
| E-11 | This enhancement process involves light-activated migration of oxygen atoms and charge transfer… | 1 | Partially Supported | Minor | Medium |
| E-12 | Optimial doping at δ=0.07, gives a maximum Tc of 92 K, while… | 1 | Partially Supported | Minor | Low |
| F-01 | systematically investigated their photoresponse under visible-light irradiation, integrating results from thickness-dependent (15–300… | 1 | Partially Supported | Minor | High |
| F-02 | Our findings reveal rich nonequilibrium superconducting dynamics, manifested as a tunable double-dome… | 2 | Partially Supported | Major | High |
| F-03 | Laser-induced nonequilibrium dynamics in high-temperature superconductors offer a non-destructive approach to perturb… | 1 | Unsupported | Minor | Medium |


## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Yang, M. Y. Han, F. G. Chang, Origin of photovoltaic effect in superconducting YBa2Cu3O6.96 ceramics, Sci. Rep. 5, 11504 (2015) | full_text | confirmed |
| C-002 | S. K. Tolpygo, Effect of oxygen defects on transport properties and Tc of YBa2Cu3O6+x: Displacement energy for plane and chain oxygen and implications for irradiation-induced resistivity and Tc suppression, Phys. Rev. B 53, 12462 (1996) | abstract | confirmed |
| C-003 | S. T. Hartman et al., Direct observation of apical oxygen vacancies in the high-temperature superconductor YBa2Cu3O7-x, Phys. Rev. Materials 3, 114806 (2019) | abstract | confirmed |
| C-004 | Y. B. Li et al., Raman studies of laser-written patterns in YBa2Cu3Ox films, J. Appl. Phys. 80, 2929 (1996) | abstract | confirmed |
| C-005 | A. M. Kadin, M. Leung, A. D. Smith, Photon-assisted vortex depairing in two-dimensional superconductors, Phys. Rev. Lett. 65, 3193 (1990) | abstract | confirmed |
| C-006 | J. P. Walko, S. V. Rao, D. J. Van Harlingen, Photon-induced vortex-antivortex pair creation in superconducting films, Supercond. Sci. Technol. 7, 246 (1994) | abstract | confirmed |
| C-007 | L. R. Testardi, Destruction of Superconductivity by Laser Light, Phys. Rev. B 4, 2189 (1971) | abstract | confirmed |
| C-008 | J. L. Nieva et al., Photoinduced enhancement of superconductivity, Appl. Phys. Lett. 60, 2159 (1992) | abstract | confirmed |
| C-009 | J. F. Federici et al., Defect mechanism of photoinduced superconductivity in YBa2Cu3O6+x, Phys. Rev. B 52, 15592 (1995) | abstract | confirmed |
| C-010 | R. Mankowsky et al., Nonlinear lattice dynamics as a basis for enhanced superconductivity in YBa2Cu3O6.5, Nature 516, 71 (2014) | abstract | confirmed |
| C-011 | W. Markowitsch et al., Persistent photoconductivity in YBa2Cu3Ox by visible and UV excitation below Tc, Physica C 405, 173 (2004) | metadata | unverified |
| C-012 | R. J. Cava et al., Structural anomalies at the disappearance of superconductivity in Ba2YCu3O7-d, Physica C 156, 523 (1988) | metadata | unverified |
| C-013 | K. Il'in et al., Critical current of Nb and NbN thin-film structures: The cross-section dependence, Phys. Status Solidi C 2, 1680 (2005) | metadata | unverified |
| C-014 | A. Stockhausen et al., Adjustment of self-heating in long superconducting thin film NbN microbridges, Supercond. Sci. Technol. 25, 035012 (2012) | metadata | unverified |
| C-015 | S. Kaiser et al., Optically induced coherent transport far above Tc in underdoped YBa2Cu3O6+d, Phys. Rev. B 89, 184516 (2014) | metadata | unverified |
| C-016 | W. Hu et al., Optically enhanced coherent transport in YBa2Cu3O6.5 by ultrafast redistribution of interlayer coupling, Nat. Mater. 13, 705 (2014) | metadata | unverified |
| C-017 | W. Markowitsch et al., Persistent photoconductivity in oxygen-deficient and ion-irradiated YBa2Cu3Ox, Supercond. Sci. Technol. 22, 034011 (2009) | metadata | unverified |


## Appendix C: Limits of this review

- Supplementary Note 1 and Figs. S1-S7 were not supplied (the arXiv page lists no ancillary files); claims A-02, A-03, A-07 and A-08 are Cannot Evaluate for that reason, and parts of A-06, D-01, D-05 and E-07 would be informed by them.
- Full texts of refs. 7, 14, 21, 22 and 23 were behind paywalls or an inaccessible repository; those sources were judged from abstracts. Refs. 3, 9, 11, 12, 13, 18 and 19 were confirmed as records only. Statements resting on them are Cannot Evaluate or marked as unverified (C-10, D-02, D-07, E-01, E-11, E-12).
- Values read from figures carry a reading uncertainty of about 0.5 K for Tc and 2% for R; the review states where its conclusions depend on such readings (notably C-02, A-06, E-07).
- The order-of-magnitude temperature estimate in 3.1.1 uses the R(T) slope of a different film (Fig. 1f) and is not a measurement; it does not show that heating explains the data, only that the data do not exclude it.
- The journal version of the paper (Appl. Phys. Lett. 129, 012602) was not read; this review covers arXiv v1.
- No sub-agent was used; the whole method, including Phase 7, ran in one agent and one context, so Phase 7 was not done in a fresh context.
- This is an AI-assisted draft for a qualified person to check.
