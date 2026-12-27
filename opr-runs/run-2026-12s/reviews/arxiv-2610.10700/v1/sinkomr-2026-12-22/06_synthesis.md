# Review of "Millisecond phonon lifetimes in piezoelectric nanomechanical resonators"

| | |
|---|---|
| Paper | arXiv:2610.10700 v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports lithium niobate (LN) phononic crystal resonators, metallized through a stencil after all surface cleaning, with long energy lifetimes at 10 mK. The central advance holds: a directly measured total lifetime of 4.9 ms at 3.6 GHz, about three orders of magnitude beyond the earlier LN devices compiled, so a microsecond limit is not fundamental (D-01, B-01). The stronger numbers are less secure. The 21 ms internal lifetime is a small difference of two rates on the best of six devices, the Qi > 4×10^8 and T1,in > 10 ms bounds carry no stated confidence level and rest on one or two devices, and external coupling sets the lifetime only for the 2800 nm group. The single most important reason is that κe, on which every internal-loss number rests, is not shown for the weakest-coupled device and the population result (T1/Te = 0.50) is weaker than the wording.

**In plain language.** The researchers built tiny vibrating structures that keep their vibration far longer than earlier ones of the same material. That much is measured directly. How long they would last without the measuring circuit is an estimate with large uncertainty. Whether they would keep quantum information, which also needs a steady frequency, was not tested.

## 2. What the paper establishes

- A 4.9 ms total lifetime, read from a clean ringdown that needs no loss model, and a monotonic rise of lifetime with electrode spacing (B-01, D-01).
- A stencil metallization that puts no resist on the cleaned surfaces (A-01, A-02).
- Internal loss lower in the SC1-treated, shadow-masked devices than in the other variants; this also holds when the rate κi is compared instead of the ratio T1/Te (C-01).
- A combination of Qi above 10^8 and k2eff near 10^-3 that no compiled device has, and a figure of merit at least 35 times the next best entry (E-02, E-07).
- Fair background on earlier microsecond lifetimes (D-02).
- Good practice: rates are tabulated so that derived numbers reproduce, simulated and measured κe are both given, and the weaker process variants are reported.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline internal-loss numbers are weaker than worded (B-04, B-05, B-06)

κi/2π = 32.5(7) − 25(2) = 7.5 ± 2.1 Hz gives 21 ms; a 20 % change in κe gives 13 to 64 ms. Reading Fig. 1c, the other five 4760 nm devices give about 2.6–7.5 ms. The 2800 nm ">10 ms" bound is κi plus its quoted uncertainty, at no stated confidence level (the Fig. 1 caption's 95 % statement may or may not cover κe; if the figure is one standard deviation, a 95 % limit is about 7 ms). That bound implies Qi > 2.1×10^8, not 4×10^8, which is the lower uncertainty edge of the best device; at single phonons the paper's own table gives 2.4×10^8. The Qi is also about 20–45 times what the bulk LN TLS loss tangent of Gruenke-Freudenstein et al. would suggest at low power [C-003]; that benchmark is for bulk resonators, tentatively tied to congruent-LN defects, and may not transfer to these MgO-doped films, but the gap is not discussed. **Resolve:** per-device κi with stated coverage and drive power.

#### I-2: The κe extraction is not demonstrated where it matters (B-02)

The argument assumes fast frequency noise and shows one 2800 nm spectrum (App. B, Fig. 5). Related work on this platform reports slow telegraph noise from single TLS [C-005]. At 4760 nm the dip is about 1.5×10^-3 in amplitude and is not shown. **Resolve:** that spectrum with fit and residuals, and a telegraph-noise simulation.

#### I-3: "Set by external coupling" holds for one spacing group (B-07, B-08)

Table IV gives T1/Te = 0.37 (360 nm, one device), 0.86(15) (2800 nm, 16) and 0.50(16) (4760 nm, 6). At the widest gap about half of the decay is, on average, not into the circuit. **Resolve:** a gap sweep on matched resonators that reaches T1 = Te, or a measured internal floor.

#### I-4: The single-phonon statement rests on two points (B-10)

Fig. 1c has two single-phonon points, about 0.58 ms and 4.0 ms. No decay trace, occupation number or uncertainty is given, and only one is in the milliseconds. **Resolve:** ringdowns and T1 against phonon number.

#### I-5: "Comparable to the best mechanical materials" leaves out the paper's own ref. 1 (D-03)

Ref. 1 reports Q = 4.9×10^10 (about 1.5 s) in silicon [C-001], about 100 times the best Qi here; it is absent from Table III and Fig. 3. The values are within a few times those of electrically coupled silicon [C-002]. **Resolve:** narrow the wording to that class, or include ref. 1.

#### I-6: Coupling and lifetime are still traded in the paper's own data (D-04, D-05, D-06)

The long-lived geometry has k2eff of 5×10^-4 to 3.5×10^-3, 50–370 times below earlier LN phononic crystals. The strongly coupled 360 nm device has Qi = 2×10^5. LN clearly can do much better than before at low coupling; access "at any coupling strength" is not shown. **Resolve:** long T1 on a device with k2eff near 0.1.

#### I-7: The surface-damage explanation is not isolated (A-03, C-02, D-07)

No microscopy shows that SC1 removes the milled layer; in Gruenke-Freudenstein et al. an ion-milled sample that had also seen an SC1 dip still showed about 3 nm of amorphous LN [C-003]. Their recipe may differ. A matched pair (Table IV variants 4 and 5) does show that the final SC1 clean helps (0.36 against 0.09), though not what it removes. All lift-off variants are on a silicon-handle substrate and all SC1-thinned ones on oxide, so shadow masking is not tested alone; shadow-masked silicon-handle devices (0.11) are no better than lift-off ones (0.13, 0.42). Electrode placement also changed, and coherence was not measured. **Resolve:** matched controls on one substrate and TEM.

#### I-8: Readiness for memory and sensing is not shown (E-08)

A 34 kHz spectroscopic linewidth implies T2 of order 10 µs at the drive level used, against T1 of 4.9 ms. No Ramsey or echo data are given. **Resolve:** measure T2 at single phonons.

## 4. Minor and cosmetic points

- κe is tuned by a factor of 480, not "more than three orders of magnitude" (A-07).
- Table III gives 35×, not "more than 50x", in figure of merit (E-03), and 11×, not "nearly 100x", in lifetime once the 1.02 ms quartz entry is counted (E-05). The f·Q factor is about 400–1000 (E-04).
- The milled layer in the cited study is about 3 nm, not about 10 nm (A-04). Ref. 12 saw little gain from electrode distance at base temperature but about tenfold at 800 mK (A-05).
- Defect size and frequency change with electrode spacing (A-06); the 360 nm metal-interface reading rests on one device (B-09).
- Distortion was mapped over 2.5 × 4 mm, not the whole membrane (A-08).
- Mask reuse, annealing compatibility, air stability, a low defect count, more orders of magnitude of T1, manageable noise and transfer to other materials are asserted or forecast without data (A-09, C-04, B-11, D-09, E-09, E-10).
- Line-loss calibration is not described (B-03); chips, cooldowns and device selection are not stated (C-03).
- The simulated κe at 4760 nm is 4.4 times the measured value, which weakens the upper k2eff (E-01).
- The compiled trade-off trend is loose and selective (E-06).
- The antisite density was not checked (D-08).

## 6. References

Refs. 2, 5 and 24 support their use. Ref. 1 is cited only as a lower bound and reports far more than the comparisons allow for. Ref. 9 supports surface-limited loss but not the 10 nm figure, and its TEM does not support SC1 removing the layer. Refs. 10 and 12 support their use in part. Ref. 18 was not read. All other records with an identifier match; no notices were found.

## 7. Methods

Fabrication is well described in outline, but recipe values and surface checks are missing. The dephasing-aware κe analysis is a sensible idea, not yet demonstrated for the key device. The loss subtraction reproduces arithmetically but lacks stated coverage. Ringdowns are sound; power dependence is missing. The process comparison is informative but changes more than one thing at a time. No data or analysis code is offered.

## 8. What would settle the open questions

The first two items are the smallest set that would settle the Major findings on the headline numbers (there are no Critical ones).

1. The 4760 nm reflection fit with residuals, a telegraph-noise simulation, and per-device κe and κi with coverage.
2. A coupling sweep at fixed geometry with T1 against phonon number down to n ~ 1.
3. T2 on the long-lived devices.
4. One-change process controls on one substrate, with TEM after SC1.
5. A long lifetime at strong coupling.
6. Corrected comparison factors and inclusion of ref. 1.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: microsecond limit not fundamental | established |
| B-01: T1 rises from 5 µs to 4.9 ms | established |
| B-04: T1,in = 21(6) ms | established in part |
| B-05: T1,in exceeds 10 ms | established in part |
| B-06: Qi > 4×10^8, f·Qi > 10^18 | established in part |
| B-08: lifetime set by external coupling | established in part |
| D-03: comparable to the best mechanical materials | established in part |
| D-04: strong electromechanical coupling | established in part |
| D-06: coupling–coherence trade-off not fundamental | established in part |
| D-07: earlier poor coherence caused by surface damage | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | shadow-mask and surface-restoration process | 1 | Supported | none | High |
| A-02 | no organics after cleaning | 1 | Supported | none | Medium |
| A-03 | SC1 removes the damage layer | 2 | Unsupported | Major | Medium |
| A-04 | thickness of the milled amorphous layer | 1 | Partially Supported | Minor | High |
| A-05 | earlier electrode-distance attempts | 1 | Partially Supported | Minor | High |
| A-06 | spacing changes only κe | 2 | Partially Supported | Minor | High |
| A-07 | range of κe | 1 | Contradicted | Minor | High |
| A-08 | no membrane distortion | 1 | Partially Supported | Minor | High |
| A-09 | mask reuse and annealing | 1 | Unsupported | Minor | High |
| B-01 | T1 rises with spacing | 2 | Supported | none | High |
| B-02 | κe extraction under dephasing | 2 | Partially Supported | Major | Medium |
| B-03 | phonon-number calibration | 1 | Partially Supported | Minor | Medium |
| B-04 | 21 ms internal lifetime | 3 | Partially Supported | Major | Medium |
| B-05 | internal lifetime above 10 ms | 3 | Partially Supported | Major | Medium |
| B-06 | Qi and f·Qi bounds | 3 | Partially Supported | Major | Medium |
| B-07 | T1 close to Te at wide spacings | 2 | Partially Supported | Major | High |
| B-08 | lifetime set by external coupling | 2 | Partially Supported | Major | High |
| B-09 | extra loss at 360 nm | 2 | Partially Supported | Minor | Medium |
| B-10 | millisecond lifetimes at single phonons | 2 | Partially Supported | Major | High |
| B-11 | few intrinsic defects | 2 | Unsupported | Minor | Medium |
| C-01 | variants 1 and 2 have lower internal loss | 2 | Supported | none | Medium |
| C-02 | gain assigned to shadow-mask and restoration | 2 | Partially Supported | Major | High |
| C-03 | reproducibility | 2 | Partially Supported | Minor | Medium |
| C-04 | retention after air exposure | 2 | Unsupported | Minor | High |
| D-01 | microsecond limit is not fundamental | 3 | Supported | none | High |
| D-02 | prior lifetimes microseconds | 1 | Supported | none | Medium |
| D-03 | comparable to the best mechanical materials | 3 | Partially Supported | Major | High |
| D-04 | strong coupling retained | 2 | Partially Supported | Major | High |
| D-05 | access at any coupling strength | 3 | Unsupported | Major | High |
| D-06 | historical trade-off not fundamental | 3 | Partially Supported | Major | Medium |
| D-07 | earlier poor performance was surface damage | 3 | Partially Supported | Major | Medium |
| D-08 | congruent LN defect density | 1 | Cannot Evaluate | Minor | Low |
| D-09 | orders of magnitude remain | 3 | Unsupported | Minor | Medium |
| E-01 | k2eff range | 2 | Partially Supported | Minor | Medium |
| E-02 | figure of merit beats all | 3 | Supported | none | Medium |
| E-03 | more than 50x in M | 2 | Contradicted | Minor | High |
| E-04 | f·Q above piezoelectric devices | 3 | Partially Supported | Minor | Medium |
| E-05 | nearly 100x in lifetime | 2 | Contradicted | Minor | High |
| E-06 | earlier devices follow a trade-off | 2 | Partially Supported | Minor | Medium |
| E-07 | new region of parameter space | 3 | Supported | none | Medium |
| E-08 | practical platform | 3 | Unsupported | Major | High |
| E-09 | noise now manageable | 3 | Unsupported | Minor | Medium |
| E-10 | transfer to other materials | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | MacCabe et al., Nano-acoustic resonator with ultralong phonon lifetime, Science 370, 840 (2020) | full_text | confirmed |
| C-002 | Bozkurt et al., A mechanical quantum memory for microwave photons, Nature Physics 21, 1469 (2025) | full_text | confirmed |
| C-003 | Gruenke-Freudenstein et al., Surface and bulk two-level-system losses in lithium niobate acoustic resonators, Phys. Rev. Applied 23, 064055 (2025) | full_text | corrected |
| C-004 | Wollack et al., Loss channels affecting lithium niobate phononic crystal resonators at cryogenic temperature, Appl. Phys. Lett. 118, 123501 (2021) | full_text | confirmed |
| C-005 | Maksymowych et al., Spectral diffusion of nanomechanical resonators due to single quantum defects, Phys. Rev. Applied 24, 044066 (2025) | full_text | confirmed |
| C-006 | Hu et al., Quartz phononic crystal resonators for hybrid acoustic quantum memories (2025) | full_text | confirmed |
| C-007 | Wollack et al., Quantum state preparation and tomography of entangled mechanical resonators, Nature 604, 463 (2022) | full_text | confirmed |
| C-008 | Probst et al., Efficient and robust analysis of complex scattering data under noise in microwave resonators, Rev. Sci. Instrum. 86, 024706 (2015) | abstract | confirmed |
| C-009 | Volk and Wöhlecke, Lithium Niobate: Defects, Photorefraction and Ferroelectric Switching, Springer (2008) | none | unverified |
| C-010 | Hitchcock et al., Millisecond phonon lifetimes in piezoelectric nanomechanical resonators, Nature Nanotechnology (2026) | metadata | unverified |
| C-011 | Yuksel et al., Intrinsic phononic dressed states in a nanomechanical system, Nature Physics (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Reference texts are arXiv versions, searched and read in the relevant passages; journal versions were not opened. The fitting-method benchmark (C-008) was read as an abstract only.
- Ref. 18 (a book) was not accessed. Most Table III entries were not checked against their sources.
- Values read from Figs. 1c and 11 carry about ±10 %.
- The CAD repository was not opened. A journal version of this paper (Nature Nanotechnology, C-010) exists and was not opened or reviewed.
- No systematic novelty search was done.
- This is an AI-assisted draft for a qualified person to check.
