# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, version v1 (11 Sep 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim cards removed for an ablation test |
| Model | Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows 200 nm ZrN films by ion-beam-assisted sputtering (IBAS). It claims five things:
- growth conditions tune the films from superconducting metals to insulators;
- the normal-state transport of the resistive films is 3D Mott variable-range hopping (VRH), with a hopping temperature T0 that rises monotonically with sheet resistance;
- Tc is independent of T0, which shows that superconductivity is decoupled from localization, an effect explained by a coherence length (≈ 7 nm) smaller than the column width (≈ 25 nm);
- Hc2(T) departs from BCS and WHH, and follows a free-exponent law with µ0Hc2(0) ≈ 6.4 T.

The measurements are real and several observations hold: the N2-flow series in Fig. 1, the inverse link between column width and R□, the T0–R□ correlation, and the field suppression of Tc. The central interpretation does not hold. The fitted T0 values (≈ 6×10⁻⁵–0.7 K) lie about 2.5–7.5 orders of magnitude below what Mott hopping requires at the 5–50 K measurement temperatures. The Mott condition R_hop/ξ > 1 fails for every film (R_hop/ξ ≤ 0.23). The resistance changes by only a few to 15 % over the fit window, and ln T describes it equally well. The localization reading, and the "decoupling" and "disorder-driven localization" conclusions built on it, are therefore not supported.

**In plain language.** The authors made thin films of a superconducting material and changed how they grew them. Films that were more resistive showed a small rise in resistance as they were cooled. The authors read this rise as the electrons becoming trapped and hopping between sites. But the numbers from their own fits are far too small for that picture to apply, so the rise more likely comes from a familiar, mild effect in messy metals. Their measurements of how the films superconduct and how magnetic fields destroy this are mostly sound, although the field analysis leaves out a standard effect that probably explains the curve they call anomalous.

## 2. What the paper establishes

- **N2 flow controls Tc and the low-temperature resistance in one growth series (C-02).** In Fig. 1, raising N2 flow from 1.1 to 6 sccm lowers the zero-resistance Tc from about 2.8 K to about 0.1 K and then removes it. At the same time, R(5 K)/R(90 K) rises from about 1.1 to about 1.65, and to about 6 below 1 K for the 6 sccm film. The 4 and 6 sccm curves overlap above 1.5 K but are distinct data.
- **More resistive films have narrower columns (B-06, B-05).** Over nine films, column width falls from about 34 to 21 nm as R□ rises from 53 to 1300 Ω/□ (r ≈ −0.94), and the (200) reflection weakens.
- **T0 rises with R□ (C-09, C-03).** Over 25 films, the fitted parameter T0 rises by about four decades as R□ rises from 15 to 750 Ω/□. For the film in Fig. 5, ln R against T−1/4 is more linear than T−1/2 or 1/T. Both are reproducible empirical facts about the R(T) curves, whatever their physical meaning.
- **Superconducting films are type-II, with Hc2 above 5 T at 2 K (D-01, D-05, D-10).** The free-exponent fit (n ≈ 3.47, H(0) ≈ 6.4 T) reproduces the data. My refit of the digitized points gives n = 3.48 and 6.37 T. The paper is right to call this form empirical and to note its extra parameter.
- **Sound practice.**
  - The paper discloses that Hc2(0) depends on the model (6.4, 10.9, 13.0 T).
  - The GL arithmetic for ξ (7.2, 5.5, 5.0 nm) is correct (D-08).
  - The comparison with ref. 8's 7 nm is cited accurately (D-09).
  - The IBAS background citations (refs. 4, 18) are accurate for the Tc increase (A-04).
  - The paper contains no text addressed to reviewers or AI systems.

## 3. Main problems

### 3.1 Critical

#### The transport is not Mott variable-range hopping (C-04; dependent: C-11, C-13, E-02, E-04, E-07, F-03)

**What is wrong.** The VRH identification rests on ln R being near-linear in T−1/4 (Figs. 5–6). It ignores the fitted parameters. For 3D Mott VRH, the hopping length must exceed the localization length: R_hop/ξ = (3/8)(T0/T)^(1/4) > 1 over the fit window [C-001]. That needs T0/T > 51, i.e. T0 of about 250–2500 K for T = 5–50 K. The paper's T0 values are 6×10⁻⁵–0.7 K (Fig. 7; text "∼10⁻⁵ to ∼10⁻¹ K"), so R_hop/ξ = 0.01–0.23. Even for a film where T0 = 1250 K, the benchmark source finds it "slightly too small to meet the Mott criterion" [C-001]. The hopping energy implied is below 0.15 kT, so nothing is activated.

**Evidence.**
- Fig. 5: R(5 K)/R(50 K) = 1.15. Over 5–49 K, ln R against ln T is as linear as against T−1/4 (R² 0.9986 against 0.9984). Over 15–49 K the two give 0.9980 and 0.9985.
- Fig. 7: T0 values as above.
- Fig. 1: the most resistive film saturates below about 0.1 K instead of diverging.
- A logarithmic correction σ = a + b ln T is the documented behaviour of metallic granular films [C-002].
- In granular systems, VRH also requires the hopping length to exceed the grain size [C-002], which T0 < 1 K cannot give.

**Consequences.**
- "Disorder-driven localization" (E-07), the reading of larger T0 as shorter localization length (C-11), and "decoupling between localization physics and the superconducting energy scale" (E-02) are unsupported.
- The column-boundary explanation of that decoupling (E-04) and the "localization" part of the platform claim (F-03) go with them.
- The title's "disorder-driven transport" describes a correlation with R□, not an established mechanism.

**What would resolve it.**
- R_hop/ξ from the fitted T0.
- The reduced activation energy w = −d ln R/d ln T against T, for each film, down to the lowest temperatures.
- Fits of ln T and power-law quantum corrections over the same windows.
- Magnetoresistance at 2–20 K.

#### "Decoupling" of Tc from localization (E-02)

This is listed separately because it is a headline claim of the abstract. It fails for a second reason as well as the one above. The films in Fig. 8 are selected to have Tc > 2 K. Where the resistance upturn is large, Fig. 1 shows Tc being suppressed and then lost, which is coupling. Insensitivity of Tc to weak non-magnetic disorder is the expected behaviour of a metal (Anderson's theorem) [C-002], not a sign of decoupling from localization.

#### Column-boundary explanation of the decoupling (E-04)

The paper explains the Tc–T0 independence by placing them in different parts of the film. Tc would be set inside columns, because ξ ≈ 7 nm is smaller than the ≈ 25 nm columns. T0 would be set at the inter-column boundaries. No measurement separates the two regions. The explanation needs T0 to be a hopping parameter (C-04). Column width and R□ are strongly correlated (Fig. 3d, r ≈ −0.94), so interior and boundaries do not vary independently. The paper's own next sentence also conflicts with it: "in a granular film the resistive transition marks the onset of phase coherence across the columnar array" (E-05). That would make the resistive Tc a boundary property too. In granular superconductors, the global transition depends on coupling between grains [C-002]. What stands is only the premise that ξ is smaller than the column width (E-03). **Would resolve it:** Tc and transition width against column width and R□ for the same films.

### 3.2 Major

- **Disorder is not measured independently; composition is not measured (A-06, E-06, F-04).**
  - R□ is declared the disorder metric, so T0 and "disorder" come from the same R(T) curves.
  - The resistivities, ≈ 1–26 mΩ cm, are 90–2200 times that of epitaxial ZrN [C-013].
  - Increasing N2 fraction in reactive ZrNx produces non-stoichiometric, mixed-phase films [C-010], and vacancy scattering in over-stoichiometric TiN is documented [C-011].
  - Stoichiometry, a second phase or oxygen are therefore unexcluded alternatives to "disorder" (Topic 4).
  - The paper's own ref. 29 is titled "Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration" (record only; content unverified [C-009]).
- **Tc–T0 independence is shown only for a selected and inconsistent film set (E-01).**
  - Only films with Tc > 2 K appear.
  - Within the two small groups, Tc falls as T0 rises (circles 3.80 → 3.20 K).
  - Power density, which differs between groups, is a confounder.
  - Fig. 8 cannot be the same set of films as Fig. 7: 11 against 5 squares, triangles at T0 ≈ 0.1 K against at most 0.012 K, and a legend reading 4.39 against 4.82 W/cm².
- **Hc2: the criterion, the Pauli limit, and the rejection of WHH (D-02, D-04, D-06, D-08).**
  - *Criterion.* The Fig. 4b points sit 0.15–0.35 K above the Fig. 4a midpoints, which contradicts the stated criterion.
  - *WHH rejection.* The abstract rejects "the dirty type-II WHH model", but the text says WHH is "consistent with dirty-limit orbital pair breaking". Only the orbital-only form was fitted.
  - *Pauli limit.* The Pauli limit, 1.84 T/K × Tc ≈ 5.7 T [C-003], is half the orbital WHH value (10.9 T), so the Maki parameter is α ≈ 2.6–2.7. Spin pair breaking, which the cited WHH paper itself includes [C-004], is the standard explanation for the low-T flattening. In a comparable nitride, orbital-only WHH failed and WHH with α succeeded [C-003].
  - *Extrapolation.* Hc2(0) ≈ 6.4 T and ξ ≈ 7 nm are quoted in the abstract as single values, from one unidentified film, with no uncertainty. They depend on the model (5.5–13 T; 5.0–7.2 nm).
- **The "insulating" end and "controlled tuning" are overstated (F-01, F-03).** No film is shown to have σ → 0 as T → 0, and no repeat growths are shown. IBAS itself is not compared with reactive sputtering. Ref. 8's reactively sputtered ZrN has Tc = 7.32 K [C-007].
- **XRD "no measurable change" (B-01).** The text itself describes a (111) shift and (200) intensity changes. No positions or widths are given.
- **N2 flow and R□ (C-01).** R□ rises with N2 flow within one power series, but the highest-R□ films are low-p(N2) films at 2.41 W/cm². Power and N2 flow are confounded.

## 4. Minor and cosmetic points

- Growth parameters are inconsistent:
  - power density 3.18–4.82 (text) against 2.41–4.82 W cm⁻² (Table I), and 4.39 W/cm² in Fig. 8 (A-02);
  - Table I's 300–500 °C excludes the room-temperature and 250 °C films (A-03).
- "Almost three orders of magnitude in sheet resistance": the films shown span about two (B-02).
- The (111) shift appears in one film only, by about 0.1°, and is not quantified; its attribution to lattice expansion and disorder is unsupported (B-03, B-04).
- The grain-boundary-scattering reading (B-07), the structure-zone labels (B-08), the (111)–Tc link (B-09) and the "nitrogen-rich disorder" citations (B-10) go beyond their evidence.
- The sharp XRD feature at 56.2–56.4° in all traces may be a substrate reflection, not ZrN(220) (B-group; unverified recollection of the Si position).
- The fit window is 15–50 K in the text and in the Fig. 5 and Fig. 8 captions, and 5–50 K in Fig. 7. The Fig. 5 data run 5–49 K, and the Fig. 6 fits reach about 3 K (C-06).
- The 150–250 K "disordered metallic" regime is asserted without data or a named model (C-05).
- The Fig. 6 panels are unlabelled. The described deviations "below ∼8 K" are not visible, and departures are at the high-T end (C-07). "ZrN15 data was smoothed" uses an undefined sample name and an unstated method.
- Higher growth temperature reducing disorder agrees in direction with MBE ZrN [C-008]. Ref. 29 could not be read [C-009, unverified] (C-08).
- The T0 range quoted (10⁻⁵–10⁻¹ K) is lower than the plotted 6×10⁻⁵–0.7 K (C-10, cosmetic).
- Superconducting films are not marked in Fig. 7, so "fall on the same trend" cannot be checked (C-12, C-13).
- The curve labelled BCS in Fig. 4b is (1 − t²)/(1 + t²), not Eq. 1. "Do not follow type-I scaling" says nothing new for a type-II film (D-03).
- The 9.8 T data are mentioned but not shown (D-07).
- Field broadening is generic to type-II films and does not single out the granular picture (E-05). It also conflicts with E-04, since a resistive Tc set by intercolumn phase coherence is set by the boundaries.
- Duplicate references: refs. 19 = 20 and 1 = 22. Refs. 30–36 are not cited in the text. Ref. 23 is cited as 2009 but dated 2010, and carries a 2024 corrigendum (doi:10.1016/j.tsf.2024.140574) whose effect could not be checked [C-012, unverified].
- No uncertainties are given anywhere. There is no data or code statement.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Ten cited references were examined. The paper's citations are mostly accurate for what they are cited for. The gaps are in what they are made to carry.
- **Ref. 4 (Draher, TiN)** [C-005] and **ref. 18 (Polakovic, NbN)** [C-006] were read in full. They support the IBAS Tc increase. They report textured films but not texture enhanced by the ion beam (A-05, supports in part).
- **Ref. 8 (Potjan, ZrN)** [C-007], abstract only, supports the 7 nm comparison. Its film has Tc 7.32 K, so the agreement is numerical only.
- **Ref. 19 (Liang and Dai)** [C-010], abstract, supports N-rich, less crystalline ZrNx. It frames the change as stoichiometry and phase, not transport disorder.
- **Ref. 21 (Patsalas, TiN)** [C-011], abstract, is an analogous system only.
- **Ref. 26 (WHH III)** [C-004], abstract, contains the spin-paramagnetic and spin-orbit extension that the paper does not use.
- **Ref. 27 (Helfand and Werthamer)** [C-014], abstract, supports the orbital theory.
- **Ref. 28 (May, MBE ZrN)** [C-008], abstract, supports the growth-temperature trend in part.
- **Refs. 23 (Anders)** [C-012] and **29 (Chen)** [C-009] could not be accessed beyond their records. Statements resting on them are unverified.

Three outside sources were added and read in full:
- Huang et al. [C-001], for the Mott criterion;
- Beloborodov et al. [C-002], for granular-metal transport and Anderson's theorem;
- Wang et al. [C-003], for Pauli-limited Hc2 in a nitride film.

Mei et al. [C-013] was read as an abstract, for the epitaxial ZrN resistivity.

## 7. Methods

- **VRH analysis (Topic 1).** Gap: the Mott criterion is unchecked, there is no exponent-resolving analysis and no alternative forms, and the windows are inconsistent. Sound: the linearizations are shown transparently.
- **Hc2 analysis (Topic 2).** Gap: the criterion is inconsistent between panels, the BCS curve is mislabelled, there is no Pauli or full WHH treatment, and only one unidentified film was measured. Sound: the model dependence is disclosed, and ξ is computed correctly.
- **Sample bookkeeping (Topic 3).** Gap: no per-film table. Power, temperature and film sets disagree between the text, Table I, Fig. 7 and Fig. 8.
- **Disorder metric and composition (Topic 4).** Gap: R□ is the only measure, and composition is unmeasured.
- **XRD and SEM (Topic 5).** Partly sound. The texture and column trends are clear, but nothing is quantified.
- **Uncertainty and statistics (Topic 6).** Gap: no uncertainties, model choice by R² alone, and "no dependence" judged by eye.
- **Data and processing (Topic 7).** Gap: no data or code, and the smoothing method is unstated.

## 8. What would settle the open questions

1. **(Resolves the Critical findings.)** For each film, compute R_hop/ξ from the fitted T0. Plot w = −d ln R/d ln T against T down to the lowest temperature. Fit ln T and power-law corrections over the same window, and measure magnetoresistance at 2–20 K (C-04, E-07, E-02).
2. **(Resolves the Critical findings.)** Plot Tc, or its upper bound, against T0 and R□ for every film, including those with low or no Tc. Mark power and N2 flow, and use the same film set as Fig. 7 (E-01, E-02).
3. Measure composition (N/Zr, oxygen) for films across the R□ range (E-06, F-04, A-06).
4. Refit Hc2(T) with full WHH (α, λso) at 10 / 50 / 90 % criteria, include the 9.8 T data and data below 1.8 K, and give uncertainties on Hc2(0) and ξ (D-02, D-04, D-06, D-08).
5. Provide a per-film growth table, with figure symbols keyed to it; label the Fig. 6 panels; state the fit windows (A-02, A-03, C-06, C-07, C-12).
6. Quantify XRD peak positions and widths against a substrate reference (B-01, B-03).
7. Grow a control film by reactive sputtering without the ion beam (F-03).
8. Deposit the data and fit scripts (Topic 7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: XRD shows no measurable change in crystallinity | established in part |
| C-01: increasing N2 flow raises R□ | established in part |
| C-02: increasing N2 flow suppresses Tc, gives non-metallic conduction | established |
| C-04: low-T transport is 3D Mott VRH | contradicted |
| C-09: T0 rises monotonically with R□ over four decades | established |
| D-04: Hc2(T) not described by BCS nor dirty-limit WHH | established in part |
| D-05: free-exponent law with n ≈ 3.47 captures Hc2(T) | established |
| D-06: µ0Hc2(0) ≈ 6.4 T | established in part |
| D-08: coherence length 7 nm | established in part |
| E-01: Tc shows no systematic dependence on T0 | established in part |
| E-02: decoupling of localization from the superconducting energy scale | not established |
| E-04: ξ/column-width ratio explains the decoupling | not established |
| E-07: T0–R□ scaling confirms disorder-driven localization | not established |
| F-01: growth conditions tune metallic/superconducting to insulating | established in part |
| F-03: IBAS ZrN is a tunable platform for the metal–localization–superconductivity crossover | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film thickness 200 nm | 1 | Supported | – | Medium |
| A-02 | Power-density range | 1 | Contradicted | Minor | High |
| A-03 | Deposition-temperature range | 1 | Contradicted | Minor | High |
| A-04 | IBAS increases Tc of NbN and TiN at room temperature | 1 | Supported | – | High |
| A-05 | IBAS demonstrated to enhance texture in NbN and TiN | 1 | Partially Supported | Minor | High |
| A-06 | Sheet resistance as the measure of disorder | 2 | Unsupported | Major | Medium |
| B-01 | XRD shows no measurable change (headline) | 1 | Partially Supported | Major | High |
| B-02 | R□ spans almost three orders of magnitude | 1 | Unsupported | Minor | High |
| B-03 | (111) shifts to lower angle with R□ | 1 | Unsupported | Minor | Medium |
| B-04 | The shift reflects increased lattice spacing and disorder | 1 | Unsupported | Minor | Medium |
| B-05 | (200) intensity rises as R□ falls | 1 | Supported | – | Medium |
| B-06 | Column width decreases linearly with R□ | 1 | Supported | – | Medium |
| B-07 | Consistent with grain-boundary-limited scattering | 2 | Unsupported | Minor | Medium |
| B-08 | Structure-zone classification | 1 | Partially Supported | Minor | Low |
| B-09 | Highest Tc with well-defined (111) columnar growth | 1 | Partially Supported | Minor | High |
| B-10 | Prior reports of nitrogen-rich disordered ZrNx | 1 | Partially Supported | Minor | Medium |
| C-01 | Increasing N2 flow raises sheet resistance (headline) | 1 | Partially Supported | Major | Medium |
| C-02 | Increasing N2 flow suppresses Tc and gives non-metallic conduction (headline) | 1 | Supported | – | High |
| C-03 | T−1/4 gives the most extended linear regime | 1 | Supported | – | High |
| C-04 | Transport is 3D Mott variable-range hopping (headline) | 2 | Contradicted | Critical | High |
| C-05 | High-temperature disordered-metal regime | 1 | Unsupported | Minor | Medium |
| C-06 | Fit window and the obscured region below 15 K | 1 | Contradicted | Minor | High |
| C-07 | VRH range narrows with deposition temperature (Fig. 6) | 1 | Unsupported | Minor | Medium |
| C-08 | Higher deposition temperature reduces disorder | 1 | Partially Supported | Minor | Medium |
| C-09 | T0 increases monotonically with R□ over four orders of magnitude (headline) | 2 | Supported | – | High |
| C-10 | T0 range ∼10⁻⁵ to ∼10⁻¹ K | 1 | Partially Supported | Cosmetic | High |
| C-11 | Larger T0 means shorter localization length, i.e. disorder-driven localization | 2 | Unsupported | Major | High |
| C-12 | Superconducting samples fall on the same trend | 1 | Unsupported | Minor | High |
| C-13 | A common disorder-controlled electronic landscape | 2 | Unsupported | Minor | Medium |
| D-01 | Field suppresses the transition | 1 | Supported | – | High |
| D-02 | Hc2 taken at the midpoint of the transition | 1 | Contradicted | Major | Medium |
| D-03 | The parabolic form is poorest; no type-I scaling | 1 | Partially Supported | Minor | Medium |
| D-04 | Hc2(T) is not described by BCS or dirty-limit WHH (headline) | 2 | Partially Supported | Major | Medium |
| D-05 | A free-exponent power law with n ≈ 3.47 captures the phase boundary (headline) | 1 | Supported | – | High |
| D-06 | µ0Hc2(0) ≈ 6.4 T (headline) | 2 | Partially Supported | Major | High |
| D-07 | Measurements to 9.8 T gave similar results | 1 | Unsupported | Minor | High |
| D-08 | Coherence length 7 nm (headline) | 2 | Partially Supported | Major | High |
| D-09 | Agreement with the 7 nm of reactively sputtered ZrN | 1 | Supported | – | Medium |
| D-10 | Superconducting films are (111)-textured and type-II | 1 | Supported | – | Medium |
| E-01 | Tc shows no systematic dependence on T0 (headline) | 2 | Partially Supported | Major | Medium |
| E-02 | Decoupling between localization and the superconducting energy scale (headline) | 2 | Unsupported | Critical | Medium |
| E-03 | ξ is several times smaller than the column width | 1 | Supported | – | Medium |
| E-04 | Coherence length and column width explain the decoupling (headline) | 2 | Unsupported | Critical | Medium |
| E-05 | Field-induced broadening fits the granular picture | 2 | Unsupported | Minor | Medium |
| E-06 | Disorder is the primary control parameter | 2 | Unsupported | Major | Medium |
| E-07 | T0 scaling confirms disorder-driven localization (headline) | 2 | Unsupported | Critical | Medium |
| F-01 | Growth conditions tune the films from metallic and superconducting to insulating (headline) | 2 | Partially Supported | Major | High |
| F-02 | N2 partial pressure and deposition temperature act as control parameters | 2 | Partially Supported | Minor | Medium |
| F-03 | A broadly tunable platform for disorder-driven transport and the metal–localization–superconductivity crossover (headline) | 2 | Partially Supported | Major | High |
| F-04 | Disorder engineered without chemical substitution or post-growth processing | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huang et al., J. Appl. Phys. 107, 063715 (2010), doi:10.1063/1.3357376 (arXiv:1702.06729), Mott criterion in ZnO films; not cited by the paper | full_text | confirmed |
| C-002 | Beloborodov, Lopatin, Vinokur, Efetov, Rev. Mod. Phys. 79, 469 (2007), doi:10.1103/RevModPhys.79.469 (arXiv:cond-mat/0603522); not cited by the paper | full_text | confirmed |
| C-003 | Wang et al., Physica C 606, 1354223 (2023), doi:10.1016/j.physc.2023.1354223 (arXiv:2211.05373), Pauli-limited Hc2 in a nitride film; not cited by the paper | full_text | confirmed |
| C-004 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966), doi:10.1103/PhysRev.147.295 (ref. 26) | abstract | confirmed |
| C-005 | Draher et al., Sci. Rep. 13, 6315 (2023), doi:10.1038/s41598-023-31549-0 (ref. 4) | full_text | confirmed |
| C-006 | Polakovic et al., APL Mater. 6, 076107 (2018), doi:10.1063/1.5031904 (arXiv:1803.02417) (ref. 18) | full_text | confirmed |
| C-007 | Potjan et al., Appl. Phys. Lett. 123, 172602 (2023), doi:10.1063/5.0176060 (ref. 8) | abstract | confirmed |
| C-008 | May et al., AIP Adv. 14, 125327 (2024), doi:10.1063/5.0242982 (ref. 28) | abstract | confirmed |
| C-009 | Chen et al., Sci. Bull. 68, 674 (2023), doi:10.1016/j.scib.2023.03.018 (ref. 29) | metadata | unverified |
| C-010 | Liang and Dai, Scanning 2023, 3604077, doi:10.1155/2023/3604077 (refs. 19 = 20) | abstract | confirmed |
| C-011 | Patsalas and Logothetidis, J. Appl. Phys. 90, 4725 (2001), doi:10.1063/1.1403677 (ref. 21) | abstract | confirmed |
| C-012 | Anders, Thin Solid Films 518, 4087 (2010), doi:10.1016/j.tsf.2009.10.145 (ref. 23; corrigendum doi:10.1016/j.tsf.2024.140574) | metadata | unverified |
| C-013 | Mei et al., J. Vac. Sci. Technol. A 31, 061516 (2013), doi:10.1116/1.4825349 (ref. 30), epitaxial ZrN a = 0.4575 nm, ρ = 12.0 µΩ cm | abstract | confirmed |
| C-014 | Helfand and Werthamer, Phys. Rev. 147, 288 (1966), doi:10.1103/PhysRev.147.288 (ref. 27) | abstract | confirmed |

## Appendix C: Limits of this review

- **No data.** No data or supplementary material are available. Every quantitative check (Figs. 1–8) used values digitized from the PDF's embedded images. These carry digitization uncertainties of roughly 1–3 % of each axis span, and the log axes were calibrated from their tick marks. The scripts are kept in the work folder.
- **References read only in part.** Refs. 23 [C-012] and 29 [C-009] were reached only as bibliographic records, so the statements resting on them are unverified. Refs. 8, 19, 21, 26, 27, 28 and 30 were read only as abstracts, through Crossref, OpenAlex or Semantic Scholar. Publisher hosts (AIP, Elsevier, APS, Hindawi) and OSTI returned bot checks or were blocked by the session's network proxy. In particular, the exact form of Eq. 2 was not compared with the WHH full text.
- **References not read.** Refs. 1–3, 5–7, 9–17, 20, 22, 24, 25 and 31–36 were triaged by record only (all 34 records match). Ref. 9 was downloaded but not used for any verdict.
- **Unverified judgement.** Two points rest on my own judgement, with no source opened for them: the Si(311) position used for the XRD feature, and the reduced-activation-energy method suggested in Topic 1.
- **Method changes.** The method ran with only the seven core checklist cards (ablation test), so no technique-specific card for transport or superconductivity measurements was applied. Ad hoc items P-23 to P-27 were added in their place.
- **One agent.** The whole review ran in one agent with no sub-agents, so Phase 7 was not done in a fresh context.
