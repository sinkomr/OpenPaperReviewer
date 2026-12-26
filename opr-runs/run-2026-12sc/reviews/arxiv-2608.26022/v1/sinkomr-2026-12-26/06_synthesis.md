# Review of "Symmetry Origins of the Field-Free Superconducting Diode Effect in the Kagome Superconductor CsV3Sb5"

| | |
|---|---|
| Paper | arXiv:2608.26022v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial (ref. [55] and the records-only refs. [49], [50] not read; no finding rests on them) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that encapsulated CsV3Sb5 flakes show no zero-field superconducting diode effect, that oxidation or etching produces one whose sign and size change from sweep to sweep, that an out-of-plane field fixes the sign, and that Ti-doped devices show none. It reads this as time-reversal-symmetry-breaking domains inherited from the charge-density wave. The sweep-to-sweep variation and the field-odd response under 0.1-0.2 T are shown. A zero-field diode effect with a nonzero average is not: in the repeated-sweep data read here, the difference between positive and negative switching currents averages to zero within error, which is what random switching currents alone would give (one temperature, 1.25 K, is an unexplained exception at about -0.8%). The interpretation in terms of domains, their training and a CDW origin therefore lacks support.

**In plain language.** A superconducting diode lets more current pass without resistance one way than the other. In these devices the current at which resistance appears is different each time it is measured, in both directions, and on average neither direction clearly wins. A magnetic field does make one direction win while it is on, but that happens in ordinary superconducting films too. So the data do not yet show a hidden magnetic order in the material.

## 2. What the paper establishes

- Device 1 and nine further hBN-encapsulated flakes show overlapping forward and backward sweeps at 1.8 K, at roughly the 1% level (B-01, B-02, B-03).
- Exposure of a flake to air splits its transition and lowers its onset (C-01).
- In etched and some oxidized devices single sweeps switch at different currents for the two polarities, and this changes between consecutive sweeps (D-01). It persists after 1 T field cooling and field removal (D-04). Showing repeated sweeps, not one, is a real strength: it exposes scatter that a single-sweep study would report as a diode effect.
- In Device 13, a field of +/-0.1 T gives a nonreciprocity of fixed sign, odd in field; at +/-0.2 T it is about 1% and reproducible (D-07).
- Two Ti-substituted devices show reciprocal sweeps (E-02) and Ti doping removes long-range CDW order (E-01).
- The symmetry statement that inversion breaking is needed is standard (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: No zero-field nonreciprocity beyond switching scatter (C-04, C-05, D-05, D-06, F-01)

For the etched devices the forward-minus-backward switching current, read from Figs. S6-S9 (+/-0.2 uA), is +0.3 +/- 1.5, -0.5 +/- 1.2, +0.5 +/- 2.6 and +1.5 +/- 2.3 uA (mean and standard error, six pairs each). Each polarity alone varies from ramp to ramp by a similar amount (Device 13: Ic+ 35.6 to 46.2 uA). Two independent random switching currents would give eta of either sign, centred on zero. Switching currents are expected to be random [C-010].

The paper's answer is that the diode itself is stochastic. A diode state shared by the two ramps of a pair would then make Ic+ and Ic- differ more than two ramps of one polarity do. They do not: pooled over 24 pairs the root-mean-square differences are 4.5 and 4.6 uA. A state that changes between the two ramps cannot be told from switching scatter.

What does count for the authors: single sweeps of pristine devices coincide while activated devices often differ by several percent, and the etched Ti device does not scatter. So activation changes the switching, by a large and unexplained amount; that is not yet nonreciprocity. In Fig. 3e all six sweeps at 1.25 K are negative (-0.8 +/- 0.2%), but five of six at 1.0 K are positive and all 36 average +0.8 +/- 0.5%.

The time traces of Fig. S12 show no telegraph switching at four fixed currents, but do not test ramp-to-ramp scatter. Trapped flux changing between ramps is a second ordinary source and no remanence procedure is stated. Resolution: several hundred ramps per polarity and device; compare the means, and the spread of Ic+ - Ic- with same-polarity differences. A difference in either would overturn this finding.

#### I-2: Field response does not show training or domain selection (D-09)

Control is shown only with the field on. Cooling in 1 T and removing the field leaves mixed signs (Fig. S8; the starting temperature is not stated), so no memory is demonstrated, in contrast to the earlier normal-state field-training report [C-002]. A field-odd diode effect from vortex edge barriers and screening currents appears in ordinary superconducting films [C-005]; at 0.1 T about 48 flux quanta pass through each square micrometre.

#### I-3: The Ti control does not isolate the CDW (E-03)

The oxidized Ti device differs in transition temperature (about 1.5 K against 3-4 K) and critical current. The etched Ti device has sharp switching that reproduces from sweep to sweep, the authors' best point, but the scatter it lacks is not shown to be a diode effect. Short-range CDW order survives Ti substitution [C-007]. The absence of a difference in two devices cannot be assigned to the removal of CDW order.

### 3.2 Major

#### I-4: The pristine null does not carry the general statement (B-04)

The pristine devices are shown as single sweeps at 1.8 K; the activated ones were swept repeatedly, some down to 0.25 K. Zero-field diode signals have been reported in CsV3Sb5 flakes without intentional asymmetry [C-001, C-002], including hBN-encapsulated flakes of 30 and 65 nm (preprint [C-003]); 155 nm showed none. The paper's thicknesses are 21-76 nm. The established statement is: no difference above about 1% in these ten devices at 1.8 K.

#### I-5: Large efficiencies depend on an unstated onset criterion (C-02, C-03, D-03)

![Fig. 2c: forward and backward dV/dI with the onset markers](figures/fig2c_crop.png)

*What to look at: the curves nearly coincide above the foot, while the dashed onset markers sit at about 4 and 45 uA. From Fig. 2c of Liu et al., arXiv:2608.26022v1; cropped and enlarged.*

At fixed dV/dI levels of 0.05, 0.1, 0.25 and 0.5 ohm the same curves give eta of about 10%, 6%, 3% and 2%, against 83.61% quoted. The S3 panels state a 10 uA AC excitation, larger than the 4 uA backward onset. By the supplement's account a diode response appears in one of three sweeps at two oxidation stages and in none at another. In Fig. S4e, f nearly coincident curves are assigned -30.86% and -14.07%.

#### I-6: Vortex physics is not excluded by the in-plane estimate (D-10)

The Fig. S10 estimate (0.59 T parallel entry field) covers an aligned field on a uniform film. It does not cover the out-of-plane data, misalignment (1 degree of 0.3 T is about 5 mT) or edges [C-005].

## 4. Minor and cosmetic points

- A-02: (P x B) . I applies to polar superconductors, not to every noncentrosymmetric one.
- A-04: ref. [34], cited for Kerr evidence, reports a null result [C-004].
- A-05: earlier work on CDW inheritance (refs. [17], [39]) is not discussed; [39] appears only inside a block citation [C-002].
- C-06: after the second stage the transition changes little; the supplement says superconductivity is destroyed at final oxidation, but Fig. S3j-l show transitions.
- C-07: in Eq. 2 the term is (P x B) . I. A surface oxidation gradient has P along c, as has a field trained out of plane, so it vanishes; the in-plane component from edges or disorder (named on p.7) should be identified.
- D-05: Fig. S12 excludes telegraph switching at four bias points, not ramp-to-ramp scatter (part of I-1).
- D-02: mean |eta| is not monotonic in temperature; at 1.25 K all six values are negative.
- D-08: Device 14 was measured at only one out-of-plane field and sign.
- Device labels conflict (Fig. 2 and S3; text and S4; S13/S14 panels and captions).
- "generally should generally" in the abstract; "same fabrication protocol used for the pristine devices" on p.6 appears to mean the oxidized or etched ones.

## 6. References

Refs. [31] supports and [29] supports in part (sister compound) the CDW-state statements; [34] contradicts its use; [3] supports the symmetry relation for polar superconductors only; [17] supports TRS-breaking inference and reports a zero-field diode effect in unmodified flakes; [39] addresses the CDW-inheritance question directly; [8] supports its generic use; [55] could not be read.

## 7. Methods

Sound: hBN-encapsulated baseline, before/after measurement of one device, repeated sweeps, field reversal in Device 13. Gaps: no onset criterion; large AC excitation where stated; no switching distributions; no remanence procedure; controls not matched; conflicting device records; data on request only.

## 8. What would settle the open questions

The first two form the smallest set that would resolve the Critical findings.

1. Several hundred alternating-polarity ramps per device at zero field: histograms, difference of means, and the spread of Ic+ - Ic- against same-polarity differences, on activated, pristine and Ti devices.
2. A field-memory test: apply and remove +/-B through each candidate ordering temperature and count zero-field polarity; remanence calibrated.
3. A matched control (Ti series or pressure) at equal T/Tc and similar switching sharpness.
4. DC V(I) with a voltage criterion; eta against criterion; pulsed or order-reversed sweeps against heating.
5. Devices with mirrored in-plane edge asymmetry: the sign of a symmetry-allowed effect should mirror.
6. A device table and deposited raw sweeps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: no intrinsic SDE in pristine CsV3Sb5 | established in part |
| C-04: oxidation or etching activates a large nonreciprocal supercurrent | not established |
| D-01: sweep-dependent polarity and magnitude | established |
| D-06: indicates TRS-breaking domains | not established |
| D-07: field stabilizes the response | established |
| D-09: field selects preexisting domains | not established |
| E-02: no SDE in Ti-doped devices | established |
| E-03: TRS breaking linked to CDW order | not established |
| F-01: symmetry requirements established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Centrosymmetry forbids SDE | 1 | Supported | none | High |
| A-02 | Form of the diode invariant | 1 | Partially Supported | Minor | High |
| A-03 | CDW-state TRS breaking reported | 1 | Supported | none | Medium |
| A-04 | Kerr and muSR implicate TRS breaking | 1 | Partially Supported | Minor | High |
| A-05 | Origin of TRS breaking unresolved | 2 | Partially Supported | Minor | Medium |
| B-01 | Superconducting transition of Device 1 | 1 | Supported | none | High |
| B-02 | Device 1 is reciprocal | 1 | Supported | none | Medium |
| B-03 | Ten pristine devices reciprocal | 2 | Supported | none | Medium |
| B-04 | No intrinsic SDE in pristine CsV3Sb5 | 3 | Partially Supported | Major | Medium |
| C-01 | Oxidation changes the transition | 1 | Supported | none | Medium |
| C-02 | Clear diode response on further oxidation | 3 | Partially Supported | Major | High |
| C-03 | Efficiency of 83.61% | 3 | Unsupported | Major | High |
| C-04 | Activation of a large nonreciprocal supercurrent | 3 | Unsupported | Critical | High |
| C-05 | Etched device shows SDE | 2 | Partially Supported | Major | High |
| C-06 | Continued oxidation destroys transition | 1 | Partially Supported | Minor | High |
| C-07 | Fixed polar axis allows the SDE | 2 | Partially Supported | Minor | High |
| D-01 | Sweep-to-sweep variation | 2 | Supported | none | High |
| D-02 | Temperature dependence | 2 | Partially Supported | Minor | High |
| D-03 | Oxidized-device range | 2 | Unsupported | Major | High |
| D-04 | Survives field cooling | 2 | Supported | none | High |
| D-05 | Time-dependent fluctuations ruled out | 2 | Partially Supported | Major | High |
| D-06 | Stochasticity indicates TRS-breaking domains | 3 | Unsupported | Critical | High |
| D-07 | Field stabilizes polarity and amplitude | 2 | Supported | none | High |
| D-08 | Device 14 shows the same evolution | 2 | Partially Supported | Minor | High |
| D-09 | Field selects preexisting domains | 3 | Unsupported | Critical | High |
| D-10 | Not vortex physics | 2 | Unsupported | Major | Medium |
| E-01 | Ti doping removes long-range CDW | 1 | Supported | none | Medium |
| E-02 | No SDE in Ti-doped devices | 2 | Supported | none | Medium |
| E-03 | TRS breaking is tied to CDW order | 3 | Unsupported | Critical | High |
| F-01 | Symmetry requirements established | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Le et al., Superconducting diode effect and interference patterns in kagome CsV3Sb5, Nature 630, 64 (2024) (doi:10.1038/s41586-024-07431-y) | full_text | confirmed |
| C-002 | Ge et al., Nonreciprocal superconducting critical currents with normal state field trainability in kagome superconductor CsV3Sb5, Nat. Commun. 17, 6056 (2026) (doi:10.1038/s41467-026-72799-6; read as arXiv:2506.04601v2) | full_text | confirmed |
| C-003 | Zhang et al., Thickness-driven crossover from conventional to chiral nonreciprocal superconductivity in kagome metal CsV3Sb5, arXiv (2026) (arXiv:2605.29665) | full_text | confirmed |
| C-004 | Saykin et al., High resolution polar Kerr effect studies of CsV3Sb5, Phys. Rev. Lett. 131, 016901 (2023) (doi:10.1103/PhysRevLett.131.016901) | full_text | confirmed |
| C-005 | Hou et al., Ubiquitous superconducting diode effect in superconductor thin films, Phys. Rev. Lett. 131, 027001 (2023) (doi:10.1103/PhysRevLett.131.027001) | full_text | confirmed |
| C-006 | Nadeem, Fuhrer and Wang, The superconducting diode effect, Nat. Rev. Phys. 5, 558 (2023) (doi:10.1038/s42254-023-00632-w) | full_text | confirmed |
| C-007 | Yang et al., Titanium doped kagome superconductor CsV3-xTixSb5 and two distinct phases, arXiv (2021) (arXiv:2110.11228) | full_text | confirmed |
| C-008 | Wu et al., Competitive charge density waves in the doped kagome superconductor CsV3-xTixSb5, Phys. Rev. B 112, 144512 (2025) (doi:10.1103/ls5k-8q3d) | metadata | unverified |
| C-009 | Xu et al., Three-state nematicity and magneto-optical Kerr effect in the charge density waves in kagome superconductors, Nat. Phys. 18, 1470 (2022) (doi:10.1038/s41567-022-01805-7) | full_text | confirmed |
| C-010 | Vedin and Lidmar, Switching current distributions in superconducting nanostrips, arXiv (2024) (arXiv:2406.19024) | full_text | confirmed |
| C-011 | Mielke et al., Time-reversal symmetry-breaking charge order in a kagome superconductor, Nature 602, 245 (2022) (doi:10.1038/s41586-021-04327-z) | full_text | confirmed |
| C-012 | Wu et al., Nonreciprocal charge transport in topological kagome superconductor CsV3Sb5, arXiv (2022) (arXiv:2210.10437) | full_text | confirmed |
| C-013 | Guguchia et al., Tunable unconventional kagome superconductivity in charge ordered RbV3Sb5 and KV3Sb5, Nat. Commun. 14, 153 (2023) | metadata | unverified |
| C-014 | Graham et al., Depth-dependent study of time-reversal symmetry-breaking in the kagome superconductor AV3Sb5, Nat. Commun. 15, 8978 (2024) | metadata | unverified |

## Appendix C: Limits of this review

- Values from plots were read from 300 dpi renders; no raw data were available. The statistics of I-1 use six pairs per dataset and cannot exclude a mean asymmetry of a few uA.
- The threshold analysis of Fig. 2c reads overlapping plotted lines (about +/-3 uA).
- Sources were read as arXiv versions; published versions were not opened. Refs. [49], [50] and [55] were not read. [3], [17], [29], [31] and [8] were read in the relevant passages, not cover to cover.
- The AC amplitude is stated only in the Fig. S3 panels; whether it is rms or peak, and its value elsewhere, is unknown.
- Zhang et al. (arXiv:2605.29665) is an unrefereed preprint.
