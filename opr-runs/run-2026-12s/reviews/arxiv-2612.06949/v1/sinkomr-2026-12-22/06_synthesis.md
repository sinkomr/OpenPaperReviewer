# Review of "Non-monotonic Superconducting Transition in YBCO Thin Films under Laser Irradiation"

| | |
|---|---|
| Paper | arXiv:2612.06949v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the resistive transition of 300 nm and 15 nm YBCO films on MgO, read under continuous laser light, varies non-monotonically with power (two "domes"), and attributes this to oxygen, carrier and lattice dynamics. The non-monotonic variation of the thermometer-reading transition is visible in one sweep of each film, though for the 300 nm film its shape depends on which figure's power labels are right. That the film's Tc does this is not shown. The single most important reason: the 90 K resistance moves together with the transition temperature in the way expected if the lit film is warmer than the thermometer records, and the film temperature was not measured. Several figures also disagree with one another, including which 300 nm curve belongs to which laser power.

**In plain language.** Shining a laser on a superconductor warms it. The paper's measurements look as they would if the thermometer were reading colder than the film, by an amount that depends on the laser setting. Until the film's own temperature is measured, the data cannot show that light changes its superconductivity in a new way.

## 2. What the paper establishes

- Predominantly c-axis YBCO films with superconducting transitions were grown on MgO (A-02, A-03).
- Under light the curves of the 300 nm film separate with wavelength (C-01), and Rn and Tc move oppositely (C-04).
- The raw readings of the 15 nm film follow the quoted values, and it shows a smaller measured drop than the 300 nm film (D-09, D-10). Both films show a low point at 155.9 mW/cm2 followed by a recovery; a shared shape beyond that is only partly supported (D-12).
- At 0 T the derivative peak of Fig. 4a sits at the midpoint of that curve (E-03).
- I–V curves are hysteretic near the transition (D-05).
- A 9 T field broadens the 300 nm transition, with a shoulder in dR/dT; the 15 nm film keeps one peak (E-01, E-02, E-05).

Showing raw R(T) families for both films (Figs. 2e, 3b) lets a reader test the results, and that is how the findings below were obtained.

## 3. Main problems

### 3.1 Critical

#### I-1: Laser heating is not excluded, and the data point to it (D-11, F-05, C-02, C-05, F-04, F-06)

Calculation from values read off the figures. 15 nm, ten powers: Rn = 37.61 Ω + (0.249 Ω/K)(−ΔT0.5), r = 0.995, including both sides of the "recovery" (Figs. 3c–d); the slope matches dR/dT near 90–100 K in Fig. 3b (about 0.27 Ω/K). 300 nm, wavelength sweep: ΔRn ≈ (0.0145 Ω/K)(−ΔT0.5), r = 0.995 (Figs. 2c–d). 300 nm, power sweep: in Fig. 2e, across all 14 curves R(90 K) rises as the transition moves down (about 0.012 Ω/K, r ≈ 0.98); the curve with midpoint near 48 K (1.89 Ω) needs an offset of about 37 K. A film warmer than recorded gives exactly this pattern. Ramp-rate tests cannot detect a steady offset (C-02); no thermal measurement supports fast heat removal (F-04); heating of about 1.5 K under illumination is reported for a YBCO-based superlattice [C-017]. The paper states that local heating cannot be quantitatively excluded, yet concludes the structure is not a thermal artifact.

**What this does not show.** It is a consistency argument, not proof. The recovery between about 156 and 181–242 mW/cm2 would require the delivered or absorbed power, or the thermal contact, to be non-monotonic in the nominal setting; the paper gives no information either way. A real Tc change whose normal-state resistance change happens to follow the same ratio is not excluded.

**What would resolve it.** Thermometry on the chip under each laser setting, with measured optical power, in repeated random-order sweeps. The interpretation here fails if the chip thermometer agrees with the cryostat thermometer to much less than the shifts while the shifts persist.

#### I-2: The stated mechanism has no direct support (F-03)

The abstract attributes the pattern to oxygen stoichiometry, nonequilibrium carriers and lattice dynamics. None is measured, and heating is open (I-1). The discussion itself calls the origin unclear. Probes of oxygen (persistence after illumination, Raman), carriers and lattice would be needed after a film-temperature-corrected effect is established.

### 3.2 Major

#### I-3: The 300 nm power-sweep panels disagree (D-01, D-04, D-12)

Matched by colour, the curves of Fig. 2e carry exactly the R(90 K) values of Fig. 2f (colour bar read with dark red as 0; as labelled, the dark film would sit near 74 K). That assigns the 48 K curve to 241.8 mW/cm2 and a 69.5 K midpoint to 181.4, where Fig. 2g gives 79.1 and 80.3 K. So the second dome of Fig. 2g, and the 81.6 K recovery, depend on which labelling is right. At 172.9 mW/cm2 the figures give about 76.4 K (Fig. 2g; Fig. 2h roughly agrees), 79 K (Fig. 2e) and 80 K (Fig. 4a). Raw files labelled by power would settle this.

#### I-4: Thickness claims exceed two films (A-10, D-14, D-13)

Only 15 and 300 nm are shown, not a 15–300 nm dependence. The 15 nm grid has no 181.4 mW/cm2 point, so a thickness-dependent peak position is not established. Both films are on MgO in one setup, so their agreement cannot exclude substrate or instrument effects.

#### I-5: Attributions to particular microscopic processes (B-03, F-01, F-02, E-06)

Formation energies are thermodynamic, not optical thresholds [C-001]. No persistence test supports oxygen diffusion. Field data at one power cannot explain the power dependence, and there is no dark 9 T curve, so the shoulder cannot be assigned to an irradiated layer.

#### I-6: The significance statement rests on the above (F-07)

It follows only if I-1 and I-2 are resolved.

## 4. Minor and cosmetic points

- A-01: Epitaxial superconducting films are shown; "high-quality" is not defined and Tc, width, a-axis grains and Y2O3 qualify it.
- A-04: The calculation is in a note that was not supplied.
- A-05: The (005) scans are in Fig. S4, not supplied; no uncertainty is given.
- A-06: A 0.15% c difference has other causes; no in-plane lattice parameters are measured.
- A-07: Linear R(T) down to 130 K does not fix the doping; Tc is 5–10 K below the quoted 92 K maximum.
- A-08: A downturn near 130 K is visible; no criterion, uncertainty or per-film value is given.
- A-09: Three values match the drawn tangents; the 15 nm onset construction crosses near 83.8 K, not 82.10 K.
- B-01: The cited article was not opened.
- B-02: Ref. 7 gives these as DFT values at x = 0.06: apical 1.35, chain 1.39, planar 1.90–1.91 eV.
- B-04: The cited article could not be opened.
- B-05: The abstract of ref. 21, a Raman study of laser writing, gives no penetration depth; the full text was not reached.
- C-03: The read-off transition temperatures follow this trend among illuminated points, by 0.3 K, at an unstated power and with no repeat.
- C-06: A 0.1 K single-point change and no defect level of 1.38 eV in the cited work. The paper calls it a preliminary conjecture.
- D-02: The points are as quoted, but a 0.9 K rise from one sweep has no reproducibility bound.
- D-03: Fig. 2g puts the onset at about 74.1 K; 71.2 K is the zero-resistance value.
- D-06: Self-heating and temperature drift during the sweep are not excluded.
- D-07: Curves pass near the origin at 172.9 mW/cm2; data at the maximum intensity are not shown.
- D-08: Ref. 20 attributes YBCO photovoltage to the electrode interface, not to oxygen defect concentration.
- E-04: Fig. 4b has no dark curve; it compares 0 T and 9 T under light.
- The first XRD peak is labelled (100) and should presumably be (001) (A-02).

## 6. References

Refs. 14, 18 and 20 do not support the specific use made of them (abstract or full text); refs. 7, 19, 22 and 23 support a narrower statement; refs. 9 and 21 could not be judged [C-001 to C-009]. Ref. 3 was confirmed only as a record [C-015]. Related work on light-induced effects in oxygen-deficient YBCO is not discussed [C-014].

## 7. Methods

Growth and XRD are sound in outline. The gaps that matter are film thermometry, absorbed power, replication and ordering, consistency of sample states between figures (for example the 15 nm film reads about 165 Ω in Fig. 1 and 38 Ω in Fig. 3 near 90 K), missing dark in-field controls, and data available only on request. Supplementary Note 1 and Figs. S1–S7 were not available.

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) On-chip thermometry under each laser power and wavelength, with measured power at the sample.
2. (Smallest set) Repeated, randomized sweeps with dark returns, on the same film and contacts.
3. Raw R(T) files by power, reconciling Figs. 2e–g, 2h and 4a.
4. Dark 9 T curves.
5. Matched power grids on three or more thicknesses and a second substrate.
6. Persistence after illumination and Raman for oxygen content.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-10: thickness-, wavelength- and field-dependent study over 15–300 nm | established in part |
| D-11: two dome-shaped regions in Tc against laser power | not established |
| F-03: attributed to oxygen, carrier and lattice dynamics | not established |
| F-05: genuine nonequilibrium dynamics, not thermal artifacts | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film quality | 1 | Partially Supported | Minor | Medium |
| A-02 | c-axis epitaxy | 1 | Supported | none | High |
| A-03 | secondary orientations and phase | 1 | Supported | none | Medium |
| A-04 | c-axis fraction | 1 | Cannot Evaluate | Minor | High |
| A-05 | c-axis lattice parameters | 1 | Cannot Evaluate | Minor | High |
| A-06 | strain inference | 2 | Unsupported | Minor | Medium |
| A-07 | optimal doping | 2 | Unsupported | Minor | Medium |
| A-08 | pseudogap temperature | 1 | Partially Supported | Minor | Medium |
| A-09 | Tc values | 1 | Partially Supported | Minor | High |
| A-10 | thickness range | 1 | Partially Supported | Major | High |
| B-01 | doping limits | 1 | Cannot Evaluate | Minor | Low |
| B-02 | vacancy formation energies | 1 | Partially Supported | Minor | High |
| B-03 | light can create vacancies | 3 | Unsupported | Major | Medium |
| B-04 | prior low-power enhancement | 1 | Cannot Evaluate | Minor | Low |
| B-05 | penetration depth | 1 | Cannot Evaluate | Minor | Low |
| C-01 | curves separate with wavelength | 1 | Supported | none | High |
| C-02 | thermometry control | 2 | Unsupported | Major | High |
| C-03 | Tc against wavelength | 2 | Partially Supported | Minor | Medium |
| C-04 | inverse relation with Rn | 1 | Supported | none | High |
| C-05 | pair breaking explains wavelength trend | 2 | Unsupported | Major | Medium |
| C-06 | 900 nm defect resonance | 3 | Unsupported | Minor | High |
| D-01 | Rn against power, 300 nm | 2 | Partially Supported | Major | Medium |
| D-02 | low-power enhancement | 2 | Partially Supported | Minor | Medium |
| D-03 | minimum onset value | 2 | Contradicted | Minor | High |
| D-04 | recovery and second suppression | 3 | Partially Supported | Major | Medium |
| D-05 | I–V regimes | 1 | Supported | none | High |
| D-06 | origin of loops | 2 | Unsupported | Minor | Medium |
| D-07 | no photovoltaic signal | 1 | Partially Supported | Minor | Medium |
| D-08 | low defect concentration | 2 | Unsupported | Minor | High |
| D-09 | 15 nm values | 2 | Supported | none | High |
| D-10 | weaker suppression in 15 nm | 2 | Supported | none | Medium |
| D-11 | double dome | 3 | Unsupported | Critical | Medium |
| D-12 | consistency across thickness | 2 | Partially Supported | Major | Medium |
| D-13 | intrinsic, not substrate | 3 | Unsupported | Major | High |
| D-14 | thickness sets peak position | 3 | Unsupported | Major | High |
| E-01 | 9 T broadening | 1 | Supported | none | High |
| E-02 | two bumps at 9 T | 1 | Supported | none | Medium |
| E-03 | 0 T peak equals midpoint | 1 | Supported | none | High |
| E-04 | 15 nm normal state unchanged | 1 | Unsupported | Minor | High |
| E-05 | 15 nm single bump | 1 | Supported | none | High |
| E-06 | two-layer explanation | 3 | Unsupported | Major | Medium |
| F-01 | oxygen diffusion at low power | 3 | Unsupported | Major | Medium |
| F-02 | origin of Dome II | 3 | Unsupported | Major | High |
| F-03 | attribution in abstract | 3 | Unsupported | Critical | High |
| F-04 | heat dissipation | 3 | Unsupported | Major | High |
| F-05 | not thermal artifacts | 3 | Unsupported | Critical | High |
| F-06 | inverse trend corroborates mechanism | 2 | Unsupported | Major | High |
| F-07 | significance | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. T. Hartman et al., Direct observation of apical oxygen vacancies in the high-temperature superconductor YBa2Cu3O7-x, Physical Review Materials 3, 114806 (2019) | full_text | confirmed |
| C-002 | W. Markowitsch et al., Persistent photoconductivity in YBa2Cu3Ox by visible and UV excitation below Tc, Physica C 405, 173 (2004) | metadata | unverified |
| C-003 | S. K. Tolpygo et al., Effect of oxygen defects on transport properties and Tc of YBa2Cu3O6+x, Physical Review B 53, 12462 (1996) | abstract | confirmed |
| C-004 | K. Il'in et al., Critical current of Nb and NbN thin-film structures: The cross-section dependence, physica status solidi (c) 2, 1680 (2005) | abstract | confirmed |
| C-005 | A. Stockhausen et al., Adjustment of self-heating in long superconducting thin film NbN microbridges, Superconductor Science and Technology 25, 035012 (2012) | abstract | confirmed |
| C-006 | F. Yang, M. Y. Han, F. G. Chang, Origin of photovoltaic effect in superconducting YBa2Cu3O6.96 ceramics, Scientific Reports 5, 11504 (2015) | full_text | confirmed |
| C-007 | Y. B. Li et al., Raman studies of laser-written patterns in YBa2Cu3Ox films, Journal of Applied Physics 80, 2929 (1996) | abstract | unverified |
| C-008 | A. M. Kadin, M. Leung, A. D. Smith, Photon-assisted vortex depairing in two-dimensional superconductors, Physical Review Letters 65, 3193 (1990) | abstract | confirmed |
| C-009 | J. P. Walko, S. V. Rao, D. J. Van Harlingen, Photon-induced vortex-antivortex pair creation in superconducting films, Superconductor Science and Technology 7, 246 (1994) | abstract | confirmed |
| C-010 | J. F. Federici et al., Defect mechanism of photoinduced superconductivity in YBa2Cu3O6+x, Physical Review B 52, 15592 (1995) | abstract | confirmed |
| C-011 | W. Markowitsch et al., Persistent photoconductivity in oxygen-deficient and ion-irradiated YBa2Cu3Ox, Superconductor Science and Technology 22, 034011 (2009) | abstract | confirmed |
| C-012 | A. Filippetti et al., Chain metallicity and competition between paramagnetism and antiferromagnetism in underdoped YBa2Cu3O6+x, Physical Review B 78, 233103 (2008) | abstract | confirmed |
| C-013 | S. Kaiser et al., Optically induced coherent transport far above Tc in underdoped YBa2Cu3O6+δ, Physical Review B 89, 184516 (2014) | abstract | confirmed |
| C-014 | R. El Hage et al., Disentangling photodoping, photoconductivity, and photosuperconductivity in the cuprates, arXiv:2310.02761 (2023) | abstract | confirmed |
| C-015 | R. J. Cava et al., Structural anomalies at the disappearance of superconductivity in Ba2YCu3O7-δ, Physica C 156, 523 (1988) | metadata | unverified |
| C-016 | A. L. Solovjov et al., Effect of annealing on a pseudogap state in untwinned YBa2Cu3O7-δ single crystals, Scientific Reports 9, 9274 (2019) | abstract | confirmed |
| C-017 | K. Kawashima et al., Persistent photoconductivity in oxygen deficient YBa2Cu3O7-δ/La2/3Ca1/3MnO3-x superlattices grown by pulsed laser deposition, arXiv:1309.1295 (2013) | full_text | confirmed |

## Appendix C: Limits of this review

Supplementary material was not supplied and is not among arXiv files. Refs. 9 and 3 were reached only as records and ref. 21 only as an abstract without the cited value. Most other sources were read as abstracts. Plot values were read from embedded images of about 200 dpi; no raw data were available. The curve-to-power matching in Fig. 2e rests on colour reading. The penetration depth of ref. 21 was not checked against any other source.
