# Review of "Spontaneous topological diode effect induced by non-coplanar antiferromagnetic order"

| | |
|---|---|
| Paper | arXiv:2610.37003v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a second-harmonic longitudinal signal along [001] in a CoTa3S6 lamella at zero field, and attributes it to a non-reciprocal ("diode") response of the non-coplanar antiferromagnetic order that needs no spin-orbit coupling (SOC). The measurement holds up well: the signal is clear, linear in current, reverses with the antiferromagnetic domain, does not follow the magnetization and is strongly suppressed above the non-coplanar transition, and symmetry allows it. Three headline statements go further than the evidence. The non-relativistic origin of the *measured* signal rests on band dispersions along one line, with no transport coefficient calculated. "Larger than typical ferromagnets" rests on two chiral magnets whose numbers could not be checked, while other work reaches comparable or larger values. "Efficient" readout has no figure of merit. No finding is Critical.

**In plain language.** In this magnetic material, electricity flows very slightly more easily one way than the other, even with no magnet applied, and the preferred direction flips when the hidden magnetic pattern flips. That observation looks solid. The explanation for how large it is, and why, is less firmly shown. The effect is tiny, about two parts in a hundred thousand.

## 2. What the paper establishes

- A domain-odd, zero-field second-harmonic signal of about 2 nΩ cm along [001], linear in current density up to about 1.7e7 A/m² (B-04, B-05, B-07, B-09).
- It is set by the antiferromagnetic order, not the magnetization: it stays flat at 10 K while M changes about twentyfold (C-04).
- The derived γ/ρ0 recomputes from the plotted values (C-01).
- Magnetic point group 32' allows σzzz, and the collinear phase forbids it (C-05, A-07).
- DFT for the assumed all-in-all-out order gives kz-asymmetric bands without SOC (D-01).
- No earlier verification of the SOC-free non-coplanar version was found in a limited search (E-02).
- Background statements A-01, A-02, A-04, A-06, B-01 and B-03 stand.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The SOC-free ("topological") character of the observed effect is inferred, not demonstrated (D-03, E-01)

The only mechanism-specific evidence is Fig. 4: band energies along Ā-Γ-A with and without SOC. No nonlinear conductivity is calculated, so neither the size, the sign nor the temperature dependence of the measured signal is compared with theory. The experiment cannot switch SOC off, and CoTa3S6 contains Ta. SOC changes the bands visibly:

![DFT bands without and with spin-orbit coupling](figures/fig4bc_soc.png)

*Compare the window between about 0.1 and 0.18 eV (empty without SOC, occupied with it) and the crossings near 0 eV. From Fig. 4B,C of Khanh et al., arXiv:2610.37003v1; cropped.*

The asymmetry survives SOC, so the calculation does show that SOC is not *required* for band asymmetry. The narrower established statement is a zero-field diode effect of the non-coplanar phase, consistent with the predicted topological effect. Calculating σzzz with and without SOC and comparing with experiment would settle it.

#### I-2: "Larger than typical ferromagnets" is not shown (C-03)

The comparison uses two chiral helimagnets (1.5e-15 and 1.8e-13 m²/A) against 3.1e-12. Neither number could be confirmed (C-02). Converting the values of the paper's ref. [25] [C-004] gives about 4e-11 m²/A in a topological-insulator heterostructure at 0.7 T (reviewer's conversion). The source of one benchmark quotes 1e-12 to 3e-12 m²/TA for CrNb3S6 and MnSi [C-006]; these are maxima per tesla, partly from near or above the ordering temperature, so they are indicative only. The zero-field antiferromagnet of ref. [37] gives about 4e-12 m²/A (reviewer's estimate from its figure, about ±30 %) [C-003]. None of these is a like-for-like bulk ferromagnet at the same temperature, so the claim is narrowed, not refuted: the value exceeds the two quoted ones, if they are right. A table on a stated normalization (γ/ρ0, and σ(2) = γ/ρ³) would resolve it.

#### I-3: "Efficient" electrical readout has no support beyond readability (E-03)

The domain sign is readable. The signal ratio ρ2ω/ρ1ω is 1.7e-5, about 2 nV for an estimated 10 µm probe spacing. No signal-to-noise per time or power, and no comparison with the spontaneous Hall readout of the same domains, is given. The claim stands as "a second electrical readout of the domain sign".

## 4. Minor and cosmetic points

- A-03: refs. [25, 26] are cited for *zero-field* ferromagnet diode effects in "several" systems. The Ta|Co sweep in [26] persists to zero field [C-005]; [25] is near zero at 0 T [C-004]; both read as preprints.
- B-02: anti-symmetrization does not remove heating voltages that reverse with the domain. Symmetry excludes an order-odd Seebeck voltage along z in an ideal crystal, but not a transverse anomalous Nernst voltage picked up by offset contacts. At the estimated dissipation (about 2e-8 W) this would need a coefficient of at least about 0.1 to 10 µV/K, which limits but does not exclude it; raw data and a thermal check are not shown.
- B-06: at 8 K |ρ2ω| falls from about 3.0 to 2.3 nΩ cm between low field and 7 T, so "almost constant" holds at 10 K, not at all temperatures.
- B-08: Fig. 3D draws TN1 near 35 K (text: 38 K); the 25 K and 40 K points are about 2 to 3 error bars from zero; bars are undefined.
- C-02: benchmark values need their derivation.
- D-02: SOC changes are not "minor" on a 0.1 eV scale.
- D-04, E-04: hedged suggestions (enhancement due to SOC-free origin; SOC-free writing) with no supporting calculation or data.
- A-05 (cosmetic): "2H-NbS2" should read 2H-TaS2.
- Reference list (bibliographic records only): [25] year 2016, not 2019 [C-004], and it has an erratum [C-012, not read]; [41] 1996, not 1997 [C-015]; [42] page 17953, not 17593 [C-016]; [5] first page 212 [C-014]; [24] carries a published correction [C-013, not read].
- Fig. 3B curves are offset vertically without saying so; j0 is not given for Figs. 2 and 3B-D.

## 6. References

Refs. [9], [15], [28] and [37] support their use (preprint versions). For the zero-field statement, [26] supports it in part and [25] does not (preprint versions). The specific numbers taken from [33] and [34] could not be checked; [34] was read only as an abstract.

## 7. Methods

Sound: second-harmonic lock-in with current-linearity and temperature selectivity; a stated symmetrization procedure; DFT with and without SOC. Gaps: one device as far as stated; no raw traces; no frequency, contact-pair, orthogonal-current or thermal control in the main text; undefined error bars; no transport calculation; data on request only.

## 8. What would settle the open questions

1. Calculated σzzz (with the scattering model stated) with and without SOC, against measured γ/ρ0 and its temperature dependence. This addresses I-1.
2. A like-for-like benchmark table with derivations. This addresses I-2.
3. A second device; frequency, contact-pair and orthogonal-current controls; raw loops; a bound on the order-odd Nernst voltage.
4. Readout signal-to-noise against Hall readout (I-3).

There are no Critical findings; items 1 and 2 are the smallest set that resolves I-1 and I-2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: observation of the spontaneous topological diode effect | established in part |
| B-04: zero-field non-reciprocal transport along [001] | established |
| C-03: larger than typical ferromagnets | established in part |
| C-04: governed by the antiferromagnetic order, not magnetization | established |
| D-01: DFT band asymmetry without SOC | established |
| D-03: non-relativistic origin of the observed response | established in part |
| E-02: not previously verified in real materials | established |
| E-03: efficient electrical readout | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Conventional non-reciprocity needs SOC and scales with B or M | 1 | Supported | none | Medium |
| A-02 | Theory predicts an SOC-free diode effect | 1 | Supported | none | High |
| A-03 | Zero-field diode effect in ferromagnets: cited sources | 1 | Partially Supported | Minor | Medium |
| A-04 | Collinear and coplanar order need SOC for band asymmetry | 1 | Supported | none | High |
| A-05 | Host layer named as NbS2 | 1 | Contradicted | Cosmetic | High |
| A-06 | Transition temperatures | 1 | Supported | none | Medium |
| A-07 | Fictitious field along [001] and the expected diode direction | 1 | Supported | none | High |
| B-01 | Spontaneous magnetization | 1 | Supported | none | High |
| B-02 | Anti-symmetrization removes misalignment and heating | 2 | Partially Supported | Minor | Medium |
| B-03 | Flat linear resistivity | 1 | Supported | none | High |
| B-04 | Zero-field non-reciprocity along [001] | 2 | Supported | none | Medium |
| B-05 | Field switching follows the magnetization | 2 | Supported | none | High |
| B-06 | Field independence | 1 | Partially Supported | Minor | High |
| B-07 | Linearity in current density | 1 | Supported | none | High |
| B-08 | Signal only in the non-coplanar phase | 2 | Partially Supported | Minor | Medium |
| B-09 | Monotonic growth on cooling | 1 | Supported | none | High |
| C-01 | Value of γ/ρ0 | 2 | Supported | none | High |
| C-02 | Benchmark values for two chiral magnets | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Larger than typical ferromagnets | 3 | Partially Supported | Major | Medium |
| C-04 | Order parameter, not magnetization | 2 | Supported | none | High |
| C-05 | Symmetry allows σzzz in 32' and forbids it in Phase III | 1 | Supported | none | High |
| D-01 | DFT band asymmetry without SOC | 2 | Supported | none | Medium |
| D-02 | SOC changes only slightly | 2 | Partially Supported | Minor | Medium |
| D-03 | Non-relativistic origin of the measured signal | 3 | Partially Supported | Major | Medium |
| D-04 | SOC-free nature explains the enhancement | 2 | Unsupported | Minor | High |
| E-01 | Observation of the spontaneous topological diode effect | 3 | Partially Supported | Major | Medium |
| E-02 | Not previously verified experimentally | 2 | Supported | none | Low |
| E-03 | Efficient electrical readout | 2 | Partially Supported | Major | Medium |
| E-04 | SOC-free electrical writing | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [15] H. Takagi et al. | full_text | confirmed |
| C-002 | [16] P. Park et al. | full_text | confirmed |
| C-003 | [37] K. Sudo et al. | full_text | confirmed |
| C-004 | [25] K. Yasuda et al. | full_text | confirmed |
| C-005 | [26] C. O. Avci et al. | full_text | corrected |
| C-006 | [33] D. Nakamura et al. | full_text | confirmed |
| C-007 | [34] R. Aoki et al. | abstract | confirmed |
| C-008 | [28] S. Hayami et al. | full_text | confirmed |
| C-009 | [9] H. Watanabe et al. | full_text | confirmed |
| C-010 | [36] A. Gao et al. | full_text | confirmed |
| C-011 | [27] H. Zhu et al. | full_text | confirmed |
| C-012 | [25] erratum, PRL 122, 159903 | metadata | unverified |
| C-013 | [24] correction, PNAS (2025) | metadata | unverified |
| C-014 | [5] S. Nakatsuji et al. | metadata | unverified |
| C-015 | [41] J. P. Perdew et al. | metadata | unverified |
| C-016 | [42] P. E. Blöchl | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material was not available (no arXiv ancillary files), so current-dependence details, transition data and Phase II were not checked.
- All sources read in full were arXiv versions; published versions were not opened. Several were read in searched passages only. The erratum to [25] and the correction to [24] were not read.
- [34] was read as an abstract only.
- The errata and the reference-list corrections rest on bibliographic records [C-012 to C-016].
- In verification, several supporting quotations were checked by searching the text copy, not by rereading the source.
- The benchmark estimates in C-03 are the reviewer's conversions and figure readings, with stated assumptions.
- The heating estimate assumes a thermal conductance range that was not measured.
- No experimental data or code were available; values were read from figures.
- The prior-work search was two web queries.
- Model and effort are as reported by the session.
