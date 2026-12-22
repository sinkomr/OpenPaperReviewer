# Review of "Magnetoelastic coupling in Triple-layer Ferromagnetic Sr4Ru3O10"

| | |
|---|---|
| Paper | arXiv:2611.35219v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines X-ray and neutron diffraction with magnetization on Sr4Ru3O10. It holds up on the basic structure (space group Bbem, very different RuO6 rotations on the two sites, elongated outer and slightly flattened inner octahedra) and on excluding large in-plane or antiferromagnetic moments at 60 K. The two features that make up its magnetoelastic picture are indicated but not established: an enhanced inner-octahedron distortion in the intermediate phase, and an inner-moment canting present there but absent at low temperature. The main reason is that the paper's own data do not corroborate them: the 90 K X-ray refinement shows no Ru1-O1 splitting, and the in-plane-sensitive (0,0,2) intensity is larger at 10 K than at 60 K. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The study maps how the atoms and tiny magnets are arranged in a layered ruthenium oxide. The basic arrangement is convincing. The idea that the magnets tip slightly in a middle temperature range, and straighten out when colder, is not yet shown by the measurements presented.

## 2. What the paper establishes

- Phase purity and sample quality within stated limits (A-01, A-02, A-05).
- Bbem describes the crystals within the data's sensitivity (B-01).
- Inner rotation much larger than outer; outer rotation grows on cooling (B-02).
- Outer octahedra elongated, inner slightly flattened, seen by both X-rays and neutrons (B-07).
- The volume rises slightly on cooling at low temperature (B-05).
- In narrower form: powder neutrons indicate a larger Ru1-O1 splitting at 35-85 K (B-08), and the intermediate phase differs only slightly from the low-temperature one, with mainly c-axis moments (D-03).
- c is the easy axis at all temperatures below TC (C-03); the double metamagnetic feature also appears for a twin-equivalent field direction (C-01).
- The outer-layer antiferromagnetic model fits these data far worse (D-04), and there is no large (0,0,2) change between 110 and 60 K (D-06). Both proposed earlier models combine two representations (D-09).

Several rival magnetic models were fitted, and the (0,0,2) temperature dependence was measured with good statistics on more than one instrument.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The enhanced inner-octahedron distortion is indicated, not established (B-08, B-09)

Powder neutron data give a Ru1-O1 splitting of about 0.04-0.05 A at 35-85 K against 0.015-0.020 A at 1.5, 110 and 250 K (Fig. 7b; 0.032 A at 300 K). The single-crystal X-ray refinement at 90 K (Table I) gives -0.0015 +- 0.004 A, about 3.5 sigma from the powder value at 85 K if errors are independent. The probes may differ by an offset (they also differ at 250 K), and X-rays see oxygen less well, so this does not refute the enhancement; it leaves it uncorroborated. The significance of the temperature dependence within the powder data depends on the correlation between O1 x and y, which is not reported: about 2 sigma from independent Table I errors, much more from the Fig. 7b bars. At 1.5 K the splitting returns to its paramagnetic powder value rather than clearly to zero (B-09). Single-crystal refinements at 60 K and base temperature would decide.

#### I-2: A canting that disappears at low temperature is not shown (D-03)

Only in-plane moments give magnetic (0,0,2) intensity. Fig. 11b shows it rising monotonically: about 1.015 (60 K) and 1.028 (10 K) relative to 110 K on IN12, and 1.018 and 1.025 on Zebra. If the excess is magnetic, the in-plane moment at 10 K is at least as large as at 60 K, contrary to the claim. The paper notes that extinction can change with canting-induced domains (Sec. III D, [108]); that does not explain the higher value at 10 K, but it means (0,0,2) alone cannot decide. If the excess is instead non-magnetic, it cannot support canting at 60 K either. Earlier studies [C-001, C-002] found a maximum near 50-60 K and a fall below; these data do not. What stands is that the two phases differ only slightly. A 2 K single-crystal magnetic refinement with free in-plane components would decide.

#### I-3: The low-temperature and intermediate structures are less constrained than stated (D-01, D-02, E-05)

c-axis ferromagnetism dominates, but no in-plane component was tested at low temperature (D-01). At 60 K a small Ru1 canting fits (+1.9 % predicted on (0,0,2), +1.5 +- 0.4 % seen), yet Rwp 7.1 % against 7.8 % for equal canting of both sites comes with no reflection or parameter counts (D-02). Excluding large in-plane models is a real result; the replacement picture is not settled (E-05).

#### I-4: The magnetoelastic mechanism is a reading, not a demonstration (E-01, E-02, E-04, B-10)

No orbital occupation or anisotropy is measured or calculated (E-01, E-04). The inner flattening is below 1 %. Its decrease below T* rests on an O3 position change of about 2 sigma, and the implied bond change (0.45 %) is far larger than the c-axis change (0.033 %) said to cause it (B-10, E-02).

## 4. Minor and cosmetic points

- The quoted volume contraction is wrong (B-06): Table I gives (868.70-865.20)/868.70 = 40 x 10^-4 between 250 and 1.5 K, not 12 x 10^-4, which reverses the contrast with 20-21 x 10^-4 in related ruthenates. The invar-like effect rests on the low-temperature upturn and is unaffected.
- Higher low-temperature symmetry does not forbid a continuous change at T*, and a change of symmetry is not a crossover (D-10).
- No T^2 analysis behind the Fermi-liquid statement (A-03); the in-plane resistivity does not visibly show a larger kink at T* (A-04).
- M(T) sharpness does not show a discontinuous transition at TC (A-06).
- c-axis negative expansion is attributed to rotation by analogy (B-03); only dc/dT shows a clear feature (B-04).
- Band-structure origin of the metamagnetic splitting is asserted (C-02); a transition is not excluded by M(H) alone (C-04).
- Fig. 10b moments at the kink differ by 20-45 %; "only little" holds only relative to the tenfold difference in kink field (C-05).
- [61] states no 45 deg tilt; its model is a common canting angle (D-05).
- Extinction as the source of earlier results is untested (D-07).
- Powder and single-crystal moments at 60 K differ (0.96(11) against 1.30(10) muB on Ru1, 2.3 sigma) although called good agreement (D-08).
- Rotation as cause of flattening is asserted (E-03).
- Table I: PND Sr z values coincide with apical O positions; SCN angle errors are about 100 times too small; the Sec. III A room-temperature lattice parameters disagree with Table I (methods Topic 2).
- Fig. 11 caption and legend disagree on instruments; Zebra wavelength 2.305 against 2.315 A (methods Topic 4).
- The Ru1+ form factor is used for Ru4+ without an estimate of the effect (methods Topic 3).
- Ref. [33] title reads "Sr3RuO7". A 2006 neutron preprint reporting an ab-plane easy axis [C-003] is not discussed.

## 6. References

[61] supports a tilted ferromagnet and a 17 % (0,0,2) rise, not a 45 deg tilt. [62] (preprint read) supports the model described; its rise is about 14 %. Other references were checked at most for their records.

## 7. Methods

Samples and purity: sound. Nuclear refinements: rotations recompute correctly, but Table I and Fig. 7 have coordinate and uncertainty questions, and X-ray and powder disagree on the splitting. Magnetic refinement: rival models well covered, counts and significance missing, only 60 K tested [C-004, C-005 unverified benchmarks]. Intensities: good statistics, but the (0,0,2) trend conflicts with the interpretation. Magnetization: adequate, without hysteresis data. Availability: the Zenodo record could not be reached.

## 8. What would settle the open questions

No finding is Critical. Most decisive for the Major findings: (1) single-crystal nuclear refinements at 60 K and 2 K with propagated bond-length errors; (2) a single-crystal magnetic refinement at 2 K with free in-plane components, compared with 60 K.

Then: reflection and parameter counts with a significance test for the canted models; corrected Table I and volume ratio; (0,0,2) on a second crystal or wavelength for extinction; a DFT+SOC or spectroscopic test of the orbital argument; up and down field sweeps at intermediate temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: space group Bbem | established |
| B-02: distinct, T-dependent rotations | established |
| B-07: outer elongated, inner flattened | established |
| B-08: enhanced inner deformation in intermediate phase | established in part |
| B-09: distortions nearly vanish at low T | established in part |
| D-01: low-T ferromagnetism along c | established in part |
| D-02: 16 deg canting of inner moments | established in part |
| D-03: intermediate differs only by canting | established in part |
| E-01: shapes determine anisotropy | established in part |
| E-05: controversy clarified | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | impurity below 2 % | 1 | Supported |  | Medium |
| A-02 | RRR 25 | 1 | Supported |  | High |
| A-03 | T^2 resistivity | 1 | Unsupported | Minor | High |
| A-04 | larger kink at T* | 1 | Unsupported | Minor | Medium |
| A-05 | no SrRuO3 | 1 | Supported |  | High |
| A-06 | jump at TC | 2 | Unsupported | Minor | Medium |
| B-01 | Bbem | 2 | Supported |  | Medium |
| B-02 | rotation angles | 2 | Supported |  | High |
| B-03 | cause of c NTE | 2 | Partially Supported | Minor | Medium |
| B-04 | derivative anomalies | 2 | Partially Supported | Minor | Medium |
| B-05 | negative volume expansion | 2 | Supported |  | Medium |
| B-06 | dV/V 12e-4 | 2 | Contradicted | Minor | High |
| B-07 | octahedral shapes | 2 | Supported |  | High |
| B-08 | enhanced inner deformation | 2 | Partially Supported | Major | Medium |
| B-09 | distortions vanish at low T | 2 | Partially Supported | Major | Medium |
| B-10 | flattening decreases | 2 | Partially Supported | Major | High |
| C-01 | splitting intrinsic | 2 | Supported |  | Medium |
| C-02 | band origin | 2 | Unsupported | Minor | Medium |
| C-03 | c easy axis | 1 | Supported |  | High |
| C-04 | kinks not a transition | 2 | Partially Supported | Minor | Medium |
| C-05 | similar kink moment | 1 | Partially Supported | Minor | Medium |
| D-01 | low-T c-axis FM | 1 | Partially Supported | Major | Medium |
| D-02 | 16 deg Ru1 canting | 2 | Partially Supported | Major | Medium |
| D-03 | phases differ only by canting | 2 | Partially Supported | Major | Medium |
| D-04 | AF model rejected | 2 | Supported |  | High |
| D-05 | 45 deg model of [61] | 1 | Partially Supported | Minor | Medium |
| D-06 | no strong (0,0,2) effect | 2 | Supported |  | High |
| D-07 | extinction explanation | 2 | Unsupported | Minor | Medium |
| D-08 | moments agree | 1 | Partially Supported | Minor | Medium |
| D-09 | no continuous PM transition | 2 | Supported |  | Medium |
| D-10 | no continuous low-T transition | 2 | Unsupported | Minor | High |
| E-01 | shape sets anisotropy | 2 | Partially Supported | Major | Medium |
| E-02 | anisotropy grows along c | 2 | Unsupported | Major | Medium |
| E-03 | rotation flattens | 2 | Unsupported | Minor | Medium |
| E-04 | phase diagrams explained | 2 | Unsupported | Major | Medium |
| E-05 | controversy clarified | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhu et al. 2018 | full_text | confirmed |
| C-002 | Capogna et al. 2020 (preprint) | full_text | confirmed |
| C-003 | Bao et al. 2006 | full_text | confirmed |
| C-004 | Hamilton 1965 | metadata | unverified |
| C-005 | McCusker et al. 1999 | metadata | unverified |

## Appendix C: Limits of this review

- zenodo.org was not reachable, so no raw data or code were examined and no refinement was repeated.
- References other than [61], [62] were not opened, including [34], [47], [55], [100] and the Ca2RuO4 works.
- Plot values are read by eye with the stated uncertainties.
- Error propagation on bond lengths ignores parameter correlations, which may be large for O1 x and y, and assumes the 60 K errors also apply at 85 K.
- Structure factors computed here neglect displacement factors and extinction.
