# Review of "Field-induced magnetic phase transitions and transport anomalies in GdAlSi"

| | |
|---|---|
| Paper | arXiv:2601.07275, version v1 |
| Notices on the paper | none found on the arXiv listing (which also lists a journal version, doi:10.1103/6qj9-gv6f, not reviewed) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistivity, Hall, magnetization and heat-capacity measurements on GdAlSi crystals and builds a temperature-field phase diagram for fields along c. The central observations hold: a magnetic transition near 31-32 K, a second boundary below it that separates clearly at high field, a further sharp feature just below TN1 above about 8 T, and hysteretic resistivity steps. Several statements built on them go further than the data. The second zero-field transition at 31.1 K is not visible as described in heat capacity (the peak itself is at 31.2 K; C_p has its shoulder near 29 K) or in susceptibility. The origins offered for the hysteresis and for the phase diagram are not tested, and no measurement addresses topology. Some quoted numbers and readings disagree with the paper's own figures (effective moment, magnetization at 14 T, low-field asymmetry).

**In plain language.** The authors cooled a magnetic crystal and watched how its electrical resistance, magnetism and heat capacity change in a magnetic field. The changes are real and interesting. The explanations for them, and the link to exotic "topological" electrons, are suggestions that these measurements do not test. A few numbers in the text do not match the paper's own graphs.

## 2. What the paper establishes

- Single crystals of GdAlSi with the expected structure and near 1:1:1 composition (A-02, A-03).
- With field along c, the upper transition moves by about 1 K and the lower boundary from about 31 to 22 K by 14 T, with resistivity, susceptibility and C_p agreeing (C-01).
- Above 8 T a second sharp feature appears just below TN1 in three probes, and the C_p peaks show it is a bulk effect (C-02, C-03).
- Hysteretic resistivity steps with weak magnetization counterparts between about 20 and 28 K, and a large resistive loop at 30 K with no visible magnetization feature (D-01, D-09, D-10). These steps are far less pronounced for field in the ab plane at 24 K (D-12), and show how sensitive transport is here (F-04).
- Magnetization is close to linear with no saturation to 14 T, and MR reaches 16 % at 2 K (D-02, D-05).
- The 12 T kink at 24 K lies on the lower boundary found from temperature sweeps (E-03).
- The cited scattering study does report a cycloidal zero-field state (B-07, F-01, F-07).

The up and down field sweeps, both field polarities, and the use of three probes for the temperature boundaries are sound practice shown by the paper.

## 3. Main problems

No finding is Critical.

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The second zero-field transition is less clear than stated (B-01, B-03)

The abstract says resistivity, susceptibility and specific heat all show TN1 ≈ 31.9 K and TN2 ≈ 31.1 K. Resistivity shows a rounded maximum with a change of slope near 31 K, which one broadened transition can also produce. Susceptibility shows no second anomaly at low field. The zero-field C_p curve of Fig. 4a has one sharp peak at 31.2 K and a broad shoulder near 29 K, not a shoulder at 31.1 K, and Fig. 6 plots the lower zero-field point at 30.3 K (C_p) or 31.0 K (resistivity). A second boundary does exist at high field, so the narrower statement is that its zero-field temperature is not well determined. Zero-field C_p and d(χT)/dT on an expanded scale with a stated criterion would settle it.

![Zero-field heat capacity with 31.1 K marked at the peak and a shoulder near 29 K](figures/fig4a_cp0T.png)

*The curve peaks at 31.1-31.2 K; the shoulder is near 29 K. Redrawn from the vector data of Fig. 4a of Li et al., arXiv:2601.07275v1; zero-field curve only, 22-36 K, markers added.*

#### I-2: Parts of the field-induced diagram go beyond its data (C-04, E-04)

The temperature-sweep boundaries and the hysteretic B1/B2 transition are supported, and the single point B3 lies on the lower of those boundaries. The junctions between the lines are extrapolated (E-01, E-02), and B4 is a single resistivity point. The argument that B4 "coincides" with the TN3 line, and so comes from a first-order transition between two magnetic structures, has one point (30 K, 11.4 T) and a line that runs almost parallel to the field axis at about 30 K. A small temperature drift or slow relaxation near that line has not been excluded. Loops at several temperatures around 30 K, at two sweep rates with temperature logged, would settle it.

#### I-3: Mechanisms and topological significance are not tested (D-14, F-03, F-05)

The magnetization kinks show that the resistive hysteresis accompanies a magnetic change, but no probe of moment directions for field along c shows "moment flopping". The attribution of the phase diagram to 4f-conduction-electron interplay and DM interactions has no calculation or measurement behind it here; DM relevance to the zero-field cycloid has outside support (Nakano et al., read as preprint). No measurement concerns topological states, so "establish" and "demonstrate potential for engineering topological phase transitions" should read as a motivation for further work, as the conclusion's "may offer" does. Diffraction with B∥c across 6 T and band calculations for each phase would address these.

## 4. Minor and cosmetic points

- **Effective moment (B-04, contradicted).** The 1/χ data and fit line of Fig. 3a give about 12 µB under Eq. (1), not 7.68 µB. A constant term of about 0.012 emu/(mol·Oe) would reconcile them, but none is stated. The Fig. 3c inset gives M/H about 0.010 below Fig. 3a.
- **Magnetization at 14 T (D-06, contradicted).** The Fig. 3c axis labels read 2, 1, 1, 0, −1, −1, −2; calibrated against Fig. 5c the ticks are 1.5, 1.0, 0.5, and M(14 T) is about 1.41 µB, not 1.8 µB.

![Fig. 3c with repeated y-axis labels](figures/fig3c_axis.png)

*Note the repeated labels "1" and "−1". From Fig. 3c of Li et al., arXiv:2601.07275v1; cropped.*

- **Low-field asymmetry (D-03, contradicted).** The odd part of ρxx is linear in B with similar slope from 2 K to 32 K, just above TN1 (1.4 µΩ·cm at 2 K and 14 T, 17 % of ρyx): Hall-voltage mixing, not domain walls.
- **Shoulder temperature** is covered under I-1.
- Saturation moment of Gd3+ is 7 µB, not 7.94 µB (D-07).
- dM/dB peaks are visible at 20-28 K only (D-08); Hall anomalies are shown at 24 and 28 K only (D-13).
- Open loops at 14 T are not evidence of first order (D-04); the B1/B2 boundary below 20 K has no stated criterion (E-01); the TN3 line is extrapolated below 7 T, and the onset is given as about 6 T and 8 T (E-02).
- Earlier work also used specific heat and resistivity (B-02). For the comparison in D-11, ref. [31] reports mainly jumps shared with magnetization, and only one weak resistivity bump without a counterpart.
- ZFC/FC splitting and "upturn" do not identify a glass or a complex ground state (B-05, B-06). Small ΔM does not bound the structural change (F-02). Collinear antiferromagnets need not have IT symmetry (F-06).
- "High-quality" is not quantified; the resistivity ratio is about 2.2 (A-01).
- Fig. 5 absolute ρxx is higher than Figs. 2a and 4d by about 2 (24 K) and 3.5 µΩ·cm (28 K). Step sizes agree, so no claim changes.
- The sharp dM/dB peak at B = 0, read in Sec. III as a response of the noncollinear state, looks the same at 32 K; a ferromagnetic impurity component is not excluded.

## 6. References

Support their use: Laha et al. [22], Nakano et al. [30], Yao et al. [21], Gaudet et al. [19] (the last three as preprints). In part: Honda et al. [31] (one weak anomaly without a magnetic counterpart), Gong et al. [23] (abstract only; it also used specific heat), Guo et al. [12], Lyu et al. [27] (abstract). Could not access: Prokleška et al. [32], Xia et al. [29].

## 7. Methods

- **Transport processing:** not described; raw ρxx includes a Hall admixture; Fig. 2c appears symmetrized.
- **Consistency of values:** Fig. 5 ρxx offset, Fig. 3a versus 3c offset, Fig. 3c labels.
- **Heat capacity:** sound at high field; zero field needs an expanded plot and a criterion.
- **Magnetometry:** weak kinks shown well; Curie-Weiss parameters missing.
- **Hysteresis and phase diagram:** two polarities and a B∥ab comparison are sound; sweep rate, history and repeats are not given.
- **Samples and availability:** identity adequate; crystal count, sizes and data statement absent.

## 8. What would settle the open questions

There are no Critical findings; the first three items would address the Major ones.

1. Zero-field C_p and d(χT)/dT on one crystal, 27-35 K, with the transition criterion.
2. Field loops of ρ, M and C_p at several temperatures between 24 and 31 K, at two sweep rates, with temperature logged.
3. Neutron or resonant X-ray diffraction with B∥c across 6 T and 11 T; band calculations for the phases found.
4. Curie-Weiss parameters (χ0, C, θ), corrected Fig. 3c axis, stated symmetrization, and which crystal and run each panel shows.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two successive transitions, 31.9 and 31.1 K, seen in three probes | established in part |
| C-02: third transition above 8 T | established |
| C-04: cascade of metamagnetic transitions, dendritic diagram | established in part |
| D-01: stepwise MR anomalies with hysteresis | established |
| D-14: hysteresis from moment flopping | established in part |
| F-03: attributed to 4f-itinerant interplay, possibly DM | established in part |
| F-05: platform for topological states and engineered transitions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth and quality | 1 | Partially Supported | Minor | Medium |
| A-02 | Crystal structure | 1 | Supported | — | Medium |
| A-03 | Composition | 1 | Supported | — | High |
| B-01 | Two successive zero-field transitions | 2 | Partially Supported | Major | Medium |
| B-02 | Earlier work reported one transition | 1 | Partially Supported | Minor | High |
| B-03 | Shoulder in specific heat at 31.1 K | 1 | Contradicted | Major | High |
| B-04 | Effective moment from Curie-Weiss fit | 1 | Contradicted | Minor | High |
| B-05 | Origin of the ZFC/FC splitting | 2 | Unsupported | Minor | Medium |
| B-06 | Complex ground state from χ(T) | 2 | Partially Supported | Minor | Medium |
| B-07 | REXS cycloid | 1 | Supported | — | High |
| C-01 | Field dependence of TN1 and TN2 | 1 | Supported | — | High |
| C-02 | Third transition above 8 T | 2 | Supported | — | Medium |
| C-03 | Field-induced Cp peaks are bulk | 1 | Supported | — | High |
| C-04 | Cascade and dendritic diagram | 2 | Partially Supported | Major | Medium |
| D-01 | Stepwise MR with hysteresis | 1 | Supported | — | High |
| D-02 | Size of MR | 1 | Supported | — | High |
| D-03 | Low-field asymmetry and domain walls | 2 | Contradicted | Minor | High |
| D-04 | Irreversibility and first-order transition | 2 | Partially Supported | Minor | Medium |
| D-05 | Quasi-linear magnetization | 1 | Supported | — | High |
| D-06 | Magnetization at 14 T | 1 | Contradicted | Minor | High |
| D-07 | Comparison with the Gd moment | 1 | Partially Supported | Minor | High |
| D-08 | dM/dB peaks below 28 K | 1 | Partially Supported | Minor | High |
| D-09 | Correspondence of M and MR fields | 1 | Supported | — | Medium |
| D-10 | 30 K loop without magnetic signature | 1 | Supported | — | Medium |
| D-11 | Anomalies decoupled from magnetism in other systems | 1 | Partially Supported | Minor | Medium |
| D-12 | Anisotropy of the transport features | 1 | Supported | — | High |
| D-13 | Hall anomaly from 20 to 30 K | 1 | Partially Supported | Minor | High |
| D-14 | Moment flopping as cause of hysteresis | 2 | Partially Supported | Major | Medium |
| E-01 | Boundaries of phase I | 2 | Partially Supported | Minor | Medium |
| E-02 | Extent of phase III | 2 | Partially Supported | Minor | Medium |
| E-03 | B3 marks the II to III boundary | 1 | Supported | — | Medium |
| E-04 | B4 coincides with TN3 | 2 | Unsupported | Major | Medium |
| F-01 | Phase I as the cycloid | 2 | Supported | — | Medium |
| F-02 | Only minor changes in magnetic structure | 2 | Partially Supported | Minor | Medium |
| F-03 | Attribution to 4f-itinerant interplay and DM | 2 | Partially Supported | Major | Medium |
| F-04 | Transport as a sensitive probe | 1 | Supported | — | High |
| F-05 | Platform for topological states | 3 | Partially Supported | Major | Medium |
| F-06 | Berry curvature in collinear antiferromagnets | 1 | Partially Supported | Minor | Medium |
| F-07 | Helical order in NdAlSi and SmAlSi | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Laha et al. 2024 [22] | full_text (preprint) | confirmed |
| C-002 | Nakano et al. 2025 [30] | full_text (preprint) | confirmed |
| C-003 | Gong et al. 2024 [23] | abstract | confirmed |
| C-004 | Guo et al. 2023 [12] | full_text (preprint) | confirmed |
| C-005 | Honda et al. 2019 [31] | full_text (preprint) | corrected |
| C-006 | Yao et al. 2023 [21] | full_text (preprint) | confirmed |
| C-007 | Gaudet et al. 2021 [19] | full_text (preprint) | confirmed |
| C-008 | Lyu et al. 2020 [27] | abstract | confirmed |
| C-009 | Xia et al. 2025 [29] | metadata | unverified |
| C-010 | Prokleška et al. 2010 [32] | metadata | unverified |

## Appendix C: Limits of this review

- Published version (Phys. Rev. B) not opened; only arXiv v1 was reviewed.
- Refs. [29] and [32] were not read; D-11 and the [29] comparison in B-06 rest partly on unread sources. Ref. [23] was read as an abstract only. Several sources were read as preprints, some only in the relevant sections.
- No raw data are available. Values marked as vector reads were taken from the PDF's vector graphics and inherit any error in how the figures were made.
- The two ad hoc checklist points on symmetrization and on Cp criteria have no opened benchmark and are unverified judgement.
