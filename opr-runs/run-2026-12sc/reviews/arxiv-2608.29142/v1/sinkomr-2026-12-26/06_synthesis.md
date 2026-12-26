# Review of "Evolving charge order in the CDW state of AV3Sb5 metals"

| | |
|---|---|
| Paper | arXiv:2608.29142, v1 |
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

The paper uses avoided-level-crossing (ALC) muon spectroscopy, zero-field (ZF) µSR and DFT+µ simulation to argue that CsV3Sb5 and KV3Sb5, like RbV3Sb5 before them, have a second electronic change inside the charge-density-wave (CDW) state that redistributes charge on the vanadium planes. The observations are solid: the resonance areas grow about threefold at low temperature in both compounds, the Cs resonance fields rise by 0.6–1.2 mT below about 50 K, and static magnetic fields of the size allowed by the data do not explain either. The step from there to a charge redistribution and a new charge modulation is shown less well. The Cs shift implies a 13–17 % change in the vanadium quadrupole splitting sensed by the muon, whereas bulk 51V NMR cited by the paper shows about 1 % change in the measured component below 50 K; the cause of the deeper dips is not identified; and for K there is no field shift at all, with the onset near 60 K, well below TCDW ≈ 78 K, not in its vicinity.

**In plain language.** The researchers implanted short-lived particles (muons) into three related metals and watched how their spins responded. Something around the muon clearly changes when the metals are cooled well below the temperature where their electrons first form a regular pattern. The data do not yet settle what changes: a new pattern of electric charge in the material is possible, but effects caused by or local to the muon have not been ruled out.

## 2. What the paper establishes

- The ALC dips deepen strongly at low temperature in CsV3Sb5 and KV3Sb5, visible in the raw spectra (B-02, B-03, B-10); for K a second analysis based on relaxation rates agrees (B-09).
- The three CsV3Sb5 resonance fields rise below about 50 K (B-05), and this is not a magnetic-field effect (D-02).
- Static internal fields within generous bounds do not produce the deeper dips in the CsV3Sb5 model (C-06).
- A plain displacement of the main muon site is an unlikely cause (C-05).
- Muon sites are calculated and tabulated (C-01), and a simulation without fitted parameters reproduces the dip positions and the ZF curves (C-03); this is a strong part of the work.
- Dip positions at 5 K (B-01), the K ZF width behaviour (A-03) and the summary of the earlier Rb result (E-03) stand.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The charge redistribution is shown at most near the muon (D-05, D-08, D-09)

With magnetism excluded, the paper reads the Cs shift as a change of charge on the V nuclei, then as an additional charge modulation in the V plane. The resonance field follows the 51V quadrupole frequency, so the shift implies a change of 13–17 % below about 50 K (or a large change of the gradient asymmetry). The NMR work the paper cites for its precision finds the c-axis quadrupole frequency of CsV3Sb5 moving from about 0.364 to 0.368 MHz over that range [C-003], and two environments differing by a few percent appearing near 65 K [C-004]. The authors' own Rb study put the muon-sensed change near 5 % and already called it larger than NMR [C-001]; its fit also let the gradient asymmetry change with temperature. The paper does not make this comparison. Alternatives left open include a gradient change induced by or local to the muon, redistribution between sites, and muon dynamics. NMR does report an additional change below about 40 K [C-002], so a secondary charge order is plausible; ALC-µSR itself has no wave-vector sensitivity and measures no modulation. Resolution: angle-resolved NMR or NQR of the full V gradient tensor between 60 and 5 K, ideally on the same batch.

#### I-2: The cause of the area increase is not identified (D-06)

The dip areas grow about threefold. Static fields do not explain it (C-06), but "connected to charge rearrangement" is not backed by any calculation: a change of charge does not by itself change the muon–vanadium dipolar coupling, it could change the area through the orientation of the gradient tensor (SM S6 B) but the computed V gradients change little, and the Supplement says a full explanation is beyond the work. Resolution: a simulation in which a stated gradient change reproduces areas and fields together.

#### I-3: Dynamic fields and a sharp transition are not tested (D-01, D-07)

The exclusion of dynamical magnetism rests partly on agreement with a nuclear-only model, which fails below T*, the range in question; no bound on a fluctuating field is derived. The authors' objection to the earlier dynamic-field conclusion (a 5 mT field sits on a resonance) is sound. The observed changes are gradual, and nothing separates a transition from a crossover. Resolution: longitudinal-field scans away from the resonances with a stated bound; a thermodynamic or bulk probe on the same samples.

#### I-4: The KV3Sb5 timing and interpretation (D-10)

The abstract places the K change "in the vicinity of TCDW". The K areas start to rise between 65 and 50 K (Fig. 3d), the text itself gives T* ≈ 60 K, and the ZF rate λ is flat from about 110 to 65 K, across TCDW ≈ 78 K, before rising again (Fig. 1b). The K resonance fields show no systematic shift, so there is no charge-sensitive signature for K; the conclusion says as much ('barely visible'), the abstract does not. Resolution: restate the K onset as below TCDW and drop or separately support the charge statement for K.

## 4. Minor and cosmetic points

- A-02: the K λ anomaly is placed in the vicinity of TCDW, but λ is flat from 110 to 65 K and rises clearly only below about 60 K, where the paper's own T* lies.
- A-07 (cosmetic): the Cs CDW line in Fig. 1a sits near 104 K; it should be 94 K.
- D-03: the SM quotes a ∼2 mT shift; Fig. 3c shows 0.6–1.2 mT.
- B-04: Cs widths are not temperature independent; they grow by roughly 25–80 %.
- B-08: areas grow about 3–4 times, not 2–3.
- B-07: K B2 scatters over 0.5 mT, far beyond its error bars.
- B-06: "close to TCDW" for the K area onset should read below about 65 K.
- A-04: "smaller than 0.03 µs⁻¹" holds from the CDW-state plateau, not from high temperature (about 0.045).
- A-05: an extra Gaussian width adds in quadrature, giving about 0.12 mT, not 0.04 mT; conclusions survive.
- A-01, B-11: the Cs λ rise is smooth; no sudden step at 45 K or two separate anomalies are resolved.
- A-06: the K data agree with earlier work on the low-temperature increase, not on an increase "just below TCDW".
- C-02, C-07: model depths match Cs well, K and Rb less; the scaled one-V model overshoots.
- C-04: the 10⁻³ Å anharmonic shift is not shown for Cs or K.
- D-04: NMR reports line splitting below 40 K and at 65 K, more than "a small change in width".
- D-11: the two-site mixture is hand-tuned, with a site about 435 meV higher and no occupation mechanism.
- E-01: Fig. 6 places the K references at 60 K; as read, they report 40 K or features at other temperatures.
- E-02: a magnetic channel is assumed more than shown.
- Cosmetic, outside the claim list: ref. [13] has no authors and duplicates ref. [36]; "Fig. S3 of SM" (p. 4) should be Fig. S1.

## 6. References

Record checks matched for all checked references except ref. [13] (no authors) and ref. [55] (an ISIS data-set DOI not found in the registry queried). Ref. [40] carries a correction notice; nothing here leans on it. The deep-dives found: ref. [53] supports a weaker statement ("primarily") than the paper attaches to it; refs. [71] and [74] support the field bound but also limit the size of bulk gradient changes; ref. [20] reports more than a width change; refs. [64] and [65] do not report an anomaly at 60 K in what was read ([64] abstract only). Refs. [51] and [52] on ALC theory were not opened.

## 7. Methods

Sound: standard fit functions, a second ALC analysis for K, a disclosed run offset, calculated muon sites with a parameter-free comparison, and links to the beamtime data. Gaps: no fit-parameter table, background values or goodness of fit; no onset criterion; no characterization of the measured powders; no bound on fluctuating fields; no quantitative comparison with NMR quadrupole data; no analysis code.

## 8. What would settle the open questions

1. Full V gradient tensor versus temperature (NMR/NQR, 60–5 K) on the same material; compare with the ALC-implied 13–17 %. This and item 2 address the largest issues.
2. A simulation or measurement that accounts for the threefold area change, including muon site occupation and hopping against temperature.
3. Wide-range longitudinal-field decoupling away from the resonances at 5 and 60 K.
4. Denser temperature points between 80 and 30 K, with error bars and an onset criterion, especially for K.
5. Fit tables, residuals and powder characterization.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: dip areas increase in both compounds | established |
| B-05: Cs resonance fields shift below about 50 K | established |
| C-06: static fields do not explain the deeper dips | established |
| D-01: no dynamical magnetism | established in part |
| D-05: shift is charge rearrangement on V | established in part |
| D-06: areas from charge rearrangement | established in part |
| D-07: a second transition, not solely magnetic | established in part |
| D-08: electronic mechanism changes V-plane charge | established in part |
| D-09: additional charge modulation below TCDW (Cs, Rb) | established in part |
| D-10: the same near TCDW for K | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Shape of the Cs Lorentzian rate | 1 | Partially Supported | Minor | Medium |
| A-02 | Where the K anomaly in λ sets in | 2 | Partially Supported | Minor | Medium |
| A-03 | K Gaussian width rises only below 30 K | 1 | Supported | none | High |
| A-04 | Size of the ZF rate increase | 1 | Partially Supported | Minor | High |
| A-05 | Field equivalent of the extra ZF relaxation | 1 | Partially Supported | Minor | Medium |
| A-06 | Agreement of K ZF data with earlier work | 1 | Partially Supported | Minor | Medium |
| A-07 | TCDW marker in the Cs inset | 1 | Contradicted | Cosmetic | High |
| B-01 | Dip positions at 5 K | 1 | Supported | none | High |
| B-02 | Resonance areas grow on cooling | 2 | Supported | none | High |
| B-03 | Onset of the Cs area increase | 2 | Supported | none | Medium |
| B-04 | Cs widths against temperature | 1 | Contradicted | Minor | High |
| B-05 | Cs resonance fields move below about 50 K | 2 | Supported | none | High |
| B-06 | Onset of the K area increase | 2 | Partially Supported | Minor | High |
| B-07 | K resonance field and width | 1 | Partially Supported | Minor | High |
| B-08 | Size of the area increase | 2 | Partially Supported | Minor | Medium |
| B-09 | Relaxation analysis against TI analysis | 1 | Supported | none | Medium |
| B-10 | Dip increase across the family | 1 | Supported | none | High |
| B-11 | Two λ anomalies matching the ALC onsets | 2 | Unsupported | Minor | Medium |
| C-01 | Similarity of the three muon sites | 1 | Supported | none | Medium |
| C-02 | Parameter-free agreement above T* | 2 | Partially Supported | Minor | Medium |
| C-03 | ZF simulation against data | 1 | Supported | none | Medium |
| C-04 | Anharmonic shift of the muon | 1 | Cannot Evaluate | Minor | Medium |
| C-05 | A c-axis muon shift as the cause | 2 | Supported | none | Medium |
| C-06 | Static fields do not deepen the dips enough | 2 | Supported | none | Medium |
| C-07 | Scaled one-V model | 1 | Partially Supported | Minor | High |
| D-01 | Exclusion of dynamical magnetism | 2 | Partially Supported | Major | Medium |
| D-02 | The Cs shift is not a magnetic field effect | 2 | Supported | none | High |
| D-03 | Size of the shift quoted in the SM | 1 | Contradicted | Minor | High |
| D-04 | What NMR has reported around T* | 1 | Partially Supported | Minor | High |
| D-05 | Charge redistribution at V as the only cause of the Cs shift | 3 | Partially Supported | Major | Medium |
| D-06 | Charge rearrangement as cause of the area increase | 3 | Partially Supported | Major | Medium |
| D-07 | A second transition not solely magnetic | 2 | Partially Supported | Major | Medium |
| D-08 | An electronic mechanism changing V-plane charge | 3 | Partially Supported | Major | Medium |
| D-09 | An additional charge modulation below TCDW in Cs and Rb | 3 | Partially Supported | Major | Medium |
| D-10 | K modulation in the vicinity of TCDW | 3 | Partially Supported | Major | Medium |
| D-11 | Two-site mixture for the low-temperature data | 2 | Partially Supported | Minor | Medium |
| E-01 | K literature markers in Fig. 6 | 1 | Partially Supported | Minor | Medium |
| E-02 | Electronic and magnetic channels | 2 | Partially Supported | Minor | Medium |
| E-03 | Earlier Rb result | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bonfà et al., Phys. Rev. Research 7, L032046 (2025), doi:10.1103/bvgk-q2qn | full_text | confirmed |
| C-002 | Luo et al., npj Quantum Materials 7, 30 (2022), doi:10.1038/s41535-022-00437-7 | full_text | confirmed |
| C-003 | Song et al., Sci. China Phys. Mech. Astron. 65, 247462 (2022), doi:10.1007/s11433-021-1826-1 | full_text | confirmed |
| C-004 | Wang et al., Phys. Rev. B 112, 235123 (2025), doi:10.1103/91c9-z267 | full_text | confirmed |
| C-005 | Shan et al., Phys. Rev. Research 4, 033145 (2022), doi:10.1103/PhysRevResearch.4.033145 | full_text | confirmed |
| C-006 | Kenney et al., J. Phys.: Condens. Matter 33, 235801 (2021), doi:10.1088/1361-648X/abe8f9 | full_text | confirmed |
| C-007 | Mielke et al., Nature 602, 245 (2022), doi:10.1038/s41586-021-04327-z | full_text | confirmed |
| C-008 | Jiang et al., Nano Letters 23, 5625 (2023), doi:10.1021/acs.nanolett.3c01151 | full_text | confirmed |
| C-009 | Zhang et al., Nano Letters 24, 6560 (2024), doi:10.1021/acs.nanolett.4c01050 | abstract | confirmed |
| C-010 | Feng et al., arXiv:2606.25251 (2026) | full_text | confirmed |
| C-011 | Liu et al., Phys. Rev. X 14, 031015 (2024), doi:10.1103/PhysRevX.14.031015 | full_text | confirmed |

## Appendix C: Limits of this review

- Sources read as arXiv preprints, published versions not opened: C-001 to C-008 and C-011; D-05 and I-1 rest partly on C-001, C-003 and C-004 in preprint form. C-009 abstract only.
- Refs. [51] and [52] (ALC theory) were not opened and no statement here rests on them; the d⁻⁶ estimate in C-05 is this review's own weak-coupling estimate.
- The NMR comparison uses one component of the field-gradient tensor; a change of asymmetry is not excluded by it.
- Values read from figures carry the reading uncertainties stated; raw data and fit files were not available or not opened.
- The Supplementary reference list was not record-checked separately.
