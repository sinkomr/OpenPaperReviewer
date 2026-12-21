# Review of "Frustrated Magnetism from Dimerized S = 1/2 Co2+ in Rose-Phase Na2CoP2O7"

| | |
|---|---|
| Paper | arXiv:2611.11772, v1 (9 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports melt-grown single crystals of rose-phase Na2CoP2O7 and their magnetization, heat capacity and dielectric response, and concludes that the compound is a strongly frustrated, short-range-correlated effective spin-1/2 magnet built from coupled Co2+ dimers on a nearly triangular network, with a magnetodielectric response that follows the magnetization. The measurements are internally consistent and establish a good deal: strong magnetic anisotropy, dominant antiferromagnetic coupling, an effective spin-1/2 description with g ≈ 4–6, magnetic anomalies at 2.2–3.1 K that fields of about 2 T remove, and a small (0.1 %) field-dependent capacitance below about 6 K. The interpretation built on them is not established. The single most important reason is that the case for frustration compares Weiss temperatures of 21–46 K, fitted at 100–300 K where Co2+ is not yet an effective spin-1/2, with the low-temperature anomalies; the paper's own 10–20 K susceptibility and its saturation fields put the exchange scale at 6–10 K, only about two to five times the anomaly temperatures. In addition, the data stop at 1.9 K, within 0.3–1 K of the anomalies, so short-range order cannot be told from an ordinary antiferromagnetic transition; the field-induced drop of the "recovered" entropy is ordinary thermodynamics and says nothing about frustration; and the structural premise (dimers on a triangular net) is not documented by any distance, angle or usable coordinate table.

**In plain language.** The authors grew crystals of a cobalt phosphate and measured how it responds to magnetic fields, heat and electric fields at low temperature. Their measurements look reliable and show a strongly direction-dependent magnet whose cobalt moments pair up antiparallel below about 3 kelvin. The paper's main message, that the magnet is "frustrated" and never orders, goes beyond what was measured: the key number used to argue it comes from the wrong temperature range, and the experiments do not reach cold enough to see whether the magnet orders. The paper would be on solid ground if it described the material as an anisotropic antiferromagnet whose low-temperature state remains to be determined.

## 2. What the paper establishes

- **The material and its preparation.** The rose phase crystallizes from the melt and persists to room temperature (A-07), in agreement with the cited phase study; the powder pattern is fitted with the triclinic cell (A-02); XPS shows Co2+ (A-05); crystals are oriented by Laue diffraction (A-06). The growth recipe is complete.
- **Anisotropic magnetization.** At 2 K the magnetization nears saturation at 3.1, 2.5 and 2.1 μB per Co for the three measured directions (B-01, in the form stated there), with anomalies in dM/dH at 1.1 T (H ∥ a) and 1.7 T (H ∥ c) (B-02). The anisotropy is large and reflects an anisotropic g tensor (B-08): the saturation moments equal g/2 with g from the paper's own low-temperature susceptibility, direction by direction.
- **Dominant antiferromagnetic coupling** (B-06). This follows independently of any Curie–Weiss fit: at 2 K and 1 T the magnetization is 18 % of its saturation value, where free moments would reach 78 %.
- **An effective spin-1/2 ground state** (C-08), supported by the entropy lower bound (C-07: 84 % of R ln 2 between 1.93 and 9.57 K, correctly computed) and by the magnetization check above. The effective moments at high temperature exceed the spin-only value as expected for octahedral Co2+ (B-07).
- **Low-temperature anomalies and their field dependence.** The low-field susceptibility has a maximum (B-03, at 2.4–3.1 K), the heat capacity a maximum at 2.2 K (C-02), and fields suppress both and reduce the entropy change in the measured window (B-04, C-05, C-09). The lattice fit describes the high-temperature heat capacity (C-01).
- **A magnetodielectric response.** For E ∥ c and H ∥ a the capacitance changes by −0.12 % at 9 T and 2 K after a small initial rise (D-01); the effect depends on field direction and disappears above about 6 K, which shows that the dielectric response is coupled to the magnetic state (D-08).
- **Accurate use of several references** (C-11, D-10, E-06, E-08).
- **Internal consistency of the data.** Independent runs agree where they overlap: χ against M/H, dM/dH against low-field χ, the field-crossing of Cmag/T against the inflection of χ(T), the field dependence of the entropy against the Maxwell relation, and the field sweeps of ε against its temperature sweeps. These checks are the reason the observations above can be relied on.

## 3. Main problems

### 3.1 Critical

#### I-1: Strong frustration, and its origin in the dimer network, are not established (E-03, E-04, E-10)

The paper infers strong frustration from the gap between |θCW| = 21–46 K and an anomaly temperature of about 4 K (E-03). Both ends of the comparison fail.

The Weiss temperatures come from fits of 1/χ over 100–300 K with no constant term (Fig. 2c). For octahedral Co2+ this window lies above the crossover to the effective spin-1/2 doublet, and for a magnet of this kind it is the Weiss temperature from a low-temperature fit that was taken to measure the exchange acting on the doublet [C-003]; the paper's own comparison compound carries the warning that such parameters depend on the fitting range [C-002]. The paper's 0.1 T data between 10 and 20 K (Fig. 2d–f, digitized) give θ ≈ −9, −7 and −6 K for the three directions, with g values (6.5, 4.8, 5.1) that reproduce the measured saturation moments (3.1, 2.1, 2.5 μB ≈ g/2); the 100–300 K parameters do not, and they order the three directions the opposite way. An independent estimate from the saturation field (gμBB/kB ≈ 29 K at 7 T for H ∥ a, which mean-field theory equates to 3–4 times |θ|) gives 7–10 K. The anomalies are at 2.2–3.1 K, not 4 K. The ratio is therefore about 2–5, which does not indicate strong frustration. The comparison compound CaCoV2O7 has a Weiss temperature of −22.5 K from a fit over the same 100–300 K window (there with a constant term) and simply orders at 3.44 K [C-002].

The attribution of the frustration to antiferromagnetic inter-dimer interactions on a nearly triangular network (E-04) has no quantitative support: no bond geometry, no exchange constant, no model comparison, and the thing to be explained is itself not shown. The platform claim (E-10) leads with "frustrated" and "strongly interacting" and inherits this; what stands is an accessible anisotropic effective spin-1/2 antiferromagnet with a small magnetodielectric effect.

What would resolve it: Curie–Weiss fits with a constant term in several windows including one below about 30 K; the ordering temperature or a bound on it from sub-2 K data; exchange constants from a model fit of χ(T) and M(H) or from neutron scattering.

#### I-2: A smaller entropy change in a field does not indicate enhanced frustration (C-10)

The entropy curves of Fig. 3(d) are all set to zero at 1.93 K and end at 9.57 K. Their decrease with field, from 4.85 to 4.28 J mol⁻¹ K⁻¹ at 4.5 T, is a change in how much entropy is gained inside that window. Fig. 3(c) shows where it goes: Cmag/T at the upper limit doubles with field, so the weight moves above the window, as a Zeeman splitting does in any magnet. The size of the effect follows from the Maxwell relation and the measured susceptibility: a slope ∂χ/∂T ≈ −0.008 emu mol⁻¹ Oe⁻¹ K⁻¹ at 9.57 K gives −0.8 ± 0.4 J mol⁻¹ K⁻¹ at 4.5 T, against −0.57 observed. Nothing in the observation separates a frustrated magnet from an unfrustrated one. Of the two papers cited as precedent, one reports the same observation and reads it as fluctuations [C-005]; the other makes the same inference without testing it [C-006].

What would resolve it: absolute entropies at each field, integrated from below 0.5 K to above 30 K with a measured lattice reference.

### 3.2 Major

#### I-3: Short-range correlations without long-range order are not shown (C-03, C-04, E-01)

The conclusion rests on the heat-capacity anomaly being "broad rather than … λ-type" (C-03). The data begin 0.3 K below the 2.2 K maximum, with three points on the low-temperature side, so its shape is not determined. Its height, 0.72 R per Co, exceeds what any non-cooperative level scheme or isolated dimer can give (0.44 R and 0.51 R), so it is a cooperative anomaly. No probe of static order is reported. What the data do show below 3 K is what an easy-axis antiferromagnet shows on ordering: a 28 % drop of χ along one direction within 1 K, a hysteretic dM/dH peak at 1.1 T for that direction, a zero-field dM/dH peak in the transverse direction. The comparison compound, with similar energy scales, shows features of the same kind in powder data (a susceptibility peak followed by a drastic decrease, low-field hysteresis, metamagnetic steps at 1 and 3 T) and has neutron-confirmed order at 3.44 K [C-002]; the orthorhombic polymorph of the same composition orders at about 6.5 K [C-012]; and where short-range order was established in a related Co2+ phosphate, it was by neutron diffraction [C-007]. What stands (E-01) is that antiferromagnetic correlations develop below about 10 K and produce maxima at 2.2–3.1 K. The stated "approximately 4 K" matches neither maximum. The paper itself calls the 2.22 K feature an anomaly "whose microscopic origin remains to be clarified" (Sec. III E), yet the same section states the absence of long-range order as fact. That about 70 % of R ln 2 is gained between the maximum and 9.57 K shows correlations above 2.2 K; it does not show what forms below it.

What would resolve it: heat capacity and susceptibility to 0.4 K, or neutron diffraction or μSR below 2 K.

#### I-4: The structural premise is not documented (A-04)

"Corner-sharing dimers" on "a nearly triangular lattice" is the title's premise, but the paper gives no Co–Co distance, no Co–O–Co angle and no inter-dimer separations, only two polyhedral drawings in which the octahedra appear in pairs. The one coordinate table (Table S1) cannot be used: it lists half the atoms the cell must hold (1.63 g cm⁻³ against 3.25 for four formula units), gives no octahedral coordination for Co, and carries Wyckoff labels of P-1 under a caption that says P1 (A-03). The cited structure paper could be read only in abstract, which does not describe the connectivity [C-001].

What would resolve it: a CIF and a short table of the relevant distances and angles.

#### I-5: The dielectric response does not "closely follow" the magnetization (D-07)

The abstract's statement is stronger than the body's and is not backed by a comparison. M(H) rises monotonically and saturates; Δε(H) for H ∥ a rises, turns over at 2.2–3.0 T, changes sign and is still falling at 9 T. It cannot be proportional to M², whose sign is fixed. For H ∥ c, Δε is flat up to 6 T, by which point M has reached 91 % of its 9 T value. What corresponds is coarser: the response is even in field, larger for the direction of larger magnetization, structured in the same field range, and absent above about 6 K.

What would resolve it: Δε plotted against M and M² for each direction.

## 4. Minor and cosmetic points

- A-01: "high-quality" is not quantified (no mosaic width, impurity limit or number of crystals).
- A-03: Table S1 is internally inconsistent (density, coordination, space group against Wyckoff labels); see I-4.
- A-06 (note): field directions are not defined as direct axes or plane normals, which differ by 17° (a) and 26° (c).
- B-01: the saturation moments are compared with a "spin-only" value that is not the relevant benchmark; they match g/2 for an effective spin-1/2.
- B-02 (note): a hysteretic region in dM/dH for H ∥ a and a zero-field peak for H ⊥ a,c are visible in Fig. 2(b) and not discussed.
- B-03: the susceptibility maximum is at 2.4–3.1 K, not "near 4 K", and its breadth cannot be judged from data that begin at 1.95 K.
- B-05: the uncertainty of θCW for H ∥ a is (14) on −21.22 K in the text and on −21.2 K in the legend; uncertainties are fit statistics only; no constant term; no test of the fit window.
- C-06: the Cmag/T crossover (3.9 K) does not coincide with the susceptibility maximum (2.85 K for H ∥ c); it matches the inflection of χ(T), as thermodynamics requires.
- C-07, C-08 (notes): the entropy below 1.93 K is unmeasured and not small; power-law extrapolation would exceed R ln 2, so the accounting needs sub-2 K data and a bounded lattice term.
- D-02: off-diagonal dominance is not shown; for E ∥ a the diagonal configuration gives the larger change (Fig. S2c), and those data drift by 0.3–0.5 %.
- D-03: the dielectric turnover (2.2–3.0 T) is not at the main dM/dH peak (1.1 T).
- D-04: the two dielectric maxima are at −2.2 and +3.0 T; only one sweep trace is visible.
- D-05, D-06: the field dependence of ε(T) sets in near 6 K, not 4 K; the temperatures said to coincide span 2.2–6 K.
- D-09: "sizable" has no benchmark; attribution to short-range correlations depends on I-3.
- E-02: a is the nearest of three measured directions to the easy direction; the axis itself is not located.
- E-05: the data exclude isolated antiferromagnetic dimers but do not show that dimers are the relevant magnetic units.
- E-07: the cited preprint [32] contains no heat-capacity data and places its susceptibility peak at the ordering transition, not above it.
- E-09: true as a general statement about triclinic symmetry; no result is tied to it, and P1 versus P-1 is unresolved.
- Cosmetic: the inset of Fig. 3(a) is labelled Cp but captioned Cp/T; the unit of Cmag in Fig. 3(b) lacks an exponent; "Fig. S3" should be Fig. S2; Fig. 4(a) shows a configuration (E ∥ c, H ∥ c) that the methods do not list; Fig. 2(c) uses different colours for the directions from Fig. 2(a), (b); "2 - 3 muB" is unformatted; the hyperlink of reference [18] points to an unregistered DOI [C-013]; reference [25] abbreviates the journal name.

## 6. References

Six sources were read for the deep-dives.

- [22] Avdeev et al. (abstract only): supports the phase identification and the melt route; could not be checked for the structural description (A-04). Supports in part.
- [30] Yao and Li (full text): reports a field-reduced entropy release, measured with a non-magnetic reference up to 40 K, and reads it as fluctuations. Supports in part.
- [31] Xu et al. (full text): reports the same inference the paper draws. Supports the citation; does not test the inference.
- [32] Murasaki et al. (full text): supports the statement about ferromagnetic dimers (E-06); does not contain the statement about heat capacity and broad maxima above TN that is attributed to it (E-07). It is also the closest comparison for the present data, and it orders.
- [29] Nair et al. (full text): supports the citation (E-08); in it, short-range order was established by neutron diffraction.
- Li et al. 2020, brought in by this review (full text): shows the high- versus low-temperature Curie–Weiss distinction for octahedral Co2+.

[27] (full text) and [28] (abstract) support the sentence they are cited for (D-10). [26] was reached in abstract only, which does not mention XPS. All other references were checked at record level only: every record matches, with no correction or retraction found; the embedded DOI of [18] does not resolve, although the printed reference is correct. The paper cites no earlier magnetic study of Na2CoP2O7; one exists for the orthorhombic polymorph [C-012].

## 7. Methods

- Sample preparation and structure: recipe complete and consistent with the literature; the structural report (Table S1, no agreement factors, no bond geometry, undefined field directions) is the weak point.
- Magnetization: sound and internally consistent data; the Curie–Weiss analysis uses one high-temperature window without a constant term.
- Heat capacity: sound execution and correct statement that the entropy is a lower bound; limited by the 1.9 K cutoff, an extrapolated lattice model and a 9.57 K upper limit.
- Order versus short-range order: no suitable probe.
- Dielectric measurements: the main data set (Fig. 4) is clean and self-consistent; loss, frequency, background and striction checks are absent, and the supplementary configurations are too noisy to rank.
- Consistency: the data pass every cross-check tried; several statements in the text do not match the figures.
- Uncertainty and replication: fit statistics only; number of crystals not stated.
- Availability: no data, CIF or availability statement.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical findings.

1. Curie–Weiss analysis with a constant term over several windows, including one below about 30 K, tabulated with realistic uncertainties; this needs no new data (I-1).
2. Entropy at each field integrated across the whole anomaly, from below 0.5 K to above 30 K, with a non-magnetic reference or an otherwise bounded lattice term (I-2; also C-08).
3. Heat capacity and susceptibility to 0.4 K, and neutron diffraction or μSR below 2 K (I-3, and the denominator of I-1).
4. A CIF with the full site list and correct space group, agreement factors, and the Co–Co distances and Co–O–Co angle (I-4, A-03).
5. Exchange constants from a model fit of χ(T) and M(H), or from inelastic neutron scattering (I-1, E-04, E-05).
6. Δε against M and M²; loss and frequency dependence; up and down sweeps; the E ∥ a configurations re-measured at the noise level of Fig. 4 (I-5, D-02, D-04).
7. Corrections of the text to the plotted values (temperatures, uncertainties, figure labels).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: corner-sharing dimers on a nearly triangular lattice | established in part |
| B-06: dominant antiferromagnetic interactions | established |
| B-08: pronounced anisotropy, anisotropic g tensor | established |
| C-08: effective spin-1/2 (doublet) ground state | established |
| C-09: fields suppress the anomalies and reduce the recovered entropy | established |
| C-10: reduced entropy indicates enhanced frustration | not established |
| D-07: magnetodielectric response closely follows the magnetization | established in part |
| D-08: coupling between magnetic and dielectric degrees of freedom | established |
| E-01: broad maxima suggest short-range correlations below about 4 K | established in part |
| E-03: strong magnetic frustration | not established |
| E-04: frustration arises from the coupled-dimer network | not established |
| E-10: a platform for frustrated quantum magnetism and coupled functionalities | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth of high-quality single crystals | 1 | Partially Supported | Minor | High |
| A-02 | Powder pattern refined with the reported triclinic model | 1 | Supported | none | Medium |
| A-03 | Table S1 gives the refined coordinates | 1 | Contradicted | Minor | High |
| A-04 | Corner-sharing dimers on a nearly triangular lattice | 2 | Partially Supported | Major | Medium |
| A-05 | Co2+ from XPS | 1 | Supported | none | Medium |
| A-06 | Orientation confirmed by Laue | 1 | Supported | none | Medium |
| A-07 | Rose phase forms from the melt and persists | 1 | Supported | none | Medium |
| B-01 | Saturation at 2–3 μB, close to spin-only value | 1 | Partially Supported | Minor | High |
| B-02 | dM/dH anomalies for H ∥ a and H ∥ c | 1 | Supported | none | High |
| B-03 | Broad susceptibility maximum in weak fields | 1 | Partially Supported | Minor | High |
| B-04 | Field suppresses the maximum | 1 | Supported | none | High |
| B-05 | Curie–Weiss temperatures and moments | 1 | Partially Supported | Minor | High |
| B-06 | Antiferromagnetic interactions dominate | 1 | Supported | none | High |
| B-07 | Moments above spin-only value, orbital contribution | 1 | Supported | none | Medium |
| B-08 | Anisotropic g tensor | 1 | Supported | none | Medium |
| C-01 | Two-Debye lattice fit | 1 | Supported | none | High |
| C-02 | Heat-capacity maximum near 2.2 K | 1 | Supported | none | High |
| C-03 | Anomaly is broad, not λ-type | 2 | Unsupported | Major | High |
| C-04 | Short-range correlations, not long-range order | 2 | Unsupported | Major | High |
| C-05 | Field raises Cmag above 4 K, lowers it below | 1 | Supported | none | High |
| C-06 | Crossover coincides with susceptibility maximum | 1 | Contradicted | Minor | High |
| C-07 | Entropy 4.848 J/mol/K, 84 % of R ln 2 | 1 | Supported | none | High |
| C-08 | Effective doublet ground state | 2 | Supported | none | Medium |
| C-09 | Fields suppress anomalies and reduce recovered entropy | 1 | Supported | none | High |
| C-10 | Reduced entropy indicates enhanced frustration | 2 | Unsupported | Critical | High |
| C-11 | Similar behaviour reported in two tellurates | 1 | Supported | none | High |
| D-01 | Field dependence of Δε for E ∥ c, H ∥ a | 1 | Supported | none | High |
| D-02 | Off-diagonal response dominates | 2 | Partially Supported | Minor | Medium |
| D-03 | Dielectric kink close to M–H anomaly | 1 | Partially Supported | Minor | Medium |
| D-04 | Symmetric in field, no hysteresis | 1 | Partially Supported | Minor | Medium |
| D-05 | Field dependence of ε(T) below about 4 K | 1 | Partially Supported | Minor | Medium |
| D-06 | Onset coincides with short-range correlations | 1 | Partially Supported | Minor | Medium |
| D-07 | Response closely follows the magnetization | 2 | Partially Supported | Major | High |
| D-08 | Coupling between magnetic and dielectric degrees of freedom | 2 | Supported | none | Medium |
| D-09 | Short-range correlations induce a sizable coupling | 2 | Partially Supported | Minor | Medium |
| D-10 | Magnetodielectric effects without long-range order elsewhere | 1 | Supported | none | Medium |
| E-01 | Broad maxima suggest short-range correlations below 4 K | 2 | Partially Supported | Major | High |
| E-02 | The a axis is the easy axis | 1 | Partially Supported | Minor | Medium |
| E-03 | Separation of θCW and anomaly indicates strong frustration | 2 | Unsupported | Critical | Medium |
| E-04 | Interdimer interactions on the triangular network as origin | 2 | Unsupported | Critical | Medium |
| E-05 | Coupled dimers, not isolated dimers | 2 | Partially Supported | Minor | Medium |
| E-06 | CaCoV2O7: ferromagnetic dimers, antiferromagnetic coupling | 1 | Supported | none | High |
| E-07 | CaCoV2O7: broad maxima above TN | 1 | Unsupported | Minor | High |
| E-08 | Similar short-range state in γ-BaCo2(PO4)2 | 1 | Supported | none | High |
| E-09 | Low symmetry enables paths and relaxes constraints | 1 | Partially Supported | Minor | Medium |
| E-10 | Platform for frustrated quantum magnetism | 2 | Partially Supported | Major | Medium |

Totals: 21 Supported, 17 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Avdeev et al., Inorg. Chem. 58, 16823 (2019) [22] | abstract | confirmed |
| C-002 | Murasaki et al., arXiv:2108.00715 (2021) [32] | full_text | confirmed |
| C-003 | Li et al., Nat. Commun. 11, 4216 (2020) | full_text | confirmed |
| C-004 | Chamorro, McQueen and Tran, Chem. Rev. 121, 2898 (2021) [5] | full_text | confirmed |
| C-005 | Yao and Li, Phys. Rev. B 101, 085120 (2020) [30] | full_text | corrected |
| C-006 | Xu et al., Phys. Rev. B 108, 174432 (2023) [31] | full_text | corrected |
| C-007 | Nair et al., Phys. Rev. B 97, 134409 (2018) [29] | full_text | confirmed |
| C-008 | Saha et al., Phys. Rev. B 107, 155105 (2023) [27] | full_text | confirmed |
| C-009 | Xu et al., Adv. Electron. Mater. 11, 2400308 (2025) [28] | abstract | confirmed |
| C-010 | Gond et al., ACS Appl. Mater. Interfaces 14, 40761 (2022) [26] | abstract | confirmed |
| C-011 | Catalan, Appl. Phys. Lett. 88, 102902 (2006) | full_text | confirmed |
| C-012 | Barpanda et al., Inorg. Chem. 52, 395 (2013) | abstract | confirmed |
| C-013 | Xu et al., Nat. Commun. 14, 8034 (2023) [18] | full_text | confirmed |

## Appendix C: Limits of this review

- The full text of [22], the source of the structural model, could not be opened (publisher access refused; repository copy unreachable). The structure description (A-04) and the true space group could therefore be checked only against the paper's own figures and table. References [26], [28] and Barpanda et al. 2013 were read in abstract only.
- Several preprint or accepted-manuscript versions were read in place of the published versions ([5], [27], [29], [30], [31], Li et al. 2020, Catalan 2006); differences from the versions of record were not checked.
- Values not printed in the paper were read or digitized from figures; the reading uncertainties are stated where they are used. The low-temperature Curie–Weiss estimates are two-point estimates from digitized curves and carry an uncertainty of ±2–3 K; the saturation-field estimate assumes isotropic mean-field exchange.
- No numerical data, CIF or code accompany the paper, so no reanalysis beyond digitization was possible.
- The typical bond lengths used in the comment on Table S1, and the statements about what magnetostriction of a given size would do, are general knowledge of the field, not sources opened in this run; no verdict of Contradicted or severity of Critical rests on them.
- No expert in the field has checked this review.
