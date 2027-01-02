# Review of "Direct observation of the electronic structure of even-layer puckered SnTe monolayer films on graphene"

| | |
|---|---|
| Paper | arXiv:2609.27672v1 (accepted manuscript of Phys. Rev. B 114, 165408) |
| Notices on the paper | Crossref lists a publisher "correction" dated 2026-10-15 on the journal DOI (https://api.crossref.org/works?filter=updates:10.1103/p3hj-vdc2); its content could not be read. None on arXiv |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The journal version carries a correction notice whose content is unknown to this review; it may change points raised here.

## 1. Summary

The paper reports ARPES, momentum-microscopy, core-level and LEED measurements of thin and thick SnTe on graphene, compared with DFT, and concludes that the monolayer is puckered, with buckling reduced by graphene, that graphene screens it, and that thicker films are more p-type and more bulklike. The measurements of oriented domains, monolayer dispersion, multilayer subbands and an unshifted graphene cone stand. The structural conclusion agrees with earlier STM work, but the paper's own spectroscopic case for it is weaker than stated: one fitted parameter, a valence-band maximum that is not seen in the thin film, and a flat-layer model not computed under the same conditions. The interfacial screening claim is not supported by the core-level data shown.

**In plain language.** The authors grew films of tin telluride a few atoms thick on graphene and measured the energies of their electrons. The films do line up with the graphene, and the measured bands look much like the computer model of a crinkled (puckered) layer. The data are less decisive than claimed about how crinkled it is and why. The claim that graphene changes the electric environment of the layer is not shown by these measurements.

## 2. What the paper establishes

- LEED shows SnTe domains in three preferred orientations on graphene, broadening into rings in thicker films (A-02, A-05, A-06).
- The thin film has a flat band near 0.95 eV, an avoided crossing and a V-shaped band, with polarization contrast; the DFT reproduces the character of these, including spin–orbit opening of the gap (C-03, C-07). Momentum maps show SnTe pockets, clearly so at the six angles free of graphene replicas (C-01).
- The thick film has several subbands and ringlike maps (D-01, D-02).
- The freestanding DFT reference results are consistent between table and figure (B-01, B-02), and 0.13 Å is the best of the calculated points for a 1.0 eV width (C-04).
- The graphene Dirac cone does not move by more than about 0.05 eV, which bounds charge transfer to a few 10¹² cm⁻² (E-05, E-06). This rests partly on the reviewer's fit to the figure.
- The Te 4d line moves by about 0.15 eV between films (E-01), and the prior STM work is reported correctly (F-03). The dispersion of the thin film is a measured result (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Interfacial screening is not shown (E-07)

The argument is a null graphene shift plus a Sn 4d "linewidth" difference (p.4). The null shows no large charge transfer; it is not evidence of screening. The Sn 4d difference is a nearly flat raised baseline reaching 23.5 eV, with no background subtraction or fit (Fig. 4b; E-04). No calculation includes graphene. The abstract and conclusion state the effect as shown. Screening by a conducting substrate is physically expected, and the lower Te 4d binding energy in the thin film would be compatible with it, but Sn 4d barely moves (about 0.03 eV). A fitted thickness series of both levels, an Auger parameter, or a slab calculation with graphene would settle it. Confidence: Medium.

### 3.2 Major

#### I-2: Monolayer thickness is not fixed independently (A-01)

"Monolayer" rests on deposition time and on agreement with the 1UC calculation, which was tuned to this spectrum. The absence of interlayer splitting (Fig. 3e against 3f) supports a mostly 1UC film, but coverage is unknown and the two growth systems used different time ratios (SM p.7). STM or flux-calibrated thickness would resolve it.

#### I-3: The width, and with it the puckered-versus-flat test and the Δz value, are less secure than stated (C-02, C-05, C-08, C-09)

The width of 1.0 eV assumes the valence-band maximum is at E_F. In Fig. 3(e) the dispersing arms fade above about 0.4 eV. STM spectroscopy on monolayer SnTe/graphene puts the edge at −0.15 eV [C-004], which would give about 0.80 eV (different growth, so not necessarily this film). Δz is then chosen to match the width (slope about 2.7 eV/Å, so ±0.1 eV is ±0.04 Å), and the overall agreement is partly by construction. The flat model was computed only at a = 4.545 Å, not at the measured 4.49 Å, and already shows the flat band, avoided crossing and V shape. Extrapolating Fig. S1 suggests that the lattice constant alone changes the flat-layer width little, so the weight falls on the measured width: a flat layer would fit if the maximum lay about 0.35 eV below E_F.

![Non-puckered calculation of Fig. 1(e) beside the fitted puckered calculation of Fig. 3(d)](figures/fig1e_vs_fig3d.png)

*Compare the topmost Γ band, the second band with its minimum near 1.8 eV and the avoided crossing between them. The left panel spans Y–Γ–X–S with its own zero and scale; the right spans X–Γ–X. From Figs. 1(e) and 3(d) of Ichinokura et al., arXiv:2609.27672v1; cropped and placed side by side, quoted for comment.*

The energies differ (top Γ band near 0.9 eV with the maximum near 0.3 eV, so a smaller width), and that does count against the flat model; so does earlier STM, which finds the distorted, ferroelectric structure [C-003], [C-004]. The structural conclusion is probably right. What is missing is a like-for-like test by these data, and any calculation containing graphene to support the attribution of the reduced Δz to the substrate.

#### I-4: The polarization dependence is not a test of the structure (C-06)

The flat p_z band behaves as expected. The in-plane V-shaped band in s polarization is allowed once rotated domains and spin–orbit mixing are counted, although the mirror-plane rule [C-005] would suppress it for an unrotated domain and the paper does not discuss this. Only orbital weights are calculated, with no matrix elements and no flat-model comparison, so the data are consistent with the orbital assignment but do not separate puckered from flat.

#### I-5: "Stronger p-type" and "more bulklike" are not carried by the quantities offered (E-03, D-03)

The multilayer Te 4d level lies at higher binding energy; a rigid shift from more holes goes the other way [C-007] (E-02, Minor), and the proposed local chemical shift is not fitted. The lattice constant 4.44 Å is no closer to the bulk 4.47 Å than 4.49 Å (A-04, Minor). The multilayer is visibly different (subbands, rings), and earlier STM gives a reason to expect more vacancies and a cubic-derived phase in thicker films [C-001]; the narrower statements stand on that basis.

#### I-6: "Interface-stabilized" is not tested (E-08)

Orientation is affected by graphene. No stability comparison exists; the paper's own DFT favours puckering without a substrate (Table I) and has graphene reducing it.

## 4. Minor points

- A-04 (Minor): relaxation toward bulk does not follow from 4.49 and 4.44 Å.
- E-02 (Minor): Te 4d shift read as p-type.
- E-04 (Minor): Sn 4d "linewidth" difference looks like a baseline.
- Notes without a lowered verdict: the Dirac markers in Fig. 4(c,d) are EDC maxima, not the crossing near 0.45 eV (E-05); the "Y" pocket marked in Fig. 3(b) coincides with a graphene replica (C-01); no preferred orientation was reported by earlier STM [C-001], which is worth discussing (A-05); no resolution, sample count or uncertainty method is stated.

## 6. References

[4], [21] (read as open manuscripts) and the abstract of [3] support the use made of them, except that lattice values in [3] could not be checked. [18] was read as an abstract only. [20] supports its sentence (it describes an effective three-atomic-layer system). [29] and [31] (abstracts) support Sn vacancies as acceptors. [16], [17] and [26]–[28] were not used for any verdict.

## 7. Methods

Sound: two polarizations, internal momentum and LEED references, a no-SOC control calculation, clear data figures, listed DFT parameters. Gaps: independent thickness; extracted band positions and resolution; equal-constraint model comparison; substrate in the calculation; core-level fitting; data and sample numbers.

## 8. What would settle the open questions

1. Fitted core levels across a thickness series, with an Auger parameter or a graphene-plus-SnTe slab calculation (smallest set for the Critical finding).
2. EDC/MDC extraction of the thin-film bands including the maximum, and both structures computed at a = 4.49 Å.
3. Independent thickness and coverage on both growth systems.
4. DFT with graphene, or a structural measurement of Δz.
5. Matrix-element simulation over domain orientations.
6. Carrier densities (Luttinger count or valence offset) for both films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: thin film is 1UC | established in part |
| A-05: graphene selects orientation | established |
| C-05: dispersion reproduced by renormalized puckered model | established in part |
| C-06: polarization dependence reproduced | established in part |
| C-08: puckered rather than flat | established in part |
| C-09: buckling renormalized by graphene | established in part |
| D-03: evolution toward bulk | established in part |
| E-03: multilayer more p-type | established in part |
| E-07: interfacial electrostatics modified | not established |
| E-08: graphene stabilizes the monolayer | established in part |
| F-01: momentum-resolved observation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monolayer thickness | 2 | Partially Supported | Major | Medium |
| A-02 | Twelve-fold LEED pattern | 1 | Supported | — | High |
| A-03 | LEED lattice constants | 1 | Supported | — | Medium |
| A-04 | Relaxation toward bulk | 2 | Unsupported | Minor | High |
| A-05 | Graphene sets the domain orientation | 2 | Supported | — | Medium |
| A-06 | Multilayer LEED rings | 1 | Supported | — | High |
| B-01 | Freestanding DFT reference | 1 | Supported | — | High |
| B-02 | Anisotropy in the models | 1 | Supported | — | High |
| C-01 | Monolayer pockets and replicas | 1 | Supported | — | Medium |
| C-02 | Monolayer valence-band width | 2 | Partially Supported | Major | Medium |
| C-03 | Flat band and V-shaped band | 1 | Supported | — | High |
| C-04 | Best-match buckling | 2 | Supported | — | High |
| C-05 | Dispersion reproduced by the fitted model | 2 | Partially Supported | Major | Medium |
| C-06 | Polarization dependence | 2 | Partially Supported | Major | Medium |
| C-07 | Orbital character and SOC gap | 1 | Supported | — | Medium |
| C-08 | Puckered rather than non-puckered | 2 | Partially Supported | Major | Medium |
| C-09 | Substrate-reduced buckling | 2 | Partially Supported | Major | Medium |
| D-01 | Multilayer subbands | 1 | Supported | — | High |
| D-02 | Multilayer constant-energy map | 1 | Supported | — | High |
| D-03 | Evolution toward bulk | 2 | Partially Supported | Major | Medium |
| E-01 | Te 4d shift | 1 | Supported | — | High |
| E-02 | Te 4d shift read as p-type | 1 | Unsupported | Minor | Medium |
| E-03 | Multilayer more p-type | 1 | Partially Supported | Major | Medium |
| E-04 | Sn 4d line shape | 2 | Unsupported | Minor | Medium |
| E-05 | Graphene Dirac cone | 1 | Supported | — | Medium |
| E-06 | Charge transfer bound | 1 | Supported | — | Medium |
| E-07 | Interfacial electrostatic screening | 2 | Unsupported | Critical | Medium |
| E-08 | Graphene stabilizes the monolayer | 2 | Partially Supported | Major | Medium |
| F-01 | Momentum-resolved observation | 2 | Supported | — | Medium |
| F-02 | Thickness in Ref. [20] | 1 | Supported | — | High |
| F-03 | Prior STM work | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chang & Parkin, J. Appl. Phys. 127, 220902 (arXiv:2006.07547) | full_text | confirmed |
| C-002 | Chang et al., Adv. Mater. 31, 1804428 | full_text | confirmed |
| C-003 | Chang et al., Science 353, 274 | abstract | confirmed |
| C-004 | Chang et al., PRL 122, 206402 | full_text | confirmed |
| C-005 | Damascelli et al., RMP 75, 473 | full_text | confirmed |
| C-006 | Liu et al., Nat. Mater. 13, 178 | abstract | confirmed |
| C-007 | Onipede et al., arXiv:2409.08515 | full_text | confirmed |
| C-008 | Tan et al., JACS 136, 7006 | abstract | confirmed |
| C-009 | Hua et al., ACS AMI 13, 56446 | abstract | confirmed |
| C-010 | Bostwick et al., Nat. Phys. 3, 36 | full_text | confirmed |
| C-011 | Jing et al., Nat. Commun. 17, 817 | full_text | corrected |
| C-012 | Chang & Parkin, APL Mater. 7, 041102 | abstract | confirmed |
| C-013 | Liu et al., Nano Lett. 15, 2657 | abstract | confirmed |

## Appendix C: Limits of this review

- The journal correction notice of 2026-10-15 could not be read (publisher 403; repository copy blocked; no separate erratum found).
- [3] and [18] were read only as abstracts; publisher or repository copies were refused or blocked. Preprints or accepted/submitted manuscripts stand in for [4], [20], [21], and several review-introduced sources.
- [16] and [17] were read as abstracts; [26]–[28] and other background references were checked for record only or not at all.
- Values read from figures and the reviewer's fits to embedded images (Fig. 3a,b azimuthal sampling; Fig. 4c,d momentum fits) assume equal scales between panels and are approximate. Raw data are not public.
- The escape-depth remark on Fig. 2(e) is from recollection.
- Priority of the ARPES observation was checked by one web search only.
