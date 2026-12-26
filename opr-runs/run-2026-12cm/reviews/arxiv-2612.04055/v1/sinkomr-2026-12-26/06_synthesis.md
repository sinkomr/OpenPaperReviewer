# Review of "Common decoherence sweet-spots in hole spin qubits with aligned quantization axes"

| | |
|---|---|
| Paper | arXiv:2612.04055, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies two neighbouring hole spin qubits in Ge/SiGe grown on a Ge wafer. It reports closely matching g-tensors, quantization axes aligned within about 7°, common coherence maxima, and a Hahn echo of 396 µs at 10 mT. The tensors, the alignment and the long echo hold up; the tensor results recompute from the supplementary matrices. The noise attribution is weaker. The orientation used as a "charge-noise hotspot" control has, for Q2, about the same electrical susceptibility as the best operating points, by the paper's own curves, while its coherence is many times shorter. So the data do not show that suppressing charge noise is what made the difference.

**In plain language.** The two qubits behave almost identically, and at certain magnetic-field directions both keep their quantum state much longer. The paper explains this as removing two kinds of noise at once. One half of that explanation (nuclear spins) is supported; the other half (electrical noise) is not yet demonstrated by these measurements.

## 2. What the paper establishes

- The two g-tensors agree to about 1% in the two larger principal values and 7% in the smallest (A-02, A-03).
- The quantization axes stay within about 7° for every field direction; this recomputes from the published matrices (A-04). The 13 literature pairs in Supp. Table 1 also recompute (A-06).
- The frequencies remain distinct at the operating points (A-07), and blockade readout works across in-plane sweeps (A-05).
- Both qubits share coherence maxima near the common hyperfine-protection plane (C-01). Caveat: their position follows that plane more closely than the susceptibility map (Q2 has about the same ξ at 15° as at its maximum, with an echo more than 30 times shorter; Q1's ξ minimum in region I lies where its coherence is low), and the noise weights in ξ were fitted to coherence data. The paper says both conditions are combined and notes Q1's offset.
- Zero contours of the per-gate susceptibility lie within a few degrees of the plane (B-02).
- Away from the hyperfine-protection plane, T2* is about 2–3 µs, consistent with hyperfine dephasing (C-06).
- T2* shows no clear field dependence (D-01); a Hahn echo of 396 µs at 10 mT and a quality factor of 364 are supported by repeated raw traces (D-03, D-07, D-09).
- The echo time matches an earlier nuclear-spin-free projection (E-01).

Publishing the full G and ∂G/∂V matrices lets a reader check much of the analysis.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The charge-noise hotspot control does not show a charge-noise limit (C-05 Unsupported, C-02 Partially Supported)

In region III the field crosses the hyperfine-protection plane, T2* stays near 3 µs and the echo near 5 µs, and the paper concludes that charge noise limits. Its own susceptibility ξ there is 0.009–0.014 MHz for Q2, against 0.008 MHz at the best point of region I: at most 1.7 times larger, and at one end of the cut only 1.1 times. T2* differs about six-fold and the echo about fifty-fold. With Eq. (1) alone, ξ would allow T2* of 16–24 µs for Q2 and 10–14 µs for Q1. In the paper's own fit (Supp. Eq. 9) the susceptibility term is 4% (Q2) and 11% (Q1) of the measured rate squared at 180°; the rest is carried by the term built from the measured echo time.

Region III is a local maximum of ξ inside a ring of lower values, and with the hyperfine term near zero there, something else must limit. Noise whose spatial pattern no gate reproduces, or a fast electrical component, could be responsible, as could field drift or higher-order noise. None is shown. What stands is that hyperfine protection did not by itself give long coherence there. The abstract's "requires the concurrent suppression of charge and hyperfine noise" therefore stands only in part: the need for hyperfine protection is shown (region IV), the charge half is not isolated. Field-magnitude dependence in region III, or a path that changes ξ while holding nz' = 0, would settle it.

## 4. Minor and cosmetic points

- B-01: the rings are said to "enclose regions of high charge sensitivity". The interiors are local extrema of opposite sign, but for most gates |β| there is smaller than elsewhere (over 80–100° the median inside is below the median outside in all eight maps; Q2, P2: 0.008 against 0.30 MHz/mV). Within 90° ± 5°, three of the eight interiors (Q1 P2, Q1 B2, Q2 B1) are about as sensitive as their surroundings or more.
- E-02: the echo matches the projection, but that charge noise is what remains is not shown. T2* shows no clear change from 50 to 10 mT, although noise acting through β scales with field; scaling the paper's Q2 susceptibility prediction gives about 80 µs at 10 mT against 18 µs measured. The earlier projection for charge-limited T2* at 10 mT was 44 µs on other devices [C-008].
- D-10: "At B = 30 mT … QH = 364" uses 10 mT data (Fig. 6d). Fig. 6c reads 21.3(8) µs and its caption 21.1(6) µs.
- D-04: Fig. 6b gives a log–log exponent near 0.7 (local 0.4 to 2.2), not clearly 1/|B|.
- D-05: the cited Si study [C-007] does not report a field-magnitude dependence in the text read.
- D-02: the main text invokes nuclear-spin noise for the flat T2*, while Supp. Sec. 5.1 says it is no longer dominant in this range.
- D-06: no Rabi frequency is compared across orientations, so "not at the expense of driving speed" is untested.
- C-03: the explanation for Q1's lower coherence is plausible but untested.
- B-03: the match to homogeneous-strain theory is qualitative [C-003].
- A-01: the mismatch ratio from the stated composition is nearer 5 than 4.
- References [22] and [35] are the same work.
- Decay fit functions, exponents and the echo time convention are not stated.

## 6. References

The heterostructure, noise-projection and sweet-spot sources support their main uses [C-001, C-004, C-008]. The Si nanowire study supports the sweet-spot citation but not the 1/|B| statement [C-007]. The sweet-line theory supports the topology comparison in part [C-003]. Two benchmark sources named only in the checklist were not opened [C-010, C-011].

## 7. Methods

The g-tensor reconstruction is sound and reproducible from the published matrices. Repeated raw coherence traces are shown. Gaps: noise weights fitted to the data they explain, with a cap term that absorbs any unexplained dephasing; no uncertainties on β, ξ or Fig. 5; no decay model; field calibration not described; one double dot; data not yet released.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. T2* and echo against |B| at one region III point and one region I point, interleaved in one session (I-1).
2. Coherence along the protection plane from a low-ξ to a high-ξ orientation (I-1).
3. Noise weights fitted on a subset of orientations and tested on the rest (C-01, C-03).
4. Noise spectroscopy at (90.25°, 33°) (E-02).
5. A map of |β| or a restated meaning of "hotspot" (B-01).
6. A fitted field exponent, stated decay models and the data release.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: matching g-tensors | established |
| A-04: aligned quantization axes | established |
| C-01: common sweet spots from LSES mapping | established |
| C-02: concurrent suppression of both noises required | established in part |
| D-03: 396 µs Hahn echo | established |
| D-07: quality factor 364 | established |
| E-04: basis for larger devices | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | mismatch reduction and dislocation density | 1 | Partially Supported | Cosmetic | Medium |
| A-02 | matching g-tensors | 2 | Supported |  | High |
| A-03 | component differences | 1 | Supported |  | High |
| A-04 | aligned quantization axes | 2 | Supported |  | High |
| A-05 | Pauli spin blockade over in-plane angles | 1 | Supported |  | Medium |
| A-06 | comparison with Si-wafer pairs | 2 | Supported |  | Medium |
| A-07 | frequencies remain distinct | 1 | Supported |  | High |
| B-01 | what the zero contours enclose | 2 | Contradicted | Minor | Medium |
| B-02 | sweet lines near the equator | 1 | Supported |  | High |
| B-03 | agreement with homogeneous-strain theory | 2 | Partially Supported | Minor | Medium |
| B-04 | homogeneous strain inferred from small rotation ratio | 2 | Supported |  | Medium |
| C-01 | common sweet spots from LSES mapping | 2 | Supported |  | Medium |
| C-02 | concurrent suppression required | 2 | Partially Supported | Major | Medium |
| C-03 | why Q1 is less coherent | 2 | Partially Supported | Minor | Medium |
| C-04 | region III coherence times | 1 | Supported |  | High |
| C-05 | charge noise limits region III | 2 | Unsupported | Major | Medium |
| C-06 | hyperfine limit in region IV | 2 | Supported |  | High |
| D-01 | field independence of T2* | 1 | Supported |  | High |
| D-02 | Overhauser attribution | 2 | Partially Supported | Minor | Medium |
| D-03 | 396 µs Hahn echo | 2 | Supported |  | Medium |
| D-04 | 1/|B| scaling | 2 | Partially Supported | Minor | High |
| D-05 | precedent for 1/|B| | 1 | Partially Supported | Minor | High |
| D-06 | no cost in driving speed | 2 | Partially Supported | Minor | High |
| D-07 | quality factor 364 | 2 | Supported |  | High |
| D-08 | among the most coherent | 2 | Supported |  | Medium |
| D-09 | drift of Ramsey, stability of echo | 1 | Supported |  | High |
| D-10 | quality factors stated at 30 mT | 1 | Contradicted | Minor | High |
| E-01 | agreement with a nuclear-spin-free projection | 2 | Supported |  | High |
| E-02 | charge noise is the remaining limit | 2 | Partially Supported | Minor | Medium |
| E-03 | uniformity consistent with Ge-wafer growth | 2 | Supported |  | Medium |
| E-04 | basis for larger devices | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Stehouwer et al., Germanium wafers for strained quantum wells with low disorder, Appl. Phys. Lett. 123, 092101 (2023) | full_text | confirmed |
| C-002 | Wang et al., Operating semiconductor quantum processors with hopping spins, Science 385, 447 (2024) | full_text | confirmed |
| C-003 | Mauro et al., Geometry of the dephasing sweet spots of spin-orbit qubits, Phys. Rev. B 109, 155406 (2024) | full_text | confirmed |
| C-004 | Hendrickx et al., Sweet-spot operation of a germanium hole spin qubit with highly anisotropic noise sensitivity, Nat. Mater. 23, 920 (2024) | full_text | confirmed |
| C-005 | John et al., Robust and localised control of a 10-spin qubit array in germanium, Nat. Commun. 16, 10560 (2025) | full_text | confirmed |
| C-006 | Yu et al., Optimising germanium hole spin qubits with a room-temperature magnet, Commun. Phys. 9, 272 (2026) | full_text | confirmed |
| C-007 | Piot et al., A single hole spin with enhanced coherence in natural silicon, Nat. Nanotechnol. 17, 1072 (2022) | full_text | confirmed |
| C-008 | Stehouwer et al., Exploiting strained epitaxial germanium for scaling low-noise spin qubits at the micrometre scale, Nat. Mater. 24, 1906 (2025) | full_text | confirmed |
| C-009 | Seidler et al., Spatial uniformity of g-tensor and spin-orbit interaction in germanium hole spin qubits, arXiv:2510.03125 (2025) | full_text | confirmed |
| C-010 | Venitucci et al., Electrical manipulation of semiconductor spin qubits within the g-matrix formalism, Phys. Rev. B 98, 155319 (2018) | metadata | unverified |
| C-011 | Crippa et al., Electrical spin driving by g-matrix modulation in spin-orbit qubits, Phys. Rev. Lett. 120, 137702 (2018) | metadata | unverified |

## Appendix C: Limits of this review

- Cited works were mostly read as arXiv preprints; published versions were not opened, except the Si nanowire study (text only).
- The data repository is not yet released. Fig. 5 values were read from the figure.
- Recomputations use the rounded matrices printed in the Supplement and take them as correct.
- The entries of Supp. Table 1 were not traced to their sources, and the completeness of that comparison was not searched.
- Two checklist benchmark sources were not opened.
