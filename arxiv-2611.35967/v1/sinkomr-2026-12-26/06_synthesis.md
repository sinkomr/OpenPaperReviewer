# Review of "High-Temperature Interfacial Antiferromagnetism in Graphene-Confined EuO/Co Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.35967, v1 |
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

The paper reports that a nominally two-layer EuO film can be grown under graphene on 5 ML Co, that EuO and Co stay antiparallel up to 483 K, and that graphene above it is heavily n-doped. The growth of an ordered, mainly divalent EuO phase, selective oxidation of Eu rather than Co, heavy graphene doping, and opposite Eu and Co contrast in one large magnetic domain at 156, 300 and 483 K are visible in the figures. No finding is Critical. The most important limit is that the 483 K statement rests on a weak (about 1 %) Eu contrast in one field of view, in which the faceted feature shows the same sign as Co and the one null check cited (on over-oxidized Eu2O3) is in supplementary material that was not available. The thickness is not measured, the calculations use a different EuO lattice from the one observed, no spectrum before oxidation isolates the effect of EuO on graphene, and two sets of numbers (LEEM shifts, Fermi velocities) disagree with the figures. Verdicts over 45 claims: 21 Supported, 15 Partially Supported, 3 Unsupported, 3 Contradicted, 3 Cannot Evaluate.

**In plain language.** The authors built a very thin magnetic oxide hidden between a one-atom carbon sheet and a cobalt film. Their images show the oxide's magnetism pointing against cobalt's even when hot, but the hot-temperature signal is faint and one part of the image behaves differently. The claimed thickness, the supporting computer model and some numbers need more work.

## 2. What the paper establishes

- An ordered EuO(100) phase with three rotational domains forms in the graphene/Co stack (A-01, A-04, A-05); the staged growth is followed by LEED, XPS and LEEM-IV.
- Eu is predominantly divalent and Co stays largely metallic (B-01, B-02).
- In the large upper domain Eu and Co carry opposite XMCD contrast at all three temperatures, strongly so at 156 K (C-02 in part, C-03). If magnetic, order at 483 K cannot be bulk-like EuO (C-04). A mean-field estimate from the computed 27 meV per Eu (exchange field about 33 T, Eu polarization about 14 % at 483 K) shows the size is plausible.
- Eu 4f and O 2p bands are resolved, and graphene is heavily n-doped with linear pi branches (D-01, D-03, D-08, D-14); the gap is worded with suitable caution (D-07), as is the intensity at M (D-11).
- The computed model favours antiparallel alignment (E-01, E-04, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 483 K antiparallel statement has an unexplained exception and no inspectable artefact control (C-02)

In Fig. 2 the faceted region on the right is white in the Eu images at 156 and 300 K (d, f) and black at 483 K (h), while the Co images keep it dark. Measured from the figure, that region relative to the lower-left background reads Co +8.3, +4.0, +2.7 % and Eu -2.2, -2.3, +4.2 %: same sign at 483 K. The large upper domain does stay antiparallel (Eu -2.0, -0.85, -1.07 % against Co +8.4, +5.6, +5.9 %), and the small domains are not resolved in Eu at 483 K. The paper calls the feature a substrate defect used for alignment. Either it is magnetically different, which limits "antiparallel" to part of the field of view, or Eu-edge asymmetry of 4 % can arise without magnetism, which matters for a 1 % domain signal. The paper does report no detectable XMCD on over-oxidized Eu2O3 (Fig. S2, not supplied), but not for this field, the defect or a stated temperature that we can check. Pre-edge asymmetry images, azimuthal rotation and more regions would decide.

![XMCD-PEEM panels: Co (top) and Eu (bottom) at 156, 300 and 483 K](figures/fig2_xmcd.jpg)

*What to look at: the faceted shape at right in d and f (light) against h (black), and its dark appearance in c, e, g. From Fig. 2 of Jugovac et al., arXiv:2611.35967v1; cropped and enlarged from the embedded figure, nothing else changed.*

#### I-2: "Synthetic antiferromagnet" goes beyond antiparallel coupling (C-06)

The images show antiparallel contrast between an oxide film and a 5 ML Co film at zero field in the as-grown state. No moments, compensation, hysteresis or field response are given. What stands is an antiparallel-coupled EuO/Co interface; related work calls such bilayers synthetic ferrimagnets [C-003]. Element-specific loops and sum-rule moments would decide.

#### I-3: The thickness is nominal and not measured (A-03)

Two 1/3 ML Eu doses are stated, monolayer undefined. If it means one Eu per three graphene cells, the total is 1.27e15 cm^-2, or 1.67 EuO(100) planes (7.6e14 cm^-2 each). No thickness measurement or LEEM image is shown, and ref. [34], cited beside the statement, is about graphite on SiC [C-006]. The dose calibration and an independent thickness measurement would settle it.

#### I-4: Graphene's role in selective oxidation is not tested (B-03)

Oxidation under graphene was selective, but no Co/Eu sample without graphene received the same O2 dose. Eu's far stronger affinity for oxygen could give the same result.

#### I-5: The change of graphene caused by EuO formation is not measured (D-13)

ARPES is shown only after oxidation. Eu intercalation alone is reported to open a gap in graphene on Co (abstract of ref. [32], C-004). Spectra of Gr/Co and Gr/Eu/Co from the same preparation are needed.

#### I-6: The calculations model a different EuO lattice and agree only qualitatively (E-02, E-03)

The text describes two buckled honeycomb (111) layers; LEED shows square EuO(100). Fig. 4 has Dirac crossings at both Gamma and K, which indicates a sqrt3 graphene supercell (our inference), with in-plane Eu spacing near 4.3 A against 3.62 A measured. Against experiment the crossing is at 1.35 against 1.60 eV, the gap is not reproduced, and O 2p and the pi-band bottom differ by about 1 eV. "Excellent agreement" should read as qualitative, and the antiferromagnetic preference as a result for a model structure.

## 4. Minor and cosmetic points

- A-02: "semiconducting" is not measured.
- A-06: lattice constant has no uncertainty; A-07: intermediate "crystallites" not identified.
- A-08: a new O 1s component at 529.7 eV appears, the 529.2 eV one persists; ref. [20] gives no 529.7 eV value [C-001].
- A-10, A-11: Fig. 1g,h show a second shift of about 0.87 V (not 0.46 V) and a total of about 2.0 V; the 2.20 eV work function and its Gr/Co reference need revisiting (about 1.8 eV with the same implied reference).

![LEEM-IV low-voltage region](figures/fig1h_leem.png)

*What to look at: the spacing of the green and blue edges against the black to green spacing. From Fig. 1h of Jugovac et al., arXiv:2611.35967v1; cropped and enlarged from the embedded figure, nothing else changed.*

- D-04 (Contradicted): the dashed fit lines of Fig. 3c give about 7.1e5 m/s on the hole side (text 8.61e5) and 4.5 to 4.9 eV A on the short electron-side lines (text 5.19). No conclusion depends on the exact value, but t_eff would be about 2.2 eV.

![Linear fits at the K point](figures/fig3c_fits.png)

*What to look at: the dashed lines; the hole-side (lower) lines are clearly less steep than the quoted 8.61e5 m/s implies. From Fig. 3c of Jugovac et al., arXiv:2611.35967v1; cropped and enlarged from the embedded figure, nothing else changed.*

- B-04, C-01, D-15: rest only on supplementary figures.
- C-05: the cited proximity study measured above T_C at about 80 K only; room temperature is from its simulations [C-003].
- D-02: the pi bottom reads 9.0 +/- 0.5 eV and ref. [7] is not an example of strong hybridization [C-008].
- D-05: 9 % asymmetry is 1.6 sigma on the quoted errors and not resolved by the plotted lines. D-06 follows D-04.
- D-09: density holds for a linear cone only; D-10: the Fermi map shows a connected warped hexagon, not six separate pockets.
- F-01: device and quantum-technology routes are outlook.

## 6. References

Refs. [29], [32], [25], [21], [27], [33], [39], [42] support their use. [30], [7], [41] support in part. [20] supports T_C but not the O 1s value. [34] does not support the EuO thickness statement. [36] (abstract only; it does not state the Eu M5 energy) and [8] (record only) remain unverified. [32] was read as an abstract only.

## 7. Methods

Element-resolved imaging and spectroscopy on one instrument and staged in situ monitoring are strengths. Gaps: XMCD artefact checks; MDC-based ARPES analysis; dose and thickness calibration; graphene-free and before-oxidation controls; a DFT model of the observed lattice; uncertainties, sample counts, data statement and the Supporting Information.

## 8. What would settle the open questions

No Critical finding exists. In order of weight:

1. At 483 K: pre-edge asymmetry images, 180 degree azimuthal rotation, several regions, raw helicity images; then asymmetry against temperature.
2. Element-specific hysteresis loops and sum-rule moments.
3. ARPES before oxidation; MDC fits on Fig. 3c.
4. Eu dose calibration and thickness measurement.
5. DFT for an EuO(100) bilayer.
6. The same oxidation without graphene.
7. Supporting Information, LEEM raw curves, onset criterion.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Ordered EuO film at the buried interface | established |
| A-03: Two-layer, laterally homogeneous thickness | established in part |
| B-01: Oxidation is selective for Eu | established |
| B-02: Eu is predominantly divalent | established |
| B-03: Graphene as selective membrane | established in part |
| C-02: Antiparallel Eu and Co domains up to 483 K | established in part |
| C-03: Antiferromagnetic interfacial coupling | established |
| C-04: Exchange-stabilized, not bulk-like | established |
| C-06: Atomically thin synthetic antiferromagnet | established in part |
| D-08: Strong n-doping | established |
| D-13: EuO formation engineers graphene | established in part |
| D-14: Doped and renormalized pi bands | established |
| E-02: Calculations support the AFM state | established in part |
| E-03: Excellent agreement with theory | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ordered EuO film at the buried interface | 2 | Supported |  | Medium |
| A-02 | The EuO film is semiconducting | 2 | Unsupported | Minor | Medium |
| A-03 | Two-layer, laterally homogeneous thickness | 2 | Partially Supported | Major | Medium |
| A-04 | Eu intercalation at 540 K | 1 | Supported |  | Medium |
| A-05 | Three EuO(100) domains | 1 | Supported |  | High |
| A-06 | Lattice parameter 5.125 A | 1 | Partially Supported | Minor | Medium |
| A-07 | Intermediate oxide crystallites | 2 | Partially Supported | Minor | Medium |
| A-08 | O 1s at 529.7 eV matches literature | 1 | Partially Supported | Minor | Medium |
| A-09 | No hydroxyl or over-oxidized oxygen | 1 | Supported |  | Medium |
| A-10 | Mirror-mode shifts of 1.17 V and 0.46 V | 1 | Contradicted | Minor | High |
| A-11 | Total shift and 2.20 eV work function | 2 | Contradicted | Minor | High |
| B-01 | Oxidation is selective for Eu | 2 | Supported |  | Medium |
| B-02 | Eu is predominantly divalent | 1 | Supported |  | Medium |
| B-03 | Graphene as selective membrane | 2 | Partially Supported | Major | Medium |
| B-04 | Effects of over-oxidation | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | Domains of pristine Gr/Co | 1 | Cannot Evaluate | Minor | High |
| C-02 | Antiparallel Eu and Co domains up to 483 K | 3 | Partially Supported | Major | Medium |
| C-03 | Antiferromagnetic interfacial coupling | 2 | Supported |  | Medium |
| C-04 | Exchange-stabilized, not bulk-like | 2 | Supported |  | Medium |
| C-05 | Consistency with Fe/EuO and Co/EuO | 2 | Partially Supported | Minor | High |
| C-06 | Atomically thin synthetic antiferromagnet | 3 | Partially Supported | Major | Medium |
| D-01 | Eu 4f and O 2p bands | 1 | Supported |  | High |
| D-02 | Pi-band bottom at 9.46 eV | 1 | Partially Supported | Minor | Medium |
| D-03 | Linear branches | 1 | Supported |  | High |
| D-04 | Fermi velocities | 2 | Contradicted | Minor | Medium |
| D-05 | 9 % electron-hole asymmetry | 2 | Unsupported | Minor | High |
| D-06 | Effective hopping 2.55 eV | 2 | Partially Supported | Minor | Medium |
| D-07 | Apparent gap 0.67 eV | 2 | Supported |  | Medium |
| D-08 | Strong n-doping | 1 | Supported |  | High |
| D-09 | Carrier density | 2 | Partially Supported | Minor | Medium |
| D-10 | Six electron pockets | 1 | Partially Supported | Minor | Medium |
| D-11 | Intensity near M | 1 | Supported |  | High |
| D-12 | Eu states modify the Dirac cone | 2 | Supported |  | Medium |
| D-13 | EuO formation engineers graphene | 2 | Partially Supported | Major | Medium |
| D-14 | Doped and renormalized pi bands | 2 | Supported |  | Medium |
| D-15 | Doping after over-oxidation | 2 | Cannot Evaluate | Minor | High |
| E-01 | AFM favoured by 27 meV per Eu | 2 | Supported |  | Medium |
| E-02 | Calculations support the AFM state | 2 | Partially Supported | Major | Medium |
| E-03 | Excellent agreement with theory | 2 | Partially Supported | Major | Medium |
| E-04 | Eu moments 7 mu_B | 1 | Supported |  | High |
| E-05 | Weak graphene spin polarization | 2 | Supported |  | Medium |
| F-01 | Route to devices and quantum technologies | 2 | Unsupported | Minor | High |
| F-02 | 2D synthetic antiferromagnets are a challenge | 1 | Supported |  | Low |
| F-03 | Earlier EuO/graphene experiments | 1 | Supported |  | Medium |
| F-04 | Thickness dependence of T_C | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. [20] (10.1103/PhysRevLett.88.047201) | full_text | confirmed |
| C-002 | Ref. [29] (10.1103/PhysRevB.64.134409) | full_text | confirmed |
| C-003 | Ref. [30] (10.1038/s41598-024-70548-7) | full_text | confirmed |
| C-004 | Ref. [32] (10.1002/adma.202301441) | abstract | confirmed |
| C-005 | Ref. [33] (10.1038/s41598-018-34595-1) | full_text | confirmed |
| C-006 | Ref. [34] (10.1103/PhysRevB.77.075413) | full_text | confirmed |
| C-007 | Ref. [41] (10.1073/pnas.1100242108) | full_text | confirmed |
| C-008 | Ref. [7] (10.1103/PhysRevB.105.L241107) | full_text | confirmed |
| C-009 | Ref. [25] (10.1103/PhysRevLett.110.046603) | full_text | confirmed |
| C-010 | Ref. [27] (10.1021/acsami.8b04289) | abstract | confirmed |
| C-011 | Ref. [39] (10.1109/tmag.1969.1066661) | abstract | confirmed |
| C-012 | Ref. [36] (10.1063/1.3076044) | abstract | unverified |
| C-013 | Ref. [21] (10.1103/PhysRevB.106.054424) | abstract | confirmed |
| C-014 | Ref. [42] (10.1103/PhysRevLett.104.136803) | abstract | confirmed |
| C-015 | Ref. [8] (10.1016/j.carbon.2020.03.034) | metadata | unverified |

## Appendix C: Limits of this review

- Supporting Information (Figs. S1 to S5) was not available: no arXiv ancillary files.
- Ref. [32], [27], [39], [36], [21], [42] read as abstracts; [8] record only. Several publisher and repository hosts were not reachable.
- [20], [29], [30], [7], [25], [34], [41] read as arXiv versions.
- Values from figures come from low-resolution embedded images (110 to 220 ppi); XMCD percentages use a linear grey-scale conversion, a fixed image shift and reviewer-chosen regions.
- The DFT supercell is inferred from Fig. 4, not stated in the paper.
- No raw data were available. The benchmarks for some checklist items are reviewer judgement.
