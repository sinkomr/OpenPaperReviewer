# Review of "Atomic-scale spin sensing of a 2D d-wave altermagnet via helical tunneling"

| | |
|---|---|
| Paper | arXiv:2512.23290v1 |
| Notices on the paper | none found (arXiv listing; landing page of the later Nature version, doi:10.1038/s41586-026-11257-1) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It judges arXiv v1; a revised version has since appeared in Nature, with supplementary material this review did not read.

## 1. Summary

The paper puts Bi4Br4 crystal slivers on STM tips and argues that their helical edge modes act as a topology-guaranteed spin filter, then uses them to identify a d-wave altermagnet, KV2Se2O. The data show something worth attention: x/y quasiparticle-interference anisotropy that changes sign with bias for three tips, anti-phase stripes on Fe1.02Te, and opposite field shifts on two differently oriented defects. The weak link is the probe. The tip's polarization, spin axis and mechanism are not established, and the paper's short argument that tunneling direction fixes spin does not follow from helical locking along an edge. The altermagnetic interpretation agrees with an earlier spin-resolved photoemission and NMR report on this material [C-002], but the paper's own evidence supports it less firmly than "unambiguously". No finding is rated Critical.

**In plain language.** The authors built a new kind of microscope tip meant to sense electron spin without being a magnet. The tip does produce patterns that flip when the voltage is reversed. The paper does not yet show why, or that the flip must come from spin. The magnetic order they report fits what others had found in this material.

## 2. What the paper establishes

- A density-wave-like √2×√2 pattern and unidirectional interference from defects in KV2Se2O, with a gapped spectrum away from defects (C-01, C-02, C-04, D-02).
- Bi4Br4 strips can be mounted as tips that resolve atoms; Fe1.02Te contrast reverses between +50 and -50 mV (B-10).
- With these tips, the x/y anisotropy reverses with bias for three tips (E-02). A fixed tip shape cannot do that, and equivalent Vx and Vy defects in unequal numbers would not either. This is the paper's strongest result.
- Field shifts of defect states have opposite signs on the two defects shown (D-05).
- The paper states that c-axis stacking remains open (F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The tip's spin sensitivity is inferred, not established (B-01, B-02, B-09, B-11, B-12)

Helical locking ties spin to the direction of motion along an edge. The paper moves from this to "electrons injected into or launched from" the tip carry opposite spins, with no calculation. An isolated nonmagnetic tip has both movers, with opposite spins, at every energy. Calculation (assumption: one ballistic edge, imbalance of order I(h/e²)/V): 1 nA × 25.8 kΩ = 26 µV against 10 mV gives about 0.3 %, far below the 12-18 % reported. This bounds only that simple current-imbalance route. Two later preprints disagree on the mechanism: one finds no magnetic component from a time-reversal-symmetric apex in weak tunneling [C-006]; one obtains polarization only with asymmetric contacts and spin-relaxing dephasing [C-007]. Neither supports a guarantee from topology. The paper also says the edge-mode spin is horizontal while the sample moments are out of plane (p. 18), which would give no contrast unless the axis is tilted; the tilt is not measured. Proof of helical-mode tunneling rests on fits not available (p. 17).
Resolve with: one tip toggled between tip states on one field; a temperature or field test; P(E) and spin axis on a reference.

#### I-2: The edge-mode tip spectrum does not match the crystal edge spectrum (B-06)

Fig. 2f falls with energy (about 2 at +0.1 eV, 1.4 at +0.7 eV) and follows the PtIr curve apart from a dip at EF; Fig. 2b's edge spectrum rises on both sides. A metallic apex with a zero-bias dip is not excluded. Resolve with deconvolved spectra and apex analysis.

#### I-3: The sign pattern of M(q) is built into its definition (E-03)

M(q) = [I(q) - Rπ/2 I(q)]/I_Bragg. Because I(-q) = I(q), M(Rq) = -M(q) for any image. Opposite signs along qx and qy are therefore no evidence for d-wave order; a nematic sample or elongated tip gives them too. Only the reversal with bias carries information.

#### I-4: The momentum-space spin assignment rests on the probe (E-05, E-07, E-08)

Bias reversal rules out a fixed tip shape, not apex states whose anisotropy depends on energy. The paper states that both biases come from a single measurement (p. 6), and three tips share the sign pattern; both narrow the room for a tip artefact without closing it. The spin and valley labels come from calculation plus the tip argument, and the two spin channels are seen at different biases. Narrower statement: a bias-odd x/y anisotropy consistent with the d-wave splitting already reported for this compound [C-002]. Resolve with rotated domains or azimuth, or a field-reversed magnetic tip.

#### I-5: Real-space checkerboard order is not mapped (C-05, D-06)

No spin-contrast image of alternating V sites is shown. The site-resolved evidence is one Vx and one Vy defect in ±7 T. Further defects are cited to a Supplementary Note not available. Resolve with sublattice-resolved spin contrast or field shifts on many defects.

#### I-6: Conclusions are stated more strongly than the evidence (F-01, F-02)

"Pin down" and "unambiguously" depend on I-1, I-4 and I-5. The evidence is consistent with a surface-layer d-wave order; bulk neutron data report G-type stacking [C-003], which the paper acknowledges.

## 4. Minor and cosmetic points

- Fig. 5l has the opposite sign to P as defined and as seen in Figs. 5f-i, and spans about +18 to -8 %, not "±12 %" (E-06). A sign convention or axis needs correcting.
- The 0.9 meV shift reads as 0.58-0.83 meV in Fig. 4g,h (D-03). A 0.8 meV shift between ±7 T is what any g = 2 electron state gives, so it does not measure the V moment (D-04).
- Neither the field insensitivity of the tips' spin selectivity nor its survival after tip contact is tested (B-13).
- The printed TLL expression lacks the Gamma-function factor [C-004] (B-08).
- Bias-tied spin-polarized tunneling from topological tips had been reported with SmB6 [C-001], so "previously overlooked" does not hold (B-03).
- Ref. 57 predicts, rather than establishes, the monolayer QSHI [C-005] (B-04).
- The PtIr anisotropy is small, not zero (E-01); DFT agreement is rough (D-01); the simulation is at EF only (E-04).
- Necessity, priority, terrace-width, FIB-damage, defect-registry, topography-symmetry and outlook statements need caveats or unseen data (A-02, A-03, B-05, B-07, C-03, C-06, E-09, F-04).
- The Fig. 2h period (about 0.69 nm) is about 10 % short of twice the Te spacing; no calibration is given.
- Wording: "three accepts", "Extended Dada", "sample tip".

## 6. References

Ref. 62 supports its use and also precedes the novelty claim. Ref. 40 (read as preprint) supports the altermagnetic order and c-axis moments. Ref. 67 was read as abstract only; the moment value was not checked. Ref. 69 has the complete TLL expression. Ref. 57 is a prediction.

## 7. Methods

Sound: tip calibration on Au, two spectroscopic tip classes, a non-magnetic-tip comparison, raw line cuts, both defect orientations in reversed fields. Gaps: no control tying contrast to the tip's helical modes; unstated windows and tip orientation; no uncertainties; data and code not deposited with v1.

## 8. What would settle the open questions

Most decisive first. No Critical findings exist; items 1-3 would settle most Major ones.

1. Toggle one tip between edge-mode and bulk state (or warm it) over one KV2Se2O field.
2. Calibrate polarization and spin axis of the same tips on a reference antiferromagnet in field.
3. Image two π/2-rotated domains, or rotate the sample, with one tip.
4. Field shifts for many Vx and Vy defects, with a reference feature.
5. Publish P(E) for the PtIr tip, window sizes, code and maps; fix the Fig. 5l sign.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: topology-guaranteed spin filter | established in part |
| F-01: spin-resolved STM pins down dual-space features | established in part |
| C-05: real-space checkerboard AFM and density wave | established in part |
| E-07: direct visualization of d-wave splitting | established in part |
| E-08: spin-polarized excitations from X and Y valleys | established in part |
| F-02: unambiguous 2D d-wave altermagnetic order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Altermagnets combine spin response and zero magnetization | 1 | Supported |  | High |
| A-02 | Dual-space measurement is necessary | 2 | Partially Supported | Minor | Medium |
| A-03 | Milestone not yet achieved | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Bi4Br4 hinge modes as a topology-guaranteed spin filter | 3 | Partially Supported | Major | Medium |
| B-02 | Direction of tunneling fixes spin | 3 | Unsupported | Major | Medium |
| B-03 | Idea previously overlooked | 2 | Contradicted | Minor | Medium |
| B-04 | Monolayer Bi4Br4 established as QSHI | 1 | Partially Supported | Minor | High |
| B-05 | Edge modes at bilayer steps | 2 | Partially Supported | Minor | Medium |
| B-06 | Tip spectra resemble bulk crystal spectra | 2 | Partially Supported | Major | Medium |
| B-07 | Electronic structure unchanged by FIB | 2 | Partially Supported | Minor | Medium |
| B-08 | TLL fit expression | 2 | Contradicted | Minor | High |
| B-09 | Tunneling proven to be via helical modes | 3 | Cannot Evaluate | Major | Medium |
| B-10 | Fe1.02Te stripes reverse with bias | 2 | Supported |  | Medium |
| B-11 | Bias reversal is due to helical tunneling | 3 | Partially Supported | Major | Medium |
| B-12 | Tip spin axis versus sample moments | 2 | Unsupported | Major | Medium |
| B-13 | Tips are robust and field-insensitive | 2 | Unsupported | Minor | Medium |
| C-01 | Hard gap in defect-free regions | 1 | Supported |  | High |
| C-02 | Defects attributed to V sites | 1 | Supported |  | Medium |
| C-03 | Alternating defect sites form a √2×√2 supercell | 2 | Partially Supported | Minor | Medium |
| C-04 | Supercell is intrinsic, not from K | 2 | Supported |  | Medium |
| C-05 | Real-space mapping demonstrates checkerboard AFM and density wave | 3 | Partially Supported | Major | High |
| C-06 | Topography reveals altermagnetic modulation | 3 | Unsupported | Minor | High |
| D-01 | QPI dispersion matches DFT | 2 | Partially Supported | Minor | Medium |
| D-02 | Unidirectional QPI from V defects | 1 | Supported |  | High |
| D-03 | Field shift of 0.9 meV and 1.13 µB | 2 | Partially Supported | Minor | Medium |
| D-04 | Moment agrees with neutron V moment | 2 | Unsupported | Minor | High |
| D-05 | Shifts are opposite on Vx and Vy defects | 2 | Supported |  | Medium |
| D-06 | Opposite spin of the two sublattices | 2 | Partially Supported | Major | Medium |
| E-01 | PtIr tip sees no x/y difference | 1 | Partially Supported | Minor | Medium |
| E-02 | Anisotropy rotates with bias sign | 3 | Supported |  | Medium |
| E-03 | Opposite signs of M along x and y | 3 | Unsupported | Major | High |
| E-04 | Agreement with simulation | 2 | Partially Supported | Minor | High |
| E-05 | Tip artefacts excluded | 3 | Partially Supported | Major | Medium |
| E-06 | Polarization about ±12 % | 2 | Contradicted | Minor | High |
| E-07 | Direct visualization of d-wave spin splitting | 3 | Partially Supported | Major | Medium |
| E-08 | Spin-polarized excitations from X and Y valleys | 3 | Partially Supported | Major | Medium |
| E-09 | Rotated domains observed | 2 | Cannot Evaluate | Minor | High |
| F-01 | Spin-resolved STM pins down dual-space features | 3 | Partially Supported | Major | Medium |
| F-02 | Unambiguous 2D d-wave altermagnetic order | 3 | Partially Supported | Major | Medium |
| F-03 | Stacking order left open | 2 | Supported |  | High |
| F-04 | Solid basis for exploration | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aishwarya, A. et al., Spin-selective tunneling from nanowires of the candidate topological Kondo insulator SmB6, Science 377, 1218-1222 (2022), doi:10.1126/science.abj8765 | full_text | confirmed |
| C-002 | Jiang, B. et al., A metallic room-temperature d-wave altermagnet, Nature Physics 21, 754-759 (2025), doi:10.1038/s41567-025-02822-y | full_text | confirmed |
| C-003 | Sun, Y. et al., Antiferromagnetic structure of KV2Se2O: A neutron diffraction study, Physical Review B 112, 184416 (2025), doi:10.1103/27n8-5q4l | abstract | confirmed |
| C-004 | Stühler, R. et al., Tomonaga-Luttinger liquid in the edge channels of a quantum spin Hall insulator, Nature Physics 16, 47-51 (2020), doi:10.1038/s41567-019-0697-z | full_text | confirmed |
| C-005 | Zhou, J.-J. et al., Large-gap quantum spin Hall insulator in single layer bismuth monobromide Bi4Br4, Nano Letters 14, 4767-4771 (2014), doi:10.1021/nl501907g | full_text | confirmed |
| C-006 | Banerjee, S. et al., Axionic tunneling from a topological Kondo insulator, arXiv preprint (2025), arXiv:2512.05057 | full_text | confirmed |
| C-007 | Shi, Z.-Y. et al., Theory of spin-polarized scanning tunneling microscopy with topological insulator tips, arXiv preprint (2026), arXiv:2611.11267 | full_text | confirmed |
| C-008 | Yang, G. et al., Visualizing spin-polarization of an altermagnet KV2Se2O via spin-selective tunneling, arXiv preprint (2026), arXiv:2603.21969 | full_text | confirmed |

## Appendix C: Limits of this review

- Extended Data Figs. 1-10 and Supplementary Notes 1-8 were not available. The Nature version's supplement and figure images are on hosts this session could not reach; its peer review file was not opened. B-09 and E-09 are Cannot Evaluate for that reason.
- Refs. 40, 57, 62 and 69 were read as arXiv preprints. Ref. 67 was read as abstract only, so the neutron moment is unchecked.
- C-006, C-007 and C-008 are preprints dated after v1 (C-006 read as v3); they are used as later tests, not as things the paper should have cited.
- Values read from figures carry the stated reading uncertainties.
- Priority claims were not searched systematically.
