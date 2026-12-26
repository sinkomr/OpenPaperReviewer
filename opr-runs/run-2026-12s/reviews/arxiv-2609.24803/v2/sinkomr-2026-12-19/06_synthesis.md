# Review of "Interface engineering of spin triplet Cooper pairs for spin-valve implementation"

| | |
|---|---|
| Paper | arXiv:2609.24803, version v2 (26 Sep 2026); main text and supplementary figures S1, S2 read |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review; the intake question was not asked because the run was automated) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Nb/Pt/Ni/Pt/Nb nano-pillars grown with a rougher bottom Nb layer show, at 2 K, a hysteretic resistance step of about 0.2-0.4 Ω between the Ni switching fields whose sign reverses with the bias current, while three smooth-interface devices show nothing above about 0.3 mΩ, and it ascribes the step to a "triplet spin moment" in the Pt that is switched by the current. The measurements themselves are shown and hold up as observations (D-01, D-02, D-05). The attribution does not: no spin polarisation of the Pt is measured, the rough devices have a broad superconducting transition and a finite resistance at 2 K whose origin (barrier or electrode) the paper does not give (so the step may come from electrode material in its transition or from another ordinary origin), the bias current is not stated, and the theory cited for the effect is for a zero-voltage supercurrent in a lateral contact. The roughness mechanism (Rashba coupling and an out-of-plane Ni moment) is also not shown, and the Rashba premise (no interface coupling unless the interface is rough) is argued in one line with no calculation. The most important reason is that the explanation for the step is inferred from the step itself, with none of the controls (above Tc, weak-SOC interlayer, current dependence) that would tell a superconducting origin from the alternatives.

**In plain language.** The authors made tiny metal pillars with a thin platinum and nickel layer between two niobium superconducting contacts. In some pillars, made with rougher niobium, the electrical resistance at 2 K jumps by a few tenths of an ohm when the nickel's magnetism flips, and the jump changes sign when the current is reversed. The authors say this is caused by special paired electrons that carry spin. The jump is real in their data, but the data do not show that special pairs cause it, because the rough pillars still show a finite resistance on a broad superconducting transition and more ordinary effects could give the same pattern.

## 2. What the paper establishes

- Roughness and growth: raising the sputtering pressure of the bottom Nb gives markedly rougher Nb films (A-01; A-02 in part), and the Ni switching window at 10 K is wider in the rough devices (B-03).
- Tc: Nb/Pt/Ni trilayers have a Tc 0.17-0.39 K below a Nb/Ni film (C-01).
- Transport observations (as observations): three smooth devices show no 2 K step down to about 0.3 mΩ (D-01); the rough devices show a hysteretic step of 0.2-0.4 Ω at the Ni switching fields (D-02) that reverses with the bias current (D-04, in part) and shrinks from about 0.42 to 0.09 Ω between 2 and 4 K (D-05).
- Methods done well: careful vacuum practice in film growth; the raw R(H) curves are shown beside ΔR; supplementary devices of both types are shown; the milling steps are described.
- Citations: the null result of Satchell et al. for canted Co/Ni with Pt is reported correctly (C-07 in part), and the ≈ 1 mΩ comparison value matches Fig. 4c of the authors' earlier work (D-06, in part).

## 3. Main problems

### 3.1 Critical

#### I-1: The triplet origin of the resistance step is inferred, not shown, and ordinary alternatives are untested (E-01, E-07; with E-05 and D-03)

What is shown is a resistance that is odd in the bias current and in the Ni magnetisation, in rough devices only. The paper presents this as proof of a current-induced triplet spin moment in Pt (E-01) and as a route to integrate triplet polarisation into spintronics (E-07); the claimed dependence on conversion efficiency (E-02) is rated Partially Supported, Major, and is in I-4.

- No measurement of the Pt spin polarisation is made. The inference rests on the step itself, on a Tc series that has no Nb/Pt or angle control (C-03), and on theory for another regime (I-2).
- The rough devices have a broad transition (8.3 K to about 3 K, then a plateau at ≈ 0.44 Ω below ≈ 2.7 K, Fig. S2a, b) and R at 2 K spans 0.02-0.68 Ω within one field sweep (Fig. 4a); the smooth devices sit at 0.07 Ω (Fig. S1a, c). The paper does not say whether the 0.44 Ω is barrier or electrode resistance, and it cannot be settled by estimate: the authors' own thinner stack shows a barrier-dominated 0.42-0.49 Ω (C-004). That earlier work restricts its readout to a window where the electrodes are not resistive; the rough devices' R(T) has no such window between about 4 K and Tc (R rises from ≈ 0.7 Ω to several Ω).
- Ordinary alternatives are not excluded: a response of electrode material in its transition to the Ni stray field, with the non-reciprocity expected of a magnetised, inversion-asymmetric superconductor; a normal-state origin with the symmetry of the unidirectional magnetoresistance of Pt/ferromagnet bilayers (C-007; its size in the source is milliohms, so this is a point about symmetry, not magnitude); a contact-geometry or Hall-type admixture, given the field-odd 0.5 Ω background of Fig. 4(a); a difference in Nb quality between the two sets (A-03, C-08). The paper's two exclusions of a normal spin-Hall contribution (E-05) do not separate the cases: Pt's normal spin-Hall effect is not governed by Nb quasi-particles, and the smooth devices' sensitivity (0.3 mΩ on 0.07 Ω) would not reveal a small normal-state effect. The "clear signature of a spin valve" (D-03, Minor) is a sign pattern shared by these alternatives.
- A symmetry check leaves a gap: a current along z through a flat, rotationally symmetric stack gives no in-plane axis for a net M_S collinear with the field; the paper names no symmetry-breaking element.
- The bias current is not stated, nor are the measurement scheme and the number of devices.

What would resolve it: ± bias measurements of the same device above and below the Nb Tc and against current magnitude; a control with Pt replaced by a weak-SOC metal; the same stack with electrodes that are fully superconducting at the measurement temperature.

### 3.2 Major

#### I-2: Premises taken from theory and Tc data are not shown for these devices (C-09, E-04, C-03)

The triplet spin-Hall moment is taken from Mal'shukov and Chu (C-001), whose model is a lateral 2D Josephson contact at zero voltage with a stationary supercurrent; the paper's devices are vertical, resistive and, by its own statement, not shown to be Josephson-coupled (p. 5). It asserts that coupling is not needed (E-04) without a theory for that case. The Tc suppression of Fig. 1 is said to "confirm" triplet correlation (C-03), but the cited work ties such suppression to non-collinear magnetism (C-006), and there is no Nb/Pt reference. The polarisation of Pt (C-09) is therefore a premise, not a result. Resolution: a measurement of the Pt polarisation, a Nb/Pt Tc series, a theory for the dissipative vertical case.

#### I-3: The roughness mechanism is not shown, and its Rashba premise is not established (A-03, B-02, C-04, C-05, E-03)

The pressure change is real and the multilayer cross-sections of that set look wavier, but interface roughness of the stacks is not measured (A-03) and other consequences of growth pressure on the Nb (grain structure, Tc, resistivity) are not excluded. An out-of-plane Ni component is inferred from in-plane loops that cannot show one and whose saturation fields are not readable from the plotted curves (B-02, B-01). The statement that a flat interface has no Rashba field because E ∥ p (C-04) takes p to be the bias-current direction, but H_R acts on each electron's momentum, so electrons with in-plane momentum feel it at a flat interface; the sentence is one line with no calculation. The cited model of Bergeret and Tokatly (C-002) takes Rashba and Dresselhaus coupling of a flat layer as given, with no role for roughness, and puts the generation condition on those constants and the magnetisation direction (for in-plane magnetisation αβ ≠ 0 and h_y ≠ h_z). The condition is then claimed to be satisfied in the rough devices (C-05); a canted Co/Ni multilayer with Pt gave no triplet signal in the cited experiment (C-003). The "interface engineering" of the title is therefore supported only as the statement that the bottom Nb was grown at a higher pressure (E-03). Resolution: cross-section TEM of both sets, Nb Tc and resistivity at both pressures, out-of-plane and angle-dependent M(H).

#### I-4: A presence/absence contrast is read as a dependence on conversion efficiency (E-02)

The abstract says the magnitude of the effect "depends on the efficiency of singlet-triplet Cooper pair conversion". The paper has two sets that differ in growth pressure and, as the R(T) curves show, in the width of the electrode transition and probably in Nb quality, with unmatched Ni thicknesses; no efficiency is measured and none is varied in steps. The body of the paper is more careful (p. 5: the valve-like behaviour in rough devices only "is consistent with the hypothesis" of enhanced conversion), and that narrower form is what the data support; this is why the claim is Partially Supported and Major, not Unsupported and Critical. Resolution: a graded roughness series with matched Ni thickness and an independent proxy for conversion.

## 4. Minor and cosmetic points

- D-03 (Minor; first rated Major, see 07_verification.md): the sign pattern called "a clear signature of a spin valve" is not specific to a spin valve; the mechanism consequence is carried by E-01 and E-05.
- A-02 (Minor): the quoted RMS of about 1 nm for the low-pressure film does not fit a 1.1 nm full-scale image.
- A-04 (Minor): Nb is 160 nm in the Methods and 120 nm in the Fig. 3 caption.
- B-01 (Minor): the quoted saturation fields (130, 90 mT) cannot be read from Fig. 2(c), where both curves reach 1.0 only near 200 mT.
- C-02 (Minor): the rise of Tc with d_Pt is non-monotonic (7.93 K at 15 nm, 7.84 K at 20 nm).
- C-07 (Minor): the Satchell et al. attribution omits their second explanation and adds the junction size.
- C-08 (Minor): the hedged reading of the delayed transition as pair drainage is untested; the cited work reports 10-100 mK shifts.
- C-06 (Minor): [30]-[33] were not opened; the statement that triplets were "experimentally proved" could not be judged.
- D-04 (Minor): ΔR at ±I differs by 25 % (Fig. 4d) and a factor of two (Fig. S2c); Fig. S2(d) changes sign; the devices in S2(c), (d) are not identified.
- D-06 (Minor): "an order of magnitude enhancement" in the Introduction against ≈ 1 mΩ to ≈ 400 mΩ in the Discussion (a factor of 400); the comparison is of different stacks, temperatures and currents.
- E-06 (Minor): independent switching by current at fixed field is not shown.
- Figure and label slips: the Tc plot is called "Figure 2" in the text, the AFM images "the inset of Fig. 2(a)"; the Fig. 3 caption's panel letters do not match the figure; the Fig. 4d caption has an unexplained second 2 K curve and unlabelled temperatures; the Fig. S2 caption says (d) shows both polarities.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Read in full: [34] (Supports in part, C-004), [18] (Supports in part, C-001), [27] (Supports in part, C-002), [28] (Supports in part, C-003), [42] (Supports in part, C-005), [35] (Supports in part, C-006); and, brought in by the review, Avci et al. (C-007). Not opened (record confirmed only): [30]-[33], [36], [38], [39], [41]; [40] and the remaining background references were not looked up. All 15 records looked up matched their reference text.

## 7. Methods

Sound: growth under well-controlled vacuum; the milling steps described; raw R(H) shown next to ΔR; the null and positive devices both shown. Gaps: bias current and measurement scheme; the state of the electrodes during the readout; no above-Tc or weak-SOC control; no measurement of the stack interfaces or of an out-of-plane Ni moment; no Nb/Pt Tc reference; no count of devices; no uncertainties; data only on request (Phase 5).

## 8. What would settle the open questions

1. (Resolves I-1.) The same device with ± bias above and below the Nb Tc, and ΔR against current magnitude; state the current and the scheme.
2. (Resolves I-1.) A control with Pt replaced by a weak-SOC metal, and a device whose electrodes are fully superconducting at the readout temperature.
3. (I-3.) Cross-section TEM roughness of both sets; Nb Tc and resistivity at both pressures; out-of-plane M(H).
4. (I-2.) Tc of Nb/Pt bilayers and its dependence on the Ni magnetisation angle; a measurement of the Pt spin polarisation.
5. A device table with every device made, its area, resistance, Ni thickness and ΔR.

The smallest set that would resolve the Critical finding is items 1 and 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: no 2 K step in smooth devices | established |
| D-02: 0.2-0.4 Ω steps at the Ni switching fields in rough devices | established |
| E-01: the spin valve is enabled by a current-induced triplet spin moment | not established |
| E-02: the magnitude depends on the conversion efficiency | not established; the presence/absence contrast is consistent with it (p. 5) |
| E-03: roughness introduced to give Rashba coupling and an out-of-plane moment | established in part (roughness was introduced; the two effects are not shown) |
| E-07: a novel route to integrate triplet polarisation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Higher pressure gives rougher Nb | 1 | Supported | none | Medium |
| A-02 | RMS 2.1 nm and ~1 nm | 1 | Partially Supported | Minor | Medium |
| A-03 | Roughness propagates up the stack | 2 | Partially Supported | Major | Medium |
| A-04 | Nb 160 nm and Pt 15 nm in all cases | 1 | Contradicted | Minor | High |
| B-01 | Saturation fields 130 and 90 mT | 1 | Partially Supported | Minor | Medium |
| B-02 | Out-of-plane Ni component at the rough interface | 2 | Unsupported | Major | Medium |
| B-03 | Rough devices have broader MR | 1 | Supported | none | Medium |
| C-01 | Tc suppressed in all trilayers | 1 | Supported | none | Medium |
| C-02 | Tc rises with Pt thickness (exchange field) | 1 | Partially Supported | Minor | Medium |
| C-03 | Tc drop confirms triplets in Pt | 2 | Unsupported | Major | Medium |
| C-04 | Rashba field vanishes at a flat interface | 2 | Unsupported | Major | Medium |
| C-05 | Canting condition satisfied in rough devices | 2 | Unsupported | Major | Medium |
| C-06 | Triplets at Nb/Pt experimentally proved [30]-[33] | 2 | Cannot Evaluate | Minor | Low |
| C-07 | Satchell attribution of the null result | 1 | Partially Supported | Minor | High |
| C-08 | Delayed transition as pair drainage | 2 | Unsupported | Minor | Medium |
| C-09 | Triplet polarisation induced in Pt | 3 | Unsupported | Major | Medium |
| D-01 | Smooth devices featureless at 2 K | 2 | Supported | none | Medium |
| D-02 | Rough devices switch at 2 K | 2 | Supported | none | Medium |
| D-03 | Opposite switching is a clear spin-valve signature | 2 | Partially Supported | Minor | Medium |
| D-04 | Reverses with current; reproducible | 2 | Partially Supported | Minor | Medium |
| D-05 | ΔR falls between 2 and 4 K | 1 | Supported | none | Medium |
| D-06 | Order-of-magnitude enhancement over earlier work | 1 | Partially Supported | Minor | Medium |
| E-01 | Triplet spin moment enables the spin valve | 3 | Unsupported | Critical | Medium |
| E-02 | Effect depends on conversion efficiency | 3 | Partially Supported | Major | Medium |
| E-03 | Roughness introduced for Rashba and out-of-plane moment | 2 | Partially Supported | Major | Medium |
| E-04 | Josephson coupling not required | 3 | Unsupported | Major | Medium |
| E-05 | Normal spin-Hall effect excluded | 2 | Unsupported | Major | Medium |
| E-06 | Controllable by field or by current | 2 | Partially Supported | Minor | Medium |
| E-07 | Novel route to integrate triplet polarisation | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mal'shukov & Chu, PRB 78, 104503 (2008) [18] | full_text | confirmed |
| C-002 | Bergeret & Tokatly, PRB 89, 134517 (2014) [27] | full_text | confirmed |
| C-003 | Satchell, Loloee, Birge, PRB 99, 174519 (2019) [28] | full_text | confirmed |
| C-004 | Nayak et al., arXiv:2605.17066 (2026) [34] | full_text | confirmed |
| C-005 | Banerjee et al., PRB 97, 184521 (2018) [42] | full_text | confirmed |
| C-006 | Flokstra et al., PRB 91, 060501(R) (2015) [35] | full_text | confirmed |
| C-007 | Avci et al., Nat. Phys. 11, 570 (2015) | full_text | confirmed |
| C-008 | Flokstra et al., Nat. Commun. 14, 5081 (2023) [30] | metadata | unverified |
| C-009 | Jeon et al., Nat. Mater. 17, 499 (2018) [31] | metadata | unverified |
| C-010 | De Vasconcellos Neto et al., ACS Appl. Nano Mater. 9, 8227 (2026) [32] | metadata | unverified |
| C-011 | Paschoa et al., Appl. Phys. Lett. 124 (2024) [33] | metadata | unverified |
| C-012 | Rao et al., Thin Solid Films 805, 140503 (2024) [38] | metadata | unverified |
| C-013 | Stoeffler & Gautier, PRB 44, 10389(R) (1991) [39] | metadata | unverified |
| C-014 | Zhao et al., PRB 60, 1216 (1999) [41] | metadata | unverified |
| C-015 | Singh et al., PRX 5, 021019 (2015) [36] | metadata | unverified |

## Appendix C: Limits of this review

- [30]-[33], [36], [38], [39] and [41] were not opened; the statements of the paper that rest on them (C-06, A-01 in part, B-01 and B-02 in part, C-03 in part) are not judged against them. [40] and the other background references were not looked up.
- The figure values are read from raster images with the uncertainties stated in `00_extraction.md`; the bias current, the number of devices and the identity of several devices are not given in the paper, so effects that depend on them (current dependence, ΔR·A, repeatability) could not be checked.
- A bulk-resistivity estimate of the barrier resistance (0.04-0.17 Ω, assumed 5-20 µΩ·cm, nominal area) was made and then dropped: the authors' own thinner stack shows a barrier-dominated 0.42-0.49 Ω, so no finding rests on it.
- The symmetry argument of E-01 is an argument from the stated geometry; the paper's L-shaped current path may break it.
- The supplementary material that the text refers to (Fig. S1, S2) was in the PDF and was read; no other supplementary item is referred to.
- The review was written with web access and Phase 7 was done by a separate agent.
