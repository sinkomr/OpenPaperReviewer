# Review of "Large longitudinal and anomalous transverse Magneto-thermoelectric effect in kagome antiferromagnet FeGe"

| | |
|---|---|
| Paper | arXiv:2511.21361v1 |
| Notices on the paper | none found. The arXiv listing reports a journal version (Adv. Funct. Mater., doi:10.1002/adfm.77634), which was not opened and is not reviewed here |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports thermopower, Nernst and thermal-conductivity measurements on annealed FeGe with heat along the c-axis and an in-plane field. It claims a record anomalous transverse thermoelectric conductivity for an antiferromagnet (15 A/K·m), a 10²–10⁴ % field-induced change of thermopower, and a Berry-curvature origin. The raw trends are clear: below about 60 K a field-odd, non-linear Nernst signal of about 1.4 µV/K appears, and a 14 T field moves the thermopower by several µV/K. The conductivity value is large, but its basis is not shown: the stated formula uses the c-axis conductivity where the in-plane one belongs, while the plotted numbers look as if other, unshown, resistivity data were used. First place among antiferromagnets therefore holds only conditionally. The percentage changes come from dividing by a thermopower near zero, and the Berry-curvature mechanism is not demonstrated: the paper's own calculation gives at most about 1 A/K·m without shifting the Fermi level.

**In plain language.** The material does turn a temperature difference into a sideways voltage at low temperature when a strong magnet is applied, and the effect is large for a magnet of this kind. To put a number on it one needs the electrical resistance in the sideways direction, which the paper does not show. The very large percentages arise because the starting value is almost zero. Why the effect happens is still open.

## 2. What the paper establishes

- Annealed FeGe shows transport features near 108 K and 56 K that respond little to field (A-01, A-02).
- A 14 T in-plane field changes Szz substantially below 108 K and makes it non-negative at all temperatures (B-02, B-03), and lowers κzz (C-01).
- Below the canting temperature the Nernst signal is field-odd, non-linear and reaches about 1.4–1.5 µV/K; above it the signal is small and linear (D-01, D-02, D-07).
- The conductivity-times-Nernst term dominates α (E-08), and no spin-flop occurs for an in-plane field (F-03).
- Methods done well: field reversal with symmetrization and antisymmetrization, dense temperature and field coverage, and simultaneous thermal measurements.

## 3. Main problems

### 3.1 Critical

#### I-1: The Berry-curvature and spin-texture attribution is not shown (F-02)

The calculation gives 0 to about 1 A/K·m, reaching about 3.5 only with the Fermi level moved by 0.3 eV, well below the reported value. The text adds that structures not calculated might give more, which is not shown. No calculation addresses the magneto-thermopower. Figures S13 and S14 were not available. A CDW-supercell calculation of the measured component matching sign, size and temperature dependence would support the claim.

### 3.2 Major

#### I-2: The basis of the 15 A/K·m is not what the paper states (E-01, E-02, E-03)

*Established physics.* With heat along c (z) and Nernst voltage along a (x), α_xz = σ_xx S_xz + σ_xz S_zz, so the first term needs the a-axis conductivity [C-003]. The paper writes σzz, the c-axis one (p. 7). FeGe is anisotropic [C-001], [C-002].

*What the plots show.* The stated inputs (Fig. 1g, 3a, 3f) give about −21 A/K·m at 20 K, but Fig. 3d shows −14.7. Fig. 3d instead needs a resistivity close to the in-plane one in the authors' earlier study [C-001], at 10 to 40 K. So σzz may be a labelling slip, but the paper shows no in-plane data and does not say what was used.

*Estimate.* With in-plane data from [C-001] (zero field, or 14 T along c as a stand-in) the decomposition gives about 13 or 9 A/K·m; the plots give 14–15. The field direction needed has not been measured.

*Consequence.* A large value for an antiferromagnet stands, about 9–15. First place does not yet: the margin over YbMnBi₂ (10 A/K·m [C-004]) depends on the unshown data.

*What would resolve it.* Show a-axis ρ(T,B) for the same batch and state which conductivity entered Figs. 3d–f.

#### I-3: The 10²–10⁴ % thermopower change is a near-zero-denominator effect, and the comparisons built on it fail (B-04, B-05, B-06)

Near 60 K, Szz(0) passes through zero, and the field changes Szz by only about 1.5 µV/K. The manganite figure used as a benchmark is normalized by the in-field value [C-007]; on that definition FeGe at 60 K gives about 100 %, not more than 1400 %. Report ΔSzz in µV/K.

#### I-4: "Anomalous" is not separated from multiband transport (D-05, F-04)

The anomalous part is what remains after subtracting a high-field line. A multiband ordinary Nernst signal can also curve and saturate, although it would need a minority pocket of mobility near 0.2 m²/Vs (speculative estimate from μB ≈ 1), well above the average of about 0.01 m²/Vs. The argument offered against multiband effects (simultaneous sign changes) does not exclude them. The authors' earlier work leaves the Hall non-linearity open: two-band fits match the Hall conductivity above 20 K, but a joint fit with the magnetoresistance is called hardly possible [C-001]. A joint fit of all four coefficients would decide.

#### I-5: The applications statement goes beyond the data (G-02)

The signals need several tesla, vanish at zero field, and no Fermi-level tuning was done.

## 4. Minor and cosmetic points

- SAzx is 1.2 µV/K in the text and about 1.0 in Figs. 3b and 3c (D-03).
- "Higher than Mn3Sn/Ge" is wrong for Mn3Ge, per Fig. 4b and [C-003], [C-004] (D-04).
- The 5 K change is about 100 %, not 150 % (B-07).
- Szz crosses zero near 65 K, not at 56 K (B-01).
- Δκzz is largely what the Wiedemann–Franz law predicts from the magnetoresistance: about −5 W/m·K estimated against −4.5 to −6 measured at 20 K (C-02, C-03).
- The Nernst angle divides an in-field value by a zero-field one (D-06).
- The first term of Fig. 3f exceeds the second by about 6, not "almost one order" (E-06).
- The two routes to αᴬ differ by 4–18 %, unremarked (E-07).
- Comparison with the uranium compound is in order of magnitude only (E-04); against YMn₆Sn₆ the margin is 5–9 times (E-05).
- α/T does not identify a band-structure change (E-09).
- Ref. [48] does not support a field-induced chemical-potential shift (B-08).
- The canted-state calculation attributed to ref. [41] is not in its preprint; the published version was not available (F-05).
- Coherent–incoherent crossover is asserted (B-09).
- Fig. 4b places FeGe at a magnetization about three times below that implied by [C-001] (F-06). Fig. 4a's ZT is about twice what the in-field inputs give (G-01).
- Drag exclusion and the calculated values could not be checked (B-10, F-01).
- The reference list is headed "Referees"; ref. [53] has no authors. Fig. 1j's Δκ is cited in the text as Fig. 1i.

## 6. References

[20], [23] and [35] support their benchmark use ([20] for Mn₃Sn only). [31] supports its background use and contains the anisotropy data that bear on the main result. [49] gives 1400 % under a different definition. [48], read as a preprint, does not support the statement attached to it. [41] was read only as a preprint. [14] and [50] were not opened; most background references were not checked.

## 7. Methods

Field reversal and symmetrization are appropriate. Gaps: tensor component and unshown inputs (Topic 1), no dimensions, thermometry uncertainty or sample count (Topic 2), untested anomalous/ordinary separation (Topic 3), unstated α inputs (Topic 4), zero-crossing ratios (Topic 5), no electronic thermal-conductivity subtraction (Topic 6), theory far from experiment (Topic 7), no data statement or supplement (Topic 8).

## 8. What would settle the open questions

1. The a-axis ρ(T,B) used, or measured, for the same batch, and α recomputed (smallest set for the record claim).
2. Publish σ(B), S(B) inputs and the script behind Figs. 3d–f.
3. Joint multiband fit; higher field.
4. ΔSzz in µV/K with thermometry uncertainty; second sample.
5. Supplementary file and a supercell calculation of the measured component.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-02: αᴬzx of 15 A/K·m | established in part |
| E-03: highest among known AFMs | established in part |
| D-05: pronounced anomalous Nernst effect | established in part |
| B-04: 10²–10⁴ % thermopower increase | established in part |
| F-02: Berry curvature from spin texture | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two transitions in resistivity | 1 | Supported | none | High |
| A-02 | Field dependence of the two transitions | 1 | Supported | none | Medium |
| B-01 | Zero crossing of Szz | 1 | Partially Supported | Minor | High |
| B-02 | Szz positive at 14 T | 1 | Supported | none | High |
| B-03 | ΔSzz peaks near 25 K | 1 | Supported | none | High |
| B-04 | Field-induced relative change of thermopower | 2 | Partially Supported | Major | High |
| B-05 | Comparison of magneto-thermopower with other materials | 2 | Contradicted | Major | High |
| B-06 | Largest magneto-power among topological AFMs | 2 | Unsupported | Major | High |
| B-07 | Change of 150 % at 5 K | 1 | Contradicted | Minor | High |
| B-08 | Chemical-potential shift as origin of the field effect | 2 | Unsupported | Minor | Medium |
| B-09 | Coherent-to-incoherent crossover | 2 | Unsupported | Minor | Medium |
| B-10 | Magnon and phonon drag excluded | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | Field suppresses κzz | 1 | Supported | none | High |
| C-02 | Δκ as a canted-AFM effect | 2 | Partially Supported | Minor | Medium |
| C-03 | Only thermal coefficients show the peak | 2 | Unsupported | Minor | Medium |
| D-01 | Nernst signal bends below Tcant | 2 | Supported | none | High |
| D-02 | Maximum Nernst signal | 2 | Supported | none | High |
| D-03 | Anomalous Nernst maximum | 2 | Contradicted | Minor | High |
| D-04 | Larger than Mn3Sn and Mn3Ge | 2 | Contradicted | Minor | High |
| D-05 | Anomalous Nernst effect | 2 | Partially Supported | Major | Medium |
| D-06 | Nernst angle of 30 % | 2 | Partially Supported | Minor | High |
| D-07 | Linear Nernst signal above Tcant | 1 | Supported | none | High |
| E-01 | Formula for the transverse thermoelectric conductivity | 2 | Contradicted | Major | High |
| E-02 | αᴬ of 15 A/K·m | 3 | Partially Supported | Major | Medium |
| E-03 | Record among antiferromagnets | 3 | Partially Supported | Major | Medium |
| E-04 | Comparable to UCo0.8Ru0.2Al | 2 | Partially Supported | Minor | Medium |
| E-05 | Orders of magnitude above other magnets | 2 | Partially Supported | Minor | Medium |
| E-06 | Which term dominates | 2 | Partially Supported | Minor | High |
| E-07 | Consistency of the α extraction | 2 | Partially Supported | Minor | Medium |
| E-08 | Role of large conductivity | 2 | Supported | none | Medium |
| E-09 | α/T and band structure | 3 | Unsupported | Minor | Medium |
| F-01 | Calculated anomalous Nernst conductivity | 2 | Cannot Evaluate | Minor | Medium |
| F-02 | Attribution to Berry curvature from spin texture | 3 | Unsupported | Critical | High |
| F-03 | Spin-flop textures not the primary cause | 2 | Supported | none | Medium |
| F-04 | Multiband models unimportant | 2 | Unsupported | Major | High |
| F-05 | Cited DFT for the canted state | 2 | Cannot Evaluate | Minor | Medium |
| F-06 | Departure from magnetization scaling | 2 | Partially Supported | Minor | Medium |
| G-01 | Transverse figure of merit | 2 | Partially Supported | Minor | Medium |
| G-02 | Promise and Fermi-level tuning | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ma et al., arXiv:2412.18824 | full text | confirmed |
| C-002 | Yi et al., arXiv:2403.09950 | full text | confirmed |
| C-003 | Wuttke et al., arXiv:1902.01647 | full text | confirmed |
| C-004 | Pan et al., YbMnBi2 (arXiv:2109.09382) | full text | confirmed |
| C-005 | Asaba et al. (arXiv:2104.09060) | full text | confirmed |
| C-006 | Ikhlas et al. (arXiv:1710.00062) | full text | confirmed |
| C-007 | Jaime et al., APL 1996 | abstract | confirmed |
| C-008 | Teng et al. (arXiv:2210.06653) | full text | confirmed |
| C-009 | Mohamed et al. (arXiv:2206.12044) | full text | confirmed |
| C-010 | Sun et al., APL 2003 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary figures S3, S9, S10, S13, S14 were not available; the journal page returned HTTP 403, so the published version and its supplement were not checked.
- Sources were read mostly as preprints; [C-007] only as an abstract; [C-010] not opened.
- Which conductivity entered the α values is not stated; the in-plane conductivity under the relevant field direction has not been measured in any source opened, so α is given as a range.
- Values read from plots carry roughly 3–10 % reading error.
- The search for antiferromagnets with larger α was not exhaustive.
