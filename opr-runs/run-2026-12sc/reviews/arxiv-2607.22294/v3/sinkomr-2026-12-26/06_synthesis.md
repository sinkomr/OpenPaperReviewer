# Review of "Substrate-metal interface engineering enhances TaN/Ta thin film superconducting resonator performance"

| | |
|---|---|
| Paper | arXiv:2607.22294v3 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares coplanar-waveguide resonators at 100 mK made from 200 nm TaN, 200 nm Ta on 5 nm TaN, and the latter with a 10 nm Ta layer under the TaN. The central measurement holds: the two unbuffered stacks give single-photon Qi near 1.5×10^5 and the buffered one near 5.9×10^5, visibly separated at essentially every power. The attribution to the TaN–Si interface is plausible but not isolated: one comparison, qualitative microscopy of two stacks, and no separation of nitrogen from other features of TaN grown on Si. The most important problem is that the specific cause is inferred rather than isolated: the buffer changes several things at once, and the microscopy covers two of the three stacks with one field each. Separately, the plotted fits in Fig. 2 do not follow the square-root law of Eq. (1); this needs a correction but leaves the Qi results standing.

**In plain language.** Adding a very thin layer of tantalum between the silicon chip and the rest of the metal made the test circuits lose about four times less energy. The measurements show this clearly. Why it happens is a reasonable guess that has not been proven. The curves drawn through the data also do not follow the formula the paper says it used.

## 2. What the paper establishes

- The three stacks, their surfaces, phases and superconducting transitions (A-01 to A-04), with a thermal-lag check by sweeping temperature both ways.
- TaN and TaN/Ta resonators perform alike, about 1.4–1.5×10^5 at one photon (B-01, B-02); the buffered stack is about four times better (B-03), and the gap narrows at high power (B-04).
- In the buffered stack, nitrogen is held away from the silicon by the Ta layer (C-04); without it, nitrogen reaches the silicon edge (C-02).
- The results are consistent with reduced interface two-level-system loss (D-06), and that the substrate–metal interface matters is supported together with established work (D-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The microscopy shows less than the text states (C-03, C-05, C-06)

The TaN/Ta HRTEM shows mottled contrast in the Si under the TaN, but no dislocation or other defect is identified or quantified. The buffered image shows mainly one set of Si fringes where the other shows crossed fringes, so imaging conditions appear to differ and "undisturbed" is not established. The conclusion says stacks (plural) without buffer are disordered, but the TaN-only stack was not imaged. The authors' earlier preprint [C-005] does report, with inverse-FFT analysis, a distorted line in Si under a TaN seed. The disorder is credible; the specific lattice defects are not shown. §III.C images only the TaN/Ta and buffered stacks; the TaN-only interface, made with the same recipe, is expected but not observed to be alike. Resolution: matched-zone-axis images with strain mapping, several fields, and a TaN-only lamella.

#### I-2: The interface, and nitrogen in particular, is not isolated as the cause (D-01, D-02, D-05)

The buffer changes several things together: what touches Si, what TaN grows on, the etched sidewall, and possibly Ta–Si intermixing. No participation-ratio or geometry series is given. The authors' own earlier work [C-005] reports Ta on a TiN seed, sputtered on Si with the same nitrogen flow, at about 0.9×10^6, so nitrogen at the interface need not by itself cause high loss. §IV says the correlation is no direct proof of the mechanism, yet goes on to name nitrogen-related defects as a dominant source. [C-005] also reports that the low Qi of Ta on TaN recurred on a second batch. What stands: direct TaN-on-Si growth goes with high loss and the lower interface is the likeliest place.

## 4. Minor and cosmetic points

- B-05, B-06, B-07: the dashed curves of Fig. 2 are not Eq. (1). Eq. (1) has no power-independent loss; even with one added and QTLS,0, nc and the constant all free (6 GHz, 100 mK), the square-root law misses the curves by up to 8–13 %. With a free exponent β ≈ 0.14–0.18 they are reproduced to 1–1.6 % rms. Such fits recover the quoted QTLS,0 within 15 % and the much lower nc of the buffered stack, but not the individual nc of the other two (about 420 and 580 against 1710 and 2580, correlated with β). The Qi values and their ranking stand. The fitted function, β, residual loss and uncertainties should be stated.

![Fig. 2 with best square-root-law fits overlaid](figures/fig2_eq1_overlay.png)

*Compare the black lines (square-root law of Eq. (1) plus a constant loss, all parameters fitted to each dashed curve) with the dashed curves. From Fig. 2 of Singer et al., arXiv:2607.22294v3; CC BY 4.0; black curves added by this review, image resampled.*

- D-04: that the buffered stack is limited by the metal–air interface is stated as an assumption (§III.B, not repeated in §IV) and is not shown. Edge fields concentrate at the substrate–metal interface too, and the paper's own reference [38] [C-002] finds metal–air participation 40–60 times below metal–substrate and substrate–air for equal layer parameters.
- A-06: 25 µΩ·cm for the Ta stacks does not follow from Fig. 1(d), the RRR and the bar geometry, which give 34–37 µΩ·cm (TaN checks: 776 against 810).
- C-01: overview scale bars in Fig. 3 (100 nm, 50 nm) disagree with the stated 5 and 10 nm layers by several times; the 10 nm panels agree with them.
- D-03: references [36] and [37] do not say that a low nc means strong field coupling.
- A-08: the RRR statement cited to [30] could not be checked. A-09: the stated optimisation is not shown.
- E-03: the cited 600 °C film is described in its source as mostly, not purely, α-Ta.
- E-04: low Qi for Ta on TaN (≈1.3–1.4×10^5) was already reported in [24] and [35]; the text calls the similarity striking without saying so.
- E-01: scarcity of TaN resonator work was not checked.
- The arXiv listing abstract mentions "nitrogen accumulation"; the PDF abstract does not, and no accumulation is shown.
- Fig. 1 caption writes "Ta/TaN" for TaN/Ta; an IEEE copyright placeholder remains on p.1.
- No uncertainties, chip or resonator counts, or data statement.
- Fig. 1(d) shows 0.1–0.4 Ω below Tc without comment.

## 6. References

[38], [28], [29], [23] and [25] support their use. [31] supports the loss law in part: the paper's analysis departs from it. [35] supports the >10^6 value but not "pure". [24] supports α-Ta on TaN. [36] and [37] do not support the coupling inference. [30] could not be read beyond its abstract. All records with identifiers match; [25] carries a publisher correction whose content was not read.

## 7. Methods

Films and transport are mostly well documented, including the two-direction temperature sweep and in-situ deposition of the stacks. The three-stack comparison is a useful design. Gaps: fit model and uncertainties, replicate statistics, interface participation analysis, quantitative and matched microscopy, and data availability (05_methods.md).

## 8. What would settle the open questions

1. A CPW width/gap series with and without the buffer (I-2).
2. Matched HRTEM with strain mapping on all three stacks (I-1).
3. Interface controls that vary nitrogen and disorder separately (I-2).
4. Chip and resonator counts, and a replicate chip of each stack.
5. The fit function, parameters, uncertainties and per-resonator data (B-05 to B-07).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: TaN Qi ≈1.5e5 | established |
| B-02: TaN/Ta matches TaN | established |
| B-03: Buffer gives 5.9e5 | established |
| C-02: Nitrogen reaches Si | established |
| C-03: Disorder and defects at TaN–Si | established in part |
| C-05: Undisturbed interface with buffer | established in part |
| C-06: All unbuffered stacks disordered | established in part |
| D-01: TaN–Si interface limits | established in part |
| D-02: Interface, not film bulk | established in part |
| D-05: Nitrogen defects dominate | established in part |
| D-06: Consistent with less interface TLS | established |
| D-07: Interface control is pivotal | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Smooth film surfaces | 1 | Supported | — | High |
| A-02 | α-Ta grows on TaN seeds | 1 | Supported | — | High |
| A-03 | TaN film is cubic δ-TaN | 1 | Supported | — | High |
| A-04 | Tc ≈4.1 K (Ta stacks) | 1 | Supported | — | High |
| A-05 | Ta stacks have lower residual resistance | 1 | Supported | — | Medium |
| A-06 | Ta resistivity 25 µΩ·cm | 1 | Contradicted | Minor | Medium |
| A-07 | RRR<1 shows disorder | 1 | Supported | — | Medium |
| A-08 | Known effect per [30] | 1 | Cannot Evaluate | Minor | Low |
| A-09 | Deposition was optimised | 1 | Unsupported | Minor | High |
| B-01 | TaN Qi ≈1.5e5 | 2 | Supported | — | Medium |
| B-02 | TaN/Ta matches TaN | 2 | Supported | — | Medium |
| B-03 | Buffer gives 5.9e5 | 2 | Supported | — | Medium |
| B-04 | Gap narrows at high power | 1 | Supported | — | High |
| B-05 | Curves are Eq. (1) fits | 1 | Contradicted | Minor | High |
| B-06 | QTLS,0 values | 2 | Partially Supported | Minor | Medium |
| B-07 | nc values | 2 | Partially Supported | Minor | Medium |
| B-08 | Over-coupled design | 1 | Supported | — | Medium |
| B-09 | Qi rises with power | 1 | Supported | — | High |
| C-01 | Layer structure in TEM | 1 | Partially Supported | Minor | High |
| C-02 | Nitrogen reaches Si | 2 | Supported | — | Medium |
| C-03 | Disorder and defects at TaN–Si | 2 | Partially Supported | Major | Medium |
| C-04 | Buffer separates N from Si | 1 | Supported | — | High |
| C-05 | Undisturbed interface with buffer | 2 | Partially Supported | Major | Medium |
| C-06 | All unbuffered stacks disordered | 2 | Partially Supported | Major | High |
| D-01 | TaN–Si interface limits | 2 | Partially Supported | Major | Medium |
| D-02 | Interface, not film bulk | 2 | Partially Supported | Major | Medium |
| D-03 | Low nc: strong coupling | 2 | Unsupported | Minor | High |
| D-04 | Metal–air TLS with buffer | 2 | Unsupported | Minor | Medium |
| D-05 | Nitrogen defects dominate | 2 | Partially Supported | Major | Medium |
| D-06 | Consistent with less interface TLS | 1 | Supported | — | Medium |
| D-07 | Interface control is pivotal | 1 | Supported | — | Medium |
| E-01 | Little work on nitrides | 1 | Cannot Evaluate | Minor | Low |
| E-02 | Tantalum nitride versatility | 1 | Supported | — | Medium |
| E-03 | Pure α-Ta on Si >1e6 | 1 | Partially Supported | Minor | High |
| E-04 | TaN/Ta similarity striking | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McRae et al., Materials loss measurements using superconducting microwave resonators, Rev. Sci. Instrum. (2020) | full text | confirmed |
| C-002 | Wenner et al., Surface loss simulations of superconducting coplanar waveguide resonators, Appl. Phys. Lett. (2011) | full text | confirmed |
| C-003 | Gao et al., Experimental evidence for a surface distribution of two-level systems in superconducting lithographed microwave resonators, Appl. Phys. Lett. (2008) | full text | confirmed |
| C-004 | Göppl et al., Coplanar waveguide resonators for circuit quantum electrodynamics, J. Appl. Phys. (2008) | full text | confirmed |
| C-005 | Singer et al., Interfacial Strain and Structural Defects Govern the Performance of Tantalum Superconducting Waveguide Resonators (2026) | full text | confirmed |
| C-006 | Singer et al., Tantalum Thin Films Sputtered on Silicon and on Different Seed Layers: Material Characterization and Coplanar Waveguide Resonator Performance, IEEE QCE (2024) | full text | confirmed |
| C-007 | Zaman and Meletis, Microstructure and Mechanical Properties of TaN Thin Films Prepared by Reactive Magnetron Sputtering, Coatings (2017) | abstract | confirmed |
| C-008 | Müller et al., Growth optimization of TaN for superconducting spintronics, Mater. Quantum Technol. (2021) | full text | confirmed |
| C-009 | Cedillo Rosillo et al., High-temperature epitaxial growth of tantalum nitride thin films on MgO, Beilstein J. Nanotechnol. (2025) | abstract | confirmed |
| C-010 | Zhang et al., Fabrication and characterization of NbN/(TaN/NbN)N stacked Josephson junctions, Supercond. Sci. Technol. (2022) | abstract | confirmed |
| C-011 | Baity et al., Circle fit optimization for resonator quality factor measurements: Point redistribution for maximal accuracy, Phys. Rev. Res. (2024) | full text | confirmed |

## Appendix C: Limits of this review

- [30] read as abstract only (publisher host refused by the session network); [29] and [23] as abstracts.
- [31], [38], [36], [37], [24] and [25] read as arXiv preprints; published versions not opened.
- Fig. 2 curves were digitised from the embedded 744-pixel image (about ±3 %); the photon-number frequency is not stated, so 4, 6 and 8 GHz were tried.
- No raw data are available. TEM judgements are from the printed panels.
- TEM and EELS checklist items rest on unverified judgement.
- The number of chips and resonators behind each Fig. 2 data set, and whether each dashed line is one pooled fit or an average, are not stated; an average of square-root fits could flatten a curve.
