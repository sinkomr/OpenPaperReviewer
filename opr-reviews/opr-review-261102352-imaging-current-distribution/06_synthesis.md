# Review of "Imaging the Current Distribution in Superconducting Transition-Edge Sensors with Scanning SQUID Microscopy"

| | |
|---|---|
| Paper | arXiv:2611.02352, v1 (2 Nov 2026), main text and supplement |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses scanning SQUID microscopy to map, in two operating MoAu X-ray transition-edge sensors, both where the film is superconducting (diamagnetic response, DR) and where the bias current flows (reconstructed from the Oersted-field flux), at several bias points through the transition. The imaging itself is well documented: raw flux, fits and residuals are shown for every bias point, bias-point resistances recompute correctly from the I–V curves, and the qualitative findings hold. Current crowds along the contact-side edge in the superconducting state, follows lead-adjacent superconducting regions as the device enters its transition, and bypasses the meander once the 10 µm Au fingers superconduct at 20 mK. Two interpretive steps go further than the data. First, the DR suppression under bias is attributed to "current", but every in-transition image is taken with about 0.1 nW of Joule heating, so current and self-heating are not separated (F-05). Second, the abstract's claim that the results highlight the importance of mesoscale variation "for… operation, and design" is not tied to any measured performance parameter (F-07). Smaller issues: incomplete reconstruction parameters, no probe back-action check, one device per design, a misdescribed or miscited prior literature, and caption errors.

**In plain language.** A tiny magnetic sensor was scanned over two superconducting X-ray detectors while they were running. It showed which parts of each detector were still superconducting and where the electric current actually flowed. The current takes quite different routes depending on how the detector is biased and on its shape, and these routes follow the patches that stay superconducting. The authors attribute the loss of superconductivity to the current itself, but the detector also warms up when it operates, and the experiment does not separate the two causes.

## 2. What the paper establishes

- **A working imaging method for operating TESs (A-01, A-02, A-03, A-04).** Simultaneous DR, DC-flux and AC-flux maps of voltage-biased devices, with the bias points placed on measured ITES–Ibias curves (B-03, D-04 recompute correctly). Raw flux, reconstructed flux and residuals are shown for every main-text bias point (Figs. S7, S8), so readers can see that the main features are present before reconstruction. The PSF is measured on the same sensor (A-08). Device construction and Tc values agree with the group's earlier zero-bias study (A-05, A-06, A-07; ref. 26).
- **Superconducting-state current distribution (C-01–C-04, E-01).** At 0 %Rn the square device's current concentrates along the edge nearest the contacts, more sharply than in the normal state, as London screening predicts; a 2D London model reproduces this qualitatively. The meander's current follows the bilayer meander.
- **Bias-dependent reconfiguration tracking the superconducting regions (F-04 with B-04–B-08, C-05–C-07, D-05–D-08, E-02–E-06).** As %Rn rises, DR retreats to bilayer regions next to the Mo leads (stronger than the bare-lead response, B-06), and DC and AC currents follow these regions: hourglass lobes in the square device (C-06), the meander and then lead-adjacent bands in the meander device (E-03–E-06). Apparently continuous superconducting paths coexist with finite resistance at low %Rn (B-08, D-08), stated with appropriate caution (B-09).
- **Proximitized 10 µm Au fingers (E-07–E-11).** At 20 mK the Au-only fingers are diamagnetic, and the transport supercurrent bypasses the meander along the right side, so Au-only regions carry supercurrent. This redistribution occurs entirely in the zero-resistance state, where transport cannot see it.
- **Correct citation of the prior indirect work (F-03)**, and a reasonable summary statement on what shapes the current distribution (F-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**F-05: "current-induced" suppression of superconductivity is not separated from self-heating.** The paper states that "At fixed bath temperatures below Tc, DR imaging reveals where the applied current weakens or completely suppresses superconductivity", and the abstract refers to "current-induced changes in superconducting regions". From the paper's own I–V data (Figs. 1b, 3b) and Rs = 180 µΩ, the devices dissipate about 70–190 pW at every in-transition bias point and nothing at 0 %Rn. They sit on thermally isolating membranes, which the paper itself invokes to explain the hysteresis. A voltage-biased TES is held in its transition by electrothermal feedback (C-006), not at the bath temperature. The DR changes therefore reflect current and raised device temperature together, and the images do not isolate the current's role. The resemblance of the 13 %Rn DR (Fig. 2c) to zero-DC images at 90.6–95.6 mK (Fig. S9) hints that temperature does much of the work. What stands: bias weakens and suppresses superconductivity in the pattern shown. Resolution: images at one bias point for two bath temperatures, or at matched Joule power with different currents, compared with zero-bias DR maps at the inferred device temperature (Methods Topic 4).

**F-07: importance "for TES device physics, operation, and design" is proposed, not shown.** The paper shows mesoscale structure in operating devices and its dependence on geometry, which supports its importance for device physics. For operation and design, the text says only that the structure "may influence" α and β and that other lead or finger geometries "could" behave differently. No performance quantity is measured or linked to the images. The conclusion section is appropriately hedged; the abstract is less so. Resolution: α, β or transition width measured on the imaged devices, or devices differing in a single geometric feature imaged and characterized.

## 4. Minor and cosmetic points

- **A-09:** the DC-flux background "in the absence of any current" is said to be small but is not shown or quantified; it matters most for the weakest images (40–68 %Rn).
- **B-01:** the square device does not switch "to the normal branch" at 3.7 mA. By the paper's own Rs and Rn it lands at about 30 %Rn and reaches only about 54 %Rn at 7 mA. How Rn was measured is not stated.
- **D-02:** the meander's lower Tc is attributed to Au-finger inverse proximity (supported by refs. 16 and 26) "and the current distribution" (not shown). The much longer lead-to-lead path, which removes the longitudinal-proximity enhancement (ref. 15), is not mentioned.
- **D-03:** the meander's lower switching current is presented as surprising "despite… larger device area", but its current flows in a meander strip much narrower than the square, so a lower switching current is expected.
- **E-05:** at 68 %Rn the reconstructed current is concentrated in lead-adjacent bands, not spread "relatively uniformly throughout the device" (Fig. 4l).
- **F-01:** refs. 15–16 are cited as neglecting spatial variation from lead and normal-metal proximity, yet that variation is their subject (in one dimension, with uniform current). The narrower statement, that no model treats the 2D current distribution together with proximity effects, is accurate.
- **F-02:** ref. 21 (Ti/TiN multilayers for kinetic inductance detectors) does not describe TESs as weak links.
- Reconstruction parameters missing: regularization strength σ and its choice, scan height, pixel size; no check that ∫j across a lead equals ITES; edge artifacts at low signal (Figs. S5g, S5h); the 2D-current assumption is not discussed for a 0.55 µm bilayer (A-03, ref. 30).
- No check that the field-coil excitation (86 µA; of order 10 µT at the coil centre on a single-turn assumption) leaves the field-sensitive TES state unchanged (A-02).
- One device per design, one scan per bias point; data on request only; no code statement.
- Fig. S7 caption labels rows "10%, 7%, 5%, and 0% Rn" for currents the main text gives as 45, 13, 5, 0 %Rn.
- S5 placeholder "Figs. and show the residuals"; S2 describes the vortex sample as both a "2 mm thick superconducting sample" and a "film"; Λ in Fig. S11 has no units; lock-in phase reference and field-coil rms/amplitude convention not stated.
- Typographical: "the its screening", "in in the zero-resistance", "indention", "molydenum". Refs. 1 and 2 duplicate one chapter; ref. 25 lacks volume and DOI (vol. 35, pp. 1–6 per Crossref).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- Ref. 15 (Sadleir 2010) and ref. 16 (Sadleir 2011): support in part. They are weak-link descriptions as cited, but they model the lead and normal-metal proximity effects that the paper says such descriptions neglect (F-01). Ref. 16 also supports the Au-finger contribution to the meander's lower Tc (D-02).
- Ref. 17 (Swetz 2012): supports the paper's description of earlier indirect inference (F-03, E-11).
- Ref. 21 (Vissers 2013): does not support; it is about Ti/TiN films for kinetic inductance detectors (F-02).
- Ref. 25 (Walker 2025): supports the ITES readout; minor bibliographic mismatch (no volume; pages 1–7 vs 1–6).
- Ref. 26 (Kaczmarek 2026, same group): supports the DR interpretation, Tc0, the 98.5 mK Tc, lead and bank proximity structure and finger proximitization. It is not independent of this paper.
- Ref. 29 (Clement 2019) supports the reconstruction framework. Ref. 30 (Ferguson 2023) supports it in part: its stated condition for treating current as 2D (film thinner than the pickup loop and height by over an order of magnitude) is not clearly met here.
- Not read: refs. 31–35 (dissipation mechanisms, London theory) and background references; their records were checked where they had identifiers.

## 7. Methods

- DR imaging (Topic 1): sound at field-coil resolution with sensible internal controls; scan height and probe back-action not addressed.
- Current reconstruction (Topic 2): well documented with raw data and residuals; σ, height, current-conservation check and 2D assumption missing.
- Transport and bias points (Topic 3): %Rn labels recompute correctly; Rn determination, Tc criteria and uncertainties missing.
- Device temperature (Topic 4): the main gap; self-heating under bias not considered.
- Lock-in AC images (Topic 5): sign changes explained; phase reference not stated.
- London modelling (Topic 6): adequate for a qualitative claim; Λ without units.
- Replication and availability (Topic 7): one device per design; data on request.
- Consistency (Topic 8): caption and placeholder errors, cosmetic.

## 8. What would settle the open questions

1. DR and current images at a fixed bias point for two or more bath temperatures (or matched Joule power, different current), compared with zero-bias DR at the inferred device temperature (settles F-05). **Smallest set for the Major findings, together with item 2.**
2. α, β or transition width measured on the imaged devices and related to the imaged structure; or two devices differing only in lead placement or finger width (settles F-07).
3. ITES and a DC-flux image with the field coil off and on at an in-transition bias (probe back-action, A-02, B-08, D-08).
4. Reconstruction parameters (σ and its selection, scan height, pixel size), a σ scan, and ∫j across a lead compared with ITES (A-03).
5. A zero-current DC-flux image of each device (A-09).
6. A statement of how Rn was measured and an I–V curve reaching the normal branch (B-01).
7. A second device of each design, or a repeat after thermal cycling (F-04, F-07 generality).
8. Corrected captions (Fig. S7), placeholder (S5) and references (1/2, 21, 25).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: SSM directly images local superconductivity and transport current in two MoAu TES designs | established |
| A-02: DR identifies superconducting regions in devices biased in the transition | established |
| A-03: Oersted-field flux used to reconstruct the current distribution | established |
| E-09: MoAu bilayer proximitizes 10 µm Au traces enough to carry screening currents | established |
| F-04: bias-dependent current reconfigurations track changes in superconducting regions | established |
| F-05: those changes are current-induced at fixed bath temperature | established in part |
| F-07: importance of mesoscale variation for TES physics, operation and design | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SSM images local SC properties and transport current in two TES designs | 2 | Supported | none | High |
| A-02 | DR identifies superconducting regions under bias | 2 | Supported | none | Medium |
| A-03 | Current distribution reconstructed from Oersted flux | 2 | Supported | none | Medium |
| A-04 | Images are time averages of current and DR | 1 | Supported | none | High |
| A-05 | 46 nm Mo, 507 nm Au bilayer fabrication | 1 | Supported | none | High |
| A-06 | Square Tc ∼ 98.5 mK | 1 | Supported | none | Medium |
| A-07 | Intrinsic Tc0 ∼ 92.8 mK | 1 | Supported | none | Medium |
| A-08 | PSF from a vortex image, multi-Gaussian fit | 1 | Supported | none | Medium |
| A-09 | DC-flux background small | 1 | Unsupported | Minor | Medium |
| B-01 | Switch to "normal branch" at 3.7 mA, return at 1.3 mA | 1 | Partially Supported | Minor | High |
| B-02 | Hysteresis from membrane thermal decoupling | 1 | Supported | none | Medium |
| B-03 | Square bias points 5, 13, 45 %Rn | 1 | Supported | none | High |
| B-04 | Superconducting throughout at 0 %Rn | 1 | Supported | none | High |
| B-05 | DR concentrated near leads in the transition | 1 | Supported | none | High |
| B-06 | DR near leads at 45 %Rn exceeds bare-lead DR | 2 | Supported | none | High |
| B-07 | Structure from competing direct and inverse proximity | 2 | Supported | none | Medium |
| B-08 | Apparent continuous SC path with finite R at 5 %Rn | 2 | Supported | none | High |
| B-09 | Dissipation via flux flow or sub-resolution normal region | 1 | Supported | none | Medium |
| C-01 | Flux and |j| scale with ITES | 1 | Supported | none | High |
| C-02 | Current enters/exits at upper/lower right contacts | 1 | Supported | none | High |
| C-03 | 0 %Rn current along right edge | 2 | Supported | none | High |
| C-04 | Self-screening; London model reproduces qualitatively | 2 | Supported | none | Medium |
| C-05 | Current spreads, more uniform with %Rn | 2 | Supported | none | High |
| C-06 | AC current follows hourglass regions | 2 | Supported | none | Medium |
| C-07 | Proximity widens leads, shrinking normal region at 45 %Rn | 2 | Supported | none | Medium |
| D-01 | Meander Tc ∼ 78.5 mK | 1 | Supported | none | Medium |
| D-02 | Lower Tc from finger inverse proximity and current distribution | 2 | Partially Supported | Minor | Medium |
| D-03 | Lower Ic than square despite larger area | 1 | Partially Supported | Minor | Medium |
| D-04 | Meander bias points 11, 40, 68 %Rn | 1 | Supported | none | High |
| D-05 | Uniform DR along meander, faint in fingers at 0 %Rn | 2 | Supported | none | Medium |
| D-06 | Continuous path at 11 %Rn, weaker at 40 %Rn | 1 | Supported | none | High |
| D-07 | At 68 %Rn DR only near leads | 1 | Supported | none | High |
| D-08 | Finite R with apparently continuous path (11, 40 %Rn) | 2 | Supported | none | Medium |
| E-01 | 0 %Rn current confined to meander | 1 | Supported | none | High |
| E-02 | AC current crosses bottom Au finger diagonally | 2 | Supported | none | Medium |
| E-03 | 11 %Rn current follows meander | 2 | Supported | none | Medium |
| E-04 | 40 %Rn current split; AC prefers meander | 2 | Supported | none | Medium |
| E-05 | 68 %Rn current spreads relatively uniformly | 1 | Partially Supported | Minor | High |
| E-06 | Lead-adjacent bilayer stays SC, shortening normal region | 2 | Supported | none | Medium |
| E-07 | DR in Au fingers at 20 mK = proximity-induced SC | 2 | Supported | none | Medium |
| E-08 | Right-edge current at 20 mK; self-screening | 2 | Supported | none | Medium |
| E-09 | 10 µm Au traces proximitized to carry screening currents | 2 | Supported | none | Medium |
| E-10 | Indentation near central finger from bank inverse proximity | 1 | Supported | none | Medium |
| E-11 | Zero-resistance redistribution invisible to transport | 1 | Supported | none | Medium |
| F-01 | Existing models largely neglect spatial variations | 1 | Partially Supported | Minor | High |
| F-02 | Ref. 21 as weak-link TES description | 1 | Unsupported | Minor | High |
| F-03 | Swetz et al. inferred current distribution indirectly | 1 | Supported | none | High |
| F-04 | Current reconfigurations track SC regions | 2 | Supported | none | Medium |
| F-05 | Changes are current-induced at fixed bath temperature | 2 | Partially Supported | Major | Medium |
| F-06 | Current shaped by self-screening and proximity-structured regions | 2 | Supported | none | Medium |
| F-07 | Importance for TES physics, operation and design | 2 | Partially Supported | Major | Medium |

Totals: 42 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate (51 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sadleir et al., PRL 104, 047003 (2010), arXiv:0910.2451 | full_text | confirmed |
| C-002 | Sadleir et al., PRB 84, 184502 (2011), arXiv:1108.4632 | full_text | confirmed |
| C-003 | Swetz et al., APL 101, 242603 (2012), arXiv:1212.3537 | full_text | confirmed |
| C-004 | Vissers et al., APL 102, 232603 (2013), doi:10.1063/1.4804286 (read as arXiv:1209.4853) | full_text | confirmed |
| C-005 | Kaczmarek et al., arXiv:2602.19399 (2026) | full_text | confirmed |
| C-006 | Walker et al., IEEE TAS 35 (2025), arXiv:2410.01940 | full_text | confirmed |
| C-007 | Ferguson et al., Nat. Mater. 22, 1100 (2023), arXiv:2112.13122 | full_text | confirmed |
| C-008 | Clement, Sethna, Nowack, arXiv:1910.12929 | full_text | confirmed |

Statuses are final after Phase 7; see `citations.json`.

## Appendix C: Limits of this review

- Read from the PDF and rendered page images; values read from plots (ITES in Figs. 1b, 3b) carry a reading uncertainty of about ±0.01 mA. No raw data were available.
- Joule-power and field-coil estimates are the reviewer's calculations from the paper's numbers; the field estimate assumes a single-turn coil, which the paper does not state.
- Arxiv preprint versions of refs. 15, 16, 17, 21, 25, 29 and 30 were read rather than the journal versions. Journal pages were not reachable.
- Refs. 31–35 and background references were not read; refs. 28 (Irwin 1995) and 6 could not be opened (publisher access refused). No statement in this review relies on them.
- Ref. 26 is by the same group and very likely on the same devices; it supports interpretations but is not independent.
- Phase 7 was not run in a fresh context: no sub-agent tool was available, so one agent ran all phases.
