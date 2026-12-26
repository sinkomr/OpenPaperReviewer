# Review of "Large Field-Free Superconducting Diode Effect with Nonmonotonic Polarity Reversals in NbSe2/CrBr3 Heterostructures"

| | |
|---|---|
| Paper | arXiv:2608.19099v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a superconducting diode effect at zero applied field in NbSe2/CrBr3, up to 35.7 %, with a polarity that depends on field history and changes sign nonmonotonically with field. It attributes this to a layered ferrimagnet in CrBr3 acting through a cubic-in-momentum pairing term. The asymmetry of the critical currents, including after zero-field cooling (15 %), and the sign changes against the set field are well shown. The explanation is not. The field axis of the Fig. 2(a) maps is ten times that of the curves extracted in Fig. 2(b,c). On the smaller scale, the "inverted" sign-change fields that exclude an ordinary ferromagnetic picture are only -3.6 and +1.8 mT, a size that the remanent field of a superconducting magnet can reach [C-001]; on the larger they are not. No field calibration or bare-NbSe2 control is shown, and the magnetic and Meissner analyses are in supplementary material that was not available.

**In plain language.** The device lets more lossless current through in one direction than the other, even with the magnet set to zero. The authors say an unusual magnetic layering inside it causes the behaviour. The paper does not show this: the direct magnetic measurements are not in the text, and two of its own plots disagree tenfold about the field involved.

## 2. What the paper establishes

- Critical currents differ by direction at zero applied field after zero-field cooling, on zero-to-finite current sweeps (B-01, B-02), and the asymmetry persists to at least 5.5 K (B-04, narrowed).
- The efficiency depends strongly and nonmonotonically on the set field, with several tens of per cent near zero field, on a field scale that needs correction (C-01, narrowed).
- The rectification can be switched by the sign of a 6 T training field and is shown over 20 cycles (B-06).
- Symmetry allows the cubic term, and the model algebra gives a diode without finite-momentum pairing (F-01, F-03), a mechanism distinct from the helical one as a proposal (F-05, narrowed).
- Device statements (A-01 to A-03), background and citations (D-04, F-06, G-02) stand.

## 3. Main problems

### 3.1 Critical

#### I-1: The ferrimagnetic, cubic-term explanation is not established (E-06, F-04, F-05, E-05)

The mechanism rests on a chosen trilayer simulation and on RMCD and first-principles results that were not supplied. No independent value of the exchange field is given, and no control without CrBr3. The crossing markers drawn on the simulation (near -33 and +23 mT) agree with the Fig. 2(a) field scale but not with the -3.6 and +1.8 mT of Fig. 2(c). Eq. (2) makes eta proportional to B + Bprox, but the data fall toward zero at large field on either scale. A rough estimate (reviewer's calculation, assuming g = 2 and an effective field acting as a Zeeman field of the compensating size) gives mu_B B/(k_B Tc) of about 4 x 10^-4 to 4 x 10^-3, far below what an efficiency of 0.15 to 0.45 would need from a spin mechanism. An ordinary alternative, an orbital diode odd in Bz from NbSe2 or its edges [C-002, C-003] with a history-dependent offset, is not excluded; an offset from magnet remanence [C-001] would suffice only on the smaller scale. It is a hypothesis of this review, not a demonstrated cause.

The claim of a distinct mechanism (F-05, Major) survives as a theoretical proposal: a non-helical depairing diode. The trigonal cubic GL term under an out-of-plane field and its link to nonreciprocity were already published for a gated dichalcogenide in 2017 [C-004], in work the paper cites; that treatment concerns fluctuation transport.

*Resolve:* the control, device magnetometry and supplement of Section 8.

### 3.2 Major

#### I-2: The field scale and zero are not established (C-01, D-02, C-03, C-04, B-03, B-05, B-07)

The zero-resistance edges in Fig. 2(a) at -90 to +90 mT follow the critical currents of Fig. 2(b) at -9 to +9 mT, so one axis is wrong by a factor of ten. No calibration of the field at the sample is given either. On the Fig. 2(b,c) scale the branches differ by only 5 to 6 mT. A superconducting magnet's remanent field is directed opposite to the last strong field and gives apparent inverted hysteresis; it approaches 3 mT in a 7 T magnetometer after high-field excursions [C-001]. The paper's magnet may behave differently, and sweeps confined to 50 mT would leave less. The check of "sign conventions" does not address an offset. Consequences: the field values need correction (C-01); the exclusion of simple ferromagnetic proximity cannot be judged (D-02); hysteresis and crossing signs are secure only on the set-field axis (C-03, C-04); the 35.7 % value and history programmability may include a true field of a few mT and a memory in the magnet (B-03, B-05, B-07). On the Fig. 2(a) scale most of the remanence concern would fall away. The zero-field-cooled 15 % asymmetry is less exposed.

*Resolve:* state the correct axis and repeat Fig. 2 with the field measured or nulled at the sample.

#### I-3: Exclusions and replication are only in missing supplementary material (D-01, D-03, C-05, E-02, E-03)

Meissner screening, self-fields, geometry, device #2, RMCD and simulation agreement cannot be judged. The main text gives no argument for the Meissner exclusion, although Meissner-type diodes are sign-changing and can be field-free next to a ferromagnet [C-003].

#### I-4: Reach is stated beyond the results (G-03, G-04)

"Versatile platform" and the general statement about exchange fields rest on the unestablished attribution.

## 4. Minor and cosmetic points

- A-04: the exchange field in this stack is carried over from MBE monolayer CrBr3 [C-010].
- B-04: data stop at 5.5 K; Tc is near 6.5 K.
- C-02: the two sweeps are similar but not mirror images.
- E-01: mixed couplings in CrBr3 are stacking-specific, not general [C-007, C-008, C-009].
- E-04: first-principles result not supplied.
- F-02: f_min should be -alpha^2/(4 beta).
- F-07: [45] does not appear to describe an oscillatory diode [C-011].
- G-01: the comparison omits [23], above 70 % at zero field [C-005]; the 0.7-point lead over the next plotted value is within criterion dependence.
- Fig. 3(a) shows positive voltage during negative current; presumably a magnitude.
- Legend colours for the two current directions are swapped between Figs. 1 and 2.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Deep-dives: [3], [14], [16], [17], [19], [23], [26] support their use. [35], [38], [39], [44] support in part (particular stackings or a monolayer system). [45] does not support the "oscillatory" description. [11] could not be read. [10], [11] and [39] carry corrections, whose content was not read.

## 7. Methods

Current sweeps in Fig. 1 are done soundly. Gaps: conflicting field axes, field calibration and history (decisive for I-2); no bare-NbSe2 control in the main text; a single criterion with no uncertainty; flake thickness and channel width not stated; no data statement.

## 8. What would settle the open questions

1. **The correct field axis**, and a **calibrated field** at the sample (or nulled magnet) through the Fig. 2 protocol. Resolves I-2.
2. **Bare NbSe2 control** of similar thickness and width under the same protocol. With items 1 and 3, the smallest set for the Critical issue.
3. In-situ magnetometry or RMCD of the measured flake, giving switching fields to compare with transport.
4. The supplementary material.
5. Angle dependence (cos 3 theta) and a quantitative alpha3.
6. eta under several Ic criteria, with repeats and uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: field-free asymmetry of critical currents | established |
| B-03: zero-field efficiency reaching 35.7 % | established in part |
| B-05: polarity programmable by field history | established in part |
| C-01: nonmonotonic polarity reversals | established in part |
| C-03: hysteretic response | established in part |
| D-01: not explained by Meissner screening | not established |
| D-02: not explained by simple ferromagnetic proximity | cannot be judged |
| E-06: caused by layered ferrimagnetism | not established |
| F-04: originates from the cubic momentum term | not established |
| F-05: distinct mechanism | established in part |
| G-03: versatile platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Glovebox dry transfer | 1 | Supported | none | Medium |
| A-02 | Contacts on NbSe2, four-probe | 1 | Supported | none | Medium |
| A-03 | Superconducting transition | 1 | Supported | none | High |
| A-04 | Proximity exchange field at zero applied field | 2 | Partially Supported | Minor | Medium |
| B-01 | Asymmetry at zero applied field | 2 | Supported | none | High |
| B-02 | Zero-field-cooled efficiency | 2 | Supported | none | High |
| B-03 | Field-free efficiency of 35.7 % | 2 | Partially Supported | Major | Medium |
| B-04 | Persistence to all superconducting temperatures | 1 | Partially Supported | Minor | High |
| B-05 | Polarity programmable by field history | 2 | Partially Supported | Major | Medium |
| B-06 | Half-wave rectification | 2 | Supported | none | Medium |
| B-07 | Sign follows CrBr3 magnetization | 2 | Partially Supported | Major | Medium |
| C-01 | Nonmonotonic sign changes | 2 | Partially Supported | Major | High |
| C-02 | Backward sweep mirrors forward | 1 | Partially Supported | Minor | High |
| C-03 | Hysteretic response | 2 | Partially Supported | Major | Medium |
| C-04 | Inverted crossing fields | 2 | Partially Supported | Major | Medium |
| C-05 | Reproduced in device #2 | 2 | Cannot Evaluate | Major | High |
| D-01 | Meissner screening excluded | 3 | Cannot Evaluate | Major | Medium |
| D-02 | Simple ferromagnetic proximity excluded | 3 | Cannot Evaluate | Major | Medium |
| D-03 | Self-field, Meissner, geometry ruled out | 3 | Cannot Evaluate | Major | High |
| D-04 | Expectation of the conventional picture | 1 | Supported | none | Medium |
| E-01 | Coexisting couplings in multilayer CrBr3 | 1 | Partially Supported | Minor | High |
| E-02 | RMCD shows a layered ferrimagnet | 2 | Cannot Evaluate | Major | High |
| E-03 | Simulations reproduce RMCD | 2 | Cannot Evaluate | Major | High |
| E-04 | Interface layer dominates proximity | 2 | Cannot Evaluate | Minor | Medium |
| E-05 | Transport crossings are exchange compensation points | 3 | Unsupported | Major | Medium |
| E-06 | Attribution to layered ferrimagnetism | 3 | Unsupported | Critical | Medium |
| F-01 | Symmetry of the GL expansion | 1 | Supported | none | High |
| F-02 | Minimized free energy | 1 | Partially Supported | Cosmetic | High |
| F-03 | Nonreciprocity without finite momentum | 2 | Supported | none | High |
| F-04 | The measured SDE originates from the cubic term | 3 | Unsupported | Critical | Medium |
| F-05 | A distinct mechanism | 3 | Partially Supported | Major | Medium |
| F-06 | Earlier sign-reversal theory is for Rashba | 1 | Supported | none | High |
| F-07 | Oscillatory SDE from valley polarization | 1 | Unsupported | Minor | Medium |
| G-01 | Among the highest zero-field efficiencies | 2 | Partially Supported | Minor | Medium |
| G-02 | Zero-field operation is a challenge | 1 | Supported | none | High |
| G-03 | Versatile platform | 2 | Partially Supported | Major | Medium |
| G-04 | Exchange field not set by total magnetization | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Sawicki, W. Stefanowicz, A. Ney, Sensitive SQUID magnetometry for studying nanomagnetism, Semicond. Sci. Technol. 26, 064006 (2011) | full_text | confirmed |
| C-002 | Bauriedl et al., Nat. Commun. 13, 4266 (2022) | full_text | confirmed |
| C-003 | Hou et al., Phys. Rev. Lett. 131, 027001 (2023) | full_text | confirmed |
| C-004 | Wakatsuki et al., Sci. Adv. 3, e1602390 (2017) | full_text | confirmed |
| C-005 | Golod and Krasnov, Nat. Commun. 13, 3658 (2022) | full_text | confirmed |
| C-006 | Xiong et al., Nat. Commun. 15, 4953 (2024) | full_text | confirmed |
| C-007 | Yao et al., Nat. Commun. 14, 4969 (2023) | full_text | confirmed |
| C-008 | Yang et al., J. Am. Chem. Soc. 145, 28184 (2023) | full_text | confirmed |
| C-009 | Chen et al., Science 366, 983 (2019) | full_text | confirmed |
| C-010 | Kezilebieke et al., Nature 588, 424 (2020) | full_text | confirmed |
| C-011 | Hu et al., Phys. Rev. Lett. 130, 266003 (2023) | full_text | confirmed |
| C-012 | Daido, Ikeda, Yanase, Phys. Rev. Lett. 128, 037001 (2022) | full_text | confirmed |
| C-013 | Ilic and Bergeret, Phys. Rev. Lett. 128, 177001 (2022) | full_text | confirmed |
| C-014 | Jeon et al., Zero-field polarity-reversible Josephson supercurrent diodes enabled by a proximity-magnetized Pt barrier, Nat. Mater. 21, 1008 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material was not supplied, is not on arXiv, and no published version was found.
- No raw data; values were read from embedded figure images.
- References [14], [16], [17], [19], [23], [26], [35], [38], [39], [44], [45] were read as preprints, not the published versions.
- [11] not read; its plotted value is unchecked. Other background references were checked only as records or not at all.
- The remanent field of the authors' magnet is unknown; [C-001] concerns magnetometer magnets. Manufacturer application notes could not be reached.
- Which of the two field scales in Fig. 2 is correct could not be determined.
- The order-of-magnitude spin estimate is the reviewer's, not a calculation of the model.
