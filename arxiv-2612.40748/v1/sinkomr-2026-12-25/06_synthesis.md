# Review of "Spectroscopic study on the relation between the c-f hybridization and Planckian metallicity in Ni-substituted CeCoIn5"

| | |
|---|---|
| Paper | arXiv:2612.40748v1 |
| Notices on the paper | none found in the supplied PDF; landing page not separately checked |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses optical conductivity, Ce 3d hard X-ray photoemission and resonant ARPES to follow the electronic structure of Ce(Co1−xNix)In5, and argues that Ni raises c-f hybridization and carrier density, pushing the system toward the itinerant side while superconductivity dies and Planckian metallicity survives. The spectra show real changes: a higher optical peak energy and a deeper electron band at x = 0.25, with HAXPES pointing the same way. The qualitative picture stands in weaker form, but the quoted 26 % density increase comes from a mis-summed area (and the absolute densities are ten times too large), the side of the quantum critical point on which x = 0.25 lies is not measured, and control of superconductivity by hybridization is not isolated from disorder or filling. The main reason for caution is that hybridization, filling and disorder change together.

**In plain language.** Adding nickel to this superconductor changes how its electrons behave, and the measurements show that. Some of the numbers derived from them are wrong. The paper has not shown that the change in electron mixing is what destroys superconductivity.

## 2. What the paper establishes

- Ni substitution removes superconductivity by x = 0.25 (A-01, prior work), and Tcoh rises (A-03); AF correlations weaken and Hall density about doubles (A-05, prior work).
- The optical peak at x = 0.25 sits higher in energy (B-02), and a narrower coherent peak at x = 0 is the natural reading (B-03).
- The CeCoIn5 4f occupancy agrees with earlier HAXPES (C-01), with no marked temperature dependence (C-03); the CI parameter trends are as plotted (C-05).
- The α band lies about 0.14 eV deeper at x = 0.25 (D-01), and the carrier density rises with Ni, though not by the quoted 26 % (D-11).
- Three complementary spectroscopies on one doping series, with a full-multiplet analysis including plasmon loss and a stated kz caveat, are methodological strengths.

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Carrier-counting arithmetic (D-04, D-03)

The x = 0 areas 0.305, 0.236 and 0.271 Å⁻² sum to 0.812, not 0.697 Å⁻². The quoted 26 % increase is 0.880/0.697; the correct summed-area ratio is 1.08. The Luttinger count is ne − nh, which by the paper's own areas rises by a factor 2.1, in line with Hall [C-001]. The density does increase; the 26 % and the total area need replacing. Resolution: recompute Sec. III C and the conclusion.

#### I-2: Planckian metallicity is asserted, not tested (A-04, E-05)

No scattering rate is compared with kBT/ħ, and [C-001] does not discuss Planckian behaviour. What is shown is near-linear resistivity at low temperature. Coexistence of linear resistivity with no superconductivity at x = 0.25 comes from earlier transport work.

#### I-3: How far hybridization and Jcf Dc(EF) are shown to increase (B-08, C-02, D-08, E-01)

The optical shift supports a larger gap scale, but V and εf are not extracted; Δe from the paper's own CI fit quadruples. The f0 change is about 1.7 combined errors and depends on plasmon treatment, which visibly differs between compositions in Fig. 3. Dc(EF) is not measured.

#### I-4: Fermi-surface expansion (D-10)

The net electron count of the traced contours rises, but α is unchanged, the hole sheet shrinks, and the x = 0.25 contours sit on weak features with no uncertainty.

#### I-5: Position of x = 0.25 relative to the quantum critical point (E-02)

A more itinerant position than CeCoIn5 is supported (higher Tcoh, weaker AF correlations [C-004]). That x = 0.25 is past a quantum critical point is not measured: Fig. 5 is a schematic resting on a zero-field critical point at x = 0 [C-013], while other work places x = 0.25 at or near a critical point [C-001, C-002, C-003]. Resolution: low-temperature data around x = 0.20–0.30.

#### I-6: Superconductivity controlled by c-f hybridization (E-06)

One Ni series changes filling, disorder and hybridization together. Electron doping of CeCoIn5 suppresses Tc through both electronic tuning and pair breaking [C-009]; disorder is not discussed. Only an association is shown. Resolution: a pressure or co-doping control.

## 4. Minor and cosmetic points

- "Below Tcoh" both compositions are called T-linear, but Fig. 1(b) leaves its guides near 22 and 28 K, against Tcoh of 46 and 60 K; the Introduction itself says about 20 K (A-02).
- The "nearly rigid shift of the band structure" rests on the α band alone, as Sec. III C and the conclusion indicate; a 0.14 eV shift would enlarge the α pocket by about 30 %, yet its traced area is unchanged (D-02).
- Eq. (A3) with the quoted areas gives 1.8 and 3.8 ×10²¹ cm⁻³, not ×10²²; these are four to five times below Hall, not twice above, so the cylinder-approximation explanation addresses the wrong discrepancy. The paper bases its comparison on relative changes (D-06, D-07).
- Fig. 2(a) and 2(c) disagree for x = 0 by about 30 % at low energy (B-01).
- Mid-IR 75→100 meV are raw maxima; the fit gives 77→124 meV (B-05, B-06).
- The 0.35 eV feature is present in the fits at all x (B-04).
- No Drude weights are reported (B-07).
- The EF peak in Fig. 10 also appears off resonance (D-09).
- The valence, Hall-ratio, AF-fluctuation and Planckian-sufficiency statements need caveats (C-04, D-05, E-03, E-04).
- Fig. 2(b) labels 6 K for x = 0.25, whereas Appendix B gives 10–300 K. The source of the data in Fig. 1(b) is not stated.

## 6. References

Records for references with DOIs match; no notices found. [17], [20], [36] and [42] support their use. [14] and [16] support non-Fermi-liquid behaviour but not a Planckian label; [15] supports the AF statement; [18] supports the density ratio but not the Planckian statement; [35] supports the shift direction (preprint read); [40] supports it only away from the QCP. A relevant uncited work on electron doping of CeCoIn5 is [C-009].

## 7. Methods

Spectroscopic coverage and the multiplet analysis are sound in approach. Gaps: unreported Drude parameters, per-composition plasmon fits and contour uncertainties; no sample counts or data statement; no scattering-rate analysis; no control separating disorder from hybridization.

## 8. What would settle the open questions

Most decisive: (1) recompute areas, percentages and densities; (2) low-temperature transport and thermodynamics across x = 0.20–0.30 to locate the QCP; (3) pressure or co-doping at x = 0.25 to test whether superconductivity returns.

Then: scattering rates against kBT/ħ; MDC kF with error bars on all sheets; plasmon fits and w0 sensitivity for all x; full optical fit parameters; V, εf and Dc estimates.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: superconductivity suppressed by x = 0.25 | established |
| A-04: Planckian metallicity persists | established in part |
| B-08: enhanced hybridization | established in part |
| C-02: f0 up, nf down | established in part |
| D-01: band shift | established |
| D-11: carrier density increases | established |
| D-10: Fermi surface expands | established in part |
| E-01: Jcf Dc(EF) enhanced | established in part |
| E-02: x = 0.25 beyond the QCP | established in part |
| E-05: SC suppressed despite Planckian metallicity | established in part |
| E-06: SC controlled by hybridization | established in part (association only) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ni substitution suppresses superconductivity | 1 | Supported | — | High |
| A-02 | T-linear resistivity 'below Tcoh' | 1 | Contradicted | Minor | High |
| A-03 | Coherence temperature rises with x | 1 | Supported | — | High |
| A-04 | Planckian metallicity persists | 2 | Partially Supported | Major | Medium |
| A-05 | AF correlations weaken and carrier density about doubles (prior work) | 1 | Supported | — | High |
| B-01 | Gap and mid-IR peak form on cooling at x = 0 | 1 | Partially Supported | Minor | Medium |
| B-02 | Peak at x = 0.25 is higher in energy and lower | 1 | Supported | — | High |
| B-03 | Sharper coherent peak at x = 0 | 2 | Supported | — | Medium |
| B-04 | 0.35 eV shoulder as 4f7/2 feature only at x = 0.25 | 2 | Unsupported | Minor | Medium |
| B-05 | Peak shifts up, falls and broadens with x | 1 | Partially Supported | Minor | High |
| B-06 | Mid-IR 75→100 meV and gap 30→50 meV | 2 | Partially Supported | Minor | Medium |
| B-07 | Drude-weight reduction becomes smaller | 2 | Partially Supported | Minor | Medium |
| B-08 | Optics shows V, hence Jcf, increases | 2 | Partially Supported | Major | Medium |
| C-01 | x = 0 occupancy agrees with earlier HAXPES | 1 | Supported | — | High |
| C-02 | f0 weight rises and nf falls with Ni | 2 | Partially Supported | Major | Medium |
| C-03 | No significant temperature dependence | 1 | Supported | — | High |
| C-04 | Valence shift implies more itinerant 4f | 2 | Partially Supported | Minor | Medium |
| C-05 | Δe and Ve increase, other parameters unchanged | 1 | Supported | — | High |
| D-01 | α band bottom moves 0.14 eV deeper | 2 | Supported | — | Medium |
| D-02 | Nearly rigid band shift from electron doping | 2 | Partially Supported | Minor | Medium |
| D-03 | β expands, γ shrinks, total area grows 0.697→0.880 | 1 | Contradicted | Major | High |
| D-04 | Carrier density up about 26 % | 1 | Contradicted | Major | High |
| D-05 | Factor 2.1 agrees with Hall | 2 | Partially Supported | Minor | Medium |
| D-06 | Densities of 1.81 and 3.81 ×10²² cm⁻³ | 1 | Contradicted | Minor | High |
| D-07 | ARPES densities about twice Hall because of the cylinder approximation | 2 | Contradicted | Minor | High |
| D-08 | Dc(EF) increases with Ni | 2 | Unsupported | Major | Medium |
| D-09 | Clear EF peak at x = 0.25 suggests itinerancy | 2 | Unsupported | Minor | Medium |
| D-10 | Fermi surface expands | 2 | Partially Supported | Major | Medium |
| D-11 | Carrier density increases | 1 | Supported | — | Medium |
| E-01 | JcfDc(EF) increases, driving toward itinerant regime | 2 | Partially Supported | Major | Medium |
| E-02 | x = 0.25 is on the itinerant side of the QCP | 2 | Partially Supported | Major | Medium |
| E-03 | Weaker AF fluctuations may explain Tc suppression | 2 | Partially Supported | Minor | Medium |
| E-04 | Planckian metallicity alone does not sustain superconductivity | 2 | Partially Supported | Minor | Medium |
| E-05 | Superconductivity can be suppressed despite persistent Planckian metallicity | 2 | Partially Supported | Major | Medium |
| E-06 | Superconductivity is tied to c-f hybridization and can be controlled by it | 3 | Partially Supported | Major | Medium |
| E-07 | No prior report of Ni-induced electronic-structure change | 1 | Supported | — | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Koizumi et al., Carrier-doping effect and anomalous transport properties in Ni-doped CeCoIn5 investigated by Hall resistivity measurements, Phys. Rev. B 113, 224514 (2026), doi:10.1103/m2rg-symc | full_text | confirmed |
| C-002 | R. Otaka et al., Superconductivity and Non-Fermi-Liquid Behavior in the Heavy-Fermion Compound CeCo1-xNixIn5, J. Phys. Soc. Jpn. 85, 094713 (2016), doi:10.7566/JPSJ.85.094713 | full_text | confirmed |
| C-003 | A. Yashiro et al., Quantum criticality linked to the suppressed superconducting upper critical field in Ni-doped CeCoIn5, Phys. Rev. Mater. 8, L081801 (2024), doi:10.1103/PhysRevMaterials.8.L081801 | abstract | confirmed |
| C-004 | H. Sakai et al., Nested antiferromagnetic spin fluctuations and non-Fermi-liquid behavior in electron-doped CeCo1-xNixIn5, Phys. Rev. B 106, 235152 (2022), doi:10.1103/PhysRevB.106.235152 | abstract | confirmed |
| C-005 | M. Sundermann et al., Quantitative study of the f occupation in CeMIn5 and other cerium compounds with hard X-rays, J. Electron Spectrosc. Relat. Phenom. 209, 1 (2016), doi:10.1016/j.elspec.2016.02.002 | full_text | confirmed |
| C-006 | S. Kimura et al., Optical Evidence of Itinerant-Localized Crossover of 4f Electrons in Cerium Compounds, J. Phys. Soc. Jpn. 85, 083702 (2016), doi:10.7566/JPSJ.85.083702 | full_text | confirmed |
| C-007 | M. Lee et al., Phys. Rev. B 109, 125147 (2024); preprint: Hybridization gap and f-electron effect evolutions with Cd- and Sn-doping in CeCoIn5 via infrared spectroscopy, doi:10.1103/PhysRevB.109.125147 | full_text | confirmed |
| C-008 | Q. Y. Chen et al., Direct observation of how the heavy-fermion state develops in CeCoIn5, Phys. Rev. B 96, 045107 (2017), doi:10.1103/PhysRevB.96.045107 | full_text | confirmed |
| C-009 | K. Gofryk et al., Electronic tuning and uniform superconductivity in CeCoIn5, Phys. Rev. Lett. 109, 186402 (2012), doi:10.1103/PhysRevLett.109.186402 | full_text | confirmed |
| C-010 | L. Y. Shi et al., Low energy electrodynamics and a hidden Fermi liquid in the heavy-fermion CeCoIn5, Phys. Rev. B 111, 165113 (2025), doi:10.1103/PhysRevB.111.165113 | full_text | confirmed |
| C-011 | R. Romero III et al., Planckian scattering and parallel conduction channels in an iron chalcogenide superconductor, Nat. Phys. 22, 851 (2026), doi:10.1038/s41567-026-03266-8 | abstract | confirmed |
| C-012 | M. Yokoyama et al., Anisotropic magnetic-field response of quantum critical fluctuations in Ni-doped CeCoIn5, Phys. Rev. B 99, 054506 (2019), doi:10.1103/PhysRevB.99.054506 | abstract | confirmed |
| C-013 | Y. Tokiwa, E. D. Bauer and P. Gegenwart, Zero-Field Quantum Critical Point in CeCoIn5, Phys. Rev. Lett. 111, 107003 (2013), doi:10.1103/PhysRevLett.111.107003 | abstract | confirmed |
| C-014 | J. A. N. Bruin et al., Similarity of Scattering Rates in Metals Showing T-Linear Resistivity, Science 339, 804 (2013), doi:10.1126/science.1227612 | abstract | confirmed |
| C-015 | S. A. Hartnoll and A. P. Mackenzie, Colloquium: Planckian dissipation in metals, Rev. Mod. Phys. 94, 041002 (2022), doi:10.1103/RevModPhys.94.041002 | abstract | confirmed |
| C-016 | A. Damascelli, Z. Hussain and Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003), doi:10.1103/RevModPhys.75.473 | abstract | confirmed |
| C-017 | M. Dressel and G. Grüner, Electrodynamics of Solids (2002), doi:10.1017/CBO9780511606168 | metadata | unverified |

## Appendix C: Limits of this review

No supplementary material was supplied with the preprint. Several sources were read as arXiv preprints, and [C-003], [C-004] and [C-011] to [C-016] as abstracts only. The book [C-017] was not opened; checklist item P-8 rests on the reviewer's judgement. Values read from figures carry about ±3 %. Raw data were not available. The landing page of the reviewed preprint was not separately opened.
