# Review of "Operando Surface Probe Microscopy Reveals Electrochemical Origins of Reliability Variability in Hafnia Ferroelectrics"

| | |
|---|---|
| Paper | arXiv:2609.37516, version 1 (submitted 29 Sep 2026; comments field: "Submitted to Small") |
| Notices on the paper | none found (arXiv listing opened 2026-12-19: no correction, withdrawal or retraction; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50, unmodified) |
| Model | Phases 0-6: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high. Phase 7 (separate sub-agent): sonnet (alias; resolved id not reported); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Three outside sources (C-004, C-009, C-010) were reached at the level of the bibliographic record only, and nine others were read as abstracts (six) or as arXiv versions of the papers (three) (see Appendix B). Phase 7, done by a separate agent, re-opened every one of the nine and corrected one statement about C-002 (the high-field filament in ref. 34 is attributed to soft breakdown, not to Joule heating). No Critical finding or Contradicted verdict rests on an unverified source.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check.

## 1. Summary

The paper studies epitaxial Y:HfO2 (YHO) films on La0.67Sr0.33MnO3 (LSMO)/SrTiO3 with a biased AFM tip (topography, conductive AFM, PFM) and with cross-sectional STEM-EELS. It proposes that wake-up is a uniform oxidation of LSMO with oxygen moving into the hafnia layer and a uniform 2-3 nm surface rise; that leaky films have inhomogeneous LSMO oxidation that promotes oxygen evolution, blisters and a transient leakage current; and that a cooling change, based on this, gave 10 of 10 ferroelectric capacitors. What the data support is a clear contrast between a leaky and a ferroelectric film: roughening of the leaky region from about 1.2 A to 15 A at the first 9 V exposure against 1.6 A for the ferroelectric region, a 2-3 nm raised region with a matching 2.8 nm thickness increase in STEM and a lower Mn L3/L2 ratio in 8 of 9 regions, blisters in the leaky film, and a wider Mn L3/L2 spread in one pristine leaky film than in one ferroelectric film. What is not shown is the mechanism built on it: oxygen is not detected anywhere, no charge balance is given, the measurements are on bare film beside electrodes and not on devices, each film class is a single film, the leakage that is called transient is persistent in capacitors, and the improved film is described only by a yield bar. The single most important reason is that the causal chain from LSMO inhomogeneity to oxygen evolution to leakage and its repair is inferred from correlations between one film pair, with no measurement of the oxygen or of the optimized film.

**In plain language.** The authors scan a conducting AFM tip over thin hafnia films with rising voltage, and find that a film whose devices leak roughens and blisters at about 9 V, while a film whose devices switch stays smooth and rises by a few nanometres. Electron microscopy of the layers supports a change in the manganite electrode below the hafnia. The authors explain this with oxygen moving between the layers, and say a processing change based on it made all ten tested devices work. The contrast is real, but the explanation is a hypothesis that rests on one film of each kind, and the improved film is not examined.

## 2. What the paper establishes

- The films are (111)-oriented epitaxial YHO on LSMO/STO with sharp interfaces, and the leaky and ferroelectric films give the same out-of-plane XRD (A-01, A-04, A-05; A-06 in part).
- Capacitor yields of 0/9, 4/9 and 6/8 ferroelectric on three films are reported and recompute (A-07).
- Under rising tip bias, a leaky film region roughens sharply at the first exposure to 9 V, and a previously smooth part roughens on rescan; the c-AFM current in that frame appears only in the region that is changing (B-02, B-03, B-04).
- A ferroelectric film region stays below 4 A RMS through 14 scans at up to +-10 V, and a biased square of 2-3 nm rises above its surroundings, in agreement with a +2.8 nm thickness change in STEM (C-03, C-04; C-01 and C-02 in part).
- A 2 nm dark layer appears at the YHO/LSMO interface in the scanned ferroelectric region, blisters form in the scanned leaky region, and the Mn L3/L2 ratio varies more in the pristine leaky film than in the pristine ferroelectric film (D-01, D-02, D-07).
- Related work reports reversible oxygen exchange between LSMO and hafnia (E-06; refs. 25 and 34).

Done well: the same tip crosses current-carrying and current-free areas in one frame (Fig. 2K); AFM and STEM heights are measured independently and agree; EELS values are given region by region with error bars and the analysis steps are listed; the paper states its own limitation that roughness in the ferroelectric region grows at high voltage and long cycling (p. 9).

## 3. Main problems

### 3.1 Critical

None. Every headline claim has a narrower form that its evidence supports, so none is rated Critical.

### 3.2 Major

#### I-1: The origin of leakage is inferred from one film pair, at a different length scale from the devices (E-02, E-07)

The claim is that leaky behaviour "originat[es] from spatially inhomogeneous oxidation states in the pristine LSMO electrode" and that this "explain[s] the device-to-device variability". The evidence is a wider Mn L3/L2 spread (SD 0.27, n = 6 regions) in a pristine leaky film than in a pristine ferroelectric film (SD 0.09, n = 9; F = 9.4, p about 0.007), from one lamella each (Fig. 5D, 5G). A second line, a wider spread of the LSMO lattice parameter (Fig. 5F, 5I; D-08), comes from one map per film on the same two lamellae and shares that confound. The scanned ferroelectric regions scatter as widely (SD 0.27), the pristine leaky mean is lower than the ferroelectric one (2.42 against 2.78), and other differences between the films are unrecorded (A-09). The sampled regions are sub-micron, the capacitors 30-150 um, and 9 of 9 devices on the leaky film are leaky, a film-wide property. No measurement ties the oxygen state under a blister or a capacitor to its behaviour. What stands is a correlation between two films. A decisive test maps the Mn state in the region that is later biased, on several films, and under electrically classified capacitors.

#### I-2: Oxygen evolution is not detected, and ordinary breakdown fits the same data (E-03, D-03)

Blisters and interfacial dark contrast (Fig. 5C, S7) and c-AFM current (Fig. 2K) are shown. Nothing identifies the blister content: the EDS shows Mn and Sr inside it, the main text attributes that to "Joule heating", and ref. 34 (C-002) reports conductive filaments at high field, "likely produced by soft breakdown at the HZO grain boundaries" (an ordinary breakdown picture that needs no oxygen gas). No oxygen signal, bias-polarity dependence or charge balance is given; an estimate with stated assumptions (E-03) puts the O2 that the passed charge would release at 10^3 to 10^6 times the volume of the observed relief at 1 atm, which is a reason to ask for the balance, not a refutation (it is linear in the unstated scan time and on-fraction). The narrower statement that stands is that biased scanning of the leaky film produces an interfacial process that makes blisters and current. An O K-edge or gas measurement in a blister, and the charge against the blister volume, would settle it.

#### I-3: "Transient" leakage rests on one c-AFM frame, and devices stay leaky (B-05, E-04)

In Fig. 2K, current appears only inside the region being roughened and not in earlier roughened areas, with the same tip in both. The only before/after capacitor record (Fig. S5, one device) shows rounded loops with current plateaus both before and after, so it does not show leakage disappearing. The frame does not distinguish a film that becomes insulating from a roughened surface that changes the tip contact, or a blistered film that has detached from LSMO. The capacitors on the leaky film are persistently leaky (9 of 9; current rising to 0.15 mA at 6 MV/cm, Fig. S2A) and 5 of 9 moderate devices "remained leaky". The causal step "electron generation produces leakage" is also untested (I-2). I-V and current-time records on a roughened spot, a second tip, and repeat cycling of a leaky capacitor would settle it.

#### I-4: The 2-3 nm rise is not tied to capacitor wake-up, its origin is unresolved, and the PFM evidence is not secure (E-01, C-07, C-05)

The measured regions are bare film beside electrodes (pp. 5-6); no capacitor height is measured through wake-up. The rise that STEM shows (+2.8 nm, Fig. S6) is mostly a new 2 nm dark interfacial layer of unmeasured composition (D-01), the same kind of contrast the paper assigns to oxygen evolution at the leaky interface, and oxidation of manganite normally contracts the lattice rather than expanding it (recalled, not verified). No oxygen is measured in the hafnia layer. The "reversible redistribution" of Fig. 6B does not match a rise and Mn shift that persist. The PFM loop of the raised region (Fig. 4D) shows a 180 deg phase hysteresis but a one-sided amplitude reaching about 890 pm/V of drive, with one loop per region, no off-field loop and no reference; PFM loops can arise from charge injection and electrostatics (C-011). A capacitor measured with the same height, PFM and EELS before and after wake-up would settle it.

#### I-5: The processing result is one film with nothing measured on it (F-01, F-03)

The abstract's "reproducibly yield 100% ferroelectric devices" is 10 of 10 capacitors on one film (Wilson 95% interval 72-100%; against the earlier best film, 6/8, Fisher p = 0.18). Methods give only the final cooling (10 mbar O2, 6 C/min) and not the earlier values; the conclusion calls it an "annealing". No loops, XRD, AFM threshold or EELS of the optimized film are shown, so "suppress the competing electrochemical pathways", "without altering the optimized ferroelectric phase" and "a more homogeneous Mn oxidation state" are assertions. Several films per condition with the same characterization as the earlier ones would settle it.

#### I-6: "Sensitive probe", "powerful diagnostic" and "practical route" outrun the data (G-01, G-03)

The probe is a tip-bias scan of one region per film, chosen after local loops; the contrast between the two regions is strong (15 A against 1.6 A at the first 9-10 V exposure), but no sensitivity, repeatability or predictive test across films is given, the protocols differ between films (C-02), the probe damages the film (irreversible roughening), the measurement is on film beside electrodes and not on operating devices, and the cited premise that phase changes give measurable surface changes (refs. 25, 34, 36) is not found in the full texts of refs. 34 and 36. The system is a single epitaxial Y:HfO2/LSMO/STO stack. A blind test in which the scan threshold predicts each film's capacitor class across several films would settle it.

## 4. Minor and cosmetic points

- A-02 (Minor): the {111} splitting does not separate a rhombohedral from a distorted Pca21 orthorhombic cell; Figs. 1A and S1 are labelled "o (111)"; the same signature is read as an orthorhombic cell with a rhombohedral distortion in the preprint of ref. 8 (C-006).
- A-03 (Cosmetic): d(111) = 2.98 A is 2.995 A from the stated 29.80 deg.
- A-06, A-09 (Minor): the films are "structurally similar" by out-of-plane XRD only; no processing record for the three film classes; "identical optimized conditions" sits with an optimization of the cooling.
- A-08 (Minor): Pr about 8.5 uC/cm2 is from a single PUND (Fig. S3), while Figs. S2B and S5 show loops of 16-28 uC/cm2 with leakage-like plateaus; the S3 current axis is in mA (to 25 mA), 1000 times the other figures.
- B-01 (Minor): roughening starts at scan 5 (-9 V), not at +9 V in scan 6, and from about 1.2 A, not "~2 Å"; the text says there is no change up to scan 5.
- C-01, C-02, C-06 (Minor): roughness in the ferroelectric region rises 2.9-fold and accelerates at scan 14; Fig. 3I stops at scan 9 and its values differ by 0.2-0.3 A from Fig. 3H; the pristine PFM loop is weak, not absent (65 deg).
- C-08 (Minor): one capacitor before and after a high-field treatment, with leakage-like loops; the "wake-up free" citations (refs. 8, 10, 11) are not verified.
- D-04 to D-08 (Minor): the text gives Mn L3/L2 3.45 to 2.91, Fig. 5D about 2.78 to 2.39; R2 is a high outlier; the STEM c (3.94 A) differs from the text (3.92 A) and XRD (3.856 A, 2%); histograms use different bins; no calibration to valence.
- E-05, E-08 (Minor): "as grown LSMO is oxygen deficient" is asserted; "requires complete suppression of the OER pathway" is a necessity claim with no experiment.
- F-02, F-04 (Minor): no loops or criterion for the optimized devices; "annealing" versus "cooling".
- G-02, G-04 (Minor): the EELS is not operando and the link is correlative; the prevalence statement on p. 2 has no reference.
- References: refs. 1 and 7, 16 and 32, 28 and 29 are duplicates; ref. 3 (perovskite thickness limit) sits in a sentence about hafnia and was read at the record level only; ref. 25 prints no DOI; ref. 35 is a News and Views item; ref. 36 does not discuss surface morphology (C-007).
- Presentation: the Fig. 6 caption skips panel E; thickness is "10 nm" in Fig. 1 and "7-10nm" in Methods; Fig. 6F reuses the leaky and moderate bars of Fig. 1G without saying so; the PFM "bias is off" wording on p. 7 and the loops plotted against bias are not reconciled.

## 5. Concerns raised at intake

None (standard review; the intake question was not asked because the run was automated).

## 6. References

Of the references the argument leans on (Appendix B): refs. 25 and 34 support reversible oxygen exchange between LSMO and hafnia in related stacks (Supports in part; ref. 25 abstract only, ref. 34 arXiv full text). Ref. 37 supports Mn L2,3 features tracking valence in manganites (abstract only). Ref. 8 (arXiv preprint, full text) shows the same {111} signature in the same stack read as a distorted orthorhombic cell, and does not discuss wake-up; the "wake-up free" use of refs. 8, 10 and 11 is unverified. Ref. 36 does not support the surface-morphology statement (full text of the arXiv version). Ref. 33 supports operando coupling in part (abstract). Refs. 10, 35 and 3 were reached at metadata level only.

## 7. Methods

Sound: out-of-plane XRD, the within-frame design of the c-AFM map, the independent agreement of AFM and STEM heights, region-by-region EELS with error bars. Gaps: one region per film for AFM, one lamella per class for STEM, one film per class for yield; no calibration of L3/L2 to valence or of the STEM scale; PFM loops without artefact controls; no leakage-free test for most capacitors; the processing change and the optimized film undocumented; no data availability statement. Details in `05_methods.md`.

## 8. What would settle the open questions

The smallest set that resolves the principal findings is marked with an asterisk.

1. * Several films per class (leaky, ferroelectric, optimized) with the same protocol: bias-scan roughening threshold on several regions and tips, loops and PUND on every capacitor, XRD, and the processing parameters film by film (I-1, I-5, I-6).
2. * Pristine and post-bias Mn L3/L2 (with a valence calibration) and c maps of the same region, and under classified capacitors (I-1, I-5).
3. * An O K-edge or gas measurement in a blister, and the charge passed against the blister volume (I-2).
4. * Height, PFM with off-field loops, and EELS across YHO and the dark layer on one W/YHO/LSMO capacitor before and after wake-up (I-4).
5. I-V and current-time records on a roughened spot, a second tip, and repeat cycling of a leaky capacitor (I-3).
6. Pole figures and {200}/{110} spacings for the phase assignment (A-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: wake-up devices rise uniformly from LSMO oxidation and oxygen migration into YHO | established in part |
| E-02: leaky behaviour originates from inhomogeneous LSMO oxidation states | established in part |
| E-03: competing oxygen evolution at the LSMO/YHO interface | established in part |
| E-04: electron generation produces transient leakage | established in part |
| E-07: oxygen-content differences explain device-to-device variability | established in part |
| F-01: a processing change suppresses the pathways and yields 100% ferroelectric devices | established in part |
| G-01: operando surface measurements are a sensitive probe of reliability electrochemistry | established in part |
| G-03: a powerful diagnostic and a practical route to reliability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Out-of-plane XRD of the heterostructure | 1 | Supported | none | High |
| A-02 | Rhombohedral label for the YHO phase | 2 | Partially Supported | Minor | Medium |
| A-03 | d-spacings of the {111} planes | 1 | Partially Supported | Cosmetic | High |
| A-04 | Surface roughness of the as-grown film | 1 | Supported | none | Medium |
| A-05 | Sharp interfaces, no visible interdiffusion | 1 | Supported | none | Medium |
| A-06 | The ferroelectric and leaky films are structurally similar | 1 | Partially Supported | Minor | Medium |
| A-07 | Capacitor yields in the moderate and best films | 1 | Supported | none | Medium |
| A-08 | Remanent polarization | 1 | Partially Supported | Minor | High |
| A-09 | Films processed under identical conditions | 1 | Unsupported | Minor | Medium |
| B-01 | Onset of roughening in the leaky film | 1 | Partially Supported | Minor | High |
| B-02 | A previously unscanned region roughens at the threshold bias | 1 | Supported | none | High |
| B-03 | Current is found only where the surface is changing | 2 | Supported | none | Medium |
| B-04 | Size of the roughening | 1 | Supported | none | High |
| B-05 | Conduction is transient and tied to the roughening | 3 | Partially Supported | Major | Medium |
| C-01 | Roughness of the ferroelectric region stays small | 1 | Partially Supported | Minor | High |
| C-02 | Leaky versus ferroelectric region under "similar scanning protocol" | 2 | Partially Supported | Minor | Medium |
| C-03 | The biased region is raised by about 2 nm | 1 | Supported | none | Medium |
| C-04 | Shape of the height growth | 1 | Supported | none | Medium |
| C-05 | PFM in the raised region confirms switchable polarization | 2 | Partially Supported | Major | Medium |
| C-06 | The pristine region shows no discernible switching | 1 | Partially Supported | Minor | Medium |
| C-07 | The height rise is the topography change of wake-up | 2 | Unsupported | Major | Medium |
| C-08 | Samples are not wake-up free | 1 | Partially Supported | Minor | Low |
| D-01 | A dark interfacial layer after wake-up | 1 | Supported | none | High |
| D-02 | Blistering in the scanned leaky region | 1 | Supported | none | High |
| D-03 | Blisters indicate gas evolution | 2 | Unsupported | Major | Medium |
| D-04 | Mn L3/L2 falls after wake-up | 2 | Partially Supported | Minor | Medium |
| D-05 | Homogeneous oxidation across the scanned area | 2 | Partially Supported | Minor | Medium |
| D-06 | Narrow c-parameter distribution in the ferroelectric sample | 2 | Partially Supported | Minor | Medium |
| D-07 | Mn L3/L2 varies across the pristine leaky film | 2 | Supported | none | Medium |
| D-08 | Wider c distribution in the leaky sample | 2 | Partially Supported | Minor | Medium |
| E-01 | Wake-up devices rise uniformly through LSMO oxidation and oxygen migration into YHO | 2 | Partially Supported | Major | Medium |
| E-02 | Leaky behaviour originates from inhomogeneous LSMO oxidation states | 3 | Partially Supported | Major | Medium |
| E-03 | Competing oxygen evolution at the LSMO/YHO interface | 3 | Partially Supported | Major | Medium |
| E-04 | Electron generation produces transient leakage | 3 | Partially Supported | Major | Medium |
| E-05 | As-grown LSMO is oxygen deficient | 1 | Partially Supported | Minor | Low |
| E-06 | LSMO acts as a reversible oxygen reservoir for the hafnia layer | 1 | Supported | none | Medium |
| E-07 | Oxygen content differences explain device-to-device variability | 3 | Partially Supported | Major | Medium |
| E-08 | Leakage suppression requires complete OER suppression | 2 | Unsupported | Minor | Medium |
| F-01 | A processing change suppresses the competing pathways and reproducibly gives 100% ferroelectric devices | 2 | Partially Supported | Major | High |
| F-02 | 10 of 10 capacitors ferroelectric on one film | 1 | Partially Supported | Minor | Medium |
| F-03 | The change homogenized the Mn oxidation state | 2 | Unsupported | Major | High |
| F-04 | A post-deposition oxygen annealing treatment | 1 | Partially Supported | Minor | Medium |
| G-01 | Operando surface measurements are a sensitive probe of reliability-governing electrochemistry | 2 | Partially Supported | Major | Medium |
| G-02 | Techniques combined to link surface evolution with interfacial electrochemistry directly | 2 | Partially Supported | Minor | High |
| G-03 | A powerful diagnostic and a practical route to reliability | 2 | Partially Supported | Major | Medium |
| G-04 | Leaky and ferroelectric devices on nominally identical films is common but rarely reported | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nukala et al., Science 372 (2021), ref. 25 | abstract | confirmed |
| C-002 | Shao et al., Nano Lett. 24 (2024), ref. 34 (arXiv version read) | full text | corrected |
| C-003 | Varela et al., Phys. Rev. B 79, 085117 (2009), ref. 37 | abstract | confirmed |
| C-004 | Wei et al., Nat. Mater. 17 (2018), ref. 10 | metadata | unverified |
| C-005 | Nukala et al., Ferroelectrics 569 (2020), ref. 11 | abstract | confirmed |
| C-006 | Yun et al., Nat. Mater. 21 (2022), ref. 8 (arXiv preprint read) | full text | confirmed |
| C-007 | He et al., Phys. Rev. B 104, L180102 (2021), ref. 36 (arXiv version read) | full text | confirmed |
| C-008 | Zhang et al., Adv. Electron. Mater. 10 (2024), ref. 33 | abstract | confirmed |
| C-009 | Hong, Nat. Mater. 22 (2023), ref. 35 | metadata | unverified |
| C-010 | Junquera and Ghosez, Nature 422 (2003), ref. 3 | metadata | unverified |
| C-011 | Balke et al., ACS Nano 9, 6484 (2015) | abstract | confirmed |
| C-012 | Scott, J. Phys.: Condens. Matter 20, 021001 (2008) | abstract | confirmed |

## Appendix C: Limits of this review

- Only the arXiv v1 PDF and its appended Supporting Information (Figs. S1-S7) were read; no raw data, code or capacitor-level datasets are provided by the paper.
- Values read from plots (roughness, Mn L3/L2, PFM, c histograms) come from panels rendered at 300 dpi or more and carry reading uncertainties of about +-0.02-0.3 A (roughness), +-0.02 (L3/L2) and +-0.1 nm (heights); the PFM and histogram values are approximate.
- Of the outside sources, six were read as abstracts only (C-001, C-003, C-005, C-008, C-011, C-012), three as arXiv full texts of versions that may differ from the published ones (C-002, C-006, C-007), and three at record level only (C-004, C-009, C-010). The publisher or open-access copies of refs. 8 (published), 10, 25, 35 and 3 were not reachable from this session.
- The statements on the sign and size of chemical strain of manganites on oxidation (E-01) and on the PFM amplitude per volt of a hafnia film (P-24) are recalled, not verified in this run.
- The charge-balance estimate in E-03 depends on a scan time, an on-fraction and a relief volume that the paper does not give; it is an order-of-magnitude argument for asking for the balance.
- Ref. 2 (no DOI) was not checked; the references not relied on were checked at record level only.
- No human checked this review.
