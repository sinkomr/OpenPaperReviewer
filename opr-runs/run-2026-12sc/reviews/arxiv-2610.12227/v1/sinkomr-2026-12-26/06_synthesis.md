# Review of "A quasiparticle-protected superconducting qubit"

| | |
|---|---|
| Paper | arXiv:2610.12227v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares an all-Al transmon with a transmon whose ground plane and island are Au-capped Nb, both with thickness-engineered Al junctions, under 1550 nm light. The central measurement holds: at equal small excess relaxation the Nb device takes roughly 10–30× more optical power, and its frequency does not move measurably up to 10 nW while the Al device shifts by about 600 kHz. Three statements need narrowing. Relaxation in the Nb device is not unchanged (it rises about 35 % by 10 nW). The all-Al reference loses relaxation time far faster, at equal frequency shift, than the published devices it is said to match. And the chips differ in several ways, so the gain cannot be assigned to the designed gap landscape. No radiation was applied.

**In plain language.** Stray light and radiation create broken electron pairs that spoil superconducting qubits. A qubit built mostly from niobium coped with much more light than one built from aluminium. The test does not show which of the differences between the two chips is responsible, or that it would work against radiation.

## 2. What the paper establishes

- A large optical-tolerance contrast between the two measured devices (B-06), supported by the same ordering in Al and Nb resonators (B-08, B-10).
- No resolvable frequency shift of the Nb qubit up to 10 nW (C-03, C-04), far below the Al qubit's.
- Dephasing and state-preparation-and-measurement errors rise with light in the Nb device well before relaxation collapses (C-05, C-07, D-04), with no systematic change in excited-state population (D-08).
- Useful practice shown: a three-day spread on Nb relaxation times, a million-repetition reset protocol with an explicit out-of-manifold outcome, resonator controls, and pulsed tests (F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The improvement is not isolated to the gap landscape (G-01, G-02)

The two chips differ in base metal and thickness, Au cap, bandage-to-base contact, etch, fabrication date, qubit frequency and junction critical current (Table I, App. A). Fewer or shorter-lived quasiparticles in Nb/Au films would give the same result without any designed trap; base metal alone is known to change infrared-induced tunnelling (Nb against Ta, [C-011]). The expected trap from the 100 nm lead into the 300 nm bandage is 6 µeV on the paper's own model, about 1.4 kBT at 50 mK, and no measurement locates quasiparticles. Co-fabricated Nb/Au devices that vary only the bandages would resolve it. Confidence: Medium.

#### I-2: Relaxation is not unchanged where errors grow (B-04, C-08)

Fig. 2a gives Nb T1 of 47.7, 41.1, 40.0, 36.1 and 35.3 µs from 0.1 to 10 nW, and the three-day spreads at the ends do not overlap. The rise in rate is small (0.007 µs⁻¹, about 1 % of the Al device's at 10 nW) and does not explain the dephasing or readout errors, so the narrower statement stands: errors grow much more than relaxation. Stating the measured change resolves it. Confidence: High.

#### I-3: The Al reference does not match the cited benchmark (B-03)

The Al qubit has T1 = 14.5 µs at a shift of −82 kHz and 1.5 µs at −625 kHz. The strongly gap-engineered qubits of McEwen et al. [C-001] keep their T1 at shifts of 100–200 kHz and retain several µs near 600 kHz (read from their Fig. 4; wavelength and power scale differ, so frequency shift is the common quantity). The tenfold contrast is therefore measured against a reference that is less protected than published junction-only gap engineering. It does not change the measured contrast, and does limit what it says about going "beyond the junction". An Al device matching the 15 nm design, or an overlay of T1 against δf/f, would settle it. Confidence: Medium.

#### I-4: Radiation resilience is not tested (G-03)

Only CW and pulsed optical light was applied. Impacts deposit energy differently and act through substrate phonons [C-003, C-005]. Treat it as a hypothesis until burst monitoring is done on both designs. Confidence: Medium.

## 4. Minor and cosmetic points

- C-02: the "∝ √Po" curve in Fig. 2d is positive at 0.32 nW; it matches a square root plus about +140 kHz. The Al shifts grow with exponent about 0.9.
- E-03, E-04: the bandage factor "∼500" (and "∼400" from simulation) should be of order 10³ at the measured transmon Q of 2.5×10⁴ (about 1200 from the lumped model, 2300 from Fig. 7); D1, at equal density, gives a Q ratio of about 240, not ∼500. Bandage loss is then less plausible than stated.
- B-09: "Po ≤ 10 µW" with data only to 100 nW.
- A-02: ∆(t) lacks the 180 µeV bulk term.
- A-07, C-01: the reference device and its shift differ from Ref. [30] in thickness and power law.
- E-01: Ref. [48] reports hot, non-thermal quasiparticles.
- D-02, D-07, F-02, F-05, F-06: statements with no data shown.
- D-03, G-04: ionization and "additional error channels" not separated from readout drift as the resonator moves.
- D-09, D-10: the Rabi data cannot show what is drawn from them.
- F-01, F-04: pulsed and CW T1 differ up to twofold at equal average power; CW Al T1 at 1 nW differs between Figs. 2a and 9a.
- F-07, F-08: "worst-case" and "promise" are not demonstrated or quantified.

## 6. References

Read in full (preprint versions): Refs. 3, 29, 30, 31, 32, 37, 38, 39, 45, 48. Refs. 31, 32, 37, 38 and 45 support their use. Ref. 30 supports the design approach and thickness model but not the close match of behaviour. Refs. 29 and 39 support in part. Ref. 48 reports the opposite of what it is cited for. Ref. 43 could not be read. Refs. 35 and 36 were not opened. All 49 records were looked up; ref. 10 carries a published correction and is background only. Kerschbaum et al. [C-011] is relevant and not cited.

## 7. Methods

Sound: same junction recipe in both devices, resonator controls, stated optical losses, large readout statistics. Gaps: one device per design with several variables changed; no plotted zero-power points; no uncertainties for Al series; per-path optical calibration and per-power readout recalibration not stated; one fit and two derived factors do not follow as described; no data or code statement.

## 8. What would settle the open questions

1. Co-fabricated Nb/Au devices with and without (or with varied) bandages. This, with item 2, is the smallest set resolving the main findings.
2. An Al reference matched to the 15 nm design, or T1 against δf/f compared with Ref. [30].
3. Interleaved zero-power measurements with uncertainties on Γ.
4. Per-power readout recalibration and readout-power sweep.
5. Burst monitoring on both designs.
6. State the fit of Fig. 2d and redo Eq. D2 at the measured Q.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: over tenfold higher optical power before excess relaxation | established |
| C-03: no resolvable frequency shift in Nb | established |
| C-07: dephasing and SPAM infidelity rise with power | established |
| C-08: they rise while relaxation is unchanged | established in part |
| G-01: landscape engineering beyond the junction raises resilience | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | gap-difference estimate | 1 | Supported | none | Medium |
| A-02 | form of the gap model | 1 | Contradicted | Cosmetic | High |
| A-03 | gap exceeds qubit frequency | 1 | Supported | none | Medium |
| A-04 | Nb and Al quasiparticle times | 1 | Supported | none | Medium |
| A-05 | subgap states in Au on Nb | 1 | Supported | none | High |
| A-06 | bandage gap | 1 | Supported | none | Medium |
| A-07 | reference device design | 1 | Partially Supported | Minor | High |
| A-08 | phase errors survive junction gap engineering | 1 | Supported | none | High |
| B-01 | low-power T1 | 1 | Supported | none | Medium |
| B-02 | Al relaxation rise | 2 | Supported | none | High |
| B-03 | Al reference against Ref. [30] | 2 | Contradicted | Major | Medium |
| B-04 | Nb relaxation below 10 nW | 2 | Contradicted | Major | High |
| B-05 | Nb high-power collapse | 1 | Supported | none | High |
| B-06 | tenfold higher optical power | 2 | Supported | none | Medium |
| B-07 | role of frequency difference | 2 | Supported | none | Medium |
| B-08 | Al resonator loss | 1 | Supported | none | High |
| B-09 | Nb resonator power range | 1 | Unsupported | Minor | High |
| B-10 | Nb resonator Q rise | 1 | Supported | none | Medium |
| C-01 | Al frequency shift against Ref. [30] | 2 | Partially Supported | Minor | High |
| C-02 | square-root fit | 2 | Contradicted | Minor | High |
| C-03 | no Nb frequency shift | 2 | Supported | none | High |
| C-04 | low density near junctions | 2 | Supported | none | High |
| C-05 | Nb T2* degradation | 2 | Supported | none | High |
| C-06 | dark T2* ratio | 1 | Supported | none | Medium |
| C-07 | dephasing and SPAM rise | 2 | Supported | none | High |
| C-08 | while relaxation is unchanged | 2 | Partially Supported | Major | High |
| D-01 | readout overlap | 1 | Supported | none | High |
| D-02 | tail is not |f> | 2 | Unsupported | Minor | High |
| D-03 | ionization interpretation | 2 | Partially Supported | Minor | Medium |
| D-04 | two SPAM regimes | 2 | Supported | none | High |
| D-05 | g and e degrade alike | 2 | Supported | none | Medium |
| D-06 | readout resonator response | 1 | Supported | none | Medium |
| D-07 | bare resonator unaffected | 1 | Unsupported | Minor | High |
| D-08 | excited-state population | 1 | Supported | none | High |
| D-09 | Rabi envelope as resilience | 1 | Unsupported | Minor | High |
| D-10 | hot bath and transmon | 2 | Unsupported | Minor | Medium |
| E-01 | thermalized quasiparticles | 1 | Partially Supported | Minor | High |
| E-02 | Al resonator quasiparticle density | 2 | Supported | none | Medium |
| E-03 | bandage resistance factor | 2 | Contradicted | Minor | High |
| E-04 | simulated resistance factor | 2 | Contradicted | Minor | High |
| E-05 | resistance limit in simulation | 1 | Supported | none | High |
| E-06 | weak power dependence at junction | 2 | Supported | none | Medium |
| F-01 | average-power scaling under pulses | 2 | Partially Supported | Minor | Medium |
| F-02 | slow Al recovery | 1 | Unsupported | Minor | Medium |
| F-03 | Nb under weak pulses | 2 | Supported | none | Medium |
| F-04 | no pulsed relaxation increase | 2 | Partially Supported | Minor | Medium |
| F-05 | recovery beyond 1 ms | 1 | Unsupported | Minor | High |
| F-06 | absorbing package result | 2 | Unsupported | Minor | High |
| F-07 | worst-case geometry | 2 | Unsupported | Minor | Medium |
| F-08 | promise for transducers | 2 | Unsupported | Minor | Medium |
| G-01 | landscape engineering raises resilience | 2 | Partially Supported | Major | High |
| G-02 | bandages trap quasiparticles | 2 | Unsupported | Major | Medium |
| G-03 | extension to radiation bursts | 2 | Unsupported | Major | Medium |
| G-04 | additional error channels | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McEwen et al., Phys. Rev. Lett. 133, 240601 (2024), https://arxiv.org/abs/2402.15644v2 | full_text | confirmed |
| C-002 | Marchegiani, Amico, Catelani, PRX Quantum 3, 040338 (2022), https://arxiv.org/abs/2205.06056v2 | full_text | confirmed |
| C-003 | Kurilovich et al., Phys. Rev. X 16, 021025 (2026), https://arxiv.org/abs/2506.18228v1 | full_text | confirmed |
| C-004 | Connolly et al., Phys. Rev. Lett. 132, 217001 (2024), https://arxiv.org/abs/2302.12330v4 | full_text | confirmed |
| C-005 | Nho et al., Phys. Rev. Lett. 136, 050601 (2026), https://arxiv.org/abs/2505.08104v3 | full_text | confirmed |
| C-006 | Serniak et al., Phys. Rev. Lett. 121, 157701 (2018), https://arxiv.org/abs/1803.00476v3 | full_text | confirmed |
| C-007 | Benevides et al., Phys. Rev. Lett. 133, 060602 (2024), https://arxiv.org/abs/2312.05892v1 | full_text | confirmed |
| C-008 | de Visser et al., Phys. Rev. Lett. 106, 167004 (2011), https://arxiv.org/abs/1103.0758v2 | full_text | confirmed |
| C-009 | Gupta et al., Phys. Rev. B 69, 104514 (2004), https://arxiv.org/abs/cond-mat/0312126v1 | full_text | confirmed |
| C-010 | Li et al., Superfluid-Cooled Transmon Qubits under Optical Excitation, PRX Quantum 6, 030303 (2025), https://doi.org/10.1103/q99s-lrnv | metadata | unverified |
| C-011 | Kerschbaum et al., Assessing the Sensitivity of Niobium- and Tantalum-Based Superconducting Qubits to Infrared Radiation, arXiv:2602.05806 (2026), https://arxiv.org/abs/2602.05806v1 | full_text | confirmed |
| C-012 | Bal et al., npj Quantum Information 10, 43 (2024), https://arxiv.org/abs/2304.13257v3 | full_text | confirmed |
| C-013 | Sank et al., Phys. Rev. Lett. 117, 190503 (2016), https://doi.org/10.1103/PhysRevLett.117.190503 | metadata | unverified |
| C-014 | Gao et al., J. Low Temp. Phys. 151, 557 (2008), https://doi.org/10.1007/s10909-007-9688-z | metadata | unverified |

## Appendix C: Limits of this review

- References were read as arXiv versions; published versions were not opened. Ref. 43 was not read (publisher 403; no other copy found). Refs. 35, 36, 40–42 and the other background items were not read.
- Plot values come from vector coordinates in the arXiv PDF; values from Ref. 30's figures were read by eye (roughly ±30 %).
- No raw data or code available. No supplementary files; App. I's experiment has no data.
- The comparison in I-3 uses frequency shift as a common quasiparticle measure across different devices.
