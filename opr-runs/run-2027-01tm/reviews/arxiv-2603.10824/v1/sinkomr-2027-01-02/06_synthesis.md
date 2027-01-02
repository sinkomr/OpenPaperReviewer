# Review of "Magnetic criticality and magnetocaloric response in MnBi2Te4 and MnBi4Te7"

| | |
|---|---|
| Paper | arXiv:2603.10824, v1 (11 March 2026) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM, magnetometry, a critical-exponent analysis and magnetocaloric results for MnBi2Te4 and MnBi4Te7 crystals. The STM terraces and the qualitative magnetocaloric contrast hold: MnBi2Te4 has both signs of entropy change, MnBi4Te7 only the conventional one. The critical-behaviour conclusions (3D Ising-like MnBi2Te4, crossover in MnBi4Te7, different exchange ranges and universality classes) are not established. The most important reason is that a method built for ferromagnets is applied to the uniform magnetization of antiferromagnets, and several of the resulting figures cannot be obtained from the measured data. The MnBi2Te4 magnetization also differs by about four times between Fig. 2(a) and 2(b), so its entropy-change magnitude and heat-capacity results cannot be relied on.

**In plain language.** The authors compare two layered magnetic materials. The microscope images and the basic observation that the two respond differently to a magnetic field's heating and cooling effect are sound. The more ambitious conclusions about how the magnetism behaves near its ordering temperature do not follow from the data shown, and some graphs contradict one another.

## 2. What the paper establishes

- Step heights of 1.41 nm in MnBi2Te4 and of 1.38 and 1.02 nm in MnBi4Te7, with atomically resolved hexagonal surfaces (A-02, A-03). The STM work is clear and well documented.
- Ordering anomalies near 24 K and 13 K (B-01, B-03), and a 6 K anomaly taken from earlier work (D-07).
- The sign structure of the magnetocaloric effect: inverse and conventional in MnBi2Te4, conventional only in MnBi4Te7 for 1-7 T (F-02, F-06, G-01). This follows directly from how the isotherms order with temperature.
- The MnBi4Te7 entropy change reaches about 1.5 J/kg/K at 7 T, and its area agrees with the isotherms to about 20% up to 30 K (F-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The critical-behaviour analysis does not support its conclusions (C-11, C-04, C-05, C-08, E-04)

The analysis extrapolates high-field uniform magnetization to get a "spontaneous magnetization" and an inverse susceptibility that vanishes at Tc. MnBi2Te4 is an A-type antiferromagnet [C-001, C-002]: its isotherms go to zero at zero field apart from a small step, and its uniform susceptibility does not diverge at TN (Fig. 2(a); the critical singularity of an antiferromagnet's susceptibility is that of its specific heat [C-005]). Yet Fig. 3(b) gives a spontaneous magnetization of 3.2 emu/g at 21 K (C-05).

Two figures that are offered as validation cannot come from the data (C-04, C-08). Fig. 3(c) reaches M^(1/beta) = 30x10^3, which with beta = 0.32 means M = 27 emu/g, while Fig. 2(b) never exceeds 9.4 (the larger scale of Fig. 2(a) could reach it). Its point at x = 20x10^3, y = 18x10^3 corresponds to a field of about 360 T; the limit was 7 T. In Fig. 4(b), the last scaled point requires M = 6.4 H^0.207 (emu/g, Oe), about 43 emu/g at 1 T; the measured M/H^0.207 never exceeds about 0.93. The conclusion of distinct exchange ranges and universality classes (E-04) rests on these exponents.

Neutron studies do find order-parameter exponents near 3D values in MnBi2Te4 [C-001, C-002, C-003], so the 3D-Ising picture may well be right; this paper has not shown it. Resolution: justify the method for an antiferromagnet with stated fit windows and replot from the isotherms, or use a staggered-order measurement.

#### I-2: MnBi4Te7 crossover criticality is not shown (D-05, D-01, D-02, D-04)

No spontaneous-magnetization or susceptibility fits, uncertainties or window dependence are shown for the four exponents, and an exponent beta above Tc or a susceptibility below Tc is not defined by the method as described (D-01, D-02). The two-branch collapse is a weak test with separate exponents on each side, and Fig. 6(a) and 6(b) disagree by a factor of 10 in field scale (D-04). A crossover needs exponents that change with reduced temperature, which is not shown, and the named causes are not tested (D-05). Neutron data report a crossover in both compounds [C-003], so it would not by itself distinguish them. Resolution: effective exponents against reduced temperature from data on the order parameter.

### 3.2 Major

#### I-3: The MnBi2Te4 magnetization scale is inconsistent, and with it the entropy magnitude (B-05, F-05)

At 2 T, Fig. 2(a) shows 3.6 emu/g at 2 K and 9.0 near 24 K; Fig. 2(b) shows about 0.85 and 2.3. Fig. 7(a) is not consistent with 2(b): the Maxwell relation requires the area under the -dS(T) curve from 2 to 50 K to equal the area between the 2 K and 50 K isotherms. At 7 T that is at most 21 J/kg from Fig. 2(b), against 85 J/kg from Fig. 7(a); at 4-6 T the ratios are similar. Fig. 7(a) fits the scale of Fig. 2(a) instead. The quoted 3 J/kg/K may be high by about four times, or Fig. 2(b) low. Comparison with published single-crystal data does not settle it [C-001]. Resolution: masses and raw moments.

#### I-4: The heat-capacity panels conflict with the entropy curves (F-10)

By Eq. (16), the steps in Fig. 7(a) at 5-7 T require heat-capacity changes of about 8-18 J/kg/K; Fig. 7(b) stays near zero. The statement of sharp, field-enhanced peaks at 20-25 K rests on this panel. Fig. 7(e) also has the opposite sign to what Fig. 7(d) implies and is about ten times too large, although the broad, smooth trend described for MnBi4Te7 survives a recalculation (F-11, Minor). Resolution: recompute both panels.

#### I-5: The exchange-range inference does not follow (E-01, E-02, E-03)

Inverting Eq. (12) for the short-range 3D Ising value gamma = 1.237 gives sigma = 1.90, essentially the 1.88 read as intermediate-range exchange. No uncertainties are given, the MnBi4Te7 value below Tc uses a formula for the disordered side, and the interaction assumed is isotropic. Resolution: measured exchange constants.

#### I-6: The MnBi4Te7 phase diagram conflicts with its isotherms (D-08)

Fig. 6(d) shows antiferromagnetic order up to about 0.4 T and a forced ferromagnet above 1 T, but the 5-6 K isotherms of Fig. 2(e) already reach about 70% of their 7 T value by 0.15 T. The earlier study cited as [24] reports saturation near 0.1 T or below [C-004]. Resolution: boundaries traced to dM/dH curves.

#### I-7: The family-level conclusion holds only for the magnetocaloric contrast (G-02)

Layering as a key parameter for critical fluctuations rests on I-1 and I-2. The magnetocaloric contrast between the two compounds stands.

## 4. Minor and cosmetic points

- "Spin-flip" at 2-4 T should be spin-flop (B-02) [C-001].
- The Fig. 7(a) text positions are wrong: inverse minima lie at 19-23 K, and the 5-7 T maxima are broad at 19-21 K (F-03, F-04).
- The MnBi4Te7 maximum moves from 15.5 to 22 K, not near 13 K (F-07). Its low-field spin-flip-like polarization is not "suppressed" (F-09).
- MnBi4Te7 entropy curves extend to 39.5 K although the isotherms shown stop at 30 K (F-01).
- The tricritical point in [22] is given as 12.4 K, 660 Oe in its abstract, not 11.9 K, 750 Oe (D-06; full text not opened) [C-007].
- The MnBi4Te7 heat-capacity panel has the wrong sign and size, though its described trend follows from Fig. 7(d) (F-11).
- gamma differs among Fig. 3 panels (1.207, 1.221, 1.228) beyond some quoted errors (C-06); delta is announced but not reported (C-07); the iteration is not documented (C-03); 3D Ising is not shown to be inadequate (C-02).
- Supplementary Figs. S2-S4 are missing (C-01, D-03); XRD and EDX data are not shown (A-01).
- Fig. 4 caption swaps panels (a) and (b); Fig. 3(b) gives Ms in "T"; the Fig. 4(c) TN near 25 K and critical end point are not discussed (C-12); "identical" STM conditions differ (A-04); the weak MnBi4Te7 kink is not at lower field (B-04); Eq. (12) is typeset with a misplaced bracket and sigma+ recomputes to 1.78, not 1.80.
- Application statements lack data (G-03, G-04); prior neutron exponents are not discussed (G-05) [C-003]; easy-axis strength is not measured (C-10); second order is better supported by neutron work than by the collapse (C-09).
- The reference list needs checking. No matching record was found for [12], [27], [28], [34], [35], [45] or [46] (Crossref or OpenAlex lookups and one web search each; for [27], [35] and [46] the volume and page cited belong or point to other work). [7], [10] and [11] have wrong titles and authors, [25] names the wrong compound, [32] has a wrong article number, and [37] is cited for the Kouvel-Fisher relations. The claim these affect most (G-06) is nonetheless established.

## 6. References

[24] supports the 6 K anomaly and conflicts with Fig. 6(d). [22] supports a low-field tricritical point at different values. [26] already compares critical exponents of both compounds from neutron data. [37] gives the long-range series used, not the Kouvel-Fisher method. [39] and [52] support the analysis method only in materials with a net magnetization, as far as their abstracts show. [10] and [11] are real works under different titles and authors. [22], [37], [39], [52], [10] and [25] were read as abstracts only.

## 7. Methods

STM is sound. The magnetization scale of MnBi2Te4 is inconsistent (Topic 1). The critical analysis lacks a justification for antiferromagnets, fit windows and delta (Topic 2), and three analysis figures cannot be traced to the isotherms (Topic 3). The magnetocaloric signs are sound, the MnBi2Te4 magnitude and both heat-capacity panels are not (Topic 4). The range inference is not discriminating (Topic 5). No data statement or supplement (Topic 6).

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Raw moment files, sample masses and sweep protocol for all Fig. 2 panels, with a replot.
2. Scripts and data for Figs. 3, 4, 5, 6 regenerated from those isotherms, with field and reduced-temperature windows and delta.
3. An order-parameter measurement (neutron) or a stated argument for applying the Arrott-Noakes analysis to uniform magnetization of an antiferromagnet.
4. Recomputed Fig. 7(a, b, e), checked against the integral of Eq. (14).
5. Isotherms at small field steps below 1 T for MnBi4Te7, with dM/dH boundaries.
6. Supplementary figures and composition data; corrected reference list.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: MnBi2Te4 septuple-layer terraces | established |
| A-03: MnBi4Te7 two terminations | established |
| C-11: MnBi2Te4 3D Ising-like criticality | not established |
| D-05: MnBi4Te7 crossover criticality | not established |
| E-04: Different exchange ranges and universality classes | not established |
| F-02: MnBi2Te4 dual magnetocaloric sign | established |
| F-06: MnBi4Te7 conventional effect only | established |
| G-01: Magnetocaloric responses differ | established |
| G-02: Layering governs criticality and magnetocaloric behaviour | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity and stoichiometry | 1 | Cannot Evaluate | Minor | High |
| A-02 | MnBi2Te4 septuple-layer terraces | 1 | Supported | none | High |
| A-03 | MnBi4Te7 two terminations | 1 | Supported | none | High |
| A-04 | Identical STM conditions | 1 | Contradicted | Cosmetic | High |
| B-01 | MnBi2Te4 AFM transition | 1 | Supported | none | High |
| B-02 | Metamagnetic spin-flip | 1 | Contradicted | Minor | High |
| B-03 | MnBi4Te7 transition | 1 | Supported | none | High |
| B-04 | MnBi4Te7 weak anomaly | 1 | Partially Supported | Cosmetic | Medium |
| B-05 | MnBi2Te4 magnetization scale | 1 | Contradicted | Major | High |
| C-01 | Mean-field Arrott slopes | 1 | Cannot Evaluate | Minor | High |
| C-02 | Predefined classes inadequate | 1 | Contradicted | Minor | Medium |
| C-03 | Self-consistent iteration is robust | 2 | Unsupported | Minor | High |
| C-04 | Final MAPs validate exponents | 2 | Contradicted | Major | High |
| C-05 | MnBi2Te4 exponent values | 2 | Contradicted | Major | Medium |
| C-06 | Kouvel-Fisher agrees with MAP | 1 | Partially Supported | Minor | High |
| C-07 | Critical isotherm and Widom check | 2 | Unsupported | Minor | High |
| C-08 | MnBi2Te4 scaling collapse | 2 | Contradicted | Major | High |
| C-09 | Second-order in both compounds | 1 | Partially Supported | Minor | Medium |
| C-10 | Easy-axis anisotropy | 1 | Partially Supported | Minor | Medium |
| C-11 | MnBi2Te4 3D Ising criticality | 2 | Unsupported | Critical | Medium |
| C-12 | MnBi2Te4 phase diagram | 2 | Partially Supported | Minor | Medium |
| D-01 | MnBi4Te7 two-sided exponents | 2 | Unsupported | Major | Medium |
| D-02 | Asymmetry excludes a single class | 2 | Unsupported | Major | Medium |
| D-03 | Single set fails to collapse | 2 | Cannot Evaluate | Minor | High |
| D-04 | MnBi4Te7 collapse confirms exponents | 2 | Unsupported | Major | Medium |
| D-05 | MnBi4Te7 crossover criticality | 2 | Unsupported | Critical | Medium |
| D-06 | Tricritical point value | 1 | Partially Supported | Minor | Medium |
| D-07 | Cluster freezing near 6 K | 1 | Supported | none | Medium |
| D-08 | MnBi4Te7 phase diagram | 2 | Contradicted | Major | High |
| E-01 | Range parameters sigma | 3 | Unsupported | Major | High |
| E-02 | Intermediate-range exchange | 3 | Unsupported | Major | High |
| E-03 | Longer range in MnBi4Te7 | 3 | Unsupported | Major | High |
| E-04 | Different ranges and classes | 3 | Unsupported | Critical | High |
| F-01 | Entropy from isotherms, 1-7 T | 1 | Partially Supported | Minor | High |
| F-02 | MnBi2Te4 dual magnetocaloric sign | 2 | Supported | none | High |
| F-03 | Inverse effect at 15-18 K, 1-3 T | 1 | Partially Supported | Minor | High |
| F-04 | Sharp conventional peak at Tc | 1 | Contradicted | Minor | High |
| F-05 | MnBi2Te4 peak magnitude | 2 | Contradicted | Major | High |
| F-06 | MnBi4Te7 conventional only | 2 | Supported | none | High |
| F-07 | MnBi4Te7 peak near Tc | 1 | Contradicted | Minor | High |
| F-08 | MnBi4Te7 peak magnitude | 1 | Supported | none | Medium |
| F-09 | Spin-flip suppressed in MnBi4Te7 | 2 | Contradicted | Minor | High |
| F-10 | MnBi2Te4 heat-capacity anomalies | 2 | Contradicted | Major | High |
| F-11 | MnBi4Te7 heat-capacity change | 2 | Partially Supported | Minor | High |
| G-01 | Magnetocaloric responses differ | 1 | Supported | none | High |
| G-02 | Layering governs criticality and MCE | 2 | Partially Supported | Major | High |
| G-03 | Cooling and switch candidate | 2 | Unsupported | Minor | Medium |
| G-04 | MnBi4Te7 reversible manipulation | 2 | Unsupported | Minor | Medium |
| G-05 | Question unresolved so far | 1 | Partially Supported | Minor | Medium |
| G-06 | A-type ground state | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yan et al., Phys. Rev. Materials 3, 064202 (2019) | full_text | confirmed |
| C-002 | Ding et al., Phys. Rev. B 101, 020412 (2020) | full_text | confirmed |
| C-003 | Ding et al., J. Phys. D 54, 174003 (2021) | full_text | confirmed |
| C-004 | Firdosh et al., Phys. Rev. B 112, 144410 (2025) | full_text | confirmed |
| C-005 | Fisher, Phil. Mag. 7, 1731 (1962) | abstract | confirmed |
| C-006 | Fisher, Ma and Nickel, Phys. Rev. Lett. 29, 917 (1972) | abstract | confirmed |
| C-007 | Zhang et al., Phys. Rev. B 109, 214428 (2024) | abstract | confirmed |
| C-008 | Yang et al., Phys. Rev. B 109, 094408 (2024) | abstract | confirmed |
| C-009 | Liu et al., Appl. Phys. Lett. 90, 032507 (2007) | abstract | confirmed |
| C-010 | Kouvel and Fisher, Phys. Rev. 136, A1626 (1964) | abstract | confirmed |
| C-011 | Das and Mukhopadhyay, arXiv:2502.08383 | full_text | confirmed |
| C-012 | Cui et al., Nano Lett. 23, 1652 (2023) | abstract | confirmed |
| C-013 | Chauhan et al., Phys. Rev. Lett. 128, 015703 (2022) | abstract | confirmed |
| C-014 | Ge et al., Phys. Rev. Lett. 129, 107204 (2022) | full_text | confirmed |
| C-015 | Pramanik and Banerjee, Phys. Rev. B 79, 214426 (2009) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S2-S4 were not supplied; claims resting on them are Cannot Evaluate.
- Plot values were read from the figures (magnetization to about 0.2 emu/g, entropy to about 0.05 J/kg/K); no raw data are available. The integral bounds use the highest curve at each field.
- Sources marked abstract were not opened in full. Preprint versions were read for [C-001] to [C-004] and [C-014].
- References reported as not found may exist in sources that Crossref, OpenAlex and a web search do not index.
- The correction to Ding et al. 2020 was not opened.
