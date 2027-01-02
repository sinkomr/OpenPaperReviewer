# Review of "Electrical manipulation and detection of perpendicular altermagnetic order via proximitized Dirac semimetal"

| | |
|---|---|
| Paper | arXiv:2607.07299v1 |
| Notices on the paper | none found on arXiv; a published version (doi:10.1038/s41563-026-02721-4) carries no correction on its record and was not reviewed |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1 without its supplementary material (Figs. S1–S41), which was not available to this run.

## 1. Summary

The paper reports that a PtTe2/CrSb bilayer shows a perpendicular anomalous Hall effect and current switching of it, and reads both as detection and manipulation of the Néel vector of the altermagnet CrSb. The Hall loops and the field-odd current switching are shown clearly. That the switched object is the Néel vector is not: no measurement probes it, the switched signal is about a quarter to a third of the Hall signal seen in field loops, and the experimental arguments offered (field-independent threshold, PNR, exchange bias, tunnelling) can all be met by an interfacial moment; the modelling assumes an ideal interface. Several quoted numbers disagree with the paper's own figures (exchange bias ±5 mT, figure of merit 11.8, coercivity at 170 K).

**In plain language.** The authors made a thin two-layer film in which an electric current can flip a magnetic signal. The signal and the flipping look real. The claim that what flips is the hidden alternating magnetic pattern of the special material in the film has not been shown, and some stated numbers do not match the paper's own graphs.

## 2. What the paper establishes

- A hysteretic, perpendicular anomalous Hall effect in PtTe2 (5 nm)/CrSb (8 nm) with near-full remanence (D-01).
- A current reverses part of that Hall state, with polarity set by an in-plane field, none at zero field (G-01), and a threshold that does not change from 10 to 150 mT (G-04); the state survives 6000 pulses (G-10, in part).
- Epitaxial growth (C-01), and an in-plane magnetization seen by PNR (E-01), with the CrSb interior compensated at 10 K (E-06).
- Symmetry allows a Hall vector along c at the interface, and DFT gives one that reverses with the magnetic configuration (B-01, B-03). Bulk CrSb with moments along c has none (A-03).
- Done well: PNR fit uncertainties by MCMC and public raw data; field dependence of switching over thirteen fields with a zero-field null.

## 3. Main problems

### 3.1 Critical

#### I-1: Néel-vector switching is not demonstrated (G-02)

Fig. 4b,c switches about 0.67–0.8 Ω, against a remanent Hall difference of about 2.5 Ω at 170 K in Fig. 2f (about 27–32%). The paper gives no switched fraction (it says only that 4 nm devices reach almost full switching, Fig. S36, unseen), and does not say whether the two figures use the same device. Partial switching alone would not refute Néel switching (Han et al. report at most 41% in Mn5Si3 [C-001]). Nothing measured responds to L independently of an interfacial moment: the same bilayer symmetry allows both. The field-independence argument (I-4) does not discriminate. The paper's model, in which switching L costs less energy than switching the interfacial moment alone (Fig. S37, unseen), is a calculation for an assumed structure, not an observation of L. He et al. list distinguishing Néel switching from switching of uncompensated interface spins as a requirement for such a demonstration [C-002]. Supplementary figures S29, S34–S36 were not read; the main text describes none as a direct probe of L.

![Fig. 2f at 170 K and Fig. 4b side by side](figures/switched_fraction.png)

*What to look at. The tan 170 K loop spans about ±1.25 Ω (left); the current loops span about ±0.33 Ω (right). From Figs. 2f and 4b of Li et al., arXiv:2607.07299v1; cropped and placed side by side.*

To resolve: image or spectroscopically read L (XMLD-PEEM, NV magnetometry) before and after pulses on the device whose Hall signal is reported.

### 3.2 Major

#### I-2: The origin and reading of the Hall signal (B-05, D-02, D-05, D-06, D-08, C-03)

The Hall effect is real, but its assignment to altermagnetic proximity rests on symmetry and DFT. The film's Néel axis is drawn (Fig. 2a), not measured. A matching coercivity shows a moment and R_xy switch together, not that either follows L. The signal is given a "Curie temperature" of 230 K while T_N is quoted as 350 K. The CrSb and PtTe2/Cr controls contain no PtTe2/CrSb junction, and Cr2O3 differs in too many ways to control for the interfacial moment. Resolve with elemental depth profiles and a direct L probe.

#### I-3: Exchange bias does not read ±5 mT, and field reversal of the order is not shown (F-01, F-02, F-05)

Dip positions in Fig. 3d give (H_c+ + H_c−)/2 of about −0.7 (field-cooled, caption says −5), +1.6, −2.7 and +1.6 mT, each ± 0.5 mT. The places where branches cross are near ±3 to 5 mT, which may be the number quoted. The sign does follow the last out-of-plane field in the steps shown. The width also shrinks after the first loop. The main text states no definition that would give ±5 mT. A small in-plane shift does not identify reversal of L.

![Fig. 3d enlarged](figures/exchange_bias.png)

*What to look at. The midpoint between the two dips of each pair, not the crossing of the branches. From Fig. 3d of Li et al., arXiv:2607.07299v1; cropped and enlarged.*

#### I-4: Field-independent threshold does not show antiferromagnetic switching (G-05)

For a perpendicular ferromagnet the macrospin threshold goes as H_K/2 − H_x/√2 [C-014], so the change between 10 and 150 mT is small when H_K is large (speculative scale: 20% at H_K = 1 T, 5% at 4 T, 1% at 20 T). H_K is not given.

#### I-5: Efficiency and efficient torque (G-08, G-11)

The figure of merit 11.8 mT cm^2/MA equals the inverse slope of the Fig. 4e inset (277 mT / 24 MA cm^−2 ≈ 11.5). The ratio μ0Hc/Jc computed from Fig. 4e is about 7.7 at 50–100 K, 4.8 at 170 K and 1.3 at 220 K; the comparison value of about 1 is a ratio [C-001]. The ratio still exceeds 1 at 50–200 K, by less than stated. No torque efficiency is measured.

#### I-6: PNR and the Pt moment (E-03, E-04, E-07)

PNR was taken at 700 mT in plane with non-spin-flip channels, so it measures an in-plane moment, not the perpendicular m_i. Integrating the CrSb-side peak gives about 1.8e−5 emu/cm^2 (1.5–2.1), about three times m_i of Fig. 2g. PNR has no element sensitivity; 0.4 µB/Pt is the 50 emu/cm^3 figure divided among Pt atoms.

#### I-7: Tunnel magnetoresistance mechanism (F-03, F-04)

A 0.3% effect is shown; its assignment to altermagnetic order is not. The strain-induced spin current invoked for it cannot be evaluated: the evidence is in Figs. S30–S33, and the main text reports no strain.

#### I-8: The concluding claim on the interfacial moment (H-05)

Nothing varies the interfacial moment while observing L, and full 180° reversal is not shown.

## 4. Minor and cosmetic points

- The SMR sign and zero crossing do not by themselves establish the antiferromagnetic phase or T_N = 350 K (C-04, C-05): the cited work is about a ferrimagnet [C-003], and a negative SMR from an antiferromagnet needs L to turn away from the field [C-015]. Exchange bias up to about 230 K still indicates order where switching is done.
- μ0Hc at 170 K: 68 mT in Fig. 4e, about 180 mT in Fig. 2f (G-09).
- Fig. 4e main panel and inset differ by about 10% at 50 K (G-07).
- AHC of 73 S/cm cannot be recomputed without ρ_xx (D-04).
- "Only in-plane L" is too general (A-02); PtTe2 and Pt statements import values from other systems (A-05, A-06).
- The substrate-side moment assignment and its citation (E-05); mixed STEM interface evidence (C-02); m_i subtraction not described (D-07); TMR device claim and memory outlook (H-06, H-07); endurance is of the Hall state (G-10).
- The text cites "Fig. 2e" for the TMR in Fig. 3e.
- Reference [36] is about phonons and is cited for electronic symmetry.
- First authors' names are printed wrongly in refs. [14] (Takeuchi), [26] (Fedchenko), [43] (Fischer), [48] (de Gennes). Ref. [24] has an Author Correction (record link only; not opened [C-024]).

## 6. References

Supported or partly supported: [5], [22] (which defines the figure of merit as a ratio), [34] (theory), [37]/[38] (1.2 eV is a prediction), [40] (bilayer value), [41] (Pt metal), [47], [51], [54]. Not supporting their use: [36] (phonons), [42] (ferrimagnet), [46] (a selenide; not "commonly observed" in tellurides). Could not access beyond abstract: [32].

## 7. Methods

Growth, transport and field-odd switching are sound as far as shown. Gaps: no Néel-vector probe; switched fraction and anisotropy field not reported; PNR geometry does not match the perpendicular moment; exchange bias not evaluated by the usual definition; SMR without single-layer controls; device numbers and uncertainties largely absent.

## 8. What would settle the open questions

Smallest set for the Critical finding (1 and 2):
1. Direct probe of L on a switched device.
2. R_xy(H_z) and current loops on the same device, with the switched fraction.
3. Anisotropy field, and J_c to fields comparable with it.
4. Elemental profile across the PtTe2/CrSb interface; Pt and Cr XMCD.
5. Tabulated coercive fields for Fig. 3d; device identities for Figs. 2f and 4e; ρ_xx.
6. Supplementary Figs. S17, S29, S34–S36.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: anomalous Hall readout via altermagnetic proximity | established in part |
| D-01: large spontaneous AHE with full remanence | established |
| G-01: current switches R_xy, polarity set by H_x | established |
| G-02: SOT manipulates the perpendicular Néel vector | not established |
| G-11: efficient spin-orbit torque | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Symmetry constraint | 1 | Supported | none | High |
| A-02 | AHE only for in-plane L | 1 | Partially Supported | Minor | Medium |
| A-03 | Bulk CrSb has no Hall vector | 1 | Supported | none | Medium |
| A-04 | Spin splitting of CrSb | 1 | Supported | none | High |
| A-05 | PtTe2 spin Hall conductivity | 1 | Partially Supported | Minor | Medium |
| A-06 | Pt metal applied to PtTe2 | 1 | Partially Supported | Minor | Medium |
| B-01 | Interface symmetry allows h along c | 2 | Supported | none | Medium |
| B-02 | Interfacial gaps enhance curvature | 2 | Cannot Evaluate | Minor | Low |
| B-03 | Computed AHC is odd in L | 2 | Supported | none | Medium |
| B-04 | Curvature attributed to Cr d states | 2 | Cannot Evaluate | Minor | Low |
| B-05 | Readout via altermagnetic proximity | 3 | Partially Supported | Major | Medium |
| C-01 | Epitaxial growth | 1 | Supported | none | Medium |
| C-02 | Atomically sharp interface | 1 | Partially Supported | Minor | Medium |
| C-03 | Néel vector along c | 2 | Unsupported | Major | Medium |
| C-04 | SMR sign as AFM/PM phase marker | 2 | Unsupported | Minor | Medium |
| C-05 | T_N = 350 K | 2 | Unsupported | Minor | Medium |
| C-06 | Blocking temperature 230 K | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Hysteretic AHE with full remanence | 2 | Supported | none | High |
| D-02 | Controls exclude defects and doping | 2 | Cannot Evaluate | Major | Low |
| D-03 | Hysteresis up to 230 K | 1 | Cannot Evaluate | Minor | Low |
| D-04 | AHC 73 S/cm | 1 | Cannot Evaluate | Minor | Low |
| D-05 | Origin of the measured AHE | 3 | Unsupported | Major | Medium |
| D-06 | Interfacial moment is not the origin | 3 | Unsupported | Major | Medium |
| D-07 | Interfacial loop matches AHE coercivity | 2 | Partially Supported | Minor | Medium |
| D-08 | Moment–Néel coupling | 3 | Unsupported | Major | High |
| D-09 | TC and TN thickness trends | 3 | Cannot Evaluate | Minor | Low |
| E-01 | Net in-plane magnetization seen by PNR | 1 | Supported | none | High |
| E-02 | Only interface moments fit | 2 | Cannot Evaluate | Minor | Low |
| E-03 | PNR agrees with magnetometry | 2 | Unsupported | Major | Medium |
| E-04 | 0.4 µB per Pt | 3 | Unsupported | Major | Medium |
| E-05 | Substrate-side moment is the soft part | 1 | Unsupported | Minor | Medium |
| E-06 | CrSb interior compensated at 10 K | 1 | Supported | none | Medium |
| E-07 | PNR shows Pt moment coupled to L | 3 | Unsupported | Major | High |
| E-08 | Cr–Te–Pt exchange | 2 | Cannot Evaluate | Minor | Low |
| E-09 | XPS charge redistribution | 1 | Cannot Evaluate | Minor | Low |
| E-10 | DFT moment 0.3 µB/Pt | 2 | Cannot Evaluate | Minor | Low |
| F-01 | Exchange bias of ±5 mT | 2 | Contradicted | Major | High |
| F-02 | Field reverses Néel order | 3 | Unsupported | Major | Medium |
| F-03 | TMR from CoFeB and CrSb switching | 3 | Partially Supported | Major | Medium |
| F-04 | Strain-induced spin current | 3 | Cannot Evaluate | Major | Low |
| F-05 | Results demonstrate Néel reversal | 3 | Unsupported | Major | High |
| G-01 | Current switches R_xy, polarity set by H_x | 2 | Supported | none | High |
| G-02 | SOT manipulates the Néel vector | 3 | Unsupported | Critical | Medium |
| G-03 | Heating does not dominate | 2 | Cannot Evaluate | Minor | Low |
| G-04 | J_c independent of H_x | 2 | Supported | none | High |
| G-05 | Field-independence shows Néel switching | 3 | Unsupported | Major | Medium |
| G-06 | Holds to other T and 4 nm | 2 | Cannot Evaluate | Minor | Low |
| G-07 | J_c linear in H_c | 2 | Supported | none | Medium |
| G-08 | Figure of merit 11.8 | 3 | Contradicted | Major | High |
| G-09 | μ0Hc(T) values | 1 | Partially Supported | Minor | High |
| G-10 | 6000-pulse endurance | 1 | Partially Supported | Minor | Medium |
| G-11 | Efficient spin-orbit torque | 2 | Partially Supported | Major | Medium |
| H-01 | Interfacial coupling size | 2 | Cannot Evaluate | Minor | Low |
| H-02 | Néel switching is favoured | 2 | Cannot Evaluate | Minor | Low |
| H-03 | Moment needed in simulations | 2 | Cannot Evaluate | Minor | Low |
| H-04 | Fast simulated dynamics | 1 | Supported | none | Medium |
| H-05 | m_i enables 180° Néel switching | 3 | Unsupported | Major | High |
| H-06 | Practical altermagnetic tunnel junction | 2 | Unsupported | Minor | High |
| H-07 | Highly scalable memory | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Han, L. et al., Electrical 180° switching of Néel vector in spin-splitting antiferromagnet, Sci. Adv. 10, eadn0479 (2024) | full_text | confirmed |
| C-002 | He, W. et al., Electrical switching of the perpendicular Néel order in a collinear antiferromagnet, Nat. Electron. 7, 975 (2024) | full_text | confirmed |
| C-003 | Nakayama, H. et al., Spin Hall magnetoresistance induced by a nonequilibrium proximity effect, Phys. Rev. Lett. 110, 206601 (2013) | abstract | confirmed |
| C-004 | Reimers, S. et al., Direct observation of altermagnetic band splitting in CrSb thin films, Nat. Commun. 15, 2116 (2024) | abstract | confirmed |
| C-005 | Ding, J. et al., Large band splitting in g-wave altermagnet CrSb, Phys. Rev. Lett. 133, 206401 (2024) | full_text | confirmed |
| C-006 | Lu, Y. M. et al., Pt magnetic polarization on Y3Fe5O12 and magnetotransport characteristics, Phys. Rev. Lett. 110, 147207 (2013) | abstract | confirmed |
| C-007 | Hoglund, E. R. et al., Emergent interface vibrational structure of oxide superlattices, Nature 601, 556 (2022) | abstract | confirmed |
| C-008 | Riddiford, L. J. et al., Understanding signatures of emergent magnetism in topological insulator/ferrite bilayers, Phys. Rev. Lett. 128, 126802 (2022) | abstract | confirmed |
| C-009 | Karetta, B. et al., Strain-controlled g- to d-wave transition in altermagnetic CrSb, Phys. Rev. B 112, 094454 (2025) | full_text | confirmed |
| C-010 | Wang, F. et al., Field-free switching of perpendicular magnetization by two-dimensional PtTe2/WTe2 van der Waals heterostructures, Nat. Mater. 23, 768 (2024) | abstract | confirmed |
| C-011 | Chen, R. et al., Probing k-space alternating spin polarization via the anomalous Hall effect, Phys. Rev. Lett. 135, 096602 (2025) | full_text | confirmed |
| C-012 | Zhou, Z. et al., Manipulation of the altermagnetic order in CrSb via crystal symmetry, Nature 638, 645 (2025) | abstract | confirmed |
| C-013 | He, Q. L. et al., Tailoring exchange couplings in magnetic topological-insulator/antiferromagnet heterostructures, Nat. Mater. 16, 94 (2017) | full_text | confirmed |
| C-014 | Lee, K.-S. et al., Threshold current for switching of a perpendicular magnetic layer induced by spin Hall effect, Appl. Phys. Lett. 102, 112410 (2013) | full_text | confirmed |
| C-015 | Hoogeboom, G. R. et al., Negative spin Hall magnetoresistance of Pt on the bulk easy-plane antiferromagnet NiO, Appl. Phys. Lett. 111, 052409 (2017) | abstract | confirmed |
| C-016 | Singh, S., Neutron reflectometry: a technique for revealing emergent phenomena at interfaces in heterostructures, arXiv:2303.13028 (2023) | full_text | confirmed |
| C-017 | Chiang, C. C. et al., Absence of evidence of electrical switching of the antiferromagnetic Néel vector, Phys. Rev. Lett. 123, 227203 (2019) | full_text | confirmed |
| C-018 | Chen, Y. et al., Electrical switching of altermagnetism, Phys. Rev. Lett. 135, 016701 (2025) | full_text | confirmed |
| C-019 | Fischer, M. G. et al., Engineering altermagnetic symmetry to enable anomalous Hall response in Cr1−xMnxSb, arXiv:2602.06173 (2026) | full_text | confirmed |
| C-020 | Li, Z. et al., Electrical manipulation and detection of perpendicular altermagnetic order via a proximitized Dirac semimetal, Nat. Mater. (2026) (published version of the paper under review) | abstract | confirmed |
| C-021 | Pylypovskyi, O. V. et al., Surface-symmetry-driven Dzyaloshinskii-Moriya interaction and canted ferrimagnetism in Cr2O3, Phys. Rev. Lett. 132, 226702 (2024) | abstract | confirmed |
| C-022 | Luo, Y. et al., Current-induced magnetization switching via 180° Néel vector reversal in Pt/Cr2O3/Co trilayers, Adv. Mater. e08347 (2025) | abstract | confirmed |
| C-023 | de Gennes, P.-G., Effects of double exchange in magnetic crystals, Phys. Rev. 118, 141 (1960) | metadata | unverified |
| C-024 | Bose, A. et al., Author Correction: Tilted spin current generated by the collinear antiferromagnet ruthenium dioxide, Nat. Electron. (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material (Figs. S1–S41, Notes I–X) not read: the publisher's host was refused by network policy (HTTP 403). Claims resting only on it are Cannot Evaluate.
- The published version was not reviewed; it may differ from v1.
- Figure values were read from 200-dpi embedded rasters.
- [32], [36], [37], [40], [41], [42], [46] read as abstracts only; several others as arXiv preprints.
- [39], [45], [48], [35] and most background references were checked by record only or not opened.
- PNR raw data were not refitted.
