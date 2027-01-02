# Review of "Multiple phases in K2Cr3As3: a playground for manipulating topological superconductivity"

| | |
|---|---|
| Paper | arXiv:2606.24108v1 (a published version, Phys. Rev. Lett. 137, 086003, doi:10.1103/kykd-2nj4, was not read) |
| Notices on the paper | none found on the arXiv listing or the Crossref record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses 75As NMR on K2Cr3As3 with B along c to propose three superconducting phases: a helical Phase A at low field near Tc, a chiral Phase B at low temperature, and a line-nodal Phase C at high field. Much of it holds: the Knight shift stays flat below Tc and falls only at a lower temperature, the d-vector is in the basal plane at high field, and the relaxation rate changes from a point-node form at low field to a line-node form at 13 T. The weak point is Phase A. It occupies only 0.4–1 K just below Tc, where the relaxation data lean towards point nodes but cannot show them firmly, so its identification as helical is a candidate assignment. No transition between distinct phases is demonstrated, and no topological property is measured.

**In plain language.** The measurements show that the electron pairs in this material respond to a magnetic field differently depending on temperature and field strength. That supports an unusual "spin-triplet" kind of superconductivity. The picture of three distinct states, one of them of a special "helical" type, is plausible in part but goes further than these measurements firmly show. No topological property is measured.

## 2. What the paper establishes

- B-01, B-02, B-04: for B∥c the Knight shift is unchanged between Tc and a lower temperature T*, then falls; below 7 T this T* moves down as the field is lowered. 1/T1 shows the sample is superconducting in the flat interval.
- D-02, E-05: the d-vector gains a component along c on cooling. Together with the earlier B⊥c result, this supports spin-triplet pairing.
- D-09: at high field d has no resolvable c component; published 16 T data for B∥c [C-001] agree with the paper's 13 T statement.
- C-02, C-06, D-08: at 13 T, 1/T1 follows about T^3 from 4.8 to 1.8 K and a line-node (polar) gap fits; a point-node gap does not.
- C-03, D-05, D-06: at 6 and 10 T the low-temperature rate follows T^5, consistent with point nodes and with the (px ± ipy)z state proposed earlier.
- C-04: at 10 T the Knight shift and the relaxation rate change at the same temperature.
- A-01 to A-06, B-05, C-07 (in part): the premises taken from earlier work are mostly as cited.

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands at least in a narrower form.

### 3.2 Major

#### I-1: Phase A's gap structure and helical state are only partly shown (D-03, D-04)

A helical state is chosen over other states with d in the basal plane, including the line-nodal pz(x, y) assigned to Phase C, because the gap in Phase A has point nodes. Phase A is 5.0–5.4 K at 6 T and 4.6–5.55 K at 5 T (Fig. 1). The T^5 range that p. 4 attributes to this phase cannot be read there: at 6 T it lies at lower temperatures, inside Phase B.

What does speak for the paper: one point-node curve runs through T*(K) at 6 T without an anomaly, and fitted by the reviewer to the points inside Phase A alone it does better than a line-node curve (rms ln-residual 0.008 against 0.046 at 6 T and 0.018 against 0.076 at 5 T, each with a free gap ratio; 0.06 against 0.17 and 0.14 against 0.28 with the paper's ratios). The margin is small in absolute terms: with Tc taken 0.1 K lower the two models are comparable. Point nodes are therefore indicated, not demonstrated, and "helical" is the candidate they leave among the states of Table I.

Resolution: a node-sensitive measurement confined to Phase A over a wider T/Tc range, with both fits and residuals.

#### I-2: Number of phases and the split boundary at 5 and 6 T (C-05, D-01)

The "change of gap structure" at 5 and 6 T is a bend in 1/T1 at T* (5.55 and 5.4 K), 0.35–0.4 K below Tc. The reviewer evaluated the paper's point-node model (2Δ0/kBTc = 6.61) opened at Tc: it also bends there and then follows the 6 T data down to 2.4 K, within about 18 % (about 10 % with a small level broadening). One point per field, nearest Tc, lies well below that curve (the curve is about 20 % high) and is matched better by a line-node gap. That is the best evidence for the sliver, and it is sensitive to the assumed Δ(T) and broadening.

![6 T relaxation data with point-node and line-node curves opened at Tc](figures/six_tesla_one_gap.png)

*Compare the solid curve with the points on both sides of T*; note the overshoot at 5.71 K. Data digitized (±0.005) from Fig. 5c of Ogawa et al., arXiv:2606.24108v1; the curves and shading are the reviewer's redrawing and calculation, with Δ(T) = Δ0 tanh(1.74 √(Tc/T − 1)) assumed.*

No thermodynamic anomaly is reported at any proposed line. The B and C states belong to the same representation E′, and the Knight shift changes continuously at T*, although an abrupt rotation of an already open gap would give a jump of about 0.17 % at 3.7 T. Earlier work on the same compound [C-001] read the delayed onset as the d-vector unpinning within one phase. Changes of d direction and gap structure are shown; distinct phases separated by transitions are not.

Resolution: specific heat or thermal expansion along the proposed lines for B∥c.

#### I-3: The energy argument for rotating d is not made (E-03)

The paper proposes that a weak antisymmetric spin-orbit coupling competes with the Zeeman energy on comparable scales. Its reference [19] finds a splitting of about 60 meV on the three-dimensional sheet [C-004], against μB B = 0.75 meV at 13 T. The effective pinning of d might still be small if the g-vector averages out, as the paper argues, but no pinning energy is estimated. Resolution: compute the d-vector anisotropy energy.

#### I-4: "Demonstrated" tunability of topological phases (E-06)

No boundary, vortex or transport probe of topology is used. The paper shows that field and temperature change the NMR response; topology follows only from proposed order parameters, one of which is only partly supported (I-1). A statement that the phases are candidates for topological states would be supported.

## 4. Minor and cosmetic points

- B-03: reference [21] is a Rb2Cr3As3 powder study; the earlier T*(B) data are in [17].
- B-06: the 13 T Knight-shift data are only in the supplement.
- E-04: reference [39], cited for the averaging argument, reports only one-dimensional sheets, no three-dimensional sheet and no resolved splitting [C-009]; drop or explain it.
- C-01: the printed 1/T1 expression gives the ratio of 1/T1T, not of 1/T1, and omits the angular average.
- C-07: gap ratios are quoted to three digits without uncertainty or procedure; the 5 T curve has no data below 4.9 K.
- D-07: the cited µSR signal is weak, at zero field near Tc, where Fig. 1 places Phase A.
- D-10: point nodes of sin θ are at kx = ky = 0, not "kz = 0" (Table I, p. 6); pz z is missing from the table; Fig. 6 caption equates the a axis with b*.
- D-11: the "Pauli-limited" 13 T value is not derived; 1.84 Tc gives 11.4 T.
- D-12: reference [30] does not show that strain promotes helical states from a chiral one.
- E-01: the helical-state Majorana statement is conditional on D-03 and on a film calculation that the cited work [32] does not give.
- E-02: the source concerns half-quantum vortices in a 2D chiral state.
- Bibliography: article numbers of [38] (92, 097001, not 097004) [C-015] and [42] (067006, not 067007) [C-016] differ from the records; [18] lists its first author as "W. Zhang", the arXiv record as Zhiyuan Zhang [C-006].

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

[15], [16], [19] (for the density of states), [20], [22], [17] and [18] support their use. [21] does not support the field-dependence statement; [30] does not support the nematicity statement; [39] does not support the three-dimensional averaging; [33] supports only weak time-reversal breaking at zero field; [9] and [32] support conditional, narrower statements. All were read as preprints; [18] is itself a preprint.

## 7. Methods

The Knight-shift analysis is sound in its main steps: an independently determined Korb, and superconductivity confirmed by 1/T1 where K is flat. The low-temperature power laws are visible in the raw points. The gaps are near Tc, where gap structures separate only weakly; in locating phase lines from onsets and bends without a thermodynamic check; in missing fit procedure and uncertainties; and in data available only on request.

## 8. What would settle the open questions

No finding is Critical; item 1 resolves most of the Major ones.

1. Specific heat or thermal expansion for B∥c at 5, 6 and 10 T, to count the transitions. *(I-2)*
2. Node-sensitive data over a wider range inside a region where K is constant at low field. *(I-1)*
3. Both gap models with residuals in each temperature window, including a single-gap-from-Tc fit and the fit procedure.
4. Publish the 13 T Knight shift with uncertainties.
5. A calculation of the d-vector pinning energy with spin-orbit coupling. *(I-3)*
6. A probe sensitive to boundary or vortex states before describing the tunability as topological. *(I-4)*

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: three distinct phases | established in part |
| D-02: d rotates from in-plane to out-of-plane | established |
| D-03: Phase A is helical | established in part |
| D-04: Phase A has point nodes | established in part |
| D-05: Phase B has point nodes | established |
| D-08: line nodes in Phase C | established |
| D-09: d in the basal plane in Phase C | established |
| E-05: evidence for spin-triplet pairing | established |
| E-06: tunable topological phases demonstrated | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc and absence of magnetic order | 1 | Supported | — | High |
| A-02 | Upper critical field above the Pauli limit | 1 | Supported | — | High |
| A-03 | Anisotropic Knight shift in earlier work | 1 | Supported | — | High |
| A-04 | Zero-field T^5 relaxation | 1 | Supported | — | High |
| A-05 | Fermi surfaces | 1 | Supported | — | Medium |
| A-06 | Phase-sensitive evidence | 2 | Supported | — | Medium |
| B-01 | Knight shift flat between Tc and T* at 10 T | 2 | Supported | — | High |
| B-02 | Spectrum position at 10 T | 1 | Supported | — | High |
| B-03 | Field dependence of T* and its earlier source | 1 | Partially Supported | Minor | High |
| B-04 | Downturn of T* below 7 T | 2 | Supported | — | Medium |
| B-05 | Orbital shift value | 1 | Supported | — | High |
| B-06 | Knight shift at 13 T | 2 | Cannot Evaluate | Minor | High |
| C-01 | Expression for the relaxation rate | 1 | Contradicted | Minor | High |
| C-02 | Line nodes at 13 T | 2 | Supported | — | High |
| C-03 | Point nodes from T^5 at 6 and 10 T | 2 | Supported | — | High |
| C-04 | The two T* agree at 10 T | 2 | Supported | — | Medium |
| C-05 | Boundary splitting and a separate gap change at 5 and 6 T | 3 | Unsupported | Major | Medium |
| C-06 | The pz gap fits the 13 T data | 2 | Supported | — | High |
| C-07 | Gap magnitudes from the fits | 2 | Partially Supported | Minor | Medium |
| D-01 | Three distinct superconducting phases | 3 | Partially Supported | Major | Medium |
| D-02 | Rotation of the d-vector on cooling | 2 | Supported | — | Medium |
| D-03 | Phase A is helical | 3 | Partially Supported | Major | Medium |
| D-04 | Point nodes in Phase A | 2 | Partially Supported | Major | Medium |
| D-05 | Point nodes in Phase B | 1 | Supported | — | High |
| D-06 | Phase B is the chiral E′ state | 2 | Supported | — | Medium |
| D-07 | µSR support for broken time-reversal symmetry | 2 | Unsupported | Minor | High |
| D-08 | Line-nodal gap in Phase C | 2 | Supported | — | High |
| D-09 | d-vector in the basal plane in Phase C | 2 | Supported | — | Medium |
| D-10 | Nodes and states listed in Table I | 1 | Contradicted | Minor | High |
| D-11 | B–C boundary and the Pauli field | 2 | Unsupported | Minor | Medium |
| D-12 | Nematicity and helical states | 1 | Unsupported | Minor | High |
| E-01 | Helical states are topological with boundary Majoranas | 3 | Partially Supported | Minor | Medium |
| E-02 | Majoranas in Phase B vortex cores | 2 | Partially Supported | Minor | High |
| E-03 | Weak spin-orbit coupling competes with the Zeeman energy | 2 | Unsupported | Major | Medium |
| E-04 | Support for averaging from isotropy and ARPES | 1 | Partially Supported | Minor | High |
| E-05 | Hallmark of spin-triplet pairing | 2 | Supported | — | Medium |
| E-06 | Tunable topological phases demonstrated | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Yang, J. Luo, C. Yi, Y. Shi, Y. Zhou, G.-q. Zheng, Spin-triplet superconductivity in K2Cr3As3, Science Advances 7, eabl4432 (2021) | full_text | confirmed |
| C-002 | F. F. Balakirev et al., Anisotropy reversal of the upper critical field at low temperatures and spin-locked superconductivity in K2Cr3As3, Phys. Rev. B 91, 220505(R) (2015) | full_text | confirmed |
| C-003 | J. Luo et al., Tuning the distance to a possible ferromagnetic quantum critical point in A2Cr3As3, Phys. Rev. Lett. 123, 047001 (2019) | full_text | confirmed |
| C-004 | H. Jiang, G. Cao, C. Cao, Electronic structure of quasi-one-dimensional superconductor K2Cr3As3 from first-principles calculations, Sci. Rep. 5, 16054 (2015) | full_text | confirmed |
| C-005 | K. M. Taddei et al., Gapless spin-excitations in the superconducting state of a quasi-one-dimensional spin-triplet superconductor, Phys. Rev. B 107, L180504 (2023) | full_text | confirmed |
| C-006 | Z. Zhang et al., Evidence of P-wave pairing in K2Cr3As3 superconductors from phase-sensitive measurement, arXiv:2408.07342 (2024) | full_text | confirmed |
| C-007 | J. Yang, Z. T. Tang, G. H. Cao, G.-q. Zheng, Ferromagnetic spin fluctuation and unconventional superconductivity in Rb2Cr3As3 revealed by 75As NMR and NQR, Phys. Rev. Lett. 115, 147002 (2015) | full_text | confirmed |
| C-008 | D. T. Adroja et al., Superconducting ground state of quasi-one-dimensional K2Cr3As3 investigated using muSR measurements, Phys. Rev. B 92, 134505 (2015) | full_text | confirmed |
| C-009 | M. D. Watson et al., Multiband one-dimensional electronic structure and spectroscopic signature of Tomonaga-Luttinger liquid behavior in K2Cr3As3, Phys. Rev. Lett. 118, 097002 (2017) | full_text | confirmed |
| C-010 | S. Ogawa et al., Single crystal growth of and hyperfine couplings in the spin-triplet superconductor K2Cr3As3, J. Phys. Soc. Jpn. 92, 064711 (2023) | full_text | confirmed |
| C-011 | S. Takamatsu, Y. Yanase, Chiral superconductivity in nematic states, Phys. Rev. B 91, 054504 (2015) | full_text | confirmed |
| C-012 | X. Wu, F. Yang, C. Le, H. Fan, J. Hu, Triplet pz-wave pairing in quasi-one-dimensional A2Cr3As3 superconductors, Phys. Rev. B 92, 104511 (2015) | full_text | confirmed |
| C-013 | X.-L. Qi, T. L. Hughes, S. Raghu, S.-C. Zhang, Time-reversal-invariant topological superconductors and superfluids in two and three dimensions, Phys. Rev. Lett. 102, 187001 (2009) | full_text | confirmed |
| C-014 | D. A. Ivanov, Non-abelian statistics of half-quantum vortices in p-wave superconductors, Phys. Rev. Lett. 86, 268 (2001) | full_text | confirmed |
| C-015 | P. A. Frigeri et al., Superconductivity without inversion symmetry: MnSi versus CePt3Si, Phys. Rev. Lett. 92, 097001 (2004) | abstract | confirmed |
| C-016 | N. T. Huy et al., Superconductivity on the border of weak itinerant ferromagnetism in UCoGe, Phys. Rev. Lett. 99, 067006 (2007) | abstract | confirmed |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed. The published version and its supplement (subscription; request refused) were not read; Figs. S1 and S4 were not available.
- All sources were read as preprints, not in their published versions; C-015 and C-016 only as abstracts and records, for their article numbers.
- The gap-model calculations use values digitized from Fig. 5, an assumed Δ(T), a single isotropic Fermi surface and no vortex contribution. They test whether the data separate the models; they are not a refit of the authors' data.
- Background references were checked only for their bibliographic records; [4] was not checked.
- Raw data are not public.
