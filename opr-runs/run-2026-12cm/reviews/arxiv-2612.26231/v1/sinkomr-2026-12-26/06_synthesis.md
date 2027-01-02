# Review of "Tunable magnetotransport across competing magnetic phases in the distorted kagome antiferromagnet HoPtSn"

| | |
|---|---|
| Paper | arXiv:2612.26231v1 (main text and supplementary information) |
| Notices on the paper | none found on the arXiv listing. The listing gives a journal version (Chemistry of Materials, doi:10.1021/acs.chemmater.6c00030), of which only the abstract was read |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, heat capacity, transport and pressure magnetometry on HoPtSn crystals, with band-structure calculations. The two ordering transitions, the first-order character of the lower one, the c-axis metamagnetic steps and the matching magnetoresistance anomalies are well supported. The claim that pressure raises the metamagnetic critical fields is not established: almost the whole change lies between the 0 GPa run and the first pressure point, and the 0 GPa run also differs by about 30 % in the paramagnetic state, where a change of magnetic phase balance is not expected to act. One angle of roughly 38° between the c axis and the field in the pressure runs would reproduce both numbers; this is a hypothesis of this review, not a demonstrated fact. The rise of TN2 is shown at 0.3 T only, and the Hall analysis includes a curve in a geometry where a Hall signal must vanish.

**In plain language.** The paper studies a metallic magnet whose tiny atomic magnets rearrange at low temperature and in small magnetic fields, and the electrical resistance follows these changes convincingly. It also says that squeezing the crystal tunes these changes. That part is uncertain, because the unsqueezed measurement may not be directly comparable with the squeezed ones.

## 2. What the paper establishes

- Two transitions, near 7 K and 2.5-2.75 K, with a hysteretic, first-order lower one (A-03, A-04, A-05, A-06), seen in magnetization, heat capacity and resistivity.
- A c-axis easy direction, metamagnetic steps for B ∥ c that move with the field component along c and fade above TN2, and a saturated moment near 8 µB (A-08, B-01, B-03, B-04, B-05, B-06).
- Magnetoresistance steps, a peak and a sign change at the metamagnetic fields, with hysteresis, and their temperature evolution (C-03, C-04, C-06, C-14). This is the strongest part: large signals that agree with two thermodynamic probes.
- TN1 does not move with pressure within the resolution of the data, and hysteresis at the lower transition persists to 1.23 GPa (D-01, D-04).
- Non-magnetic band structure with four Fermi-surface sheets, symmetry-protected degeneracies and band crossings within about 0.3 eV of the Fermi level (E-01, E-02, E-03).
- The Curie-Weiss moments recompute correctly from the plotted fits (A-09).

## 3. Main problems

### 3.1 Critical

#### I-1: Pressure tuning of the field scales rests on a reference run that may not be comparable (D-06, D-08; D-07 Minor)

*Calculation from values read off the figures.* Critical fields at 1.8 K (Fig. S5d) at 0 and 0.5 GPa: 0.47/0.60 = 0.78, 0.55/0.68 = 0.81, 0.76/0.95 = 0.80. From 0.5 to 1.23 GPa they change by at most 0.03 T, too little, without uncertainties, to carry a trend. Ambient data sets also differ among themselves by 5-10 % (Fig. S5d against Fig. 2b; Fig. 6a against Fig. S2a), well short of the 30 % here. Magnetization at 7 K and 0.3 T is 1.15 µB at 0 GPa and 0.80 µB in every pressurized run (ratio 0.70, Fig. 5a); the susceptibility maxima give 1.5/2.1 = 0.71 (Figs. 6a,b). At 7 T the moment is 7.1 against 8.2 µB (Fig. 6f).

![Pressure series of M(B)](figures/fig6def_pressure.png)

*Look at the gap between the 0 GPa curve and the others in (d) and (f). From Fig. 6(d-f) of Agarwal et al., arXiv:2612.26231v1; cropped and resized.*

*Hypothesis.* The crystal in the pressure runs sits with c at θ ≈ 38° to the field, unlike in the 0 GPa run. Assumptions: the c-axis field component sets the transitions (which the paper's own Figs. 2c and 4g support), and the paramagnetic magnetization along B is M_c (cos²θ + r sin²θ), with r = χab/χc ≈ 0.28 near 7 K (Figs. S2a,b). Then critical fields scale by 1/cos θ = 1.27 (observed 1.23-1.28) and the paramagnetic signal by 0.73 (observed 0.70-0.73). The result depends weakly on r (r = 0.2 to 0.35 gives 0.69 to 0.75) and more on θ (30° gives 1/cos θ = 1.15; 45° gives 1.41). A sample-mass or cell-background error could explain the magnetization offset but not the field shift. The authors can reply that every run is labelled B ∥ c and that a rod-shaped crystal grown along c would tend to lie along the cell axis; the paper does not say how it was held or its orientation checked. **It would be falsified** by a 0 GPa run inside the cell, with the same crystal and mounting, that reproduces the free-crystal critical fields and moment.

The consequences: the claimed systematic rise of the critical fields is not established (D-06); the loss of saturated moment cannot be read as stronger antiferromagnetic exchange, which the paper offers only as a possibility (D-07, Minor); and the statement that pressure counteracts field suppression shares the same comparison (D-08). The pressurized runs do differ from the 0 GPa run; what is missing is the evidence that pressure is the reason.

### 3.2 Major

#### I-2: The rise of TN2 and continuous tuning are shown only narrowly (D-03, D-05, F-05)

Fig. 5d gives 2.39, 2.52, 2.59, 2.60 and 2.70 K at 0.3 T. At 0.05 T, Figs. S5a-c give 2.8 K at 0, 0.5 and 0.7 GPa. A c-axis field reduced to 0.3 cos 38° = 0.24 T would by itself put TN2 near 2.50 K on the ambient line of Fig. S5a, close to the 0.5 GPa value. At 0.3 T, Figs. 5d and S5b also differ by up to 0.13 K, against a total trend of 0.18 K from 0.5 to 1.23 GPa. What stands: a small rise of the 0.3 T feature between 0.5 and 1.23 GPa. Low-field TN2 at all pressures in one mounting would settle it.

#### I-3: The Hall signal is not shown to be a Hall signal (C-11, C-12; C-13 Minor)

Fig. 4f plots 0.2 µΩ cm as ρxy at 90°, where by the convention of Fig. 4g the field is parallel to the current and to c. The Hall component must vanish there (at the latest above 1 T, where the magnetization also lies along c). The curve has steps at 0.4-0.8 T, where ρxx jumps, and the 45° curve is non-zero at zero field. The methods state no antisymmetrization. For B ∥ ab, the hysteretic ρxx feature near 2 T (about 5 % of 13 µΩ cm) is as large as ρxy there, so mixing could shape the 2 K curve. The anomalous term RS M is not examined, and M for B ∥ ab has no field-induced transition to support a "field-induced reconstruction". The 2 K transverse signal does differ from that at 4 K and above; its origin is open. Antisymmetrized data at temperatures across TN2, and a null result at B ∥ I, would settle it.

## 4. Minor and cosmetic points

- The attribution of the 2 K Hall feature to magnetic reconstruction rather than multiband conduction is not tested; the paper itself leaves the origin open (C-13).
- The exchange reading of the lower saturated moment is untested (D-07).
- Critical fields in the text (0.39, 0.45, 0.74 T) do not match Fig. 2a (0.42, 0.48, 0.72 T) (B-02).
- Fig. 5d plots TN1 = 7.30 K at every pressure; the 0.3 T data give about 6.75 K (D-02).
- TN1 is 6.8 K from Cp and 7.5 K from the M(T) maximum; no criterion or uncertainty is given (A-07).
- The work cited for TN2 = 2.7 K reports 2.4 K, and is cited as [1] although it is entry [16] (F-01).
- Cp at 0.8 T keeps a sharp peak at 5.8 K although M(T) shows none (B-08).
- Hysteresis is not seen at the 0.73 T transition, so first order is shown for the low-field steps only (B-07).
- θp signs do not by themselves show anisotropic exchange; the Ho crystal field gives B₂⁰ ≈ −0.34 K and the same anisotropy (A-10).
- MR anomalies at 30-60° shift in field more than they weaken (C-07); in-plane MR hysteresis (C-08), AMR shape (C-09) and Fermi-surface reconstruction (C-05) are not tied down.
- "No new phases" holds; "continuously" lacks points between 0 and 0.5 GPa (D-09). The in-field phase names are not identified (D-10).
- Link from DFT crossings to magnetism, RKKY dominance and ordered-state bands (E-04, E-05, E-06).
- Earlier transport work on this compound is not described (F-03).
- Pt1 and Pt2 are swapped in the layer description; the in-plane Ho-Ho distance from the quoted coordinates is 3.91 Å, not 3.95 Å (A-02).

## 6. References

The abstract of Liu et al. (C-001) supports two transitions with a first-order lower one but gives 2.4 K. Zhao et al. (C-007) and Qureshi et al. (C-008), read as preprints, support their use; Szlawska et al. (C-009, abstract) supports it in part. Szytuła et al. (C-003) could not be opened; a review (C-002) agrees with the paper's summary and records an earlier, different neutron result. Fujii et al. (C-011) and Kaštil et al. (C-010) could not be read. None of these three supports a Critical or Major finding.

## 7. Methods

Sound: crystal growth and phase identification; Sn manometry; the B ∥ c magnetoresistance; heat capacity for locating anomalies; non-magnetic DFT. Gaps: no statement of which crystal gives which data; no in-cell zero-pressure reference described; no Hall or MR field-symmetry processing or contact geometry; relaxation heat capacity across a first-order step without stated analysis (C-006); no uncertainties; no data availability statement.

## 8. What would settle the open questions

Items 1 to 2 resolve the Critical finding.

1. M(B) and M(T) at 0 GPa inside the pressure cell, same crystal, before and after pressurization.
2. A check of the crystal orientation in the cell (or an in-plane and c-axis pressure series).
3. TN2 at 0.01-0.05 T at every pressure, with criterion, ramp direction and uncertainty.
4. Antisymmetrized ρxy at ±B with raw traces, several temperatures between 2 and 4 K, and the B ∥ I null.
5. A second crystal for the in-plane MR hysteresis and the 2 K Hall feature.
6. Long-pulse heat capacity through TN2.
7. Bands for the measured collinear structure.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: two transitions at about 7.3 and 2.7 K | established |
| A-04: lower transition first order | established |
| B-01: field-induced transitions, strong anisotropy | established |
| C-03: MR anomalies and history dependence | established |
| C-11: additional Hall features in the ordered state | established in part |
| C-14: strong transport-magnetism coupling | established |
| D-01: TN1 nearly unchanged under pressure | established |
| D-03: TN2 rises with pressure | established in part |
| D-04: first order persists under pressure | established |
| D-05: phases respond differently to compression | established in part |
| D-06: critical fields rise with pressure | not established |
| E-03: Dirac-like crossings near EF | established |
| F-04: delicate balance, transport signatures | established |
| F-05: continuous tuning by pressure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported | none | Medium |
| A-02 | Layer description | 1 | Contradicted | Cosmetic | High |
| A-03 | Two transitions | 1 | Supported | none | High |
| A-04 | First order at TN2 | 1 | Supported | none | High |
| A-05 | Cp hysteresis width | 1 | Supported | none | Medium |
| A-06 | Second order at TN1 | 1 | Supported | none | High |
| A-07 | Tabulated Néel temperatures | 1 | Partially Supported | Minor | High |
| A-08 | Anisotropy and easy axis | 1 | Supported | none | High |
| A-09 | Effective moments | 1 | Supported | none | High |
| A-10 | Meaning of θp signs | 2 | Unsupported | Minor | High |
| B-01 | Field-induced transitions and anisotropy | 1 | Supported | none | High |
| B-02 | Critical field values | 1 | Contradicted | Minor | High |
| B-03 | Low-field anomalies confined below TN2 | 1 | Supported | none | High |
| B-04 | Role of the c-axis component | 1 | Supported | none | High |
| B-05 | Saturation moment | 1 | Supported | none | High |
| B-06 | Cp(B) maximum | 1 | Supported | none | High |
| B-07 | First-order metamagnetic transitions | 2 | Partially Supported | Minor | High |
| B-08 | Field suppression of order | 1 | Partially Supported | Minor | Medium |
| C-01 | Resistivity | 1 | Supported | none | High |
| C-02 | Resistive hysteresis | 1 | Supported | none | High |
| C-03 | MR follows the critical fields | 2 | Supported | none | High |
| C-04 | MR sequence at 2 K | 1 | Supported | none | High |
| C-05 | Fermi-surface reconstruction | 2 | Unsupported | Minor | Medium |
| C-06 | MR anomalies versus temperature | 1 | Supported | none | High |
| C-07 | Angle dependence of MR anomalies | 1 | Partially Supported | Minor | High |
| C-08 | Hysteretic MR for B ∥ ab | 2 | Unsupported | Minor | Medium |
| C-09 | AMR and reconstruction | 2 | Partially Supported | Minor | Medium |
| C-10 | Linear Hall resistivity at higher T | 1 | Supported | none | Medium |
| C-11 | Extra Hall feature at 2 K | 2 | Partially Supported | Major | Medium |
| C-12 | Orientation dependence of the Hall anomaly | 2 | Unsupported | Major | High |
| C-13 | Reconstruction rather than multiband | 2 | Unsupported | Minor | Medium |
| C-14 | Strong transport-magnetism coupling | 2 | Supported | none | High |
| D-01 | TN1 under pressure | 2 | Supported | none | Medium |
| D-02 | TN1 values in the P-T diagram | 2 | Contradicted | Minor | High |
| D-03 | TN2 rises with pressure | 2 | Partially Supported | Major | Medium |
| D-04 | First order survives pressure | 2 | Supported | none | High |
| D-05 | Different pressure response of the two phases | 2 | Partially Supported | Major | Medium |
| D-06 | Critical fields rise with pressure | 2 | Unsupported | Critical | Medium |
| D-07 | Moment reduction and exchange | 3 | Unsupported | Minor | Medium |
| D-08 | Pressure counteracts field suppression | 2 | Unsupported | Major | Medium |
| D-09 | No new phases | 2 | Partially Supported | Minor | Medium |
| D-10 | B-P phase diagram labels | 2 | Unsupported | Minor | Medium |
| E-01 | Fermi surface | 1 | Supported | none | Medium |
| E-02 | SOC splitting and nodal lines | 1 | Supported | none | Medium |
| E-03 | Dirac-like crossings | 2 | Supported | none | Medium |
| E-04 | Interplay with magnetism | 2 | Unsupported | Minor | Medium |
| E-05 | RKKY dominance | 1 | Partially Supported | Minor | Medium |
| E-06 | Ordered-state bands | 2 | Partially Supported | Minor | Medium |
| F-01 | Prior transition temperatures | 1 | Contradicted | Minor | High |
| F-02 | Neutron structures | 1 | Supported | none | Low |
| F-03 | Novelty | 2 | Partially Supported | Minor | Medium |
| F-04 | Delicate balance | 1 | Supported | none | High |
| F-05 | Continuous pressure tuning | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., PRMaterials 7, 074405 | abstract | confirmed |
| C-002 | Gupta and Suresh, RTX review, arXiv:1408.3238 | full text (passage) | confirmed |
| C-003 | Szytuła et al. 1996 | metadata | unverified |
| C-004 | RCo2Ge2 study, arXiv:1311.3321 | full text (passage) | confirmed |
| C-005 | Nagaosa et al., RMP 82, 1539 | full text (passage, preprint) | confirmed |
| C-006 | Scheie, arXiv:1705.07129 | full text (passage) | confirmed |
| C-007 | Zhao et al., Science 367, 1218 | full text (preprint) | confirmed |
| C-008 | Qureshi et al., Commun. Mater. 7, 128 | full text (preprint) | confirmed |
| C-009 | Szlawska et al., PRB 110, 014435 | abstract | confirmed |
| C-010 | Kaštil et al., J. Alloys Compd. 585, 98 | metadata | unverified |
| C-011 | Fujii et al., Physica B 165-166, 435 | metadata | unverified |
| C-012 | Journal version, doi:10.1021/acs.chemmater.6c00030 | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from embedded raster figures; field readings are about ±0.01 T and temperatures about ±0.05-0.1 K.
- The tilt explanation is a hypothesis. No raw data exist to test it.
- Szytuła et al., Fujii et al. and Kaštil et al. were not read (no open copy found in OpenAlex or by arXiv title search). Liu et al. was read as an abstract only, so what that work measured in transport is known only in outline.
- The journal version was not read beyond its abstract (HTTP 403); problems found here may have been changed there.
- The other background references were checked as records only.
