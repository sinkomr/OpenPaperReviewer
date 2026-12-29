# Review of "Overcoming Stochastic Flux Trapping in Superconducting Circuits"

| | |
|---|---|
| Paper | arXiv:2612.38283, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds a higher-Tc NbN plane and current drive lines to superconducting chips, so that trapped vortices can be swept into moats before the circuit is used. Scanning SQUID images support the core effect: pulses deplete the region between the lines, the direction follows the pulse sense, and on one device region a single setting clears all counted vortices from about -10 to +8 µT. No finding is rated Critical. The claims that reach furthest need narrowing. The most important reason is in the paper's own supplement: identical drive sequences on the SFQ circuit restore the main-bias margin in one series and leave it in a narrow low window in another (Fig. S18), and the shielded reference itself falls into two states (Fig. S19). Two internal inconsistencies also need correction: temperatures that differ by about 1.3 K between image series and plots, and a stated field of 1.1 µT that cannot hold the counted vortices.

**In plain language.** Stray magnetic flux can stop superconducting chips from working, and this paper shows a way to push it aside with small current pulses. The pictures show that the pushing works on test structures. On a working circuit it helped, but not the same way every time. Some numbers in the paper disagree with its own figures.

## 2. What the paper establishes

- Current pulses on integrated lines move vortices in an NbN plane and collect them at moats (B-01), in a direction set by the pulse sense, for both polarities (B-02, B-03, D-04).
- Temperature and current windows exist where counted vortices fall to zero or near zero, and they move with current as a force-against-mobility picture predicts (C-01, C-04, C-07, C-08).
- On Sample B Area 2 one setting works across a broad field range (D-01), and control of vortices by the pulses is deterministic in the imaged test structures within that window and range (B-05).
- One five-superconducting-layer device shows flux relocation under a multilayer stack in a single before/after pair (E-01).
- The London-Pearl calculation gives a translating force, barriers and current densities that are self-consistent (A-02, A-03, A-04).
- Image series for nearly every point, raw images for a field series, and supplementary runs that do not favour the headline are all shown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Circuit margin restoration is not repeatable as stated (E-02, E-03, E-04)

Fig. 8c is series 1 of Fig. S18. In series 2 the same three pulse pairs leave I_main at 0.65-0.92 mA, against 1.6-2.7 mA in series 1. Series 2 ends inside the lower of the two shielded states (I-2), not in the broad window reported as recovered. I_out and input-amplitude margins widen in every series that completes the sweep, so what stands is: pulsing repeatably widens those two margins and in some runs restores I_main. Success statistics over many cooldowns would resolve it.

![Margins in four series of the SFQ circuit](figures/s18.png)

*Compare the upper row of series 1 (red) with series 2 (orange): the same pulse pairs end in different I_main windows. From Fig. S18 of Petrelli et al., arXiv:2612.38283; cropped.*

#### I-2: The shielded reference is bimodal (E-06)

Of twelve shielded resets, eight give I_main near 0.55-1.0 mA and four 1.5-2.8 mA (Fig. S19). The text calls this a repeatable flux-free state; Fig. 8c uses the less frequent window as reference. I_out and amplitude are repeatable. A stable reference chip, with data, would resolve it.

#### I-3: The SFQ test was not shown to be in the dual-Tc regime, and does not show decoupling (E-05, E-07, E-08)

The pulses are applied after warming to 8.8 K, below the Nb transition (~8.9 K) and below the ~11 K of the second NbN layer (Table S2), while the text also says the sequence brings the circuit above the Nb Tc. No pulse temperature is measured. The 0.75 mA used is far below the current the paper's map and model require to move NbN vortices near 9 K (Figs. 2, 5); the drive geometry of this circuit is not given, so this is an estimate. No flux is imaged in the circuit. The multilayer premise therefore rests on one image pair from Sample C. Thermometry, images of the circuit, and a matched circuit without the NbN plane would resolve it.

#### I-4: Pulse temperatures differ by about 1.3 K between figures (C-05, A-05)

Figs. 4b and S2c place the windows 1.2-1.5 K above the temperatures printed on the corresponding image series (Figs. S5-S9), for every current from 2.71 to 6.32 mA. The difference exceeds the window width. It leaves the usable operating point uncertain and affects the statement that the simulated thresholds lie just below the measured band. The raw readings and any correction would resolve it.

![Plotted clearing windows](figures/s2c.png)

*Zero counts for 4.51 mA sit at 10.85-11.25 K here; the image series for 4.51 mA (Fig. S7) shows clearing near 9.4-9.9 K. Open circles are points with excluded pinned sites. From Fig. S2c of Petrelli et al., arXiv:2612.38283; cropped.*

#### I-5: Enhanced mobility is not measured (A-01)

No comparison of depinning or mobility between the NbN plane and Nb is made. Vortices are shown to move in NbN within bounded windows; that it is a more mobile medium than Nb is asserted. A Nb-plane control would resolve it.

#### I-6: Technology outlook is broader than the data (F-07)

Reliability is not established on the circuit, and nothing tests compatibility with quantum devices. The method is a candidate route. Success statistics and a loss measurement with the NbN plane would resolve it.

## 4. Minor and cosmetic points

- C-03: the zeros at 5.42 and 6.32 mA exclude pinned sites; the image series show one fixed site, but no rule or number is stated.
- D-05: "100% efficiency" to a fifth of Earth field holds to about 0.16-0.20 of 0.5 G, on one region with one trial per field; Sample A clears completely only from about -1.8 to +2.3 µT (Fig. S13).
- C-06: at 1.1 µT the counted region of Fig. 4 holds about 2 flux quanta, not 7-15; Fig. 6b on the same sample shows 1-2 at that field.
- D-02: complete clearing in Fig. 6b is about -0.10 to +0.08 G, not -0.12 to +0.10 G.
- D-03: initial counts reach about 36 and residuals about 11, not "approaching 25" and "fewer than approximately eight".
- C-02: Sample A is 10 µm lines with 5 µm gaps, not 15 and 10.
- B-04: flux conservation in Fig. 7 is not counted.
- F-02: ref. 33 drives vortices with heater gradients on a multilayer chip; it is not a stochastic method.
- F-05: ref. 22's abstract does not state what it is cited for.
- F-06: "long considered unsolvable" has no source.
- Cosmetic: the Fig. 1 caption names a panel (c) that is not labelled; Methods cites "Figure S 16 and Table S1" for the layer stack (Fig. S17, Table S2); captions of S3, S4 and S10 point to Fig. 4 where the map is Fig. 5.

## 6. References

Refs. 30 and 48 (full text) and 32 and 37 (abstract) support their use. Ref. 33 contradicts the description given of it. Refs. 40 and 44 support their use in part: the Thuneberg abstract reports quasiparticle scattering as outweighing the condensation-energy (volume) effect the paper models. Refs. 20 and 22 could not be judged from abstracts. Ref. 34 was not found at Crossref and was not checked elsewhere.

## 7. Methods

Imaging is extensive and mostly reproducible by eye; counting and exclusion rules are missing. The temperature scale is inconsistent. Controls include an effective reversal test; one drive setting is used over many cooldowns at different fields, but no point is repeated identically. Margin testing lacks statistics and a single reference state. The model states its inputs and limits; its pinning strength is assumed. Data are on request only.

## 8. What would settle the open questions

No finding is Critical. The first three would resolve most Major findings.

1. Margins for many identical cool-and-sweep cycles, with pulse thermometry.
2. The raw thermometer readings and calibration for Figs. 4, S2-S10.
3. Repeated imaging cycles at one field and temperature, with total counts including excluded sites.
4. Imaging of the SFQ circuit, and a matched circuit without the NbN plane pulsed above all circuit-layer transitions.
5. A measured pinning force and Tc for the NbN film; corrected field values and captions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: new mobile-vortex regime | established in part |
| A-02: translating force in the model | established |
| B-01: depletion and moat filling | established |
| B-02: directional reversal | established |
| B-05: deterministic control | established |
| C-03: zero or near-zero windows | established |
| C-08: diagonal operating band | established |
| D-01: broad field range with one setting | established |
| E-01: relocation in a multilayer device | established |
| E-02: margins recover | established in part |
| E-03: repeatable, deterministic restoration | established in part |
| E-04: restoration without shielding | established in part |
| E-08: NbN decouples transport from the circuit | established in part |
| F-07: pathway to quantum and efficient computing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | dual-Tc layer gives a new, more mobile vortex regime | 2 | Partially Supported | Major | Medium |
| A-02 | free-energy calculation gives a translating force | 1 | Supported | none | Medium |
| A-03 | moat retention barriers | 1 | Supported | none | Medium |
| A-04 | current density stays below depairing | 1 | Supported | none | High |
| A-05 | pinning model reproduces the current-temperature trend | 2 | Partially Supported | Major | Medium |
| B-01 | pulses clear the region and fill the moat | 2 | Supported | none | High |
| B-02 | reversal of order and polarity reverses transport | 2 | Supported | none | High |
| B-03 | motion is Lorentz-force driven, not thermal | 2 | Supported | none | Medium |
| B-04 | flux population is conserved into moats (multilayer device) | 2 | Partially Supported | Minor | Medium |
| B-05 | deterministic control of vortices | 2 | Supported | none | Medium |
| C-01 | bounded temperature window on Sample A | 1 | Supported | none | High |
| C-02 | geometry of the Fig. 3 device region | 1 | Contradicted | Minor | High |
| C-03 | each current has a window where the count is zero or nearly zero | 2 | Supported | none | Medium |
| C-04 | current and temperature are coupled | 2 | Supported | none | Medium |
| C-05 | temperatures of the clearing windows | 2 | Contradicted | Major | High |
| C-06 | operating-map data taken at 0.011 G | 1 | Contradicted | Minor | Medium |
| C-07 | pre-pulse variation is stochastic | 1 | Supported | none | High |
| C-08 | operating map with a diagonal band | 2 | Supported | none | Medium |
| D-01 | clearing over a broad field range with one setting | 2 | Supported | none | Medium |
| D-02 | quoted complete-clearing interval | 2 | Contradicted | Minor | High |
| D-03 | residual numbers at high field | 2 | Contradicted | Minor | High |
| D-04 | polarity symmetry | 1 | Supported | none | High |
| D-05 | complete efficiency up to a fifth of Earth field | 2 | Partially Supported | Minor | High |
| E-01 | clearing extends to a five-superconducting-layer device | 2 | Supported | none | Medium |
| E-02 | margins recover in a representative run | 2 | Partially Supported | Major | High |
| E-03 | repeatable and deterministic restoration | 2 | Partially Supported | Major | High |
| E-04 | restoring margins of digital electronics without shielding | 2 | Partially Supported | Major | High |
| E-05 | controlled poisoning and clearing confirm the sweeping mechanism | 2 | Unsupported | Major | Medium |
| E-06 | shielded reference is a repeatable flux-free state | 2 | Contradicted | Major | High |
| E-07 | pulses operate with Nb normal and NbN superconducting | 2 | Unsupported | Major | Medium |
| E-08 | circuit results verify the central premise | 2 | Partially Supported | Major | Medium |
| F-01 | trapped flux degrades circuits | 1 | Supported | none | High |
| F-02 | thermal methods are stochastic and hardly extendible to multilayer circuits | 2 | Contradicted | Minor | High |
| F-03 | single-vortex shuttling by chip conductors | 1 | Supported | none | High |
| F-04 | moat acceptance criterion used before | 1 | Supported | none | Medium |
| F-05 | flux trapping persists even behind strong shields | 1 | Cannot Evaluate | Minor | Medium |
| F-06 | problem considered unsolvable before | 3 | Unsupported | Minor | Medium |
| F-07 | pathway to quantum and energy-efficient technologies | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kapur et al., arXiv:2606.27415 | full_text | confirmed |
| C-002 | Stan et al. 2004 | abstract | confirmed |
| C-003 | Semenov & Khapaev 2016 | abstract | confirmed |
| C-004 | Jeffery et al. 1995 | abstract | confirmed |
| C-005 | Polyakov et al. 2011 | abstract | confirmed |
| C-006 | Petrelli et al. 2026 | abstract | confirmed |
| C-007 | Keren et al. 2023 | full_text | confirmed |
| C-008 | Thuneberg et al. 1982 | abstract | confirmed |
| C-009 | Shapoval et al. 2011 | abstract | confirmed |
| C-010 | Narayana et al. 2009 | abstract | confirmed |
| C-011 | Robertazzi et al. 1997 | abstract | confirmed |
| C-012 | Yohannes et al. 2023 | full_text | confirmed |
| C-013 | Yamanashi et al. 2018 | abstract | confirmed |
| C-014 | US patent 12367412 (not relied on) | none | unverified |

## Appendix C: Limits of this review

Raw data were not available; counts, fields and margins were read from figures. Temperatures and cleared frames in the image mosaics were judged by eye from the PDF. Several references were read as abstracts only; nist.gov, research.ibm.com and some other hosts were not reachable. The patent found by search was not opened. The core checklist benchmark sources were not opened. Phase 7 was done by a separate agent; patents.google.com was blocked, so the patent stays unopened and nothing rests on it.
