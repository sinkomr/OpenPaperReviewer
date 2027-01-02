# Review of "Nuclear-Magnetic Interference Identifies Altermagnets and Electronic Band Symmetry"

| | |
|---|---|
| Paper | arXiv:2612.21177v1 |
| Notices on the paper | none found on the arXiv abstract page, https://arxiv.org/abs/2612.21177v1 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that the interference between nuclear and magnetic neutron scattering amplitudes (NM*) identifies altermagnets and that its zeros in reciprocal space contain the spin-degenerate planes of the electronic bands. It reports polarimetry at one reflection and half-polarized diffraction over many reflections on a strain- and field-prepared MnTe crystal. The symmetry algebra holds, and the polarimetry shows convincingly that the interference at (101) is large and real. Three things need narrowing. The classification leaves out compensated magnets whose sublattices no symmetry relates. The measured map is not a direct picture of the NMI nodes, because the projection factor adds zeros and the measured values do not match the calculation where it predicts zero. The general-probe claim needs prerequisites stated. The most important single reason is that the comparison between measured and calculated half-polarized data cannot be reproduced, and in one case exceeds the bound for the vertical axis the text implies.

**In plain language.** Neutrons with a chosen spin direction can tell apart two mirror-image magnetic states of a crystal, and the paper shows this clearly for one material. The pattern of where this signal vanishes is tied by symmetry to where the electrons' two spin states have equal energy. The measured map follows the prediction only in part, and the method works as an identification test only when some things about the material are already known.

## 2. What the paper establishes

- The symmetry relations: NM* vanishes for translation-related sublattices (A-02), is imaginary for PT antiferromagnets (A-03), is real for centrosymmetric altermagnets (A-04); a nonzero real part excludes the first two (A-05).
- Zeros of Re(NM*) forced by symmetry contain every symmetry-enforced spin-degenerate plane through the origin (D-01 to D-04), and the worked cases agree (D-05 to D-08). MnTe has the four planes stated (D-02).
- Pressure plus field cooling gives a predominantly single-domain MnTe crystal whose interference reverses with the field (B-01, B-03). The absence of other orientations after field cooling is well shown by Pyy = 1.001(3).
- At (101) and 300 K the NMI is real, with |Im/Re| within 0.05 (B-07, B-08).
- Odd-l reflections show large differences between the two incident spin states, and a three-dimensional set of them was measured (C-03, C-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The classification omits compensated magnets with unrelated sublattices (A-06)

Page 3 states that a compensated collinear magnet lacking PT and translation-time-reversal symmetry is altermagnetic. The paper's own abstract defines altermagnets by a rotation or mirror that relates the sublattices. A magnet with no operation relating them lacks PT and tT, is not altermagnetic by that definition, and has no symmetry forcing Re(NM*) to vanish. Such fully compensated ferrimagnets are discussed as a separate class by Y. Liu et al. [C-002], and ref. 3, which the paper cites for the premise, groups sublattices not connected by any symmetry with the ferrimagnets [C-007]. The paper's framework (p. 2) starts from a symmetry relating the sublattices, but the sentence does not carry that condition. A nonzero Re(NM*) identifies altermagnetism only once the sublattices are known to be symmetry related. **To resolve:** state that premise, or show how the data establish it.

#### I-2: The projected map is not a direct or quantitatively reproduced picture of the NMI nodes (C-06, C-09)

- The text says the measured projected map has the nodal planes of Re(NM*) itself. For the d1 domain the projection factor vanishes on (h0l), so the calculated projected map (Fig. 3e) has zeros along k = 0, where Re(NM*) is not zero (C-09). The measured values there are small but not zero, about the size of the scatter at zero predicted value.
- The measured map (Fig. 3d) shows nonzero points at several positions where Fig. 3e predicts zero, and Fig. 3c has differences up to about +/-45 a.u. at zero predicted value, against a largest value of about 210 (C-06).
- Equal predictions near +130 a.u. correspond to measured values of about 100 and 210.
- Calculation: for a vertical axis along [010], Eq. (9) limits the asymmetry at (1-11) to 0.375, whatever N and M are; Fig. 3b gives about 0.6. The orientation used is not stated, so the cause cannot be told from the paper: a different or tilted axis, other domains at 5 K, multiple scattering and extinction are possibilities.

![Observed and calculated projected maps](figures/fig3de.png)

*Compare the positions along the h axis: crosses in e, coloured spheres in d. From Fig. 3d,e of Xu et al., arXiv:2612.21177v1; cropped.*

**To resolve:** a reflection table with orientation, both intensities and uncertainties, a domain-weighted calculation with scale and polarization efficiency, and residuals.

#### I-3: The general-probe claim needs its prerequisites (E-02, E-03)

The abstract presents the NMI as a general bulk probe that identifies altermagnets and determines the symmetry of the splitting. What is shown needs: a q = 0 structure; sublattices already known to be related by a space-group operation; a domain population imbalance; and the space group, from which the nodes follow. NMI zeros can exceed band zeros (hematite, l = 0), so a map alone gives a superset of nodal planes. One material with established altermagnetism was measured. The protocol's domain selection relies on a field coupling to a weak ferromagnetic moment (p. 3), which not every altermagnet has. The paper's own statements that balanced samples give zero and that the correspondence runs one way answer part of this, but the abstract and Discussion do not carry them. McClarty et al. had already given the real-part criterion for centrosymmetric altermagnets [C-001]. **To resolve:** state the prerequisites, or apply the protocol to a material whose answer is unknown.

## 4. Minor and cosmetic points

- B-02: Pxx = 0.789(5) and Pzz = 0.843(5) should be equal by Eq. (8). The d4 fraction is 0.91 to 0.97 depending on which diagonal fixes |M/N|.
- B-04: the matrices behind 95(1)% d1 are not printed.
- B-05: after zero-field cooling Pyy = 0.946(3), which a d1/d4 mixture cannot give. About 11% of other orientations reproduces the diagonals, and then d4 is about 53%, not 60%. Nothing else rests on these numbers.
- B-06: separating population from |M/N| relies on an assumed moment of 1.47 muB with no source.
- C-01, C-02: the even-l null is stated but not shown.
- C-08: the observed map is partial, removes values below 2%, and its crosses are not defined.
- E-03: the protocol is said to apply to compensated collinear magnets; it needs a way to imbalance the domains, and only MnTe's handles are shown.
- Moment, form factor, DFT meshes and structures used in the calculations are not given; there is no data availability statement.

## 6. References

Refs. 38, 49, 50 and 31 support the statements they are cited for (read as preprints, in part except ref. 50) [C-003, C-001, C-004, C-005]. For the classification premise, the passages read of ref. 3 place sublattices unconnected by symmetry with the ferrimagnets, against the sentence as written [C-007]; the passages read of ref. 2 do not address it [C-006]; refs. 1 and 4-7 were not read [C-008 to C-012]. Ref. 48 had no open copy [C-013]. All 24 records checked matched.

## 7. Methods

Sound: field reversal as a control, exclusion of other orientations after field cooling, polarimetry at a large signal, and symmetry algebra. Gaps: unequal diagonal matrix elements, no shown even-l null, no HPND geometry or reflection table, no domain check for the HPND state, and no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. The HPND reflection table with orientations, intensities and a quantitative fit (I-2).
2. A second orientation or polarization axis that removes the projection zeros on (h0l) (I-2).
3. A statement of the premises of the classification and protocol (I-1, I-3).
4. A joint refinement of the SNP matrices, including all six domains and polarization efficiencies.
5. Even-l differences and the -c matrices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-08: the complex NMI of MnTe is real | established |
| C-07: HPND maps the projected NMI in three dimensions | established |
| D-04: NMI nodes contain band nodes | established |
| D-05: four further altermagnets agree | established |
| E-02: general bulk probe identifying altermagnets and splitting symmetry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Scalar NMI is origin independent | 1 | Supported |  | High |
| A-02 | No interference in tT antiferromagnets | 1 | Supported |  | High |
| A-03 | PT antiferromagnets: imaginary NMI | 1 | Supported |  | High |
| A-04 | Phase in altermagnets | 2 | Supported |  | High |
| A-05 | Re(NM*) excludes tT and PT | 2 | Supported |  | High |
| A-06 | Fingerprint of altermagnetism | 2 | Contradicted | Major | Medium |
| B-01 | Pressure and field select one domain | 2 | Supported |  | High |
| B-02 | 97% d4 after +c field cooling | 2 | Partially Supported | Minor | High |
| B-03 | Sign reverses with cooling field | 1 | Supported |  | High |
| B-04 | 95% d1 after -c field cooling | 1 | Cannot Evaluate | Minor | High |
| B-05 | Zero-field-cooled imbalance | 1 | Contradicted | Minor | Medium |
| B-06 | SNP gives population and NMI together | 2 | Partially Supported | Minor | Medium |
| B-07 | Bound on the imaginary part | 2 | Supported |  | Medium |
| B-08 | Complex NMI of MnTe is real | 2 | Supported |  | High |
| C-01 | Even-l reflections show no difference | 1 | Cannot Evaluate | Minor | High |
| C-02 | Net magnetization gives no interference | 1 | Cannot Evaluate | Minor | High |
| C-03 | Odd-l reflections differ | 1 | Supported |  | High |
| C-04 | NMI formula for d1 | 1 | Supported |  | High |
| C-05 | Weak difference at (101) | 1 | Supported |  | Medium |
| C-06 | Measurement agrees with calculation | 2 | Partially Supported | Major | Medium |
| C-07 | 125-reflection projected map | 2 | Supported |  | Medium |
| C-08 | Nodes in observed and calculated maps | 2 | Partially Supported | Minor | Medium |
| C-09 | Projected map displays the symmetry directly | 2 | Contradicted | Major | Medium |
| D-01 | Exchanging operations force nodes | 1 | Supported |  | High |
| D-02 | Four nodal planes in MnTe | 1 | Supported |  | High |
| D-03 | Band splitting obeys the same sign | 1 | Supported |  | High |
| D-04 | NMI nodes contain band nodes | 2 | Supported |  | High |
| D-05 | Calculations for four altermagnets | 1 | Supported |  | Medium |
| D-06 | Hematite has an extra NMI node | 1 | Supported |  | High |
| D-07 | MnF2 map | 1 | Supported |  | High |
| D-08 | CuFeS2 real part | 1 | Supported |  | Medium |
| E-01 | Prior HPND limits | 1 | Supported |  | High |
| E-02 | General bulk probe | 3 | Partially Supported | Major | Medium |
| E-03 | Protocol applies broadly | 2 | Partially Supported | Minor | Medium |
| E-04 | 1962 observation in MnF2 | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McClarty, Gukasov, Rau, arXiv:2410.10771v1 | abstract | confirmed |
| C-002 | Y. Liu et al., arXiv:2502.15308v1 | abstract | confirmed |
| C-003 | Z. Liu et al., PRX (ref. 38), arXiv:2509.19582v3 | abstract | confirmed |
| C-004 | Z. Liu et al., PRL (ref. 50), arXiv:2605.21616v1 | full_text | confirmed |
| C-005 | Faure et al. (ref. 31), arXiv:2509.07087v1 | abstract | confirmed |
| C-006 | Šmejkal, Sinova, Jungwirth (ref. 2), arXiv:2105.05820v2 | abstract | confirmed |
| C-007 | Šmejkal, Sinova, Jungwirth (ref. 3), arXiv:2204.10844v1 | abstract | confirmed |
| C-008 | Šmejkal et al. (ref. 1) | metadata | unverified |
| C-009 | P. Liu et al. (ref. 4) | metadata | unverified |
| C-010 | Mazin et al. (ref. 5) | metadata | unverified |
| C-011 | Song et al. (ref. 6) | metadata | unverified |
| C-012 | Jungwirth et al. (ref. 7) | metadata | unverified |
| C-013 | Alperin et al. (ref. 48) | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of the outside sources were not opened; the preprints were read, mostly in part. Ref. 3 was read only in the passage used. Ref. 48 and refs. 1, 4-7 were not read; E-04 rests on a later paper's mention of ref. 48.
- No reflection data, raw data or code were available. Values from Fig. 3 are read from the plot (about +/-5 a.u. in panel c; peak heights in panel b to a few percent).
- The asymmetry bound assumes a vertical axis along [010] at (1-11); the paper does not state the orientation per reflection.
- The six-domain estimate for B-05 assumes collinear moments of fixed size along the three a* directions, time-reversal balance in the two other pairs, and |M/N| from the paper's calculated matrix.
