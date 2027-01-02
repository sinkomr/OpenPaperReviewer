# Review of "Experimental Framework for Characterizing Magneto-mechanical Coupling in Magnetorheological Elastomers"

| | |
|---|---|
| Paper | arXiv:2612.08377v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a compression rig with permanent magnets behind shimmed platens, and a way to assemble a fixed-magnet-gap load curve from runs with different shim stacks. The shim idea is sound and cheap, and the raw load curves do change with magnet gap and, in one run each, with specimen position. The quantitative layer does not hold together: the stress plot (Fig. 5d) sits about 3 N below the loads in Figs. 3–4 for the magnetic cases; the tabulated C1 and C2 overpredict the mechanical curve 2.7–2.9 times; one row of C3, C4 has the wrong sign; and no magnetic field value or pull-force curve is reported. The most important single point is that Table 1 does not reproduce the data it is said to fit.

**In plain language.** The authors built a way to squeeze a magnetic rubber cylinder between magnets and record the force. The force does change when the magnets are arranged differently. The graphs disagree with each other and with the table of fitted numbers, and key measurements are not shown. Those need fixing before anyone uses the numbers.

## 2. What the paper establishes

- Shim stacks above and below the specimen set the magnet gap and the specimen's position independently of the actuator program (F-02, C-01, C-02).
- Field-free curing is an appropriate route to a nominally isotropic specimen (A-03).
- The force contributions are coupled and not simply additive (F-04).
- The raw curves of Figs. 3–4 show load ordered by magnet gap, with a closing gap giving the largest load, and a lower load for the offset specimen; these stand in the narrower forms given under D-04, D-05 and F-01.
- Good practice shown: one silicone batch, preconditioning, a calibrated load cell, non-ferrous hardware, and columns keeping the load cell away from the magnets.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Table 1 does not reproduce the data (E-03, E-04, E-05, E-08)

With Eq. 1, the tabulated c1 = 2.83e−2 and c2 = 7.22e−3 give −0.148 N/mm² at λ = 0.70, against −0.055 in Fig. 5d (ratio 2.7–2.9 over λ = 0.6–0.7). A refit to the mechanical loads gives c1 ≈ 0.017, c2 ≈ −0.002. The increasing-field row gives tensile magnetic stress for any H, while the data show added compression. No H, units or fit curves are given. The statement that parameters are strongly sensitive to position, and the conclusion drawn from it that one configuration cannot characterise the material, therefore survive only as "the measured curves differ". Resolution: a corrected table, H, fit overlays and covariances.

![Fig. 5d with run c loads and Eq. 1 with the tabulated C1, C2 overlaid](figures/fig5d_overlay.png)

*What to look at: the blue line should lie on the grey curve, and the red circles on the yellow one. From Fig. 5d of Mitalski et al., arXiv:2612.08377v1, CC BY 4.0; cropped, with the red circles, blue line and two caption lines added.*

#### I-2: The two sets of figures disagree (D-02, D-03)

Run c in Fig. 5d is lower in magnitude than the same run in Figs. 3–4 by 2.8–3.3 N at all strains, while the mechanical curve matches. The quoted 10% and 20% increases follow Fig. 5d; Figs. 3–4 give about 17% and 33%, and about 68% instead of 60% for the closing gap. The paper does not say which is right.

#### I-3: The magnetic force correction is not shown, and cannot isolate the material (B-01, B-03, B-04)

No field value and no pull-force curve appears. Under stated assumptions the empty-gap attraction between these magnets is about 21 N at a 30 mm gap and 44 N at 19.8 mm (05_methods.md, Topic 2; the paper gives neither Br nor polarity), comparable to the specimen load. A lower load cell also reads the upper magnet's pull on the specimen (F_cell = N_top − P_t − T), so subtracting the empty-gap term does not leave the material response. The paper itself says the contributions are not linearly separable.

#### I-4: Effects rest on one run per case (D-04, D-05, F-01, F-03)

One specimen, one run per configuration, no scatter. The position effect (11–12% at 40%) is between two runs with equal total shim thickness, so a baseline error cancels, and a second pair at 2.5 mm offset shows the same sign (about 9%), both in its favour; repeatability and position-dependent body forces are not excluded. The stiffening with a closing gap depends on the unshown baseline. The data do not separate "material stiffening" from magnet-circuit forces.

#### I-5: The constant-field reconstruction is not validated (C-03)

Each curve is three points joined by an unstated interpolation, assuming the force does not depend on history, although the introduction describes field-history memory. No fixed-gap run is compared with it.

## 4. Minor and cosmetic points

- A-01: the micrographs show many particles below the stated 3–5 µm.
- A-02, A-04, B-02: VSM uniformity, validation against a commercial machine and FEMM agreement are asserted without data.
- A-05: no evidence on rate dependence. A-06: taring cannot keep magnet forces out of later readings.
- D-01: Fig. 5d starts near −0.011 N/mm², not −0.02. D-06: the stated mechanism does not give the observed sign by itself. D-07: repeatability not shown.
- E-01: Eq. 1 is attributed to Dorfmann and Ogden but none of the cited items is their magnetoelasticity work. E-02: the applied field is not the field in the specimen. E-06: the offset runs from 0 to 5 mm. E-07: identifiability asserted.
- F-05: only the abstract of the cited source for field-history memory could be read; it concerns hard-magnetic particles and does not mention the effect. F-06: the reported data are not yet usable for calibration.
- Cosmetic: the Fig. 5 caption does not describe panels (c) and (d); "Contatus LLC" and "Conatus LLC" both appear.

## 6. References

The reference list needs checking entry by entry. Of the entries with DOIs that were looked up, several DOIs do not resolve ([12], [15], [17], [18], [20], [21], [24]) and others resolve to unrelated articles ([13], [16], [22], [29]). Probable correct records exist for [12], [13], [15], [16], [17], [18], [21], [24] and [29] (01_checklist_and_references.md); for [13], [16], [17] and [24] only the record was checked (unverified). No matching article was found for [20] or [22]. These are errors of record; none changes a measured result. [19] was read only as an abstract and [23] could not be opened beyond its record.

## 7. Methods

Field characterisation and pull-force subtraction are described but not reported. The shim geometry is exact. The reconstruction is unvalidated. The calibration is inconsistent with the plotted data. Figs. 3–4 and 5d disagree for the magnetic cases. There is no replication, and data are available on request only.

## 8. What would settle the open questions

1. Release the raw and corrected loads and the fitting script; correct Table 1 and reconcile Fig. 5d with Figs. 3–4 (settles I-1 and I-2).
2. Report B(z, gap) and the empty-gap force curve with repeatability, and run the 0% specimen through the same processing as a null (I-3).
3. Repeat each configuration on at least three specimens; add an upward offset (I-4).
4. Run one fixed-gap compression and overlay it on the reconstruction (I-5).
5. A coupled finite-element model giving body forces on the specimen for centred and offset positions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: field variations significantly influence the measured behaviour | established in part |
| F-02: spacing and position varied under identical mechanical loading | established |
| B-04: system effects separated from material response | established in part |
| C-03: constant-field behaviour reconstructed | established in part |
| D-04: 5 mm offset lowers stress about 10% | established in part |
| D-05: increasing field raises stress about 60% | established in part |
| E-05: strong sensitivity of fitted parameters to position | established in part |
| E-08: one configuration cannot characterise the material | established in part |
| F-03: circuit forces and gradients strongly influence the load | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | particles 3–5 µm | 1 | Contradicted | Minor | High |
| A-02 | VSM uniformity | 2 | Unsupported | Minor | High |
| A-03 | field-free cure, isotropy | 1 | Supported | none | Medium |
| A-04 | validation against commercial UTS | 1 | Unsupported | Minor | High |
| A-05 | rate effects negligible | 1 | Partially Supported | Minor | Medium |
| A-06 | tare excludes magnet forces | 1 | Partially Supported | Minor | High |
| B-01 | applied field from spacing | 2 | Unsupported | Major | High |
| B-02 | FEMM validated | 2 | Unsupported | Minor | High |
| B-03 | baseline pull-force estimated | 2 | Unsupported | Major | Medium |
| B-04 | system effects separated | 2 | Partially Supported | Major | High |
| C-01 | spacing from geometry | 1 | Supported | none | High |
| C-02 | equal shims keep centring | 1 | Supported | none | High |
| C-03 | constant-field reconstruction | 2 | Partially Supported | Major | High |
| D-01 | start at −0.02 | 1 | Contradicted | Minor | High |
| D-02 | −0.11 at 40% | 2 | Partially Supported | Major | High |
| D-03 | +10%, +20% | 2 | Partially Supported | Major | High |
| D-04 | offset −10% | 2 | Partially Supported | Major | Medium |
| D-05 | closing gap +60% | 2 | Partially Supported | Major | Medium |
| D-06 | mechanism of position effect | 2 | Partially Supported | Minor | Medium |
| D-07 | differences are magnetic | 2 | Partially Supported | Minor | Medium |
| E-01 | Dorfmann–Ogden attribution | 1 | Partially Supported | Minor | Medium |
| E-02 | H as variable | 2 | Partially Supported | Minor | Medium |
| E-03 | C1, C2 values | 2 | Contradicted | Major | High |
| E-04 | calibration, C3, C4 | 2 | Contradicted | Major | High |
| E-05 | parameter sensitivity | 2 | Partially Supported | Major | Medium |
| E-06 | 5 mm offset of data set | 1 | Contradicted | Minor | High |
| E-07 | single scenario identification | 2 | Unsupported | Minor | Medium |
| E-08 | several configurations needed | 2 | Partially Supported | Major | Medium |
| F-01 | variations matter | 2 | Partially Supported | Major | Medium |
| F-02 | platform varies spacing, position | 1 | Supported | none | High |
| F-03 | circuit forces and gradients | 2 | Partially Supported | Major | Medium |
| F-04 | not linearly separable | 1 | Supported | none | Medium |
| F-05 | field-history memory, cited | 2 | Cannot Evaluate | Minor | Low |
| F-06 | platform for datasets | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dorfmann, Ogden 2004, Q. J. Mech. Appl. Math. | abstract | corrected |
| C-002 | Otténio, Destrade, Ogden, arXiv:0712.0243 | full_text | confirmed |
| C-003 | Koo et al. 2010 | abstract | confirmed |
| C-004 | Qiao et al. 2020 | abstract | confirmed |
| C-005 | Zhao et al. 2019 | abstract | confirmed |
| C-006 | Ogden, Saccomandi, Sgura 2004 | metadata | unverified |
| C-007 | Dorfmann, Ogden 2004, Acta Mech. | metadata | unverified |
| C-008 | Chen et al. 2023 | abstract | confirmed |
| C-009 | Elías-Zúñiga et al. 2020 | abstract | confirmed |
| C-010 | Agirre-Olabide, Elejabarrieta 2018 (record) | metadata | unverified |
| C-011 | Vatandoost et al. 2017 | abstract | confirmed |
| C-012 | Schubert, Harrison 2015 (record) | metadata | unverified |
| C-013 | Abdul Hamid et al. 2023 (record) | metadata | unverified |
| C-014 | Feng, Sun 2025 | abstract | confirmed |
| C-015 | Truesdell, Noll 1965 (record) | metadata | unverified |

## Appendix C: Limits of this review

- Curve values are read from raster figures (about ±0.5 N, ±0.001 N/mm²); no data files were available.
- The pull-force figures are the reviewer's model, with assumed Br, polarity and gap definition.
- The network policy blocked several repositories; [19] was read only as an abstract, [23] was not read, and Dorfmann and Ogden's papers were not read in full.
- Background references without a lookup, and books, were not checked.
- "Contatus"/"Conatus" and record mismatches are reported as seen; no inference is drawn from them.
