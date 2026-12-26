# Review of "Probing proximity-induced superconductivity in bilayer graphene using gate-defined quantum dots"

| | |
|---|---|
| Paper | arXiv:2609.16320v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports bilayer graphene proximitized by NbSe2, with gate-defined barriers and quantum dots used to measure the induced gap at several distances. The central experimental result holds: a gap of about 80 µeV is seen at the first gate by two methods and closes in a field of about 8 mT, and it is smaller at the second and third gates. The interpretive layer is weaker. The ballistic reading of the distance dependence, the Andreev-state reading of the finite-bias resonances and the quantitative agreement with Andreev theory at low conductance are not established as written. The most consequential single point concerns Fig. 2(f): the model assumes a mode of 2e2/h, not the 4e2/h usual for bilayer graphene, and its low-conductance end depends on an offset of 0.045 e2/h that differs from the two offsets the paper states.

**In plain language.** The researchers made a device in which a superconductor lends some of its behaviour to a sheet of graphene, and measured how far that reaches. The main measurement is convincing near the superconductor. Some of the explanations offered for the details, and some numbers, need more work or correction.

## 2. What the paper establishes

- A working BLG/NbSe2 device with tunable barriers and dots at several positions (A-01, A-02, E-01).
- An induced gap of up to about 80 to 85 µeV at the first gate, seen in tunneling and in dot spectroscopy, closing near 8 mT (B-01, B-07, C-02, C-03). The field closure is a well-chosen control.
- A smaller gap farther away, with none resolved at the fourth gate (D-01).
- Low-bias conductance enhancement in the open regime (B-02), a roughly 30 % spread of the gap with back gate (B-03), and routine dot characteristics (C-01, C-04).
- An open data and code deposit, which made several checks below possible (A-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The agreement with Andreev theory rests on an unjustified mode count and, at low conductance, an unstated offset (B-09)

The model takes a 2e2/h mode [C-005, C-006]. Bilayer graphene modes are also valley degenerate, and point contacts in it show steps of 4e2/h [C-018]; a 4e2/h mode puts the model about 2 to 5 times below the data above Gn ≈ 0.3 e2/h, and further below at lower Gn. The paper also states offsets of 0.005 e2/h (DC) and 0.1 e2/h (lock-in), while the deposited notebook subtracts 0.045 e2/h for Fig. 2(f) [C-001]. Recomputed from the deposited array, at Gn ≈ 0.15 e2/h the zero-bias value is 0.051 e2/h with no offset, 0.013 with 0.045 and negative with 0.1, against a model value of 0.006.

The authors could reply that the text already allows for excess conductance at low Gn, and that the 45 of 101 gate points left out are noise, as the notebook says; their zero-bias values do sit at the floor. Above Gn ≈ 0.5 e2/h the agreement with the 2e2/h model, within a factor of 1.0 to 1.5, holds for an offset of 0 or 0.045. What is missing is a reason for the 2e2/h mode. Resolution: justify or measure the degeneracy, measure the offset independently, and state the exclusion.

#### I-2: The data do not establish the 1/x ballistic law (D-05)

With the values and uncertainties used in the deposit [C-001], the one-parameter 1/x law gives χ² = 29 for five degrees of freedom in this review's fit, against 7 for four for an exponential. The quantum-dot points alone are compatible with 1/x (χ² = 3 for two), so the misfit comes mainly with the tunneling values. The fitted v = 5.2e4 m/s is about 14 times below the Fermi velocity implied by the paper's own gate lever arm at VBG = -2.4 V (about 7e5 m/s, using m* = 0.034 me [C-017]). The true channel density may be lower than the lever arm implies, since the measured conductance allows few modes; the paper gives no independent value. S7 says the data cannot distinguish ballistic from diffusive descriptions; that caveat is why the regime wording itself (D-07) is rated Minor, but it does not cover the poor fit or the velocity. Resolution: density in the channel at the operating gates, and more positions.

#### I-3: The finite-bias resonances are not shown to be Andreev states, and dot states are not excluded (C-06, C-07)

The lines persist when the gap has closed, so nothing shown ties them to Andreev reflection. The argument against dot excited states rests on their slope, but with asymmetric barriers dot excited states can also appear in one direction only [C-007]. Their recurrence at three charge transitions (Fig. S11c) does favour a lead origin. Resolution: tune the lead segment and not the dot, or follow the lines in field relative to the diamond edge.

#### I-4: Superconducting origin beyond 1 µm is inferred, not switched off (D-02)

At the third gate (about 1.1 µm) a clear zero-bias suppression is present, about four to six times in the dot data after the notebook's 0.1 e2/h offset (1.5 to 2 times without it), and stronger than at the fourth gate. No field or temperature dependence is shown or deposited for that position. The suppression is established; that it is proximity-induced rests on continuity with the first two gates. Resolution: the third-gate spectrum at zero and above-critical field.

## 4. Minor and cosmetic points

- D-06: the text gives ξ ≈ 740 nm; the curve drawn in Fig. 4(b) has about 950 nm and a fit to the deposited values gives about 1.0 ± 0.1 µm. The derived factor 2.4 and velocity 1.24e5 m/s in S7 change with it.
- D-03: the FG2 tunneling gap is plotted as 50 µeV; the stated peak rule applied to the deposited trace gives 73 µeV. The smaller value requires the inner shoulder. The decrease with distance survives either way.
- B-10: the offsets stated in S1 do not match the deposited code.
- D-07: the data do not establish a ballistic regime. The 250 nm quantum mean free path (which S7 calls a likely lower estimate of the transport one) is taken at another density and carrier type. The paper itself says diffusion cannot be excluded; "favors" should be dropped.
- D-08: two Fig. 4(b) tick labels are wrong (1250 and 1500 stand where 1500 and 1750 belong; the fourth gate is at 1570 nm).
- A-03: no gate sweep shows that gates A to C have no effect.
- A-05: NbSe2 critical field is "≈ 4 T" in the text, without citation, and "exceeding 1 T" in S3.
- B-06: the 240 to 360 µeV literature value is for graphene directly under NbSe2 [C-003] and is not "similarly reduced".
- B-08: the orbital area estimate agrees only to a factor of a few (2.6 in area).
- C-08: the density of states used is at the band edge; at the lever-arm density the size becomes about 510 nm instead of 300 nm.
- C-09: the valley splitting is identified by eye.
- D-04: the cited rectangular billiards are gapless; πħv/4x is a characteristic energy there, not a gap [C-008, C-009].
- B-04 (cosmetic): the -3.6 V label in Fig. 2(d) is -3.5 V in Fig. S8 and in the data.
- C-05 (cosmetic): the Fig. 3(f) legend swaps the two gate voltages relative to the caption.
- Not claims of their own: the notebook sets the tunneling points of Fig. 3(f) to zero by hand beyond about 9 to 10 mT [C-001]; the S8 caption cites Fig. 1(d) for Fig. 2(d); the deposited field axes carry different offsets that are not mentioned.

## 6. References

Of the sources read, those for the method [C-002], the excess-conductance comparison [C-006], the exponential form [C-012, C-013], the related 2026 work [C-014, C-015] and the twist-angle remark [C-011] support their use. The billiard papers cited for the ballistic law support an energy scale but not a gap [C-008, C-009]. The resonance assignment cites a review whose tests were not applied [C-007]. The ballistic-channel reference [C-018] reports 4e2/h steps, which bears on B-09. The related 2026 work uses aluminium, and its field scales are those of the aluminium. The references cited for the NbSe2 gap ([51], [52]) and addition energies were checked as records only.

## 7. Methods

Gap extraction is consistent where two regimes overlap at the first gate, but the second-gate tunneling value follows a different, unstated choice. Field closure at the first two gates is sound; the third gate lacks it. Offsets and point exclusion are not fully stated and matter for Fig. 2(f). The spatial analysis needs corrected numbers and an independent velocity. Resonance assignment lacks a discriminating test. All data come from one device; the open deposit is a strength.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. The mode degeneracy behind the Fig. 2(f) model, and an independent determination of the lock-in offset.
2. Third-gate spectra in zero and high field.
3. Channel density and mean free path at the operating gate voltages.
4. Gating of the lead segment to identify the resonances.
5. Corrected ξ, axis labels, legend and offset statement; the FG2 extraction rule.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: all-2D proximitized BLG platform | established |
| A-02: barriers and dots at different distances | established |
| C-02: induced gap up to 80 µeV | established |
| D-01: gap decreases with distance | established |
| D-02: suppression beyond 1 µm | established in part |
| E-01: tunable S-QD-N junctions | established |
| E-02: potential as a QD and point-contact platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Platform realized | 2 | Supported | none | High |
| A-02 | Barriers and dots at several positions | 2 | Supported | none | High |
| A-03 | No response of gates A to C | 1 | Unsupported | Minor | Medium |
| A-04 | NbSe2 critical temperature | 1 | Supported | none | High |
| A-05 | Parent critical field | 1 | Partially Supported | Minor | High |
| A-06 | Data deposit | 1 | Supported | none | High |
| B-01 | Gap at FG1, VBG = -2.75 V | 2 | Supported | none | High |
| B-02 | Low-bias enhancement in the open regime | 2 | Supported | none | High |
| B-03 | Gap variation with back gate | 1 | Supported | none | High |
| B-04 | Back-gate labels of Fig. 2d | 1 | Partially Supported | Cosmetic | High |
| B-05 | Ratio to the NbSe2 gap | 1 | Supported | none | High |
| B-06 | Gaps reported by others | 1 | Partially Supported | Minor | Medium |
| B-07 | Field scale of the gap | 2 | Supported | none | High |
| B-08 | Orbital dephasing and the Andreev area | 2 | Partially Supported | Minor | Medium |
| B-09 | Zero-bias against normal conductance | 2 | Partially Supported | Major | High |
| B-10 | Stated offsets | 1 | Contradicted | Minor | High |
| C-01 | Addition energies | 1 | Supported | none | High |
| C-02 | Gap of up to 80 µeV | 2 | Supported | none | High |
| C-03 | Dot and tunneling values agree at FG1 | 2 | Supported | none | High |
| C-04 | BCS-like field curve | 1 | Supported | none | Medium |
| C-05 | Colour assignment in Fig. 3f | 1 | Partially Supported | Cosmetic | High |
| C-06 | Origin of the finite-bias resonances | 2 | Partially Supported | Major | Medium |
| C-07 | Coherent Andreev states | 3 | Unsupported | Major | Medium |
| C-08 | Size of the confining region | 1 | Partially Supported | Minor | Medium |
| C-09 | Valley splitting | 2 | Partially Supported | Minor | Medium |
| D-01 | Gap decreases with distance | 2 | Supported | none | High |
| D-02 | Suppression beyond 1 µm | 2 | Partially Supported | Major | Medium |
| D-03 | Tunneling gap values | 2 | Partially Supported | Minor | High |
| D-04 | Dwell-time energy scale | 1 | Partially Supported | Minor | High |
| D-05 | The 1/x law and its velocity | 2 | Unsupported | Major | Medium |
| D-06 | Exponential decay length | 2 | Contradicted | Minor | High |
| D-07 | Ballistic regime | 2 | Unsupported | Minor | Medium |
| D-08 | Distance axis of Fig. 4b | 1 | Partially Supported | Minor | High |
| E-01 | S-QD-N spectroscopy | 2 | Supported | none | High |
| E-02 | Potential as a platform | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Schmidt, P. et al., Probing proximity-induced superconductivity in bilayer graphene using gate-defined quantum dots, data and analysis deposit, Zenodo (2026) | full_text | confirmed |
| C-002 | Jünger, C. et al., Spectroscopy of the superconducting proximity effect in nanowires using integrated quantum dots, Communications Physics 2, 76 (2019) | full_text | corrected |
| C-003 | Li, J. et al., Superconducting proximity effect in a transparent van der Waals superconductor-metal junction, Physical Review B 101, 195405 (2020) | full_text | confirmed |
| C-004 | Moriya, R., Yabuki, N., Machida, T., Superconducting proximity effect in a NbSe2/graphene van der Waals junction, Physical Review B 101, 054503 (2020) | abstract | confirmed |
| C-005 | Beenakker, C. W. J., Quantum transport in semiconductor-superconductor microjunctions, Physical Review B 46, 12841 (1992) | full_text | confirmed |
| C-006 | Kjaergaard, M. et al., Quantized conductance doubling and hard gap in a two-dimensional semiconductor-superconductor heterostructure, Nature Communications 7, 12841 (2016) | full_text | confirmed |
| C-007 | Escott, C. C., Zwanenburg, F. A., Morello, A., Resonant tunnelling features in quantum dots, Nanotechnology 21, 274018 (2010) | full_text | confirmed |
| C-008 | Melsen, J. A. et al., Induced superconductivity distinguishes chaotic from integrable billiards, Europhysics Letters 35, 7 (1996) | full_text | confirmed |
| C-009 | Cserti, J. et al., Excitation spectra for Andreev billiards of box and disk geometries, Physical Review B 66, 064528 (2002) | full_text | confirmed |
| C-010 | Möller, S. et al., Impact of competing energy scales on the shell-filling sequence in elliptic bilayer graphene quantum dots, Physical Review B 108, 125128 (2023) | full_text | confirmed |
| C-011 | Gani, Y. S., Steinberg, H., Rossi, E., Superconductivity in twisted graphene NbSe2 heterostructures, Physical Review B 99, 235404 (2019) | full_text | confirmed |
| C-012 | Natterer, F. D. et al., Scanning tunneling spectroscopy of proximity superconductivity in epitaxial multilayer graphene, Physical Review B 93, 045406 (2016) | abstract | confirmed |
| C-013 | Ganguli, S. C. et al., Confinement-Engineered Superconductor to Correlated-Insulator Transition in a van der Waals Monolayer, Nano Letters 22, 1845 (2022) | full_text | confirmed |
| C-014 | Galante-Agero, C. et al., Proximity-induced superconductivity in a bilayer graphene quantum point contact, arXiv:2608.16711 (2026) | full_text | confirmed |
| C-015 | Horgan, E. et al., Andreev-Enhanced Conductance in a Bilayer Graphene Quantum Point Contact, arXiv:2610.41915 (2026) | full_text | confirmed |
| C-016 | Wang, Q. et al., Spatial Dependence of Local Density of States in Semiconductor-Superconductor Hybrids, Nano Letters 24, 13558 (2024) | full_text | confirmed |
| C-017 | McCann, E., Koshino, M., The electronic properties of bilayer graphene, Reports on Progress in Physics 76, 056503 (2013) | full_text | confirmed |
| C-018 | Banszerus, L. et al., Observation of the Spin-Orbit Gap in Bilayer Graphene by One-Dimensional Ballistic Transport, Physical Review Letters 124, 177701 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- One paper version (v2). Published versions of cited works were not opened; arXiv copies were read where noted. Moriya and Natterer were read as abstracts only.
- References [43], [44], [46] to [52] and most background references were checked as bibliographic records only, so statements resting on them are not independently verified.
- The data deposit was read with the review's own scripts; the authors' notebook was read but not executed, so figure reproduction from it was not tested.
- Fit statistics depend on the uncertainties entered in the notebook, whose origin the paper does not describe.
- Values read from figures carry the stated reading uncertainties.
