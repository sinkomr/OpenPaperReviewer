# Review of "High-Efficiency Field-Free Superconducting Diodes in Mo2N/FePt Bilayers"

| | |
|---|---|
| Paper | arXiv:2610.16972, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a field-free superconducting diode in Mo2N(10 or 20 nm)/FePt(56 nm) bridges, with an efficiency up to about 85%, tunable and reversible by the remanent magnetization, and attributes it to stray fields of FePt stripe domains controlling vortex entry. The field-free nonreciprocity, its tuning with preparation angle and its polarity reversal are well shown. The headline size holds only for critical currents defined at a 5 µV onset: read from the paper's own Fig. 4, the efficiency falls to about 20-25% at 1 mV, and the two jumps to the high-voltage state differ by about 4-11%. The data are compatible with the proposed stripe-domain picture but do not show that the stripes are needed, and an interface diode effect of the same symmetry is not discussed.

**In plain language.** The device lets current flow without resistance more easily one way than the other, and a magnet layer sets which way. That effect is real in the data. How strong it looks depends a lot on how small a voltage counts as "resistance has started". The explanation offered is plausible but not the only one the measurements allow.

## 2. What the paper establishes

- A field-free asymmetric current-voltage response that mirrors when the magnet is reversed (C-01, C-02, D-03), with polarity switching near the coercive field.
- Graded control of the onset efficiency by the preparation angle (D-01, D-02, D-04).
- The efficiencies quoted at 2.8 K at the 5 µV criterion, recomputed from Fig. 4 (C-03).
- A robust branch that carries about 30-45% of a nominal depairing estimate (C-06, C-07); its resistivity and diffusion coefficient come from [14], which was not opened (unverified).
- A response consistent with the remanent FePt stripe state (E-01), as compatibility only: the sign follows the net edge field, and no measurement tests whether the stripes are needed.
- A micromagnetic stray-field landscape with a stripe modulation and opposite enhancements at the two edges, whose signs agree with magnetostatics (B-01 to B-04).
- Magnetometry and MFM of the FePt stripes, and FePt as the main normal-state conductor (A-02 to A-04). The resistivity used for A-02 comes partly from [14] and [17], which were not opened (unverified).

The reversal measurement is a strong internal control: it argues against heating, contacts or a fixed lithographic asymmetry as the origin of the sign.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline efficiency depends on the voltage criterion (C-04, F-05)

For Mo2N(10)/FePt, using values read from Fig. 4 (reading uncertainty of a few microamperes on the jumps, about 5% on the 43 µV points):

| Threshold | Efficiency at 2.8 K | Efficiency at 3.4 K |
|---|---|---|
| 5 µV (paper) | 78% | 85% |
| about 43 µV (top of Fig. 4b) | 64% | 70% |
| 1 mV (Fig. 4a) | 25% | 20% |
| jump to the high-voltage state (Fig. 4a) | 11% | 4% |

The 2.8 K entries in the last two rows use the red curve of Fig. 4a, whose positive jump (0.516 mA) differs from the 2.8 K value in Figs. 4b and 4d (0.57 mA); with 0.57 mA they would be 29% and 16%.

A 5 µV onset is a legitimate definition and the device does rectify between the two onsets. But the abstract's "near-ideal" and "up to approximately 85%" carry no criterion, the temperature trend (C-05) reverses for the jumps, and the comparison with other devices (F-05) does not match criteria. Plotting efficiency against criterion, and stating the criterion with the headline number, would resolve it.

#### I-2: Edge control is not singled out (E-02)

The sign and reversal of the diode follow the edge fields of the net in-plane remanence, but no measurement shows that the edges, rather than the Mo2N/FePt interface, set the asymmetry. A magnetization-controlled interface effect with the same symmetry is reported in Co-containing multilayers (C-016); the paper does not discuss it, and its size in Mo2N/FePt is unknown. The paper words the vortex picture cautiously ("proposed", a model that does not resolve vortices), and these caveats do not cover this alternative. Edge-controlled diode behaviour from in-plane magnetization is established in a related system (C-017), so the account remains plausible. Relatedly, every measured sample has stripes, so their contribution is not separated from that of the net magnetization; the abstract's statement that the response is consistent with stripe domains (E-01) holds as compatibility only. An insulating spacer, a width series and a capping layer below the stripe onset would settle both points.

## 4. Minor and cosmetic points

- Tc of the 10 nm bilayer: Fig. 1a gives about 4.7 K at 50%, the text 4.5 K (A-01). With 4.7 K the 35% depairing fraction becomes about 29%.
- Fig. 4a's "2.8 K" curve jumps at 0.52 mA, the 3.0 K value of Fig. 4d; Fig. 4c's "3.6 K" curve sits at the 4.0 K values of Fig. 4e (noted under C-03; verdict unaffected).
- Fig. 5b's legend labels both series Ic- (D-04).
- The rise of efficiency with temperature holds only for the onset criterion (C-05).
- The Py magnetization of 700 emu/cm3 is uncited; a source read fits about 860 emu/cm3 (A-06).
- Guided vortex motion is compatible with the data but not specifically observed (E-04).
- No data from the second devices are shown (A-07).
- Literature values that could not be checked: A-05, F-02, F-03, F-04.
- The closing outlook on other superconductors is not tested (F-06).
- Only one direction of switching is measured; return switching is expected from the closed M(H) loop (D-03).
- The SI gives a 0.8 T relaxation field and then a ramp from 0.3 T.
- No quantity carries an uncertainty.

## 6. References

All DOIs checked match their records. References [7], [11], [12], [13], [24] and [26] support their use as far as read; [16] supports in part. [6], [10] and [15] could not be read beyond the abstract for the values cited, and [14] only as a record. Two works not cited bear on the mechanism (C-016, C-017).

## 7. Methods

Magnetic preparation with reversal and angle series is a sound control (Topic 2). The simulation is documented, with a protocol inconsistency (Topic 3). The main gaps are the unexamined voltage criterion (Topic 1), a few figure and value mismatches (Topic 4), and no error bars, second-device data or deposited data (Topic 5).

## 8. What would settle the open questions

1. Efficiency against voltage criterion, onset and jump values, for each temperature (from existing data). Resolves I-1.
2. The same Mo2N capped with FePt below the stripe onset, and with an insulating spacer. Bears most on I-2.
3. A bridge-width series.
4. Second-device values and deposited I-V curves.
5. Corrected Tc and figure labels; R(T) data.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: field-free asymmetric I-V | established |
| C-04: up to about 85%, near-ideal | established in part |
| C-06: sizable fraction of depairing current | established |
| D-01: continuous angle tuning | established |
| D-03: switching by reverse fields | established |
| B-01: periodic stray-field modulation | established |
| B-02: asymmetric edge enhancement | established |
| E-01: consistent with stripe-domain thresholds | established, as compatibility only |
| E-02: edge-controlled entry and motion | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | critical temperatures | 1 | Contradicted | Minor | High |
| A-02 | normal-state conduction | 1 | Supported |  | Medium |
| A-03 | magnetometry | 1 | Supported |  | High |
| A-04 | stripe period | 1 | Supported |  | High |
| A-05 | stripe onset thicknesses | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Ms of FePt against Py | 1 | Partially Supported | Minor | Medium |
| A-07 | replication | 1 | Cannot Evaluate | Minor | High |
| B-01 | transverse stray-field modulation | 1 | Supported |  | High |
| B-02 | edge enhancement | 1 | Supported |  | High |
| B-03 | quality factor | 1 | Supported |  | High |
| B-04 | self-field | 1 | Supported |  | High |
| C-01 | asymmetric I-V | 2 | Supported |  | High |
| C-02 | ordering of the critical currents | 2 | Supported |  | High |
| C-03 | efficiency at 2.8 K | 2 | Supported |  | High |
| C-04 | 85% and near-ideal | 2 | Partially Supported | Major | High |
| C-05 | rise with temperature | 2 | Partially Supported | Minor | High |
| C-06 | fraction of depairing current | 2 | Supported |  | Medium |
| C-07 | depairing estimate | 1 | Supported |  | Medium |
| D-01 | angle tuning | 2 | Supported |  | High |
| D-02 | angle trend in the thinner film | 1 | Supported |  | High |
| D-03 | polarity switching | 1 | Supported |  | High |
| D-04 | both branches move | 1 | Supported |  | High |
| E-01 | role of stripe domains | 2 | Supported |  | Medium |
| E-02 | edge-controlled flux entry and motion | 2 | Partially Supported | Major | Medium |
| E-03 | no mobile vortices before switching | 1 | Supported |  | Medium |
| E-04 | guided motion | 2 | Partially Supported | Minor | Medium |
| E-05 | edge field against entry scales | 1 | Supported |  | Medium |
| F-01 | 65%, 21% and 40% | 1 | Supported |  | Medium |
| F-02 | Co/Nb asymmetries | 1 | Cannot Evaluate | Minor | Medium |
| F-03 | Py/Nb field values | 1 | Cannot Evaluate | Minor | Medium |
| F-04 | thickness comparison | 1 | Cannot Evaluate | Minor | Medium |
| F-05 | efficiency as an advance | 2 | Partially Supported | Major | Medium |
| F-06 | applicability to other superconductors | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Hou et al. [7], doi:10.1103/PhysRevLett.131.027001 | full text | confirmed |
| C-002 | A. Papon et al. [10], doi:10.1063/1.3009207 | abstract | confirmed |
| C-003 | N. Touitou et al. [9], doi:10.1063/1.1789231 | abstract | confirmed |
| C-004 | J. C. Zapata et al. [12], doi:10.1002/adfm.75836 | abstract | confirmed |
| C-005 | J. Li et al. [13], doi:10.1002/adma.202511414 | full text | confirmed |
| C-006 | G. Carapella et al. [6], doi:10.1103/PhysRevB.81.054503 | abstract | confirmed |
| C-007 | G. Carapella et al. [11], doi:10.1063/1.3155424 | abstract | confirmed |
| C-008 | S. Voltan et al. [16], doi:10.1103/PhysRevB.94.094406 | full text | confirmed |
| C-009 | N. R. Alvarez et al. [15], doi:10.1063/1.4942652 | abstract | confirmed |
| C-010 | J. R. Clem et al. [24], doi:10.1103/PhysRevB.86.174521 | full text | confirmed |
| C-011 | N. Haberkorn [14], doi:10.1016/j.tsf.2022.139475 | metadata | unverified |
| C-012 | O. V. Dobrovolskiy et al. [26], doi:10.1038/s41467-020-16987-y | full text | confirmed |
| C-013 | F. Bobba et al. [20], doi:10.1103/PhysRevB.89.214502 | full text | confirmed |
| C-014 | A. Yu. Aladyshkin et al. [22], doi:10.1063/1.3474622 | full text | confirmed |
| C-015 | O. V. Dobrovolskiy et al. [23], doi:10.1103/PhysRevApplied.11.054064 | full text | confirmed |
| C-016 | H. Narita et al. [not cited], doi:10.1038/s41565-022-01159-4 | full text | confirmed |
| C-017 | A. Gutfreund et al. [not cited], doi:10.1038/s41467-023-37294-2 | full text | confirmed |
| C-018 | W.-K. Kwok et al. [1], doi:10.1088/0034-4885/79/11/116501 | metadata | unverified |
| C-019 | O. V. Dobrovolskiy et al. [2], doi:10.1038/s41565-025-02024-w | metadata | unverified |
| C-020 | J.-X. Lin et al. [3], doi:10.1038/s41567-022-01700-1 | metadata | unverified |
| C-021 | J. Díez-Mérida et al. [4], doi:10.1038/s41467-023-38005-7 | metadata | unverified |
| C-022 | D. Y. Vodolazov and F. M. Peeters et al. [5], doi:10.1103/PhysRevB.72.172508 | metadata | unverified |
| C-023 | M. Nadeem et al. [8], doi:10.1038/s42254-023-00632-w | metadata | unverified |
| C-024 | G. Blatter et al. [17], doi:10.1088/1361-6668/ad221f | metadata | unverified |
| C-025 | A. I. Buzdin [18], doi:10.1103/RevModPhys.77.935 | metadata | unverified |
| C-026 | A. Vansteenkiste et al. [19], doi:10.1063/1.4899186 | metadata | unverified |
| C-027 | F. Lefloch et al. [21], doi:10.1016/S0921-4534(99)00297-X | metadata | unverified |
| C-028 | P. Castellini Grand et al. [25], doi:10.1016/j.tsf.2023.140086 | metadata | unverified |
| C-029 | N. Haberkorn et al. [S2], doi:10.1016/j.matlet.2017.12.045 | metadata | unverified |
| C-030 | A. J. Newell et al. [S6], doi:10.1029/93JB00694 | metadata | unverified |

## Appendix C: Limits of this review

- Full text not reached for [6], [9], [10], [11], [12], [15] (abstract only) and [14] (record only); searches are listed in the citations table. The CONICET repository copy of [15] was blocked by the network policy.
- Sources read on arXiv or in repositories were not compared with their published versions.
- Values read from figures carry reading uncertainty; raw I-V data were not available.
- No second-device data were available.
- Background references, including [17], were checked for record match only and are listed as unverified.
