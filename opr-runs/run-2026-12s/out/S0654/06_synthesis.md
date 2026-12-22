# Review of "Signatures of Kitaev quantum spin liquid states in α−RuCl3 revealed by nitrogen-vacancy spin-noise spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.33085v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the relaxation time T1 of shallow nitrogen-vacancy (NV) centres in diamond under three α-RuCl3 flakes (8, 95 and 150 nm) from 4.3 to 250 K, and reads the results as signatures of a Kitaev quantum spin liquid. The measurements show that relaxation near the flakes becomes faster below about 100 K, and that decays under the two thick flakes split into a fast and a slow part below about 50 K. The raw curves and fitted values are shown, which is a real strength. The Kitaev interpretation does not follow. Nothing measured differs from what ordinary magnetic fluctuations in a material that orders at 7-14 K, or an unexcluded artefact, could give. Some supporting statements also go beyond the paper's own data or a cited source.

**In plain language.** A tiny defect in diamond was used to "listen" to magnetic noise from thin flakes of a material that might host an exotic magnetic state. The noise does change as the flakes are cooled. The experiment does not show that the change comes from the exotic state rather than from more ordinary causes.

## 2. What the paper establishes

- Three flakes of the stated thicknesses were measured (A-01).
- Near the flakes, T1 falls below about 100 K; in the thick flakes below 50 K this is carried by a new fast component (B-04).
- Under the 8 nm flake, T1 matches the reference above about 160 K (B-01), is roughly flat from 160 to 100 K and then falls toward 4 K (B-03).
- A higher field gives longer T1 above about 170 K and shorter T1 below about 80 K (C-01, C-02).
- Flake-2 has shorter T1 than flake-1 above 100 K (D-01).
- Below about 50 K the raw decays of both thick flakes show two well-separated time scales, not seen under the thin flake or off-flake (D-03), at two fields for flake-3 (D-08).
- The cited linear magnetic heat capacity and the cited broad bump below 50 K are reported as in the source (F-05, F-06), and no earlier low-temperature NV study of this material was found in a short search (G-01).

All raw decay curves with fitted values are in the supplement, so the fitted results can be checked.

## 3. Main problems

### 3.1 Critical

#### I-1: No observation is specific to a Kitaev spin liquid (F-08, G-03)

The title and summary rest on a decrease of T1 on cooling and its rough temperature. No frequency, distance or temperature law is derived for fractionalized excitations and compared with the data. A correlated paramagnet approaching zigzag order at 7-14 K would also show growing low-frequency fluctuations [C-003, C-005], and charge, heating and structural explanations are not excluded. A model prediction that differs between a Kitaev liquid and a conventional magnet, tested against the data, would resolve this.

### 3.2 Major

#### I-2: The magnetic origin of the decrease is not isolated (F-01, G-02)

Flake-1 shows an excess rate over the one reference spot that grows mainly below 50 K: about 0.01-0.03 ms⁻¹ at 132-160 K, 0.03 at 70-100 K and 0.21 at 5 K (from the labels of Figs. S4 and S6). Magnetic origin is the natural reading but is not separated from electric, charge or thermal effects, and non-invasiveness is not tested under 38 mW of laser light.

#### I-3: The match to the 8 meV Kitaev scale is weak (F-02)

8 meV corresponds to 93 K, but the onset is gradual, the flake-1 excess rate shows no step near that temperature, and the paper's own quoted range of exchange energies is broad [C-003, C-002].

#### I-4: The NV data are not tied to the Raman and neutron continuum (F-03)

The NV probes 0.011 meV; the continua are measured at a few to 20 meV [C-003, C-008]. The neutron continuum is reported nearly unchanged up to about 100 K [C-008]. A shared temperature does not connect them.

#### I-5: The field dependence does not measure a spectral shape (C-03)

The two fields change the probe frequency only from 2.60 to 2.09 GHz, a ratio of 1.245. A Lorentzian spectrum allows at most a rate ratio of 1.55; the total rates differ by 3.6 at 40 K. The diamond's own low-temperature relaxation depends on field [C-010] and was not measured at 27.86 mT.

#### I-6: The two-component decay is shown but its cause is not (D-06, D-07)

Charge recharging in the dark, which gives a second fast component in dense NV ensembles [C-011], is dismissed without a measurement; heating under 38 mW is not addressed. Two time scales are established; "heterogeneous magnetic noise" is one reading.

#### I-7: The dips assigned to magnetic ordering are not significant (B-05)

The points near 8 and 13 K lie about 2σ and under 1σ below their neighbours, there is no 14 K point, and a straight line fits the 4.3-18 K data acceptably (χ² of 12.7 for 9 degrees of freedom). The statement that T1 captures the magnetic transitions should be withdrawn or remeasured.

#### I-8: The 160 K coincidence does not show a magnetic origin (E-02)

One turnover temperature of one flake at one field is compared with a bulk susceptibility feature in a range where a structural transition is reported [C-005, C-009]. At 9.59 mT the same flake shows no turnover at 160 K.

#### I-9: The link of the two-component onset to a Kitaev crossover rests on temperature alone (F-07)

The summary states that the onset "closely relates" to a regime change, although pp. 6-7 call the origin unclear. The cited heat-capacity bumps [C-002, C-004] and theory [C-006, C-007] give temperatures, not a prediction of two relaxation times.

## 4. Minor and cosmetic points

- A-02: Eq. 4 places the NV resonance at zero field.
- A-03: the on-flake T1 includes a temperature-dependent diamond background; the premise needs that caveat.
- B-02: off-flake T1 falls from 8.6 ms (100 K) to 7.9 ms (50 K), contrary to "continues to increase".
- B-06, E-01: the structural transition is not separated from the other explanations.
- D-02: the cited room-temperature study found thick and thin flakes closely similar [C-001], the opposite of the use made of it; flake-3 also has longer T1 than flake-1 at 80-100 K.
- D-04: the rise and fall of the slow component is within scatter.
- D-05: flake-3 also has low η above 200 K, so low η alone does not mark a low-temperature change.
- F-04: a Fano shape does not imply metallicity here; the cited study attributes it to a magnetic continuum [C-003].
- Editorial: flake-3's field appears as 27.66 and 22.66 mT; the susceptibility figure is cited as Fig. 3b and the flake-3 η inset as Fig. 3a; Note S1 refers to a non-existent Fig. S14; labels appear mistyped in Figs. S6 (175.7 K), S7 (4.3 K) and S11 (15 K).

## 6. References

Ref. 43 reports the opposite of the thickness statement it is cited for. Ref. 23 supports the linear heat capacity and, in a figure caption, the bump below 50 K. Ref. 27 supports the continuum, not a metallic reading of the Fano lines. Refs. 13 and 52 support their use; 7, 14, 26 and 64 support a narrower statement; 65 supports the crossover, not the paper's numerical factor. Refs. 22, 54-58 and 63 were not opened. The paper does not compare with 35Cl NMR relaxation on the same material [C-012].

## 7. Methods

Sound: AFM thickness, differential readout, all raw decays and fitted values shown. Gaps: one reference spot at one field; no rate subtraction; fit model switched at 50 K without amplitudes; no charge, power or temperature checks; one flake per thickness; no forward model; data only on request.

## 8. What would settle the open questions

1. (Critical) A quantitative prediction of T1 against temperature, field or depth for a Kitaev liquid and for a conventional magnet, compared with the data.
2. Off-flake sweeps at every field and near every flake; a non-magnetic control flake.
3. Laser-power series, charge-state traces and ODMR thermometry under a thick flake at 5-10 K.
4. One two-component fit model for all temperatures with amplitudes and delays down to about 1 µs.
5. Several flakes per thickness with contact mapped.
6. Dense, repeated sweeps from 4 to 18 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: pronounced T1 decrease below 100 K near the flakes | established |
| D-03: bi-exponential decay in thick flakes below 50 K | established |
| D-07: increasingly heterogeneous magnetic noise | established in part |
| F-01: enhanced GHz magnetic fluctuations | established in part |
| F-02: scale consistent with ~8 meV Kitaev interaction | established in part |
| F-08: consistent with fractionalized excitations | not established |
| G-02: NV as local non-invasive probe of spin dynamics | established in part |
| G-03: signatures of Kitaev spin-liquid states revealed | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | flake thicknesses | 1 | Supported | none | High |
| A-02 | zero-field resonance in Eq. 4 | 1 | Contradicted | Minor | High |
| A-03 | T1(T) set by flake spectrum | 2 | Partially Supported | Minor | High |
| B-01 | background above 160 K | 1 | Supported | none | Medium |
| B-02 | off-flake T1 keeps rising | 1 | Contradicted | Minor | High |
| B-03 | flake-1 plateau then decrease | 2 | Supported | none | High |
| B-04 | pronounced decrease near flakes | 2 | Supported | none | Medium |
| B-05 | dips at 14 and 7 K | 2 | Unsupported | Major | High |
| B-06 | structural transition adds noise | 2 | Partially Supported | Minor | Medium |
| C-01 | field dependence above 100 K | 1 | Supported | none | High |
| C-02 | curves separate below 100 K | 2 | Supported | none | High |
| C-03 | more low-frequency weight | 2 | Unsupported | Major | Medium |
| D-01 | flake-2 shorter than flake-1 | 1 | Supported | none | High |
| D-02 | thicker flake, more noise | 2 | Contradicted | Minor | High |
| D-03 | bi-exponential decay | 2 | Supported | none | High |
| D-04 | fast and slow trends | 2 | Partially Supported | Minor | High |
| D-05 | η means broadening | 2 | Partially Supported | Minor | High |
| D-06 | artefacts unlikely | 2 | Unsupported | Major | Medium |
| D-07 | heterogeneous magnetic noise | 2 | Partially Supported | Major | Medium |
| D-08 | same at 9.59 mT | 1 | Supported | none | High |
| E-01 | susceptibility departure | 1 | Partially Supported | Minor | Medium |
| E-02 | intrinsic magnetic origin | 2 | Unsupported | Major | Medium |
| F-01 | enhanced GHz fluctuations | 2 | Partially Supported | Major | Medium |
| F-02 | Kitaev energy scale | 2 | Partially Supported | Major | Medium |
| F-03 | extension of meV continuum | 3 | Unsupported | Major | Medium |
| F-04 | Fano means metallicity | 1 | Partially Supported | Minor | Medium |
| F-05 | linear heat capacity | 1 | Supported | none | High |
| F-06 | cited bump below 50 K | 1 | Supported | none | Medium |
| F-07 | link to regime change | 3 | Unsupported | Major | Medium |
| F-08 | fractionalized excitations | 3 | Unsupported | Critical | Medium |
| G-01 | gap in prior work | 1 | Supported | none | Low |
| G-02 | local non-invasive probe | 2 | Partially Supported | Major | Medium |
| G-03 | Kitaev signatures revealed | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kumar et al., Nano Lett. 2024 | full_text | confirmed |
| C-002 | Do et al., Nat. Phys. 2017 (arXiv version) | full_text | corrected |
| C-003 | Sandilands et al., PRL 2015 (arXiv version) | full_text | confirmed |
| C-004 | Widmann et al., PRB 2019 | full_text | confirmed |
| C-005 | Kubota et al., PRB 2015 | full_text | confirmed |
| C-006 | Nasu et al., PRB 2015 | full_text | corrected |
| C-007 | Yoshitake et al., PRL 2016 | full_text | confirmed |
| C-008 | Banerjee et al., Science 2017 (arXiv version) | full_text | confirmed |
| C-009 | Glamazda et al., PRB 2017 | full_text | confirmed |
| C-010 | Jarmola et al., PRL 2012 | full_text | confirmed |
| C-011 | Giri et al., PRB 2018 (arXiv version) | full_text | confirmed |
| C-012 | Baek et al., NMR (arXiv version) | full_text | confirmed |
| C-013 to C-019 | Paper refs 22, 54, 55, 56, 57, 58, 63 | metadata | unverified |

## Appendix C: Limits of this review

- Preprint versions were read for several sources; for some, only the passages relevant to the statement, not the whole text.
- Refs. 22, 54-58, 63 and most background references were not opened beyond the record check, which is why verification is "partial".
- No raw data files; values are read from labels printed in the figures and from plots.
- Record lookups for refs. 31 and 55 failed in Phase 1.
- The dipolar estimate and the frequency-ratio bound are order-of-magnitude checks with the assumptions stated.
- The ad hoc items on dipolar scaling and sample heating rest on unverified judgement.
