# Review of "Robust growth of α-tantalum on sapphire at room temperature using atomically thin titanium seed layer"

| | |
|---|---|
| Paper | arXiv:2611.33112v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a Ti seed of about 1-2 monolayers turns room-temperature sputtered Ta on sapphire from mostly β into α(110), reproduces this in two sputter systems, and shows resonators with TLS-limited quality factors of order 10⁶, ten working transmons, and an extra temperature-activated loss in some devices. The growth result and the rough parity in loss with the authors' own high-temperature films hold. The sharper microwave statements do not: on the "optimized" device D5, the figure of 1.64×10⁻³ for the loss tangent and QTLS,0 above 3×10⁶ rest on two of the resonators (H2, H3), while the other five give about 3×10⁻³. This is the single most important finding. The claims of a much wider growth window, of parity with the state of the art, and of what causes the activated loss also need narrowing or more evidence. No finding is rated Critical.

**In plain language.** Tantalum is used to make quantum-computer circuits, and it works best in one of its two crystal forms. The paper shows that an extremely thin titanium layer gives that form without heating the chip. Its circuits perform reasonably, but the best numbers quoted for one chip come from two of its seven test circuits.

## 2. What the paper establishes

- A thin Ti seed gives α(110) Ta at room temperature on these sapphire substrates, seen by XRD, AFM and Tc (A-02, A-05, A-06, A-11), in two sputter systems (A-07). Unseeded films at the matched settings are mostly β (A-04).
- The high-temperature films are α(111) and smoother (A-12, A-13).
- Seeded films are not worse in low-temperature loss than the high-temperature films made for comparison (B-04, D-05).
- Up to 1 K, standard TLS plus quasiparticle theory accounts for the films without activation; the kinetic-inductance fractions from loss and from frequency shift agree (C-01, C-02). This is a well-constructed cross-check.
- Activated loss that neither model describes appears in the high-temperature chips and one long-etched seeded chip (C-06, C-09).
- Ten transmons on a seeded film work with mean T1 near 96 µs (D-01, D-02).
- Methods done well: a geometry series, power and temperature sweeps, three extraction methods shown side by side, all resonators plotted in the supplement, and a data and code deposit.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The best-device numbers rest on two resonators (B-02; with B-03, B-07)

D5 has seven resonators. The value 1/(pMS·QTLS,0) is 3.4, 1.4, 1.7, 3.1, 4.1, 2.9 and 3.1×10⁻³ for H1-H7 (read from the drawing of Fig. S7f). The paper quotes 1.64×10⁻³ from a weighted fit. Refitted with residuals in QTLS,0, as Sec. S8 describes, the seven give 1.8×10⁻³ with reduced χ² about 6 (about 4 with relative-error weighting); without H2 and H3 they give 3.3×10⁻³ with reduced χ² about 0.1. H1, identical in width and gap to H2 and H3, has QTLS,0 = 1.7×10⁶. Its error bar is wide (up to 3.0×10⁶), but temperature-sweep fits of H1-H3 give only 1.5-2.0×10⁶ and the 3He fits of H1 and H3 about 2.0-2.2×10⁶ (Fig. S13), so "> 3.0×10⁶ for the widest resonators" (B-02, Major) needs narrowing to two resonators in one method.

Two related points are rated Minor. No single loss tangent describes D5 (B-07), which matters for the qubit loss estimate (D-03). The ranking of piranha plus 13 min BOE as best (B-03) rests on the same two resonators, depends on the statistic (by median per-resonator loss tangent D4, 30 min BOE, is lower than D5; by geometric mean D5 is slightly lower) and is confounded: D5 is the only seeded chip from the AJA system and had its own wiring (Table S2).

![QTLS,0 against participation ratio for device D5, with the paper's loss tangent and a fit without H2 and H3](figures/d5_participation.png)

*Five of seven resonators lie well below the paper's line. Redrawn from values read from Figs. S7f and S6a of Kamlapure et al., arXiv:2611.33112v1; the dashed fit is added by this review.*

Resolution: a second optimized chip, method spread carried into the errors, and treatment comparisons on chips from one wafer.

#### I-2: Parity with the state of the art is not demonstrated (B-01)

The abstract claims quality factors comparable to the best Ta-on-sapphire CPW resonators of similar geometry. Sec. 5 cites three studies for it, but no table or figure makes the comparison; one [18] uses lumped-element rather than CPW resonators [C-010], and [29] reports 5-15×10⁶ at one photon on its largest devices; participation ratios are defined differently between studies [C-001]. Typical values here (about 1-3×10⁶ at a 20 µm gap) sit within the published spread [C-001] [C-004] [C-007]; parity with the best is not shown. A matched-geometry table would settle it.

#### I-3: The wider growth window is shown along one axis in one system (A-03)

Seeded and unseeded films are compared only in the AC450, over Ar flow at fixed power, listed pressure and temperature. No unseeded room-temperature film was made in the AJA system, so it is not shown that the Ti seed is what gives α there. Unseeded pure α-Ta on sapphire at room temperature has been reported with tuned parameters [C-008, abstract only]. Narrower statement established: at the settings tried, the seed turns β films into α films.

#### I-4: Attribution of the activated loss to growth route and etching (C-03, C-04)

The high-temperature result is replicated on four chips, but those films differ from the seeded ones in temperature, texture, seed and, for most, sputter system, so the cause cannot be assigned to one of these. The effect of long BOE on seeded films is one chip (D4) against one same-wafer partner (D2). Both should be worded as observations on these chips until a matched, replicated set exists.

## 4. Minor and cosmetic points

- A-09, A-10: the compressive-stress and stress-relief explanations have no stress measurement; the unseeded α peak sits at the same angle as the seeded one.
- A-15: the annealed-versus-unannealed comparison is not shown.
- B-03: the "best performance" ranking of the optimized cleaning is not established (see I-1).
- B-07: the D5 loss tangent of 1.64×10⁻³ is not established (see I-1).
- C-07: the shared activation scale is imposed by Eq. 8, not tested; the highest-temperature shifts exceed the curves, and D7 and D8 show a steeper shift than loss.
- B-06: extraction methods differ by up to a factor of 2.8, more than "slightly".
- B-08: the bulk-loss bound rests on a fit stated as not shown.
- C-05: only one D8 and two D9 resonators are shown for "all resonators".
- C-08: an Arrhenius form does not single out vortex creep.
- C-10: "optimized Ti-seeded films" is one chip.
- C-11: onsets range from about 60 to 140 mK, not "above ∼150 mK".
- D-03: with the loss tangent of I-1 (3.1×10⁻³), the TLS-limited T1 is 145-225 µs, and with Purcell the estimate reaches the measured range for some qubits.
- D-04: one ten-qubit chip does not show suitability for full processors.
- D-06: no purity or disorder quantity is measured.
- D-07 (cosmetic): ref. [8] reports full, not partial, recovery on annealing.
- B-05 (cosmetic): Fig. 3b shows seven devices, not eight.
- Also: Ta film thickness is not stated (200 nm appears only as a simulation input), nor is substrate orientation in the methods; ref. [22] is garbled.

## 6. References

Deep-dives: [29], [20], [9], [11], [13], [12] support the use made of them; [8] supports the hydrogen loss but says recovery is full; [30] and [17] support in part (close-packed Ti on this surface with a second coexisting structure; compressive strain in a different growth process). [12] was read as an abstract only. The other eight deep-dive sources were read as preprints, not the published versions. [13] used a Ti seed for room-temperature α-Ta on silicon, which the text does not mention. No record showed a retraction or correction.

## 7. Methods

Phase identification by XRD, AFM and Tc is adequate for the main growth result; transport and film thickness are missing. The window comparison lacks matched controls. The resonator work is broad and openly plotted, but the device-level participation fit for D5 does not describe its data and method spread is not propagated. Chip replication is good for high-temperature films and absent for seeded-film treatments. The quasiparticle analysis is sound; the activated-loss shift fit is constrained by construction. Data and code are said to be deposited; the host was not reachable from this session.

## 8. What would settle the open questions

1. Refit D5 with method-to-method spread and measure a second optimized chip. (Resolves I-1.)
2. Treatment chips from one wafer, two per treatment, cooled together, including 30 min BOE. (I-1, I-4.)
3. Fit Tact to the frequency shift with it free. (C-07.)
4. Unseeded room-temperature films in the AJA system and a power-pressure grid. (I-3.)
5. A matched-geometry table against published QTLS,0. (I-2.)
6. RRR, Ta thickness and a strain measurement per wafer.

No finding is Critical, so there is no minimum set for Critical findings; items 1 and 2 matter most.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: room-temperature α-Ta route with a Ti seed | established |
| A-03: seed significantly widens the parameter space | established in part |
| A-05: 1-2 ML Ti gives phase-pure α(110) | established |
| B-01: quality factors comparable to the state of the art | established in part |
| B-04: seeded films comparable to the high-temperature reference | established |
| C-03: activated loss in high-temperature and long-etched films | established in part |
| C-04: growth route and post-processing govern it | established in part |
| D-05: reliable route to reproducible, low-loss α-Ta | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth of α-Ta is sensitive to conditions | 1 | Supported | none | Medium |
| A-02 | Room-temperature route with a Ti seed | 2 | Supported | none | Medium |
| A-03 | Seed widens the deposition window | 2 | Partially Supported | Major | High |
| A-04 | Unseeded films are mostly β | 1 | Supported | none | High |
| A-05 | 0.5 ML mixed, 1-2 ML phase-pure | 1 | Supported | none | Medium |
| A-06 | Stable from 9 to 17 sccm | 1 | Supported | none | High |
| A-07 | Reproduced across conditions and systems | 2 | Supported | none | Medium |
| A-08 | Upper Ti bound depends on system | 1 | Supported | none | Medium |
| A-09 | Peak shift from compressive stress | 2 | Unsupported | Minor | High |
| A-10 | Ti layer lowers interfacial stress | 2 | Unsupported | Minor | Medium |
| A-11 | Hexagonally ordered grains | 1 | Supported | none | High |
| A-12 | Roughness 0.73 against 0.39 nm | 1 | Supported | none | Medium |
| A-13 | High-temperature films are α(111) | 1 | Supported | none | High |
| A-14 | Defects resemble screw dislocations | 1 | Supported | none | High |
| A-15 | Substrate anneal makes no difference | 1 | Unsupported | Minor | High |
| B-01 | Loss comparable to the state of the art | 2 | Partially Supported | Major | Medium |
| B-02 | Above 3×10⁶ for the widest resonators | 2 | Contradicted | Major | High |
| B-03 | Optimized cleaning gives the best performance | 2 | Unsupported | Minor | High |
| B-04 | Ti-seeded films comparable to high-temperature films | 2 | Supported | none | Medium |
| B-05 | Figure 3b covers eight devices | 1 | Contradicted | Cosmetic | High |
| B-06 | Extraction methods agree | 1 | Partially Supported | Minor | High |
| B-07 | Loss tangent 1.64×10⁻³ for the optimized surface | 2 | Unsupported | Minor | High |
| B-08 | Bulk loss bound | 2 | Cannot Evaluate | Minor | Medium |
| B-09 | Nb-seeded sample broadly comparable | 1 | Supported | none | Medium |
| C-01 | TLS model describes D5 below 300 mK | 1 | Supported | none | High |
| C-02 | TLS plus quasiparticles up to 1 K | 1 | Supported | none | High |
| C-03 | Extra activated loss in high-temperature and long-BOE films | 2 | Partially Supported | Major | High |
| C-04 | Growth route and processing set the behaviour | 2 | Partially Supported | Major | Medium |
| C-05 | All high-temperature resonators show activation | 1 | Partially Supported | Minor | High |
| C-06 | TLS and quasiparticle models cannot fit it | 1 | Supported | none | High |
| C-07 | Frequency shift has the same activation scale | 2 | Unsupported | Minor | Medium |
| C-08 | Consistent with vortex creep | 2 | Partially Supported | Minor | Medium |
| C-09 | Not due to BOE alone | 1 | Supported | none | High |
| C-10 | Absent in cleaning-optimized seeded films | 2 | Partially Supported | Minor | High |
| C-11 | Onset above about 150 mK | 1 | Contradicted | Minor | High |
| D-01 | Transmon T1 averages | 1 | Supported | none | High |
| D-02 | Compatible with junction processing, 100 µs | 2 | Supported | none | High |
| D-03 | T1 shows loss beyond Purcell and surface TLS | 2 | Unsupported | Minor | High |
| D-04 | Suitable for full quantum processors | 2 | Unsupported | Minor | High |
| D-05 | A reliable route to low-loss α-Ta | 2 | Supported | none | Medium |
| D-06 | Clarifies role of purity and disorder | 2 | Unsupported | Minor | High |
| D-07 | Hydrogen loss partly recovers on annealing | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. D. Crowley et al., Disentangling losses in tantalum superconducting circuits | full_text | confirmed |
| C-002 | D. P. Lozano et al., Reversing hydrogen-related loss in α-Ta thin films for quantum device fabrication, Adv. S | full_text | confirmed |
| C-003 | F. Bahrami et al., Vortex motion induced losses in tantalum resonators | full_text | confirmed |
| C-004 | G. Marcaud et al., Low-loss superconducting resonators fabricated from tantalum films grown at room temperatur | full_text | confirmed |
| C-005 | E. Søndergård, O. Kerjan, C. Barreteau, J. Jupille, Structure and growth of titanium buffer layers on Al2O3(00 | full_text | confirmed |
| C-006 | S. K. Karuppannan et al., Development of high-quality α-Ta film at room temperature via seed layer engineering | full_text | confirmed |
| C-007 | L. D. Alegria et al., Growth and structure of alpha-Ta films for quantum circuit integration, J. Appl. Phys. 1 | full_text | confirmed |
| C-008 | K. Bu et al., Room temperature pure α-phase tantalum films on sapphire for superconducting qubits, Supercond.  | abstract | confirmed |
| C-009 | H. Jia et al., Investigation of the deposition of α-tantalum (110) films on a-plane sapphire substrate by mole | full_text | confirmed |
| C-010 | R. Dhundhwal et al., High-quality superconducting tantalum resonators with beta phase defects, Appl. Phys. Let | full_text | confirmed |
| C-011 | G. Moshel, S. Masis, M. Schechter, S. Hacohen-Gourgy, Material loss model calibration for tantalum superconduc | abstract | confirmed |

## Appendix C: Limits of this review

- [27] was read only in part and was not compared number by number.
- Plot values were read from the vector drawings in the PDF and calibrated on ticks or on values in the same panel (about ±3%); the χ² values depend on how the fit is weighted.
- The authors' 4TU data and code deposit was not reachable from this session and was not read.
- Sources were read as arXiv preprints; [12] only as an abstract; published versions were not opened.
- Many background references were not checked.
- No experiment or simulation was repeated, and participation ratios were not re-simulated.
