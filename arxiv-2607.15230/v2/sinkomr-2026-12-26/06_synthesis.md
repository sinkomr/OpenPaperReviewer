# Review of "High-Q superconducting microwave resonators using MBE titanium nitride"

| | |
|---|---|
| Paper | arXiv:2607.15230v2 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE-grown (111) TiN on c-plane sapphire, its structure by XRD and electron ptychography, and loss in CPW resonators on two chips stripped with different solvents. The narrow 18 arcsec rocking-curve peak, the basic transport values and the existence of Qi near 1 million at single photon on one chip are shown. The headline resonator numbers are stronger than the data: the abstract's values come from one resonator (5.81 GHz) on one chip, the average above 1 million holds for one chip only, and the stripper effect rests on one chip per solvent. The most important reason is that the spread between resonators and chips is large and the quoted uncertainties do not describe it.

**In plain language.** The authors made a very orderly film of a superconducting material and built tiny microwave circuits on it. Some of the circuits lose very little energy. The best numbers come from one circuit, and others are several times or tens of times worse. More chips would be needed to know which fabrication step matters.

## 2. What the paper establishes

- A TiN 111 rocking curve with an 18 arcsec half width, the narrowest the review found reported up to July 2026 (A-01).
- A crystalline TiN/sapphire interface in the imaged regions (A-05); ρ(300 K) 33 µΩ cm and RRR 2.1 (B-02).
- A measured mean Qi of 0.40 million at low power on the 1165 chip and tighter resonator-to-resonator agreement there (C-07, C-08); the AZ300T mean of 1.26 million reproduces from Fig. 4d.
- Removal of chlorine residue by AZ300T is reported for Nb on Si in the cited work (D-03).
- Per unit gap width the AZ300T mean is comparable to good nitride resonators (D-05).
- TiN-MgO lattice mismatch near 0.5 % (E-02); a reasonable motivation for epitaxial junctions (E-05).

The resonators needed no acid oxide removal, the wiring is described, and an example DCM fit is shown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Headline Q values come from one resonator and one chip (C-01, C-02, C-03)

Fig. 4d,e: at the lowest powers the ten plotted resonators read, in millions, 0.87, 1.22, 1.99, 0.32, 1.91 (AZ300T) and 0.31, 0.42, 0.34, 0.38, 0.55 (1165). The abstract's "> 10^6 at 5.8 GHz" is one resonator, with large error bars; the nearest 1165 resonator (5.71 GHz) reads 0.38. It is not the best at single photon (5.08 GHz reads 2.0-2.2). "> 20 × 10^6" is one point near 2 × 10^6 photons (25.0(17.3), lower bar about 15); at 7 × 10^5 photons the same resonator reads about 17, and no other exceeds about 4.3. The "average above 1 million" is the AZ300T chip alone (1.26, standard error 0.32). Resolution: state per-chip means with n, spread and the single-resonator nature of the best values; report Qc.

#### I-2: The stripper effect is not isolated from chip-to-chip variation (D-01)

The means differ by 3.2, with one chip per process. One AZ300T resonator falls in the 1165 range, and at high power four of five AZ300T resonators lie within or below the 1165 range. The published Nb result [C-002] makes the explanation plausible but does not test these chips. Resolution: replicate chips from one wafer, or XPS on both chips and a re-strip of the 1165 chip.

#### I-3: Sapphire-defect nucleation rests on one reconstruction (A-07)

Fig. 2b shows one disturbed region with no Burgers circuit, slice series or count, and the supplement that discusses it is not available. The co-location is shown; "nucleate" as a general statement is not.

## 4. Minor and cosmetic points

- A-04: the film is called single crystal, but the paper reports twin domains and columnar grains; the 2θ-ω window (36-42°) stops short of TiN 200 near 42.6° and no φ scan is shown. "Epitaxial, (111)-textured with twin variants" is what is supported.
- A-02, A-03: the factor of 8 compares with one film its authors call "among the best" [C-001]; a narrow peak does not give the full spread of plane tilts [C-011].
- A-06: thickness fringes show uniform thickness, not atomic sharpness.
- A-08: "for the first time" could not be established.
- A-09: "consistently" rests on one DC-sputtering study [C-006].
- A-10, A-11, B-03, C-10: grain-boundary chemistry, AFM, microwave Tc and participation simulations are not shown.
- B-01: ∆Tc < 0.03 K has no criterion; the tail reaches 4.9 K.
- C-04: "nor any overetch" against 3-4 nm of etched sapphire; say "no intentional trench".
- C-05, C-06, D-02: the parenthetical uncertainties are undefined. From plotted values the standard deviations are 0.71 (AZ300T, low power) and 6.6 (high power), the low-power spread ratio is about 7.5, not 4, and the high-power mean without the 5.81 GHz resonator is 2.2.
- C-09: Eq. 2 should use Re(1/Qc) = cos φ/|Qc| [C-008]; the effect on the example trace is below 1 %.
- D-04: the Fig. 5 "This work" point reads 1.11, not the chip mean 1.26; no selection rule.
- D-06 (cosmetic): the Fig. 5 caption should read δLP ∝ 1/g.
- D-07: the cited preprint was not found to say that strip-only performance matches full-process witness resonators [C-003].
- E-01: epitaxial Al2O3 barriers on Nb(110) exist, though leaky [C-010].
- E-03: the annealing gain depends on sapphire grade [C-007].
- E-04: no data link RRR or crystal quality to single-photon loss.

## 6. References

[13] and [8] support their use. [4], [15], [20] and [23] support narrower statements. [29] was not found to support the qubit-translation sentence. [2] supports its benchmark point. All were read as preprints; [17] only as an abstract. The reference list entries checked against registries agree (the published title of [6] differs from the cited one), and no retraction or correction was found. [5], [7], [14], [18], [21], [25]-[27], [30], [32]-[43], [45]-[48] were not checked.

## 7. Methods

- XRD: sound for the peak width and thickness; no resolution, wide rocking scan or φ scan.
- Microscopy: clear images; defect statistics and chemistry missing.
- Resonators: standard hanger measurement; Qc, photon-number formula and fit uncertainties missing.
- Statistics: means reproduce; spreads undefined; five of eight resonators shown; one chip per process.
- Benchmark: treatment is marked; selection and statistic type are not stated.
- Availability: supplement and data not provided.

## 8. What would settle the open questions

1. Per-resonator table (f0, Qc, φ, Qi with uncertainty, all 16 resonators) and a repeat cooldown.
2. Two or more chips per stripper from one wafer.
3. Wide rocking curve with instrument function, φ scan and wide 2θ-ω scan.
4. Slice series and Burgers circuits over several MEP regions.
5. The supplement.

No finding is Critical. Items 1 and 2 address the main Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 18 arcsec, lowest observed | established |
| A-07: sapphire defects nucleate TiN defects | established in part |
| C-01: Qi > 10^6 at single photon, 5.8 GHz | established in part |
| C-02: Qi > 20 × 10^6 near 10^6 photons | established in part |
| C-03: average Qi > 10^6 at single photon | established in part |
| D-01: threefold gain from AZ300T | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 18 arcsec rocking curve and record | 3 | Supported | — | Medium |
| A-02 | Factor of 8 over previous best | 2 | Partially Supported | Minor | Medium |
| A-03 | Planes extremely parallel | 2 | Partially Supported | Minor | Medium |
| A-04 | Single-crystal film | 2 | Contradicted | Minor | High |
| A-05 | Abrupt crystalline interface | 1 | Supported | — | Medium |
| A-06 | Fringes support atomic sharpness | 1 | Partially Supported | Minor | High |
| A-07 | Sapphire defects nucleate TiN defects | 2 | Partially Supported | Major | Low |
| A-08 | Novelty of the sapphire defects | 2 | Cannot Evaluate | Minor | Low |
| A-09 | Narrower on sapphire than on MgO | 2 | Unsupported | Minor | Medium |
| A-10 | Low-angle boundaries cannot host impurities | 2 | Unsupported | Minor | Medium |
| A-11 | Surface roughness 0.5 nm | 1 | Cannot Evaluate | Minor | High |
| B-01 | Sharp transition | 1 | Partially Supported | Minor | High |
| B-02 | Resistivity and RRR | 1 | Supported | — | High |
| B-03 | Microwave Tc equals dc Tc | 1 | Cannot Evaluate | Minor | High |
| C-01 | Single-photon Qi above 1e6 at 5.8 GHz | 2 | Partially Supported | Major | High |
| C-02 | High-power Qi above 2e7 | 2 | Partially Supported | Major | High |
| C-03 | Average Qi above 1e6 | 2 | Partially Supported | Major | High |
| C-04 | No overetch into the substrate | 1 | Partially Supported | Minor | High |
| C-05 | AZ300T low-power statistics | 1 | Partially Supported | Minor | High |
| C-06 | AZ300T high-power statistics | 1 | Partially Supported | Minor | High |
| C-07 | 1165 chip statistics | 1 | Supported | — | Medium |
| C-08 | Spread smaller on the 1165 chip | 1 | Supported | — | High |
| C-09 | Parameter extraction | 1 | Partially Supported | Minor | High |
| C-10 | Overetch has negligible participation effect | 1 | Cannot Evaluate | Minor | High |
| D-01 | Threefold improvement from AZ300T | 2 | Partially Supported | Major | Medium |
| D-02 | Standard deviation four times lower | 1 | Partially Supported | Minor | High |
| D-03 | Prior Nb result | 1 | Supported | — | High |
| D-04 | Among the highest on sapphire at 3 µm | 2 | Partially Supported | Minor | Medium |
| D-05 | Close to nitride state of the art | 2 | Supported | — | Medium |
| D-06 | Caption scaling direction | 1 | Contradicted | Cosmetic | High |
| D-07 | Performance will translate to qubits | 2 | Unsupported | Minor | Medium |
| E-01 | No crystalline barrier for Al, Nb, Ta | 2 | Contradicted | Minor | Medium |
| E-02 | TiN-MgO lattice mismatch | 1 | Supported | — | High |
| E-03 | Sapphire annealing loss reduction | 1 | Partially Supported | Minor | Medium |
| E-04 | Growth optimisation will raise Qi | 2 | Unsupported | Minor | Medium |
| E-05 | Path to epitaxial junctions | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [4] R. Gao et al. 2022 (preprint read) | full_text | confirmed |
| C-002 | [13] Olszewski et al. 2026 (preprint read) | full_text | confirmed |
| C-003 | [29] Olszewski et al., arXiv:2601.20091 | full_text | confirmed |
| C-004 | [2] Vissers et al. 2010 (preprint read) | full_text | confirmed |
| C-005 | [8] Takiguchi et al. 2025 (preprint read) | full_text | confirmed |
| C-006 | [20] Khim et al. 2023 (preprint read) | full_text | confirmed |
| C-007 | [15] Ganjam et al. 2024 (preprint read) | full_text | confirmed |
| C-008 | [23] Khalil et al. 2012 (preprint read) | full_text | confirmed |
| C-009 | [17] Richardson et al. 2020 | abstract | confirmed |
| C-010 | Welander and Eckstein 2007 | abstract | confirmed |
| C-011 | TiN thermal-laser epitaxy, arXiv:2609.31721 | full_text | confirmed |
| C-012 | [6] Smart et al., arXiv:2606.20317 | full_text | confirmed |
| C-013 | [11] McRae et al. 2020 (preprint read) | full_text | confirmed |
| C-014 | [21] Pinkas et al. 2010 | metadata | unverified |
| C-015 | [31] Foshat et al. 2023 | metadata | unverified |

## Appendix C: Limits of this review

- The supplement (fabrication, dislocation impact, HFSS results) was not available; no ancillary files or published version were found.
- Raw data are not available; values were read from the figure images (about ±3 % on log axes).
- Most sources were read as preprints; [17] and the Welander paper only as abstracts; most benchmark sources in Fig. 5 and [14], [18], [21] were not opened.
- A-08's remark that sub-surface polishing damage is already known rests on [21], not opened [C-014, unverified]; D-05 uses values as plotted in Fig. 5b for sources not opened, such as [31] [C-015, unverified].
- The record statement (A-01) rests on a limited web search.
