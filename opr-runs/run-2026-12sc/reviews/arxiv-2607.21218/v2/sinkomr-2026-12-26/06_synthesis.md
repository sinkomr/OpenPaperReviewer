# Review of "Emergent ferromagnetism in the NiI$_2$-NbSe$_2$ van der Waals heterostructure"

| | |
|---|---|
| Paper | arXiv:2607.21218v2 |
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

The paper reports that monolayer NiI2, a spin-spiral multiferroic on graphite, becomes ferromagnetic when grown on superconducting NbSe2. The data show that NiI2 grows on NbSe2 with a moiré, that its conduction band is shifted by about 1 V from its position on graphite and is modulated by the moiré, that the superconducting gap under an island is partly filled, and that island edges carry a striking double-row contrast that follows the moiré. They do not show ferromagnetism. The most important reason concerns the absence of stripes, the direct argument against a spiral: the images shown are at 10 mV to 1 V, inside the NiI2 gap on this substrate, where work on HOPG finds no stripe contrast even with the spiral present, and the one measurement across the conduction band is a single line of spectra (B-05). The in-gap spectra and edge images do not distinguish magnetic orders (D-06, E-05). A recent preprint reports spiral modulation persisting on NiI2/NbSe2 (C-001). That report is brief and not peer reviewed, so whether this film is ferromagnetic remains open.

**In plain language.** The authors say that placing a very thin magnetic material on a superconductor changes the way its tiny magnets line up. Their measurements show the two materials affect each other. They do not show how the magnets line up. The pictures offered as the test for the old arrangement were taken at voltages unlikely to show it.

## 2. What the paper establishes

- Growth of monolayer NiI2 islands on NbSe2 with a moiré pattern consistent with the lattice mismatch (A-01), by the stated two-source recipe (A-04); point defects plausibly iodine vacancies (A-03).
- A conduction band near 1.5–1.6 V, far from its position on graphite, modulated by the moiré (B-01, B-02).
- At 350 mK, lower coherence peaks and added in-gap weight on the island compared with NbSe2 (D-03), reasonably read as YSR states from NiI2 moments (D-02, D-05, F-02). The spectra are clear and taken with nearly equal stabilization currents.
- Double-row contrast at island edges, not in step with the atomic lattice and recurring with the moiré period (E-02).
- No stripe modulation in the topographs shown or along the line of spectra in Fig. 2c (part of B-03).
- The background on stripes on graphite, the calculated free-standing spiral wavevector, and NbSe2 lying near a ferromagnetic instability (B-04, C-03, C-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Ferromagnetism is not shown; the stripe test is incomplete (B-05, F-01, F-04)

The paper infers no non-collinear order from the absence of ferroelectric stripes (p. 2; Discussion). The topographs shown are at 1 V, 100 mV and 10 mV (Figs. 1–3). On NbSe2 the conduction-band onset is about 1.4 V (Fig. 2b). On HOPG, Amini et al. find that inside the gap the contrast is not affected by the polarization and that stripes appear at conduction-band biases (C-002). The authors can reply that Fig. 2c crosses the conduction band and shows only the moiré period. That is one line in one direction, with no Fourier analysis or limit on a stripe amplitude. Jiang et al. (arXiv:2608.11944, Supplementary Fig. S6; C-001) report a 2q charge modulation on 1 ML and 2 ML NiI2/NbSe2 with a similarly shifted band. Their data are one image per thickness in a preprint, with no Fourier transform or bias given, and moiré contrast dominates; they are a serious counter-report, not a settled result. No shown measurement is sensitive to magnetization, so the ferromagnetic ground state (F-01) and the control of magnetic order that follows from it (F-04) are not established. The text says no stripes were seen at any bias; if maps at 1.4–2 V exist and show none, showing them would answer this objection, though a positive test of ferromagnetism would still be needed.

#### I-2: In-gap states and edge symmetry do not identify the magnetic order (D-06, E-05)

Added in-gap weight shows that moments couple to NbSe2, not how they are ordered. The model curve offered for the ferromagnet (Fig. 3b) is almost the bare-NbSe2 curve. Reports on ferromagnetic overlayers on NbSe2 differ, from a nearly unchanged interior gap (CrCl3, C-006; CrBr3, C-007) to Shiba bands inside CrBr3 islands (C-008), and edge states occur on CrI2 layers taken to be antiferromagnetic (C-005). The edge-symmetry argument compares constant-current images at 10 mV, about ten times the gap, with calculated LDOS maps whose energy and parameters are not stated. By the reviewer's estimate (superconductivity moves spectral weight within about ±Δ while roughly conserving its integral), such an image mostly reflects normal-state electronic structure. Only one spiral is compared with one ferromagnet; other states that respect threefold symmetry and several spiral domains are not excluded. Nor are termination-dependent edge states: NiI2 islands on Au(111), taken to be spiral-ordered, show edge states on all three Ni-terminated edges (C-011).

#### I-3: The RKKY mechanism is asserted (C-05)

The abstract says the substrate renormalizes the exchange interactions, and the Discussion attributes this to NbSe2's ferromagnetic RKKY interaction. No exchange constant is extracted and no calculation separates RKKY from strain, charge transfer (about 1 V of band shift), hybridization or screening. The cited NbSe2 study supports a ferromagnetic susceptibility, not an interaction between Ni moments (C-004).

### 3.2 Major

#### I-4: "No stripes at any bias" is shown only for the data displayed (B-03)

The topographs and the line of spectra in Fig. 2c show none. No image series against bias, Fourier transform, temperature or number of islands is given.

#### I-5: The DFT result cannot be assessed (C-04)

Fig. 1e shows a minimum at Γ, but code, functional, U, spin-orbit coupling, mesh, supercell and strain are not given. The NiI2 and NbSe2 lattices differ by 14 %, and DFT tends to overestimate the antiferromagnetic exchange ratio in NiI2 (C-002), so these choices can affect the outcome.

#### I-6: The model comparison does not match the data as described (E-01)

The measured island spectrum has lower coherence peaks and in-gap weight at the same peak energy; the FM curve has neither change. The spiral curve is visibly worse in peak position, so the comparison disfavours that particular spiral calculation only. Model parameters are not given.

#### I-7: The equivalence of the edges rests on one edge (E-04)

Only one edge is shown for the statement that all long edges are alike. The paper points to a supplementary figure that was not available.

#### I-8: YSR states as a probe of magnetic order (F-03)

YSR spectroscopy here detects coupling of the overlayer to the superconductor. That it can tell magnetic orders apart is not demonstrated, and YSR studies of 2D magnets on NbSe2 already exist (C-008, C-006, C-007).

## 4. Minor and cosmetic points

- A-02: Fig. 1b with its own scale bar gives a lattice constant of 4.40 Å, not the 3.91 Å in the text; one of the two needs correcting.
- C-01: how close NiI2 on graphite is to the ferromagnetic transition is disputed: the estimate (in [13], not the cited [12]) reads the stripe period as half the spiral period, which later spin-polarized studies do not (C-010, C-012).
- D-01: in Fig. 2e the zero-bias level varies with the moiré period; a change of gap width is not evident.
- D-04: "robustly observed" rests on one spectrum shown.
- E-03: edge coupling depends on missing Figs. S3 and S7; of the sources cited for "CrBr3 and CrCl3", [26] is a study of CrI2.
- E-06: in-gap weight varies strongly along the edge, but separate YSR states are not resolved.
- E-07: no zero-bias peak is resolved in Fig. 3f (the middle-section average is flat between ±0.6 mV); the spectra are in a supplementary figure that was not available.
- E-08: the calculation agrees only qualitatively; its axis runs to 7.7 nm against a measured moiré period of about 2.9 nm, and Fig. 3f does not show its sharp zero-energy maximum.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[13], [17], [27] and [28] support their use. [12] supports the spiral mechanism but not the graphite statement. [26] supports edge states but is about CrI2. [31] supports the NbSe2 instability but not an RKKY renormalization of NiI2 exchange. The uncited preprint arXiv:2608.11944 reports the opposite of the central observation. [16], read for the spin-resolved wavevector, agrees with [15]. All were read in full as arXiv versions except [27] and [30] (PubMed Central).

## 7. Methods

In-gap spectroscopy at 350 mK is clear and its settings are mostly given. Gaps: stripe search energies, length calibration, in-gap controls and tip state, DFT and model parameters, sample numbers, and the missing supplementary material. Details are in `05_methods.md`.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. Spin-polarized STM on NiI2/NbSe2, with field dependence, to test directly for ferromagnetic or spiral order.
2. dI/dV maps and Fourier transforms from 1.4 to 2 V on several islands, with the bias at which each image was taken.
3. DFT inputs and control calculations separating strain, doping and the NbSe2 contribution to exchange.
4. In-gap maps of all three edges, and models for several candidate orders with stated parameters, on the experimental length scale.
5. Supplementary material, raw spectra, island counts and a corrected Fig. 1b scale.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: no stripes at any bias | established in part |
| B-05: absence of stripes as evidence against a spin spiral | not established |
| C-04: DFT ferromagnetic ground state on NbSe2 | not established |
| C-05: RKKY renormalization as the mechanism | not established |
| D-03: coherence peaks reduced and gap filled | established |
| D-06: in-gap spectra as support for ferromagnetism | not established |
| E-01: model spectra favour the ferromagnet | established in part |
| E-04: all long edges alike | not established |
| E-05: edge symmetry as confirmation of ferromagnetism | not established |
| F-01: ferromagnetic ground state of NiI2 on NbSe2 | not established |
| F-02: bulk magnetism from bulk YSR states | established |
| F-03: YSR states as an in situ probe of 2D magnetism | established in part |
| F-04: substrate engineering controls magnetic order | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | moiré from lattice mismatch | 1 | Supported | none | High |
| A-02 | lattice constant against the image scale | 1 | Contradicted | Minor | Medium |
| A-03 | iodine vacancies | 1 | Supported | none | Medium |
| A-04 | two-source growth | 1 | Supported | none | Medium |
| B-01 | conduction-band position | 1 | Supported | none | High |
| B-02 | moiré modulation of the conduction band | 1 | Supported | none | High |
| B-03 | no stripes at any bias | 2 | Partially Supported | Major | Medium |
| B-04 | origin of stripes on graphite | 1 | Supported | none | High |
| B-05 | absence of stripes as evidence against a spin spiral | 3 | Unsupported | Critical | Medium |
| C-01 | graphite case near the ferromagnetic transition | 2 | Partially Supported | Minor | Medium |
| C-02 | NbSe2 near a ferromagnetic instability | 1 | Supported | none | High |
| C-03 | calculated spiral wavevector | 2 | Supported | none | Medium |
| C-04 | DFT ferromagnetic ground state on NbSe2 | 2 | Cannot Evaluate | Major | Medium |
| C-05 | RKKY renormalization as the mechanism | 2 | Unsupported | Critical | Medium |
| D-01 | gap modulation in register with the band modulation | 2 | Partially Supported | Minor | Medium |
| D-02 | bulk YSR states suggested at 5 K | 2 | Supported | none | Medium |
| D-03 | coherence peaks reduced and gap filled | 2 | Supported | none | Medium |
| D-04 | robustness of the reduced coherence peaks | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | YSR band from NiI2 moments | 2 | Supported | none | Medium |
| D-06 | in-gap spectra as support for ferromagnetism | 3 | Unsupported | Critical | High |
| E-01 | model spectra favour the ferromagnet | 2 | Partially Supported | Major | Medium |
| E-02 | double stripes at edges | 2 | Supported | none | High |
| E-03 | stronger coupling at edges | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | all long edges alike | 2 | Cannot Evaluate | Major | Medium |
| E-05 | edge symmetry as confirmation of ferromagnetism | 3 | Unsupported | Critical | Medium |
| E-06 | several in-gap states varying over the moiré | 2 | Partially Supported | Minor | Medium |
| E-07 | zero-bias peaks | 2 | Cannot Evaluate | Minor | Medium |
| E-08 | theory reproduces the edge spectroscopy | 2 | Partially Supported | Minor | Medium |
| F-01 | ferromagnetic ground state of NiI2 on NbSe2 | 3 | Unsupported | Critical | High |
| F-02 | bulk magnetism from bulk YSR states | 2 | Supported | none | Medium |
| F-03 | YSR states as an in situ probe of 2D magnetism | 2 | Partially Supported | Major | Medium |
| F-04 | substrate engineering controls magnetic order | 2 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jiang et al., arXiv:2608.11944 | full_text | confirmed |
| C-002 | Amini et al., Adv. Mater. 36, 2311342 | full_text | confirmed |
| C-003 | Fumega and Lado, 2D Mater. 9, 025010 | full_text | confirmed |
| C-004 | Wickramaratne et al., PRX 10, 041003 | full_text | confirmed |
| C-005 | Li et al., Nano Lett. 24, 9468 | full_text | confirmed |
| C-006 | Cuperus et al., npj Quantum Mater. 10, 51 | full_text | confirmed |
| C-007 | Cuperus et al., SciPost Phys. 18, 141 | full_text | confirmed |
| C-008 | Kezilebieke et al., Nature 588, 424 | full_text | confirmed |
| C-009 | Heinrich et al., Prog. Surf. Sci. 93, 1 | full_text | confirmed |
| C-010 | Miao et al., PNAS 122, e2422868122 | full_text | confirmed |
| C-011 | Y. Wang et al., Nat. Commun. 15, 10916 | full_text | confirmed |
| C-012 | H. Wang et al., Phys. Rev. Lett. 136, 026402 (arXiv:2604.06959) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material was supplied with arXiv v2 and no published version was found; claims resting on Figs. S2, S3, S7 and S8 could not be judged.
- No raw data. Readings from Figs. 1b, 2e, 3a, 3b and 3f were made on the images embedded in the PDF; colour luminance was used as a proxy for dI/dV, so those numbers are approximate.
- Sources were read mainly as arXiv versions, including preprints that findings rest on (C-001, C-002, C-004, C-005, C-007). Published versions were not opened.
- C-001 is not peer reviewed.
- Every outside source the review relies on was opened. Other references of the paper were checked as records only.
- Fig. 2c was judged by eye and a rough periodicity fit on the embedded image, not on spectra.
