# Review of "Interfacial Engineering of Anisotropic Magnetotransport in Non-Collinear Antiferromagnet-Based IrMn3/Py and IrMn3/Au Bilayers"

| | |
|---|---|
| Paper | arXiv:2612.20731v1 |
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

The paper compares IrMn3/Py and IrMn3/Au stacks: exchange bias in the Py stack and magnetoresistance in both, and concludes that the interface controls the size and anisotropy of the transport response. The structural reflections, the TEM interface, the 62 Oe low-temperature exchange bias and the fact that the two measured devices give different, twofold angle traces are supported. The most important problem is that the transport panels disagree with each other: with θ = 0 stated to be field along [010], the angle scan of the Py stack has the opposite sign to the [010] field sweep, and the Au panels also disagree. The low-field peak heights are not consistent with the stated definition of ΔR/R0, and no control separates an interface effect from the bulk properties of the Py or Au layer.

**In plain language.** The authors put two different metals on top of an antiferromagnet and measured how the electrical resistance changes in a magnetic field. The two samples behave differently. But two sets of graphs that should agree with each other do not, and the experiment cannot tell whether the difference comes from the contact surface between the layers or simply from the top metal itself.

## 2. What the paper establishes

- A-01, A-02: MgO and IrMn3 (200)-type reflections are present and the IrMn3/Py interface is resolved by HRTEM.
- A-03, A-04: the literature statements on lattice parameter and L1₂ spin structure are correct as statements about the literature.
- B-01, B-02: the Py stack shows a shifted loop with a 62 Oe shift at 10 K; an independent reading of the loop in Fig. 2a reproduces the plotted value.
- D-04, in part: a stack without Py also gave a twofold trace, though its origin is not confirmed.
- E-02: the two measured devices give clearly different curves and amplitudes.
- E-04: the list of possible mechanisms is appropriately hedged, and the paper states that twofold symmetry alone cannot identify a mechanism.

## 3. Main problems

### 3.1 Critical

None. No headline claim is refuted outright; each survives in a narrower form.

### 3.2 Major

#### I-1: Field sweeps and angle scans disagree (C-02, C-03, D-01, D-02, D-04, E-01)

Methods define θ = 0 as field along [010]. At that point the angle scan and the [010] sweep measure the same thing. Values read from the figure images (± 0.05%):

| Stack, field | Sweep [010] | Angle scan θ = 0 | Sweep [001] | Angle scan θ = 90° |
|---|---|---|---|---|
| Py, 10 kOe | +0.66 | −0.48 | −0.81 | +0.37 |
| Py, 40 kOe | +0.55 | −0.80 | −0.90 | +0.60 |
| Au, 10 kOe | +0.25 | −0.20 | −0.55 | +0.17 |
| Au, 40 kOe | −0.05 | −0.36 | −0.75 | +0.38 |

The mismatch at θ = 0 is up to 1.35% for Py, about the size of the whole effect, and does not depend on the rotation plane. For Au at 40 kOe the angle scan reaches +0.38% although no sweep is positive. The sweep ordering (higher resistance for field along the current) matches ordinary permalloy anisotropic magnetoresistance [C-008]; the angle scan is opposite to it. A shifted angle zero or exchanged legends could explain part of this but not the values at 10 kOe. The direction assignments, and with them the Au angle result, are therefore not established. D-04 (that the twofold symmetry does not need Py) rests on the Au scan alone.

![Field sweeps and angle scans for both stacks](figures/fig3bc_4bc.png)

*Top: IrMn3/Py; bottom: IrMn3/Au. Compare the purple [010] sweep (left) with the angle scan at θ = 0 (right). From Figs. 3b, 3c, 4b and 4c of Cavalcante et al., arXiv:2612.20731v1; cropped and stacked.*

**Further evidence on I-1: the Au-stack signal is large for the current IrMn3 can carry.**

This estimate supports I-1. Assumptions: equal strip widths, σ(IrMn3) = 8.2×10³ Ω⁻¹cm⁻¹ [C-003], ρ(Au) = 4–10 µΩ·cm. IrMn3 then carries 6–14% of the current, so a 0.75% stack signal would need 5–12% inside IrMn3, far above the roughly 0.15% reported for a 2 nm metallic IrMn layer driven by a magnetic insulator at 5 K [C-006]. The measured R0 ratio of the stacks (1.5, against 3–7 expected from these numbers) suggests the geometry or layer conductivities differ from the assumptions; sample dimensions would decide.

#### I-2: Low-field peaks do not follow the stated normalisation and are not explained (C-01)

ΔR/R0 is defined with R0 at zero applied field, so it should be zero at H = 0; Figs. 3a and 4a show 0.80% and 0.54% there and zero at ±240 Oe. In addition, the 300 K loop (Fig. 2b) has a coercive half-width of 144 Oe, while Fig. 3a has one reversible peak of about 42 Oe width at zero and nothing at the switching fields. The Au stack, with no ferromagnet, shows a hysteretic peak about 68 Oe wide. Temperature and field direction of these sweeps are not stated. Raw resistance for both sweep directions, with the reference value used, would settle this.

#### I-3: The blocking temperature is not pinned down, and Figs. 2b and 2c differ (B-03)

Above 200 K the plotted bias field is 0–5 Oe without error bars, and no point lies at 380 K. The 300 K loop gives a shift of 13 ± 4 Oe, whereas Fig. 2c shows about 3 Oe; the same reading method returns 62 Oe for the 10 K loop. A magnet remanent field can shift loops [C-007] and no offset control is reported. A steep fall below 75 K and a vanishing bias somewhere between about 300 and 390 K is what the data show. An earlier report on a similar stack also gives 380 K [C-003].

#### I-4: An interface origin is not isolated, and distinct contributions are not shown (E-03, E-05)

Replacing Py by Au changes two things at once: a ferromagnet with its own anisotropic magnetoresistance of 1–2% [C-008] carrying a large share of the current [C-003] is replaced by a good conductor that shunts it. Either could produce the difference without any interfacial effect. No single-layer or spacer control is given, and no contribution is separated.

## 4. Minor and cosmetic points

- B-04: coupling at 300 K is plausible, but its value differs between Figs. 2b and 2c.
- C-04, D-03: quoted extrema differ from the plots by up to 0.1%; the Au minimum at 40 kOe (−0.36%) is shallower than at 20 kOe, contrary to "increases". Peak-to-peak reads about 1.4% and 0.75% against 1.5% and 0.85% in Sec. 3.5.
- E-06: the normalisation as plotted conflicts with the stated one; strip width and rotation plane are missing.
- E-07: "tunable" functionality is not demonstrated.
- Fig. 1b reads a = 0.374 nm (Cu Kα assumed) against the quoted 0.377 nm from the literature. L1₂ order of these films is not shown.
- Figs. 1–2 resemble results already published for a similar stack [C-003] (same T_B, similar H_EB(T)); the plotted data are not identical. The paper cites that work for the lattice parameter and in grouped citations, and should say how the samples relate.
- References: labels [21]–[23] are each used twice, and two pairs of entries are the same work. The DOI of [13] has no record (the work is [C-011]); the DOIs of the second [26] and of [31] resolve to other papers (the works named are [C-012], [C-013]).
- The contributions statement names a person who is not in the author list; the two should agree.

## 6. References

The five deep-dives that could be read ([2], [3], [6], [7], [33]) support their use, [6] and [7] only in part because they concern insulating ferromagnets. [4] and [5] had no open copy. A relevant measurement not cited is the anisotropic magnetoresistance of metallic IrMn [C-006].

## 7. Methods

Growth and HRTEM are adequate for showing a layered crystalline stack; composition and chemical order are not demonstrated. The 10 K exchange-bias value is well shown; the few-Oe region lacks uncertainty and offset control. Transport lacks temperature, rotation plane, dimensions and a normalisation that matches the plots, and field sweeps and angle scans disagree. No single-layer controls, device repeats or error bars are given; data are available on request.

## 8. What would settle the open questions

1. (Smallest set for the Major findings) Raw R(H) and R(θ) in ohms from one device in one run for each stack, with temperature, a sketch of the field rotation, and the R0 used.
2. MgO/Py, MgO/IrMn3 and MgO/Au references, and a second device per stack.
3. Sample dimensions and layer resistivities for a current-sharing analysis.
4. H_EB(T) with both cooling-field signs, a paramagnetic offset reference and error bars.
5. A superlattice reflection and composition analysis.
6. A spacer or thickness series to isolate an interfacial term.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: XRD reflections | established |
| A-02: HRTEM interface | established |
| B-02: 62 Oe exchange bias | established |
| B-03: vanishes near T_B ≈ 380 K | established in part |
| C-01: low-field peaks 0.8% and 0.55% | established in part |
| D-02: twofold angular MR in the Au stack | established in part |
| E-01: direction-dependent MR and twofold symmetry | established in part |
| E-02: distinct responses of the two stacks | established |
| E-03: influence of interfacial configuration | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD reflections | 1 | Supported | none | High |
| A-02 | HRTEM interface | 1 | Supported | none | High |
| A-03 | lattice parameter | 1 | Supported | none | High |
| A-04 | L12 triangular structure | 1 | Supported | none | High |
| B-01 | loops shifted | 1 | Supported | none | Medium |
| B-02 | 62 Oe at low T | 1 | Supported | none | High |
| B-03 | T_B near 380 K | 1 | Partially Supported | Major | Medium |
| B-04 | coupling at 300 K | 2 | Partially Supported | Minor | Medium |
| C-01 | low-field peaks | 2 | Partially Supported | Major | High |
| C-02 | Py field sweeps | 2 | Partially Supported | Major | High |
| C-03 | Py angle extrema | 2 | Contradicted | Major | High |
| C-04 | Py amplitudes | 1 | Partially Supported | Minor | High |
| D-01 | Au field sweeps | 2 | Partially Supported | Major | Medium |
| D-02 | Au twofold angular MR | 3 | Partially Supported | Major | Medium |
| D-03 | Au amplitudes | 1 | Contradicted | Minor | High |
| D-04 | symmetry not exclusive to Py | 3 | Partially Supported | Major | Medium |
| E-01 | direction dependence, twofold | 2 | Partially Supported | Major | High |
| E-02 | stacks differ | 2 | Supported | none | Medium |
| E-03 | interface is the cause | 3 | Partially Supported | Major | High |
| E-04 | possible mechanisms | 1 | Supported | none | High |
| E-05 | distinct contributions | 2 | Unsupported | Major | High |
| E-06 | comparable geometry | 1 | Partially Supported | Minor | High |
| E-07 | promising platform | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Kohn, A. Kovács, R. Fan, G. J. McIntyre, R. C. C. Ward, J. P. Goff, The antiferromagnetic structures of IrMn3 and their influence on exchange-bias, Scientific Reports 3, 2412 (2013) | full_text | confirmed |
| C-002 | W. Zhang et al., Giant facet-dependent spin-orbit torque and spin Hall conductivity in the triangular antiferromagnet IrMn3, Science Advances 2, e1600759 (2016) | full_text | confirmed |
| C-003 | J. Holanda et al., Magnetic damping modulation in IrMn3/Ni80Fe20 via the magnetic spin Hall effect, Physical Review Letters 124, 087204 (2020) | full_text | confirmed |
| C-004 | Y.-T. Chen et al., Theory of spin Hall magnetoresistance, Physical Review B 87, 144411 (2013) | full_text | confirmed |
| C-005 | X. Zhou et al., Magnetotransport in metal/insulating-ferromagnet heterostructures: spin Hall magnetoresistance or magnetic proximity effect, Physical Review B 92, 060402(R) (2015) | full_text | confirmed |
| C-006 | R. Galceran et al., Isothermal anisotropic magnetoresistance in antiferromagnetic metallic IrMn, Scientific Reports 6, 35471 (2016) | full_text | confirmed |
| C-007 | B. M. Wang et al., Large exchange bias after zero-field cooling from an unmagnetized state, Physical Review Letters 106, 077203 (2011) | full_text | confirmed |
| C-008 | M. Kateb, E. Jacobsen, S. Ingvarsson, Application of an extended van der Pauw method to anisotropic magnetoresistance measurements of ferromagnetic films (2018) | full_text | confirmed |
| C-009 | T. R. McGuire and R. I. Potter, Anisotropic magnetoresistance in ferromagnetic 3d alloys, IEEE Transactions on Magnetics 11, 1018 (1975) | metadata | unverified |
| C-010 | J. Nogués and I. K. Schuller, Exchange bias, Journal of Magnetism and Magnetic Materials 192, 203 (1999) | metadata | unverified |
| C-011 | A. E. Berkowitz and K. Takano, Exchange anisotropy - a review, Journal of Magnetism and Magnetic Materials 200, 552 (1999) | metadata | unverified |
| C-012 | C. O. Avci et al., Unidirectional spin Hall magnetoresistance in ferromagnet/normal metal bilayers, Nature Physics 11, 570 (2015) | metadata | unverified |
| C-013 | I. A. Campbell, A. Fert, O. Jaoul, The spontaneous resistivity anisotropy in Ni-based alloys, Journal of Physics C 3, S95 (1970) | metadata | unverified |

## Appendix C: Limits of this review

- Plot values were read from embedded figure images of 200–244 ppi.
- [2] was read as published; [3], [6], [7], [33], C-006, C-007 and C-008 as preprints.
- [4], [5] and the three corrected records (C-011 to C-013) were not opened.
- References [8]–[12], [14], [15] and the background entries were checked at most for their records.
- No raw data or supplementary material exists to check. No person has checked this review.
