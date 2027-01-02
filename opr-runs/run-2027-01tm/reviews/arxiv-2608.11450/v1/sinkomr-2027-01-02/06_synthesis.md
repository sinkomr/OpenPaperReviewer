# Review of "Layer-Number-Controlled Symmetry Breaking and Surface-State Transport in Rhombohedral Graphene Multilayers"

| | |
|---|---|
| Paper | arXiv:2608.11450v1 (main text and supplementary information in one PDF) |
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

The paper measures dual-gated rhombohedral graphene of four to six layers (with some eight-layer data). Its basic transport results hold: at charge neutrality the devices go from a zero-field insulator through a low-resistance state to a field-induced insulator, the first boundary stays near 0.1 V/nm, the second moves from about 0.12 to 0.31 V/nm, and the hexalayer shows Landau features that follow one gate. No finding is rated Critical. Five are Major, in three issues. The most consequential are that the contrast "six layers yes, thinner no" is not measured under matched conditions, and that the favoured explanation of the dissipative quantum Hall states leaves out an ordinary one: counter-propagating edge modes give finite resistance through the contacts without any interlayer backscattering. The interaction-strength scale Ec·d is also the applied field times thickness with no electronic screening, although the paper's own calculation screens about 90 percent or more of it.

**In plain language.** Stacks of a few carbon sheets behave differently as sheets are added and as a voltage is applied across them, and the measurements of this are mostly convincing. The explanations go further than the measurements in places. In particular, the study has too few matched comparisons to show that six layers is where a new behaviour starts.

## 2. What the paper establishes

- Wide-range maps show no moiré peaks in the devices displayed (A-01), and three phases at neutrality in 4L-6L (B-01), with a zero-field insulator consistent with a layer antiferromagnet (B-02, B-03).
- The zero-field insulator's critical field is about 0.1 V/nm from 4L to 6L (B-07), reproduced across pentalayers (B-11); the field-induced insulator sets in at a field that rises with layer number (B-08), with gaps that grow with D (B-06). This trend is not what rigid, unscreened potentials give (C-05).
- The abstract's layer dependence, a near-constant zero-field boundary beside a rising field-induced one in 4L-6L, is shown (F-01).
- Screened-electrostatics calculations reproduce the direction of that trend (C-07, C-08). The model is specified well enough to check the screened potentials against the screening factor.
- In the hexalayer, Landau oscillations run along one gate axis and the resistive peaks depend more on the adjacent gate (D-02, D-03), crossing over gradually at higher field (D-07). With the D-tunable level crossings at 12 T (E-02), this supports surface states responding separately (F-03).
- The level-crossing edge matches the expected 12 and 16 for 6L and 8L (E-04), and layer number does control the phase windows (F-02).
- Declining to read an activation gap from a nonlinear Arrhenius plot of the zero-field insulator is sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The layer-number contrast in surface-state transport is not controlled (D-05, D-06)

The single-gate behaviour is shown for one hexalayer at 4 T. The comparison maps are 4L at 9.6 T and 5L at 8 T, beside 6L at 8 T (Fig. S11), a range in which SI 10 says the hexalayer is itself crossing over to two-gate control. A 5L device at 1 and 3 T (Fig. S10) does lack the features; no 4L map at low field is shown. The 5L map at 8 T has a colour floor of 0.8 kΩ and shows no Landau fringes off the neutrality ridge. The related extra resistance peak (D-01, rated Minor) vanishes in 6L by 6 K, the 5L curves start at 3.75 K, and the 4L low-resistance window is only about 0.024 V/nm wide. The calculated screening factor at low field is 0.94 for 5L and 0.95 for 6L (Fig. S7); the difference is larger near 0.2 V/nm (unscreened fraction about 11 against 5.5 percent, read from Fig. S7). The calculated surface density of states at D = 0 rises nearly threefold from 5L to 6L (Fig. S8), which favours the authors, but no calculation turns it into a threshold. The 6L features are consistent with screening, but a threshold between five and six layers is not shown. In the paper's favour, the 6L device has the lower fitted mobility, so mobility alone does not explain why it shows more structure. Matched maps at 0 and 4 T, 1.5 K, on several 4L, 5L and 6L devices would settle it.

#### I-2: Interlayer backscattering is not needed to explain the dissipation (E-06)

The paper attributes large Rxx, where top and bottom edges carry opposite chirality, to interlayer backscattering (p. 10, Fig. 4d), hedged as "possibly" in the abstract but not on p. 10 or in the Discussion, which builds on it. In a six-terminal Landauer-Büttiker model with ideal contacts (this review's calculation), modes that do not mix at all already give Rxx = 12.9 kΩ for one mode each way and 5.7 kΩ for two against one, the scale seen in Fig. 4a. Complete mixing of the opposing pairs would instead leave the net chiral modes and Rxx = 0 whenever the total filling is not zero. The states concerned also have opposite spin, which protects against backscattering, and contacts equilibrate such modes [C-007, C-008]. Partial backscattering is not excluded, and [C-008] reports it for spin-degenerate states. Non-local resistance and two edge lengths would separate the two.

#### I-3: Ec·d is an applied-field scale, not a shown interaction strength (C-01, C-02)

Fig. 2d is reproduced by Dc(N-1)(0.335 nm)/4: 23, 36, 42, 40, 35 and 34 meV for N = 4-9. It is described as the potential difference between the surface states at which the correlated gap closes. The paper's own calculation gives a screened difference 5 to 12 percent of that on the semimetal side (S = 0.88-0.95, Figs. 2e, S7). A fair reply is that inside the gapped state screening is weaker, which the paper does not calculate. Since Dc is flat from 4L to 6L, the rise of Ec·d there is the thickness factor alone. The maximum near six layers does agree with STM [C-002] and roughly with DFT [C-003].

## 4. Minor and cosmetic points

- Ref. 25 [C-001, preprint read] already reports the critical displacement field rising with thickness, with screening theory, for films of 3 to 16.5 nm; the paper should set Fig. 2c beside it (F-01, rated Supported).
- The three two-band fits are at different D, so the density ratio does not isolate layer number (B-05).
- No trilayer data or source support the zero at N = 3; suspended trilayers are reported insulating [C-005, C-006] (B-09).
- Agreement with STM and DFT holds for the maximum, not the trilayer (C-03).
- The competition of density of states and screening is a hypothesis (C-04); the Discussion offers trigonal warping instead (C-09).
- The screening factor exceeds 0.94 only at low field (C-06).
- The Drude account of the 6L peak has no n(D) or mobility(D) data (C-10); the extra-peak contrast is uneven (D-01).
- One-gate line cuts cannot show independence from the other gate (D-04).
- With the paper's definition of D, the top-gate peak is at positive D, not negative (D-08).
- Full lifting of the 24-fold level is not resolved everywhere (E-01); "fully captured" overstates a schematic (E-03).
- The colour code of Fig. 4b is undefined and the opposite-sign correspondence holds only in a restricted region (E-05).
- Large Rxx also appears at D = 0 near fillings 0 and ±1 (E-07).
- The σxx axis of Fig. S13c,d, as labelled, does not fit a dissipationless state (E-08).
- Switchable backscattering (F-04) and wafer-scale suitability (F-05) are prospects, not results.
- Fig. 2b caption temperature range and two supplementary figure references are wrong (methods Topic 6).

## 6. References

Refs. 4, 5, 14, 25 and 39 support their use. Refs. 3, 27, 29 and 37 support it in part: Koshino treats screening of the field, not suppression of correlations; STM and DFT find a trilayer gap; ref. 37 also shows spin protection of counter-propagating modes, which the paper does not discuss. All were read as arXiv preprints. Records with identifiers matched; refs. 4, 6 and 12 carry published corrections, none affecting a finding here. Other references were not checked for content.

## 7. Methods

Sound: moiré exclusion by wide-range maps, temperature-dependent line cuts, a clearly specified electrostatic model. Gaps: no device table; no gate capacitances, offsets or Ec·d formula; no procedure for phase boundaries or their error bars; no non-local or length-dependent edge tests; data only on request and no code.

## 8. What would settle the open questions

1. Vt-Vb maps at 0 and 4 T, 1.5 K, for several 4L, 5L and 6L devices, with ridge slopes in charge units (I-1).
2. Non-local resistance and edge-length dependence of the dissipative states, against Landauer-Büttiker values (I-2).
3. The Ec·d formula and either a Hartree-Fock treatment of the gapped state or bias spectroscopy of the gap (I-3).

No finding is Critical, so no set is marked as needed to rescue a headline claim outright.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: LAF critical field constant, 4L-6L | established |
| B-08: LPI onset field rises with layer number | established |
| C-05: rise defies unscreened models | established |
| D-02: resistive peaks follow the adjacent gate | established |
| D-03: Landau levels controlled by one gate | established |
| D-05: no such behaviour in 4L and 5L | established in part |
| D-06: signature of screening absent in thinner stacks | established in part |
| E-02: valley-layer-locked Landau levels | established |
| E-06: dissipation possibly from interlayer backscattering | established in part |
| F-01: an unconventional layer dependence is uncovered | established |
| F-02: layer number is a key tuning knob | established |
| F-03: decoupled surface states | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Moiré-free devices | 1 | Supported | none | Medium |
| A-02 | Stacking confirmed after encapsulation | 1 | Supported | none | Medium |
| A-03 | No single-particle gap at zero field | 1 | Supported | none | High |
| B-01 | Three phases at n = 0 | 1 | Supported | none | High |
| B-02 | Zero-field insulator is the LAF state | 2 | Supported | none | Medium |
| B-03 | Transition signature near 20 K | 1 | Supported | none | High |
| B-04 | Semimetal confirmed by two-carrier fits | 1 | Supported | none | Medium |
| B-05 | 6L carrier density is an order of magnitude larger | 2 | Partially Supported | Minor | High |
| B-06 | LPI gap grows linearly with D | 1 | Supported | none | Medium |
| B-07 | LAF critical field constant, 4L to 6L | 2 | Supported | none | Medium |
| B-08 | LPI onset field rises with layer number | 2 | Supported | none | High |
| B-09 | LAF begins at four layers | 2 | Unsupported | Minor | High |
| B-10 | LAF weakens above seven layers | 1 | Supported | none | High |
| B-11 | Critical fields reproduce across pentalayers | 1 | Supported | none | Medium |
| C-01 | Ec·d as the interaction-strength measure | 2 | Unsupported | Major | Medium |
| C-02 | Interaction strength peaks at six to seven layers | 2 | Partially Supported | Major | Medium |
| C-03 | Agreement with STM and DFT | 1 | Partially Supported | Minor | High |
| C-04 | Competition of density of states and screening | 2 | Unsupported | Minor | Medium |
| C-05 | Rise of the LPI onset defies unscreened models | 2 | Supported | none | Medium |
| C-06 | Calculated screening exceeds 0.94 from six layers | 2 | Partially Supported | Minor | High |
| C-07 | Calculated LPI onset agrees with the trend | 2 | Supported | none | Medium |
| C-08 | Semimetal overlap gives strong screening | 2 | Supported | none | Medium |
| C-09 | Trigonal warping limits LAF in thick films | 2 | Unsupported | Minor | High |
| C-10 | Drude competition explains the 6L peak | 2 | Unsupported | Minor | High |
| D-01 | Extra resistance peak only in six layers | 2 | Partially Supported | Minor | Medium |
| D-02 | Resistive peaks follow the adjacent gate | 2 | Supported | none | Medium |
| D-03 | Landau levels controlled by one gate | 2 | Supported | none | High |
| D-04 | Line cuts show the adjacent-gate dependence | 1 | Unsupported | Minor | High |
| D-05 | No single-gate behaviour in 4L and 5L | 2 | Partially Supported | Major | Medium |
| D-06 | Contrast reflects layer-dependent screening | 2 | Partially Supported | Major | Medium |
| D-07 | Gradual crossover to two-gate behaviour | 1 | Supported | none | Medium |
| D-08 | Which D sign goes with which gate | 1 | Contradicted | Minor | High |
| E-01 | Lowest level fully split | 2 | Partially Supported | Minor | Medium |
| E-02 | Valley-layer-locked Landau levels | 1 | Supported | none | Medium |
| E-03 | Level assignment by flavour and layer | 2 | Partially Supported | Minor | Medium |
| E-04 | Crossing pattern counts layers | 2 | Supported | none | Low |
| E-05 | Dissipative states and edge chirality | 2 | Partially Supported | Minor | Medium |
| E-06 | Interlayer backscattering causes the dissipation | 2 | Partially Supported | Major | Medium |
| E-07 | Suppression only at finite D | 2 | Contradicted | Minor | Medium |
| E-08 | One ν = 3 configuration is dissipationless | 2 | Unsupported | Minor | Medium |
| F-01 | An unconventional layer dependence is uncovered | 2 | Supported | none | Medium |
| F-02 | Layer number tunes the phases | 1 | Supported | none | Medium |
| F-03 | Decoupled surface states are present | 2 | Supported | none | Medium |
| F-04 | Platform with switchable backscattering | 2 | Unsupported | Minor | Medium |
| F-05 | Wafer-scale suitability | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shi Y. et al., Electronic phase separation in multilayer rhombohedral graphite, Nature 584, 210 (2020) | full_text (preprint) | confirmed |
| C-002 | Zhang Y. et al., Layer-dependent evolution of electronic structures and correlations in rhombohedral multilayer graphene, Nature Nanotechnology 20, 222 (2025) | full_text (preprint) | confirmed |
| C-003 | Pamuk B., Baima J., Mauri F., Calandra M., Magnetic gap opening in rhombohedral-stacked multilayer graphene from first principles, Phys. Rev. B 95, 075422 (2017) | full_text (preprint) | confirmed |
| C-004 | Koshino M., Interlayer screening effect in graphene multilayers with ABA and ABC stacking, Phys. Rev. B 81, 125304 (2010) | full_text (preprint) | confirmed |
| C-005 | Lee Y. et al., Competition between spontaneous symmetry breaking and single-particle gaps in trilayer graphene, Nature Communications 5, 5656 (2014) | full_text (preprint) | confirmed |
| C-006 | Bao W. et al., Stacking-dependent band gap and quantum transport in trilayer graphene, Nature Physics 7, 948 (2011) | full_text (preprint) | confirmed |
| C-007 | Young A. F. et al., Tunable symmetry breaking and helical edge transport in a graphene quantum spin Hall state, Nature 505, 528 (2014) | full_text (preprint) | confirmed |
| C-008 | Sanchez-Yamagishi J. D. et al., Helical edge states and fractional quantum Hall effect in a graphene electron-hole bilayer, Nature Nanotechnology 12, 118 (2017) | full_text (preprint) | confirmed |
| C-009 | Kolář K. et al., Single-gate tracking behavior in flat-band multilayer graphene devices, Phys. Rev. B 113, 075131 (2026) | full_text (preprint) | confirmed |
| C-010 | Liu K. et al., Spontaneous broken-symmetry insulator and metals in tetralayer rhombohedral graphene, Nature Nanotechnology 19, 188 (2024); correction doi:10.1038/s41565-024-01604-6 | full_text (preprint) | confirmed |
| C-011 | Han T. et al., Correlated insulator and Chern insulators in pentalayer rhombohedral-stacked graphene, Nature Nanotechnology 19, 181 (2024) | full_text (preprint) | confirmed |
| C-012 | Zhou W. et al., Layer-polarized ferromagnetism in rhombohedral multilayer graphene, Nature Communications 15, 2597 (2024) | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv preprints; published versions were not opened, and searched passages were read, not every page.
- Refs. 31-36 and other background references were not opened; their content is not relied on.
- Plot readings carry the stated reading uncertainty; no source data were available.
- The Landauer-Büttiker numbers assume ideal contacts, no bulk conduction and a six-terminal bar; real devices will differ.
- The search for prior work was limited to a few queries.
