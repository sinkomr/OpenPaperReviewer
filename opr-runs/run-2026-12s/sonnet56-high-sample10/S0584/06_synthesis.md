# Review of "Observing oscillations using the non-magnetic and magnetic spin Hall effect in a non-collinear antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2611.02804v1 |
| Notices on the paper | none found on the arXiv abstract page or the Crossref record of the journal version (Eur. Phys. J. B 99, 191), which was not itself reviewed |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistance oscillations in IrMn3/permalloy (Py) and IrMn3/Pt films, attributes them to current-driven magnetization dynamics caused by the magnetic (MSHE) and ordinary (NMSHE) spin Hall effects, and calls this a new phenomenon and a new detection method. What the data show is narrower. At 10 K the Py stack has exchange bias that reverses with the cooling field and an ordinary anisotropic magnetoresistance (AMR). At 300 K and 0.1 mA the resistance of the Py stack, swept against field, carries a regular ripple of about 0.15 Ω with a period near 4.3 kOe; the Pt stack shows a smaller, irregular one. The paper's 10 K sweeps and its 0.05 mA sweeps do not show it. The single most important gap is that nothing shows the ripple is produced by the current or by magnetic motion: each panel of the oscillation figure is one field sweep at one current and one temperature, with no matched control. The claims that rest on that step (current scaling, spin Hall assignment, sustained oscillations, new method, novelty) are therefore not established. They may or may not be true.

**In plain language.** The authors see a small, regular wiggle in how the electrical resistance of a thin metal film changes as a magnetic field is swept. They read it as the film's magnetism oscillating under the electric current. The measurements shown cannot tell that apart from ordinary causes such as small temperature drifts or the electronics, because the obvious checks are not reported.

## 2. What the paper establishes

- **Films.** Sputtered IrMn3 on MgO with (100) orientation and calibrated thickness (A-01, A-02); the triangular spin structure and the literature values of spin Hall angle and anisotropy are quoted correctly (A-04, A-05, A-06). Chemical order of the present films is not shown.
- **Exchange bias at 10 K** in IrMn3/Py, reversing with the cooling-field sign (B-03) and falling with temperature (B-04). The interfacial energy J_K = M_S d H_EB ≈ 2.9×10⁻² erg/cm² follows from the stated inputs (C-07). Exchange bias at 300 K is credible from published work on thick IrMn3 (B-02), though the paper's own 300 K loop does not resolve it.
- **Transport.** Linear contacts (D-02), a smooth two-fold AMR of about 6.5 Ω (1.7 %) in the Py stack (D-06), attributable to permalloy (D-08). The sweeps at 10 K (0.1 mA) and at 75 and 300 K (0.05 mA) are smooth and would have shown a ripple of the Fig. 6 size (D-04, E-03).
- **The ripple itself.** A regular structure in the plotted Py traces, similar in period for three field directions (F-01), and an irregular one in Pt (F-02). The values quoted here for period and size were digitized from the figure in this review; the paper gives none. One sweep per panel leaves reproducibility open. It appears in the 300 K, 0.1 mA sweeps and not in the others shown (F-06, in part).
- **A limitation the paper states:** no critical current density can be determined and a current-dependent study is still required (p. 14).

## 3. Main problems

### 3.1 Critical

#### I-1: The ripple is not shown to be a current-driven magnetic oscillation (F-05, G-01, G-04, H-01, H-02)

The evidence is DC resistance against swept field (Fig. 6): one current, one temperature, one sweep per panel. There is no time trace at fixed field, no spectrum, no sweep-rate change, no repeat, no reference resistor or IrMn3-free film and no temperature log. The authors' best reply is in Figs. 3 and 4: the sweeps at 10 K and 0.1 mA, and at 75 and 300 K and 0.05 mA, are smooth, and reading the embedded images shows that a ripple of the Fig. 6 size would have been seen. This speaks against a disturbance present in every run. It does not settle the cause: temperature or current differs, and the Py stack reads about 567–576 Ω at 300 K in Fig. 4 but 506–515 Ω in Fig. 6, so device or state may differ too. Beyond this presence or absence there is no temperature series, although the abstract speaks of oscillations as the moments "evolve with temperature".

Ordinary explanations are open (hypotheses, none demonstrated here): temperature-regulation wander (about 0.25 K would give the Py ripple, assuming the dR/dT ≈ 0.6 Ω/K estimated from Fig. 4), pickup or sampling aliasing, instrument range or nonlinearity effects; an instrumental cause would have to differ between these runs. In Pt the ripple is 1.5 to 2.8 times the whole AMR amplitude measured at 10 K (Fig. 3f), so magnetization rotation read through that AMR cannot produce it, unless the 300 K AMR is much larger. No current density or device geometry is given; 0.1 mA reaches 10⁷ A/cm² in the 16 nm metal stack only if the conductor is narrower than about 60 nm. Published DC-driven oscillators are identified by a spectral signal above a threshold current [C-032], which in micromagnetic simulations rises with field [C-030], and current-driven rotation in Mn3Sn by a fluctuation with current and size dependence [C-031]. Precession at 70 kOe would be near 200 GHz and a DC reading would average over it.

The claim of a new method and of a pioneering phenomenon rests on the same step. Prior electrical detection of current-driven dynamics [C-031, C-032] is not discussed; no exhaustive novelty search was made here.

**What would falsify the current-driven reading:** the same ripple at a current ten times lower, on a metal resistor in place of the sample, or following time rather than field when the sweep rate changes.

#### I-2: Scaling with current is asserted with no current series (F-07)

The conclusion says "The intensity of the oscillations is found to scale with the applied DC current." Figure 6 uses 0.1 mA only. Page 14 says that a current-dependent study "would be required" to establish this scaling. The 0.05 mA sweeps of Fig. 4 show no ripple, but the Py stack reads about 60 Ω higher there, so they are not a second point of a series on one device, and presence against absence is not a scaling. A series of five or more currents of both polarities on one device would resolve it.

#### I-3: The assignment to magnetic and ordinary spin Hall effects is not tested (G-03, H-03)

Taking the MSHE for Py and the NMSHE for Pt follows from which layer was deposited. The magnetic spin Hall effect is identified by its sign reversal with the magnetic order [C-005]; no reversal, thickness series, spacer or angle-resolved separation is shown, at 10 K or 300 K, so neither effect is shown to contribute to the signal or to control it. Order- and current-reversal tests on a signal first shown to be real would be needed.

### 3.2 Major

#### I-4: Onset and approach to an oscillatory regime are not established (F-06, E-04, E-06)

What the data allow is narrower: the ripple is seen at 300 K and 0.1 mA and not in the 10 K or 0.05 mA sweeps (F-06). With one sweep each, no intermediate points and different resistance readings, this does not show an onset set by current and temperature. A bend in one trace at 300 K (Fig. 4e) is called an approach to threshold. The "distinct shifts" in Fig. 4(f) equal the linear field background of Fig. 4(e): −0.05 Ω/kOe × 55 kOe ≈ −2.8 Ω, with an unchanged angular amplitude. A negative linear high-field magnetoresistance from magnons is expected in ferromagnets [C-028]. From Fig. 4(f) one can keep only that the field-linear term is larger at 300 K than at 75 K.

#### I-5: The role of the interface and of IrMn3 is not isolated (G-02, G-05, F-04)

The narrower statement that stands: the 300 K structure differs between the one Py stack and the one Pt stack shown (G-02). Interface magnetism as the cause, uncompensated Mn spins as the origin, and interfacial effects as the reason Pt differs have no control: no film without IrMn3, no spacer, no replicate device, no magnetometry of the Pt stack.

#### I-6: The blocking temperature of 380 K is not determined (B-05)

Shifts near 300–390 K are a few Oe without uncertainties or field calibration, and no point lies at 380 K. The two 10 K loops give |H_EB| ≈ 62 and 33 Oe, a non-reversing part of about 14 Oe that exceeds every value plotted above about 50 K. Published work on (001) IrMn3 of 8 nm expects T_B far above 300 °C [C-001], and 560 K is reported for (111) Ir19Mn81 of 8 nm or more [C-008]; growth differs, so these do not by themselves contradict 380 K. A trapped-field-corrected measurement with error bars would settle it.

#### I-7: The analysis of Fig. 2(d) does not support interfacial antiferromagnetism below 100 K (C-01, C-03, C-04)

The plotted 1−m is undefined: it reaches 0.87, whereas permalloy loses about 0.8 % of its moment at 100 K [C-014]. The power law with β = 2 and T_N = 100 K gives 3.0 at 100 K with the printed formula (1.0 with the corrected one) against data near 0.81, and the plotted curve matches neither. The cited source of T_N (arXiv version of [31]) contains no such value; the journal version was not read. No measurement shows an ordering transition. A defined m(T), element-specific probing of interfacial Mn and a refit would settle it.

## 4. Minor and cosmetic points

- A-03: the plotted (200) peak gives a ≈ 0.375 nm, not 0.377 nm (the published L1_2 value is 0.3772 nm [C-004]); the version of [19] read gives no lattice parameter.
- B-01: the 300 K loop shift is not resolved.
- B-06: H_C is about 168 Oe in Fig. 2(a); the quoted −125 Oe equals H1+H2.
- C-02: the 3D Heisenberg β is 0.369, not the listed values.
- C-05, C-06: the energy E and the energy density have wrong exponents and units (2.1×10¹⁰ K as printed; 1.28×10⁷ from the printed inputs against 1.27×10⁻²); the 2.25×10⁻¹³ cm² area is unexplained.
- C-08: the comparison with [35] cannot be checked.
- C-09: the T^n fit holds from about 75 K, not 50 K; n = 0.06 is not a Bloch law. C-10: no mechanism is derived.
- D-01: the transport shift is read with no stated definition. D-03: no control links the smooth high-field curve to exchange coupling. D-04: the 10 K null stands, but exchange coupling as its cause is untested.
- D-05: no current-dependent data; the figure reference is wrong.
- D-07: the two AMR amplitudes are assigned to the wrong stacks.
- D-09: the 10 K field dependence of the Pt stack (about 3×10⁻⁴) is the same for all directions, so it shows neither AMR nor rotating antiferromagnetic spins.
- D-10: a 12 ppm two-fold signal does not show Stoner-enhanced Pt moments; the cited work [43] concerns permalloy/FeMn domain switching by its abstract (full text not read).
- D-11: no measurement isolates an NMSHE contribution at 10 K. No statement of the abstract or conclusion rests on D-09 to D-11.
- E-01 (cosmetic): Figs. 4(a),(b) are field sweeps, not temperature dependences; the Fig. 4 caption gives 8.5 kOe for axes running to 85 kOe.
- E-02: no transport exchange-bias values to compare. E-05: offsets change, amplitude does not.
- F-03: direction independence holds for Py, not clearly for Pt. G-06: it does not bear on spin polarization.

## 6. References

Read and supporting: [2] (MAE), [3] (spin Hall angle, and RT exchange bias of thick IrMn3). Supporting in part: [8] (MSHE in Mn3Sn), [36], [41]. Do not support the statement they are attached to: [40] (a static NiO/Pd proximity study cited for current-induced dynamics), [45] (platinum clusters cited for spin transport at antiferromagnetic interfaces). Could not be judged from what was read: [7], [19], [20]/[35], [29]–[34], [38], [42], [43]; several of these abstracts concern other systems. Bibliographic errors: the titles printed for [3], [15], [29], [30], [38], [45] do not match the records; [31] volume and page, [33] page, [34] page and [38] volume differ; five works are listed twice (14=23, 16=21, 17=39, 20=35, 24=37). Publisher corrections to [8] and [41] do not affect their use.

## 7. Methods

- **Sound:** XRD/XRR basics; reversal of the 10 K exchange bias with cooling field; the Py angular AMR.
- **Gaps:** no trapped-field calibration or uncertainties in magnetometry; fits of an undefined quantity; no device geometry or current density; magnon background not separated; no matched controls, repeats or time-domain test for the ripple; no spin Hall symmetry test; one curve per condition and no sample count; the Py stack reads about 567–576 Ω in Fig. 4 and 506–515 Ω in Fig. 6 at 300 K without explanation; data only on request.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1–3):

1. Repeat and reverse the Fig. 6 sweeps, change the sweep rate, and log R and temperature against time at fixed field. A ripple that follows time, not field, falsifies the magnetic reading.
2. Measure a metal resistor of equal value and an IrMn3-free Py and Pt film with identical settings.
3. Vary the current over at least a decade, both polarities, and state device dimensions and J.

Then:

4. Microwave or time-resolved detection with a threshold.
5. Reversal of the IrMn3 order, thickness series and Cu spacers to separate spin Hall terms.
6. Trapped-field-corrected H_EB(T) with error bars, a defined m(T), and element-specific probing of interfacial Mn and Pt.
7. Deposit the raw sweeps with time stamps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Py oscillations well defined and periodic | established |
| G-02: oscillations strongly influenced by interface magnetism | established in part |
| F-05: spontaneous oscillations under DC bias | not established |
| F-07: intensity scales with DC current | not established |
| G-01: NMSHE and MSHE oscillate as moments evolve with temperature | not established |
| G-03: MSHE drives Py, NMSHE drives Pt | not established |
| G-04: spin torques sustain interfacial magnetization oscillations | not established |
| H-01: pioneering nature of the phenomenon | not established |
| H-02: new method for observing oscillations | not established |

F-01 is established only as a description of the plotted traces, not as a magnetic oscillation.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth conditions | 1 | Supported | none | High |
| A-02 | Film orientation | 1 | Supported | none | High |
| A-03 | Lattice parameter | 1 | Partially Supported | Minor | Medium |
| A-04 | Spin structure | 1 | Supported | none | High |
| A-05 | Spin Hall angle from literature | 1 | Supported | none | High |
| A-06 | Anisotropy from literature | 1 | Supported | none | High |
| B-01 | Loop shift at 300 K | 1 | Unsupported | Minor | Medium |
| B-02 | Exchange bias at room temperature | 1 | Supported | none | Medium |
| B-03 | Shift follows the cooling field | 1 | Supported | none | High |
| B-04 | Decrease with temperature | 1 | Supported | none | Medium |
| B-05 | Blocking temperature of 380 K | 2 | Unsupported | Major | Medium |
| B-06 | Coercivity at 10 K | 1 | Contradicted | Minor | High |
| C-01 | AFM ordering below 100 K | 2 | Unsupported | Major | Medium |
| C-02 | Critical exponents | 1 | Contradicted | Minor | High |
| C-03 | Power-law fit near 100 K | 2 | Contradicted | Major | High |
| C-04 | Interfacial AFM behaviour from Fig. 2(d) | 2 | Unsupported | Major | High |
| C-05 | Exponential stability and energy | 2 | Contradicted | Minor | High |
| C-06 | Interfacial energy density | 1 | Contradicted | Minor | High |
| C-07 | Exchange energy from the loop shift | 1 | Supported | none | Medium |
| C-08 | Comparison with Ref. 35 | 1 | Cannot Evaluate | Minor | Medium |
| C-09 | Modified Bloch fit | 1 | Partially Supported | Minor | High |
| C-10 | Why the coupling grows at 100 K | 2 | Unsupported | Minor | Medium |
| D-01 | Transport exchange bias at 10 K | 1 | Partially Supported | Minor | Medium |
| D-02 | Ohmic contacts | 1 | Supported | none | Medium |
| D-03 | Uniform variation and strong exchange | 2 | Partially Supported | Minor | High |
| D-04 | No self-oscillation at 10 K | 2 | Partially Supported | Minor | Medium |
| D-05 | No MSHE change at maximum current | 2 | Unsupported | Minor | High |
| D-06 | Smooth angular AMR | 1 | Supported | none | High |
| D-07 | AMR amplitudes | 1 | Contradicted | Minor | High |
| D-08 | Py origin of the large AMR | 1 | Supported | none | Medium |
| D-09 | AFM spin rotation in the Pt stack | 2 | Unsupported | Minor | High |
| D-10 | Stoner-enhanced Pt moments | 2 | Unsupported | Minor | Medium |
| D-11 | NMSHE contribution at 10 K | 2 | Unsupported | Minor | High |
| E-01 | What Figs. 4(a),(b) show | 1 | Contradicted | Cosmetic | High |
| E-02 | Agreement with magnetometry | 1 | Unsupported | Minor | High |
| E-03 | No pronounced oscillations in Fig. 4 | 1 | Supported | none | Medium |
| E-04 | Kink as approach to threshold | 3 | Unsupported | Major | High |
| E-05 | Shifts in Fig. 4(f) | 1 | Partially Supported | Minor | High |
| E-06 | Approach to an oscillatory regime | 3 | Unsupported | Major | High |
| F-01 | Regular ripple in the Py stack | 2 | Supported | none | Medium |
| F-02 | Irregular ripple in the Pt stack | 1 | Supported | none | Medium |
| F-03 | Independence of field direction | 2 | Partially Supported | Minor | Medium |
| F-04 | Why Pt differs | 2 | Unsupported | Major | Medium |
| F-05 | Spontaneous oscillations under DC bias | 3 | Unsupported | Critical | High |
| F-06 | Onset with current and temperature | 2 | Partially Supported | Major | Medium |
| F-07 | Intensity scales with current | 2 | Unsupported | Critical | High |
| G-01 | Spin Hall oscillations evolving with temperature | 3 | Unsupported | Critical | High |
| G-02 | Influence of the adjacent layer | 2 | Partially Supported | Major | Medium |
| G-03 | MSHE for Py, NMSHE for Pt | 3 | Unsupported | Critical | High |
| G-04 | Sustained magnetization oscillations | 3 | Unsupported | Critical | High |
| G-05 | Origin in uncompensated surface spins | 3 | Unsupported | Major | High |
| G-06 | Anisotropy not dominant | 2 | Unsupported | Minor | Medium |
| H-01 | Pioneering phenomenon | 3 | Unsupported | Critical | High |
| H-02 | New detection method | 2 | Unsupported | Critical | High |
| H-03 | Control of AMR and oscillations by spin Hall effects | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Giant facet-dependent spin-orbit torque and spin Hall conductivity in the triangular antiferromagnet IrMn3, Sci. Adv. 2, e1600759 (2016) | full_text | confirmed |
| C-002 | Szunyogh et al., Giant magnetic anisotropy of the bulk antiferromagnets IrMn and IrMn3 from first principles, Phys. Rev. B 79, 020403 (2009) | full_text | confirmed |
| C-003 | Silva, Degiorgi, Holanda, Experimental Observation of a Magnetic Interfacial Effect, Adv. Mater. Interfaces (2023) | full_text | confirmed |
| C-004 | Kohn et al., The antiferromagnetic structures of IrMn3 and their influence on exchange-bias, Sci. Rep. 3, 2412 (2013) | full_text | confirmed |
| C-005 | Kimata et al., Magnetic and magnetic inverse spin Hall effects in a non-collinear antiferromagnet, Nature 565, 627 (2019) | abstract | confirmed |
| C-006 | Holanda et al., Spin Seebeck effect in the antiferromagnet nickel oxide at room temperature, Appl. Phys. Lett. 111, 172405 (2017) | abstract | confirmed |
| C-007 | Estrada, Holanda, Analyzing the magnetic influence on magneto-optical interactions (arXiv version of reference [19]) | full_text | confirmed |
| C-008 | van Driel et al., Exchange biasing by Ir19Mn81: Dependence on temperature, microstructure and antiferromagnetic layer thickness, J. Appl. Phys. 88, 975 (2000) | abstract | confirmed |
| C-009 | Migliorini et al., Spontaneous exchange bias formation driven by a structural phase transition in the antiferromagnetic material, Nat. Mater. 17, 28 (2018) | abstract | confirmed |
| C-011 | Tsunoda et al., Exchange anisotropy of polycrystalline Mn–Ir/Co–Fe bilayers enlarged by long-time annealing, Appl. Phys. Lett. 84, 5222 (2004) | abstract | confirmed |
| C-012 | Shull, Wilkinson, Neutron diffraction studies of various transition elements, Rev. Mod. Phys. 25, 100 (1953) | abstract | confirmed |
| C-013 | Hatherly et al., Spin-wave energies and exchange parameters in iron-nickel alloys, J. Appl. Phys. 35, 802 (1964) | abstract | confirmed |
| C-014 | Argyle, Charap, Magnetization of Permalloy at low temperatures, J. Appl. Phys. 35, 802 (1964) | abstract | confirmed |
| C-015 | Mendes, Rezende, Holanda, Rashba-Edelstein magnetoresistance in two-dimensional materials at room temperature, Phys. Rev. B 104, 014408 (2021) | abstract | confirmed |
| C-016 | Holanda, Enhancement of magnetic spin Hall angle by extrinsic surface roughness (arXiv version of reference [31]) | full_text | confirmed |
| C-017 | Köbler, Hoser, record with the title "A complete description of the order parameter of Heisenberg-type magnets for 0<T<Tc", Physica B (2003) | metadata | unverified |
| C-018 | Zhou, Liu, Chien, Exchange coupling and macroscopic domain structure in a wedged permalloy/FeMn bilayer, Phys. Rev. B 58, R14717 (1998) | abstract | confirmed |
| C-019 | Hoffmann et al., Investigating magnetic proximity effects in NiO/Pd with polarized neutron reflectometry, Phys. Rev. B 65, 024428 (2001) | abstract | confirmed |
| C-020 | Xiao, Wang, record for DOI 10.1021/jp0485035: Structures of platinum clusters: planar or spherical?, J. Phys. Chem. A 108, 8605 (2004) | abstract | confirmed |
| C-021 | Železný et al., Spin transport and spin torque in antiferromagnetic devices, Nat. Phys. 14, 220 (2018) | full_text | confirmed |
| C-022 | Gomonay, Loktev, Spintronics of antiferromagnetic systems (review), Low Temp. Phys. 40, 17 (2014) | abstract | confirmed |
| C-027 | Campostrini et al., Critical exponents and equation of state of the three-dimensional Heisenberg universality class, Phys. Rev. B 65, 144520 (2002) | full_text | confirmed |
| C-028 | Raquet et al., Electron-magnon scattering and magnetic resistivity in 3d ferromagnets, Phys. Rev. B 66, 024433 (2002) | abstract | confirmed |
| C-029 | Kulkarni et al., Self-magnetic compensation and exchange bias in ferromagnetic samarium systems, arXiv (2010) | full_text | confirmed |
| C-030 | Dvornik, Awad, Åkerman, On the origin of magnetization auto-oscillations in constriction-based spin Hall nano-oscillators, arXiv (2017) | full_text | confirmed |
| C-031 | Takeuchi et al., Chiral-spin rotation of non-collinear antiferromagnet by spin-orbit torque, Nat. Mater. 20, 1364 (2021) | abstract | confirmed |
| C-032 | Liu et al., Magnetic oscillations driven by the spin Hall effect in 3-terminal magnetic tunnel junction devices, Phys. Rev. Lett. 109, 186602 (2012) | full_text | confirmed |
| C-033 | Tsunoda et al., Uncompensated antiferromagnetic spins at the interface in Mn–Ir based exchange biased bilayers, J. Appl. Phys. 101, 09E510 (2007) | abstract | confirmed |
| C-034 | Oh et al., Field-free switching of perpendicular magnetization through spin–orbit torque in antiferromagnet/ferromagnet/oxide structures, Nat. Nanotechnol. 11, 878 (2016) (record of reference [15]) | abstract | confirmed |
| C-026 | Crossref record of the journal version: Observing oscillations using the non-magnetic and magnetic spin Hall effect in a non-collinear antiferromagnet, Eur. Phys. J. B 99, 191 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- The journal version (Eur. Phys. J. B 99, 191) was not reviewed.
- No supplementary material or data were supplied; ripple period and size, and all values "read" from figures, were digitized or read from the embedded images and carry that uncertainty.
- Several sources were read only as abstracts, as arXiv versions, or as records; some publisher and repository sites refused access.
- [9] has no DOI printed and was not checked.
- Whether Figs. 3 and 4 could have shown the ripple was judged from the embedded raster images, not from data.
- The thermal, current-density and frequency figures are estimates from this review with stated assumptions, not measurements.
- No search for earlier work was exhaustive; the novelty claims were tested only against two known results.
