# Review of "Two-dimensional Thyristor"

| | |
|---|---|
| Paper | arXiv:2611.30748, v1 (23 Nov 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-18: no correction, withdrawal or retraction; no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |
| Status | corrected 2026-12-23: ON-state curves in Figs. 2a, 2f and 3a coincide (I-7; D-01, D-06). See `07_verification.md`, section 8 |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports lateral WSe2–MoSe2–WSe2–MoSe2 bilayer devices that show S-shaped, hysteretic current–voltage curves in current-source mode, and claims that this is an avalanche-triggered "thyristor" with a forward-blocking voltage of ~183 V, a 175 V voltage drop, an impact-ionization index n = 32, a critical field of ~1 MV/cm, and optical, thermal and gate triggering. What holds: S-type switching recurs across about 20–25 devices, its breakover voltage falls with a contact "gate" bias, with light (up to about 76 % at 70 µW) and, at CG = 2 V, with temperature, and the photocurrent is largest at the junction taken as J2. What does not: the ON-state curves shown as gate-voltage, sweep-rate and temperature series coincide, so the holding-voltage trends are not established; the abstract's headline numbers describe one device whose breakover is about 2 times the largest and 2.7 times the median of the paper's own distribution (45–86 V; median 68 V); n = 32 and the 1 MV/cm field are not derived in a way a reader can reproduce; no control shows that the multijunction architecture or regenerative p-n-p-n action, rather than another S-type mechanism, is responsible; and the application claims stated as achieved (ESD protection, high current handling, fast switching) have no data. The single most important reason is that the mechanism and the headline numbers are inferred from a best device and from fits whose inputs do not match the curve they are attributed to.

**In plain language.** The authors built a chain of four alternating semiconductor stripes, one atom-thin bilayer thick, and measured a switch-like behaviour: current stays small until a voltage is reached, then the voltage collapses and the current stays high. This switching is real in many of their devices, and it can be shifted by a gate contact, by heat and by laser light. But the abstract quotes the best device (183 V), which is far beyond the typical devices in their own statistics (about 68 V), and the paper does not show that the switching is the textbook thyristor mechanism or that it is an avalanche, as claimed. The claims about protecting circuits and building integrated circuits are not tested.

## 2. What the paper establishes

- Lateral MoSe2/WSe2 domains were grown on Si/SiO2, and one imaged interface is coherent (A-01, A-04 in part).
- The devices show forward blocking, a voltage drop at rising current and hysteresis (B-02, D-05); the latching current exceeds the holding current in the device of Fig. 2h (D-04). The device spread is shown openly in box plots (Fig. 2d–g).
- The contact gate lowers V_BO across devices, without changing the snapback current in the device shown (D-01 in part), and V_BO falls with the sweep rate across devices (D-06 in part). The corresponding trends in V_H are not established (I-7).
- At CG = 0 V the breakover voltage of one device rises with temperature from about 29 to 72 V (C-06), which argues against tunnelling or thermal-carrier triggering at that bias, and the largest photocurrent at low bias is at the junction taken as J2 (C-08). With CG = 2 V, V_BO falls with temperature (E-01 in part).
- Laser illumination at 532 nm lowers V_BO monotonically with power, by about 76 % at 70 µW, and the ON-state voltage falls too (F-01, F-03, F-04).
- Methods done well: current-source drive suits an S-type device; temperature, gate and light are each used as a control (but see I-7 on the curves shown for gate, sweep rate and temperature); device statistics are shown as distributions and not as single curves (apart from the abstract's numbers).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Headline voltages describe one device (B-01, B-04)

The abstract and conclusion give V_BO = ~183 V and ΔV = 175 V as properties of "the device" and of "such 2D LHS-based thyristors". Fig. 1d is a single sweep of one device (183 ± 3 V, 16 ± 1 µA); the text calls it "(maximum)". Fig. 2d, for about 20–25 devices at CG = 0 V, gives V_BO of 45–86 V (median ≈ 68 V) and ΔV of 19–66 V (median ≈ 46 V); other panels show breakover from 5 V (Fig. 2h) to 70 V (Fig. 4c). The substrate potential is not stated (183 V over 285 nm SiO2 is 6.4 MV/cm if grounded), no repeat sweep is shown, and the OFF-state power just before breakover is about 3 mW. The text calls the device both "representative" (p. 3) and "(maximum)" (p. 4), and the conclusion extends it to "such 2D LHS-based thyristors". The narrower statement that stands is a best device at ~183 V and typical devices at 45–86 V. Resolved by a device table identifying the 183 V device and a repeat-sweep and substrate-bias disclosure.

#### I-2: No control shows that the architecture or thyristor action is responsible (B-03, G-06)

"Unlike single-junction 2D diodes" is not backed by any single-junction or two-junction measurement; rectification is stated without a curve (A-07). Nothing separates regenerative p-n-p-n action from thermal S-type switching, charge trapping or contact effects (ordinary alternatives; the benchmark sources are unverified here). "Canonical thyristor behavior" additionally implies current gains and gate turn-on, which are not measured (C-10, D-03). Resolved by the isolated-junction and two-junction I–V curves to breakdown, three-terminal current-gain data, and pulsed I–V to bound heating.

#### I-3: The avalanche trigger is inferred, not isolated (C-01, C-09, F-02)

The evidence is one positive temperature coefficient at CG = 0 V (+1.5 %/K in one device) and a photocurrent map taken at ≤ 3.5 V, far below breakover. That does favour an impact-ionization-type trigger over tunnelling, but no multiplication factor, electroluminescence or length scaling is shown, the "exponential increase" in photocurrent is not in any panel, and the paper's own ref. 36 shows that in 2D TMD transistors defect-assisted ionization, injection and tunnelling compete. For light, the absence of wavelength, power-law and heating controls leaves photothermal and photocurrent-as-gate-current explanations open, and the paper itself shows that temperature alone lowers V_BO at CG = 2 V. Resolved by photocurrent gain M(V) on an isolated J2 with length scaling, and pulsed illumination.

#### I-4: n = 32 and the 1 MV/cm field are not derived reproducibly (C-02, C-03, C-04, C-05)

The slope of about 32 follows from the points plotted in Fig. 1f, but those points span 17–24 V (fit window 17–19 V, a 9 % voltage range) while the curve they are attributed to (Fig. 1d) breaks over at 183 V; the fit gives V_B ≈ 19 V. M is not defined (ref. 36 uses I/I_sat; Fig. 1d has no saturation), and n = 32 is twice the largest value in that source (6–16). The conclusion that this "outperforms conventional semiconductors" has no comparison in the PDF, and refs. 39–45 are not cited. The field V_BO/1 µm is 1.8 MV/cm for the 183 V device and 0.7 MV/cm for the median, uses an unshown KPFM width at zero bias, and treats the whole anode voltage as dropped across J2. Resolved by the M extraction from the actual data with the fit window varied, the KPFM data and a junction model.

#### I-5: Gate-pulse latching is not distinguished from self-triggering (D-03)

In Fig. 2c the I–V curves for CG = 0, 1 and 2 V coincide (breakover near 18 V, ON branch near 4 V), so the figure does not show that the gate pulse turned the device ON or that it stayed ON because of it, and it disagrees with Fig. 2a and 2e where 2 V lowers V_BO from about 68 V to about 27 V. Hysteretic persistence while I_AK > I_H is shown (Fig. 2h, 2i). Resolved by the same sequence at I_AK below the self-trigger level with and without the gate pulse, and by a retention time.

#### I-6: Application claims stated as achieved have no data (G-01, G-02, G-04)

"Intrinsic ESD protection" (no ESD pulse; the largest current is a 100 µA sweep limit), "high current-handling capability" (same limit) and "fast, high-speed" optical switching (only quasi-static sweeps) are stated on p. 2 and in the Conclusion as properties of this device. They are prospects. Resolved by TLP or HBM stress to failure, switching-time measurements and a circuit demonstration; or by rewording as outlook. The abstract's prospective wording ("ultralow standby power", "opening the way for reconfigurable 2D ICs") is a Minor point (B-06, G-03; see section 4).

#### I-7: ON-state curves coincide across the gate, sweep-rate and temperature panels (D-01, D-06)

Added 2026-12-23. The five ON branches of Fig. 2a (CG = 0 to 8 V), the five of Fig. 2f (1e-3 to 1e-1 µA/s) and five of the eight in Fig. 3a (RT to 100 °C at CG = +2 V) lie at the same voltages, about 19.3, 16.0, 11.0, 7.8 and 5.8 V at 0.20 µA, and agree within 0.18 V from 0.05 to 0.48 µA. Their breakover points differ. The labels conflict: the 19 V branch is CG = 0 V in Fig. 2a and CG = +2 V in Fig. 3a. Within Fig. 3a, six of the seven differences between neighbouring temperatures are constant (3.30, 3.30, 2.00, 1.10, 1.90 and 1.30 V, standard deviation at most 7 mV), and the points of Fig. 3d agree within 0.4 V with the Fig. 3a curves (E-01). The paper does not say that a curve is replotted or offset. The fall of V_H or of the ON-state voltage with gate voltage, sweep rate or temperature is therefore not established by these figures. The V_BO trends have their own device statistics (Figs. 2e, 2g, 3e) and stand. The review reports what the figures show and draws no conclusion about how it arose. Resolved by the raw sweeps behind Figs. 2a, 2f and 3a with device, date and conditions, and V_H statistics for each variable.

## 4. Minor and cosmetic points

- Thickness and layer number are not measured in the paper (A-02); the bilayer advantage (A-03), KPFM value (A-05), FET data (A-06) and rectification (A-07) are stated without curves; scalability and yield are not shown (A-08); only one interface is imaged (A-04).
- "Ultralow holding voltage" has no benchmark and the typical V_H is 17–28 V (B-05); "ultralow standby power" and "opening the way for reconfigurable 2D ICs" are prospects in the abstract's last sentence with no data (B-06, G-03; lowered from Major in Phase 7 because no measured conclusion rests on them).
- A positive temperature coefficient identifies avalanche only in part (C-07); the two-transistor picture is not tested by gain data (C-10); a linear I–V is attributed to space-charge-limited conduction (C-11, ref. 38 could not be read).
- The independence of the snapback current is said to "confirm" the mechanism (D-02); the depletion-narrowing explanation of the dI/dt dependence is a hypothesis (D-07); the negative-gate behaviour has no data (D-09).
- Contradicted by the paper's own figures: the statement that a lower dI/dt minimizes the voltage drop (D-08; Fig. 2f inset shows the opposite) and the 0.1 µm laser spot size in the Fig. 4 caption against ~1 µm in Methods (F-06).
- The room-temperature V_BO at CG = 2 V is about 27 V in Fig. 2e and about 57 V in Fig. 3e (E-01); thermal stability is not tested (E-03); "precisely tuned" by temperature (E-04); a threefold change of the ionization coefficient under light has no data (F-05); "reconfigurable" is not defined (G-07).
- Cosmetic: the arXiv listing abstract differs from the paper's abstract; the p. 5 cross-reference "(Fig. 2c)" for J2 avalanche points to the latching panel; the Fig. 1c caption uses "C" for the cathode while the panel uses K; Fig. 1g inset axis "log I_AK (nA)" 4–8 against a 5.5 nA peak; Fig. 2g caption "0.01 s to 1 s in steps of 0.5 s" does not match the axis; "25 °C" in the text against 21 °C in the figures; "sub-nm regime" (p. 9) against a ~1.2 nm thickness; ref. 10 given as 2024 (online 2023); refs. 39–45 uncited; Fig. 2c inset I_AK in µA against the plot in nA.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated.

## 6. References

Four references were read as deep-dives (Phase 4).
- Ref. 36 (Verma et al.): the empirical multiplication law is as used; its n is 6–16 for MoS2 FETs, in a gate-controlled geometry with a saturation-current baseline, and it reports defect-assisted ionization, injection and tunnelling as competing processes. Supports in part (C-001).
- Ref. 38 (Baliga): could not be read; the claim it supports is judged on the paper's own Fig. 3c (C-002).
- Ref. 34 (Vandoolaeghe et al.): supports a type-II offset at a sharp MoSe2/WSe2 interface that doping can screen; not a statement about thyristor operation or carrier injection. Supports in part (C-003).
- Ref. 37 (Rosati et al.): the preprint is about exciton transport and does not discuss avalanche or impact ionization; used by the paper to support the explanation of n. Does not support (C-004; the preprint, not the published version, was read).
Refs. 39–45 are listed but not cited. The record check of 43 references found 42 matches and one cosmetic year mismatch; no notices on any record.

## 7. Methods

Growth is described well enough to attempt, and one STEM interface is good evidence of coherent stitching; layer number, thickness and device junction widths are not measured. The current-source drive is appropriate, but compliance, per-point delay, substrate bias, repeat sweeps and the identity of the device in each panel are not stated. The avalanche fit and the field estimate depend on an undefined M and an unshown KPFM width. Device statistics are shown as distributions, which helps, but the abstract uses the extreme device. Gate, temperature and light data are internally inconsistent in places (Topic 8 of `05_methods.md`). No data, code or supplementary files are available.

## 8. What would settle the open questions

Most decisive first; the smallest set for the Major findings I-1 to I-3 is items 1–3.
1. A table of devices (geometry, flake, V_BO, V_H, ΔV, panels used), the 183 V device identified, repeat sweeps and the substrate bias (I-1).
2. Reverse I–V to breakdown of a single MoSe2/WSe2 junction, a two-junction device and the three-segment device from the same flake, with three-terminal gain data and pulsed I–V (I-2).
3. Photocurrent gain M(V) at an isolated J2 up to breakdown at several lengths, and pulsed, wavelength-dependent illumination (I-3).
4. The M extraction from the Fig. 1d data with several fit windows; the KPFM data and a junction model for the field (I-4).
5. Gate-pulse versus no-pulse comparison at identical I_AK and retention time (I-5).
6. ESD stress, switching times and a circuit demonstration, or rewording as outlook (I-6).
7. The raw sweeps behind Figs. 2a, 2f and 3a, with device, date, CG, sweep rate and temperature (I-7). This needs no new measurement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: "forward-blocking voltage of ~183 V" | established in part (one device; typical 45–86 V) |
| B-02: thyristor-like switching with forward blocking, snapback, bistability | established |
| B-03: unlike single-junction diodes, the multijunction architecture switches | established in part (no control) |
| B-04: "forward-voltage drop of 175 V" | established in part (one device; typical 19–66 V) |
| C-01: avalanche at J2 triggers the regenerative feedback | established in part |
| C-02: "impact-ionization index of n = 32" | established in part (slope of the plotted points; not tied to the 183 V device) |
| C-04: "critical electric field of ~1 MV cm-1" | established in part (mean field V/1 µm = 0.45–1.8 MV/cm) |
| D-03: electrical latching after gate removal | established in part (hysteresis shown; gate-triggered latching not) |
| F-01: optical excitation reduces turn-on voltage by ~70 % | established (about 76 % at 70 µW) |
| G-05: thyristors unexplored on atomically thin platforms | established (limited search, low confidence) |
| G-06: canonical thyristor behaviour by gate, heat and light | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lateral MoSe2/WSe2 domains grown on Si/SiO2 | 1 | Supported | none | Medium |
| A-02 | Bilayer thickness of about 1.2 nm | 1 | Unsupported | Minor | Medium |
| A-03 | Bilayer devices outperform monolayer and trilayer | 2 | Unsupported | Minor | High |
| A-04 | Sharp 1D lateral interface | 2 | Partially Supported | Minor | Medium |
| A-05 | KPFM surface-potential difference of about 70 mV | 1 | Unsupported | Minor | High |
| A-06 | FET on/off ratio of 10^6 and n/p polarity | 1 | Unsupported | Minor | High |
| A-07 | Rectification confirms the p-n junction | 1 | Unsupported | Minor | High |
| A-08 | Scalable, reproducible CVD process | 2 | Partially Supported | Minor | Medium |
| B-01 | Forward-blocking voltage of ~183 V | 2 | Partially Supported | Major | High |
| B-02 | Forward blocking, snapback and bistability in the four-segment device | 2 | Supported | none | Medium |
| B-03 | The multijunction structure, unlike single-junction diodes, gives the switching | 2 | Partially Supported | Major | High |
| B-04 | Forward-voltage drop of 175 V | 2 | Partially Supported | Major | High |
| B-05 | Ultralow holding voltage | 2 | Unsupported | Minor | Medium |
| B-06 | Ultralow standby power | 2 | Unsupported | Minor | Medium |
| C-01 | The regenerative feedback is triggered by avalanche at J2 | 2 | Partially Supported | Major | Medium |
| C-02 | Impact-ionization index n = 32 | 3 | Partially Supported | Major | Medium |
| C-03 | High n means efficient multiplication that outperforms conventional semiconductors | 3 | Unsupported | Major | Medium |
| C-04 | Critical field of about 1 MV/cm | 2 | Partially Supported | Major | Medium |
| C-05 | Depletion width of about 1 µm from KPFM | 1 | Unsupported | Major | High |
| C-06 | V_BO rises with temperature at CG = 0 V | 1 | Supported | none | Medium |
| C-07 | A temperature-increasing breakdown indicates avalanche | 2 | Partially Supported | Minor | Medium |
| C-08 | Maximum photocurrent at J2 | 1 | Supported | none | Medium |
| C-09 | Exponential photo-response evidences avalanche | 2 | Unsupported | Major | Medium |
| C-10 | Two-transistor regenerative picture | 2 | Partially Supported | Minor | Medium |
| C-11 | Linear V_BO–current relation from space-charge-limited conduction | 1 | Unsupported | Minor | Medium |
| D-01 | Effect of CG on V_BO, snapback current and V_H | 1 | Partially Supported | Major | High |
| D-02 | Independence of snapback current confirms space-charge modulation | 2 | Unsupported | Minor | Medium |
| D-03 | Latching after gate removal | 2 | Partially Supported | Major | Medium |
| D-04 | I_L above I_H | 1 | Supported | none | Medium |
| D-05 | Hysteresis with CG applied | 1 | Supported | none | Medium |
| D-06 | V_BO and V_H fall with dI/dt | 1 | Partially Supported | Major | High |
| D-07 | Transient narrowing of J2 explains the dI/dt dependence | 2 | Unsupported | Minor | Medium |
| D-08 | Lower dI/dt minimizes the voltage drop | 1 | Contradicted | Minor | Medium |
| D-09 | Negative CG raises V_BO and V_H | 1 | Unsupported | Minor | High |
| E-01 | With CG > 0, V_BO falls with temperature | 1 | Partially Supported | Minor | Medium |
| E-02 | Thermal carriers trigger snapback | 2 | Partially Supported | Minor | Medium |
| E-03 | Stable operation up to 160 °C | 2 | Partially Supported | Minor | Medium |
| E-04 | V_BO precisely tunable by temperature | 1 | Unsupported | Minor | Medium |
| F-01 | Optical excitation reduces the turn-on voltage by about 70 % | 2 | Supported | none | Medium |
| F-02 | Avalanche photomultiplication triggers the OFF-to-ON transition | 2 | Unsupported | Major | Medium |
| F-03 | V_BO falls monotonically with optical power | 1 | Supported | none | Medium |
| F-04 | ON-state voltage falls with optical power | 1 | Supported | none | Medium |
| F-05 | Threefold decrease in the impact-ionization coefficient at 0.74 µW | 2 | Unsupported | Minor | High |
| F-06 | Laser spot size of 0.1 µm | 1 | Contradicted | Minor | High |
| G-01 | Intrinsic ESD protection in a 1.2 nm channel | 2 | Unsupported | Major | High |
| G-02 | High current-handling capability | 2 | Unsupported | Major | High |
| G-03 | Opening the way for reconfigurable 2D ICs | 2 | Unsupported | Minor | High |
| G-04 | Contactless, isolated, fast switching | 2 | Unsupported | Major | High |
| G-05 | Thyristors unexplored on atomically thin platforms | 2 | Supported | none | Low |
| G-06 | Canonical thyristor behaviour triggered by gate, heat and light | 2 | Partially Supported | Major | Medium |
| G-07 | "Reconfigurable electro-optical thyristor" | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Verma et al., npj 2D Mater. Appl. 9 (2025), the paper's ref. 36 | full_text | confirmed |
| C-002 | Baliga, IEEE Trans. Electron Devices 28, 257 (1981), ref. 38 | metadata | unverified |
| C-003 | Vandoolaeghe et al., arXiv:2509.24465, ref. 34 | full_text | confirmed |
| C-004 | Rosati et al., Nano Lett. 25, 11319 (2025), ref. 37 (arXiv preprint read) | full_text | confirmed |
| C-005 | Miller, Phys. Rev. 99, 1234 (1955), ref. 41 | metadata | unverified |
| C-006 | Moll et al., Proc. IRE 44, 1174 (1956) | metadata | unverified |
| C-007 | Ridley, Proc. Phys. Soc. 82, 954 (1963) | metadata | unverified |
| C-008 | Sze and Gibbons, Appl. Phys. Lett. 8, 111 (1966) | metadata | unverified |
| C-009 | Melitz et al., Surf. Sci. Rep. 66, 1 (2011) | metadata | unverified |
| C-010 | Lampert, Phys. Rev. 103, 1648 (1956) | metadata | unverified |

The unverified sources (C-002, C-005 to C-010) are benchmarks for standard practice or physics; no Contradicted verdict or Critical severity rests on them, and the statements that use them are marked as unopened in the claim blocks.

## Appendix C: Limits of this review

- No supplementary material was supplied, and the paper names none; the arXiv record has no ancillary files. Claims whose data are described but not shown were judged Unsupported, not Cannot Evaluate (A-02, A-03, A-05, A-06, A-07, C-05, D-09, F-05). If the supplementary files hold those data, those verdicts should be revisited.
- Sources behind IEEE, APS, IOP and Elsevier pages could not be opened (hosts not reachable): C-002 and C-005 to C-010 are metadata only. Ref. 37 was read as the arXiv preprint, not the published version.
- Values read off plots (300–400 dpi crops) carry reading uncertainties of about ±2 V or ±5 % as stated; the device behind each panel is not identified in the paper.
- The novelty search (G-05) was limited to Crossref and arXiv queries and is not exhaustive.
- Phase 7 re-opened the full texts of C-001, C-003 and C-004 and re-checked the Crossref or arXiv records of all ten sources; the other seven (C-002, C-005 to C-010) are still metadata only, so the citation verification is partial.
- The coincidence in I-7 was measured on the published figures (embedded image for Figs. 2a and 2f, vector paths for Fig. 3a), not on data. The other panels were not compared in this way.
- Phases 0–6 were run in one context; Phase 7 was done by a separate agent.
