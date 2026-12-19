# Review of "Disentangling geometric contributions to critical current oscillations in ring-shaped Josephson junction arrays"

| | |
|---|---|
| Paper | arXiv:2612.10985, version v1 |
| Notices on the paper | none found on the arXiv abstract page (no correction, withdrawal or retraction; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: [27] (C-006, abstract only; E-08 rests on it) and Ref. [4] (C-008, record only; the volume number in the minor points) remain unverified. The theory sources [15] to [17] were opened in full text; [14], [18] and two further sources (Elion et al., Tinkham et al.) at abstract level (Appendix B). No Critical severity or Contradicted verdict depends on an unverified source. Phase 7 was done in a fresh context (07_verification.md); its corrections are logged there.

## 1. Summary

The paper measures Nb-island Josephson junction arrays with a central hole on 10 nm BST (topological insulator) and on 110 nm Au films, in nine devices of different size (R = 10 rings; M = 16 to 50), and interprets the low-field oscillations of the critical current as vortices entering the hole, with a period set by an "effective" area: concentric-ring area plus a flux-focusing area (Eq. 1). It reports no topological signal. The device data are shown in detail, the three-regime description of Ic(B) is clear, the measured period is 1.7 to 2.9 times smaller than the hole-area prediction (0.44 against 1.29 G for the 40/20 device), and the high-field lattice scale B0 = 51.7 mT checks out for one device. The quantitative explanation does not hold up as written. Eq. (1) gives periods 1.2 to 1.8 times smaller than the authors' own simulations of the same geometries (Suppl. Figs. S1, S10, S11b); the periods printed in Fig. 3c and in Suppl. Fig. S7 disagree for three devices; and because the number of rings is fixed, hole, ring and array areas change together, so the data cannot separate the paper's model from a simple area offset or from the outer array area. The flux-focusing term follows from a geometry drawn to scale (Suppl. Fig. S5) but its per-device inputs are not tabulated. The stated beta_L > 1 is inconsistent with the paper's own inductance and currents. The null result for topological signals is stated without a defined signature or sensitivity, and the TI and Au devices differ in temperature, thickness and Ic.

**In plain language.** The authors built small grids of superconducting islands with a hole in the middle and watched how the current the grid can carry wobbles as a magnetic field is turned up. They explain the speed of the wobbles with a size that is larger than the hole, and they found no sign of the exotic effect they were looking for. The wobbles are real and the size of the effect is clearly not the hole's size, but their formula for the larger size does not match their own computer simulations, and their device series cannot tell their formula from simpler ones. Their statement that nothing exotic was seen is not backed by a statement of how big a signal they could have seen.

## 2. What the paper establishes

- The devices were made and imaged (A-03, A-05) and measured at stated temperatures (A-04); the supplement shows SEM images and low-field data for nine devices and a tenth in Fig. S11.
- For the Au 40/20 device the oscillation period is about 0.44 G, 2.9 times smaller than the hole area predicts (C-01); the lattice scale B0 = Phi0/a^2 = 51.7 mT is confirmed by Ic features at f = -1 and -2 to about 4% (D-01, one Au device).
- Over the series the period falls below the hole-area prediction for every device and decreases more slowly than M^-2 (about M^-1.4 over M = 20 to 50); the period of the 40/20 and 54/34 devices is the same on TI and Au films (Suppl. Fig. S7c, h; f, i), pointing to an area origin (C-06, strongest reading).
- In the simulations, hole-vortex oscillations give way to plaquette-populated states at larger f (B-03), the count of usable oscillations is about 4 of 8 for N = 6, M = 3 (B-02), and the period scales as M^-2 for large arrays with R = 5 (B-04); the regular ripple of a 66/46 device continues for about 50 periods (A-07, Suppl. Fig. S11a), with a simulated ripple of the same form (C-07).
- Au devices show multi-step switching in the intermediate-field regime (Fig. 4a, c) and TI devices a single sharp edge (Fig. 4b, d) (D-07, strongest reading; D-03).
- Larger beta_L flattens the simulated Ic(f) envelope (D-04).
- Methods done well: the supplement derives its model step by step and shows all device data it uses; the simulation code is public (Ref. [20]); B0 and the 1.29 G prediction recompute; the flux-focusing area is derived from a geometry drawn to scale.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The ring-sum area model (Eq. 1) is not supported by the paper's own simulations (C-02, C-04)

Eq. (1) takes the array as concentric rings in parallel and predicts a period of 1/N_eff^2 (in f). The paper's own simulations of the same geometries, which contain all rings and no flux focusing, give larger periods: in Suppl. Fig. S1 (R = 5, N = M + 10) by factors of 1.8, 1.7, 1.5, 1.4, 1.3 at M = 12, 15, 22, 27, 37; in Suppl. Fig. S10 (N = 40, M = 20) the envelope ripple near f = 0 has a spacing of 0.00198 +-0.0001 against 0.00116 from Eq. (1) (factor 1.7); in Suppl. Fig. S11b (N = 66, M = 46) 0.00042 against 0.000317 (factor 1.3). The factors stay between 1.15 and 1.8 whether rings are counted by islands, by junctions or from M. (Calculations by the reviewer from values read off the figures, with reading uncertainties, in 07_verification.md.) The stated N_eff = 29.63 is also not reproduced from rings of 22 to 40 islands (29.36). The one-device agreement quoted in Sec. V (0.44 against 0.42 G, 5%, no uncertainties) uses Eq. (1) and a flux-focusing area A_ff of about 14.7 um^2 implied by the 'theory' point; with the simulated ring term (20 um^2) instead of Eq. (1) the same A_ff gives 0.59 G, 34% above the measurement. A_ff itself follows from a geometry drawn to scale in Suppl. Fig. S5 (20 um^2 for the 54/34 drawing against 24 um^2 implied, C-03, Minor), but the lead dimensions, the angle and a check against the COMSOL map are not given per device. What would resolve it: evaluate Eq. (1) for the simulated devices and report the periods side by side; tabulate L, W, alpha and A_ff for each device; add a closed-hole or hole-less control array.

#### I-2: The periods plotted in Fig. 3c and printed in Suppl. Fig. S7 disagree (C-05)

For M = 18, S7b prints 0.46 G where Fig. 3c has 0.60 and 0.30 G (theory 0.48; the 0.60 point is 25% above theory and is not called an outlier); for M = 24, S7d prints 0.42 G, Fig. 3c 0.30 G; for M = 50, S7g is said to have no oscillations, Fig. 3c has a point at 0.12 G; the M = 16 device (0.36 G) is not plotted and the M = 46 device has no stated period. Using the S7 values the M = 24 device lies 27% above theory. Within Fig. 3c itself, theory and measurement agree within 11% for M = 20 to 50. What would resolve it: one table of all devices with N, M, film, temperature, period and uncertainty, and the theory value.

#### I-3: The series cannot discriminate the paper's area attribution (C-06, C-08)

Because every device has R = 10 (N = M + 20), hole, ring and outer array areas move together over M = 16 to 50. A one-parameter offset form Phi0/(a^2 (M + c)^2) with c = 16.7 reproduces the measured values of Fig. 3c (M = 20 to 50) to 7.8% rms, the paper's own model to 8.5%; with c = 15.7 it reproduces the paper's theory column to 4.3%. The outer area Phi0/(N a)^2, with no parameter, gives measured/prediction ratios of 1.07, 1.08, 1.02, 1.15 for M = 30, 34, 46, 50. The data therefore show an area clearly larger than the hole's (1.7 to 2.9 times), not which area it is. The intermediate-field regime carries no area assignment ("does not match any particular area"), so the abstract's "attribute them to the different geometric areas" holds for two of three regimes: the high-field peaks follow the lattice area (one device), the low-field period an area larger than the hole whose identity is not established. What would resolve it: devices with M varied at fixed N and N at fixed M.

#### I-4: The stated beta_L > 1 is inconsistent with the paper's inductance and measured currents (D-08)

Suppl. Sec. I gives L = 1.9 pH but no beta_L; beta_L > 1 needs 173 uA per junction, against 29 to 37 uA for the Au 40/20 device (580 uA over 20 open rows) and 4 to 5 uA for the 66/46 device of Fig. S11 (62 uA); reaching beta_L > 1 would need 5 to 40 times more current or inductance than the paper states. The paper's numbers give beta_L of about 0.03 to 0.2 (D-05), and the explanation of the missing kink in Fig. S11 and of the plateau in terms of a large beta_L needs another source of inductance or another explanation. The inductance formula in Suppl. Sec. I also differs from the thin circular-loop result (0.32 pH for the same radii by the textbook formula as recalled, 0.37 pH by the reviewer's numerical Neumann integral; Ref. [S6] was not opened), which would lower beta_L further. What would resolve it: per-junction Ic and the inductance used.

#### I-5: The null result on topological signals has no defined signature or sensitivity (E-01)

No expected 4 Phi0 modulation (period in Gauss, amplitude) is given for the TI devices; the TI traces show at most a few resolved periods (Suppl. Fig. S7); the paper says in Sec. VII that plaquette vortices hamper detection of long-period signals and that its analysis focuses on geometry, but the abstract states the null result without that caveat; the simulations contain no topological effects; the TI devices were measured at 30 mK with Ic of about 1 uA and the Au devices at 0.5-1 K with about 580 uA on a film 11 times thicker, so Au is not a like-for-like control. The data therefore show that no signal was identified, not that none could have been seen. The authors' earlier work [18] reached the same non-observation. What would resolve it: the expected signature for each TI geometry and an upper limit from the data.

#### I-6: The "framework" for complex-shaped arrays is tested only on square rings (E-02)

The regime classification (low, intermediate and high field) and the data set are useful; the quantitative framework is unvalidated (I-1, I-2, I-3) and only square arrays with a central hole were made. What would resolve it: applying the model, with inputs fixed in advance, to an array of another shape or hole position.

## 4. Minor and cosmetic points

- A-06: the supplement shows devices without oscillations (S7g) and with different shapes; "representative for all" is too strong; the number of devices measured is not stated.
- A-07: the abstract of Ref. [18] does not address flake size; the statement rests on the paper's account of its earlier work.
- B-01: M means removed islands in Fig. 1 and hole plaquettes in the simulations of Fig. 2 (4/5 and 2/3 values; N - M odd); the hole-area formula (a M)^2 neglects the extra lattice spacing ((M + 1) a)^2 (1.17 G rather than 1.29 G for M = 20).
- C-03: the flux-focusing area follows from a geometry drawn to scale (Suppl. Fig. S5) but the per-device inputs are not tabulated and the formula is not checked against the COMSOL map (Minor after the Phase 7 defence pass).
- C-07: Fig. 3b overlays the simulation after an x-axis rescaling that the caption and text state without its factor; by the reviewer's reading of Fig. S10 the unrescaled simulation gives 1.02 +-0.05 G against 0.44 G measured (factor about 2.3; for the 66/46 device 1.7), and the depths are of the same order but not compared (Minor after the defence pass: the rescaling is stated, and its meaning is the paper's result).
- D-01, D-02: the fractional-filling peaks are not visible in the Fig. 3a map as printed (only f = -1, -2 are), and the high-field statement for "our devices" rests on one Au device.
- D-05, D-06, D-07: the Au beta_L is about 0.1-0.2, not "significant" to the degree needed; the "rings no longer contribute" idea is a hypothesis; "showed how the appearance of vortices ... leads to multiple switching transitions" outruns the body's "we suspect".
- E-03, E-04: "benchmark" and "crucial" are asserted; there is no data availability statement.
- E-05: Ref. [17] predicts an "8π periodicity in the differential resistance" of a JJ array in flux flow, without saying what it is a period of (if the flux phase, 4 x 2π matches the 4 Phi0 factor); it has no statement about Ic oscillations around a ring hole.
- E-08: the abstract of Ref. [27] mentions neither a plateau nor screening; the full text was not reached.
- Ref. [16] is printed as "arXiv:2025.06334v2", which does not exist; arXiv:2505.06334 is the matching record. Ref. [4] is printed as Physics Reports 335 but the record is volume 355 (record check only, C-008). The experimental observation of the vortex Aharonov-Casher effect (Elion et al., 1993, C-007, abstract read) is not cited next to Ref. [14].
- Suppl. Eqs. S8-S15 have garbled symbols ("the period of this ring is f/N^2", Eq. S15); the digitiser is named NI PCI-5992 in the text and PXI 5922 in the supplement; the legends of Fig. 2b, c list n_hole beyond M^2.

## 5. Concerns raised at intake

Not applicable: a standard review; the intake question was not asked because the run was automated.

## 6. References

- Supports: [15] (C-001, full text), [14] (C-005, abstract level), [18] (C-004, abstract level).
- Supports in part: [16] (C-003, full text; e/4 charge in 3D TI vortex systems; the identifier is misprinted), [17] (C-002, full text; e/4 and an 8π periodicity in dV/dI of a JJ array in flux flow, variable not stated; no Ic-period or 4Φ0 statement).
- Could not access: [27] (C-006, abstract only; no mention of a plateau or screening).
- Not opened: [20] (simulation code), [19], [S6] and the background references, whose records were checked, not their content.

## 7. Methods

- Measurement chain described in detail; Ic criterion, field calibration and period uncertainties missing; the zero-field offset is about 2 to 4 periods (Topic 1).
- Au arrays are a good control for plaquette physics but not for a topological signal; the series varies N and M together (Topic 2).
- The RCSJ simulations are consistent and the code is public; their comparison with experiment uses a stated but unquantified rescaling, about 2.3 by the reviewer's reading (Topic 3).
- The effective-area model disagrees with the full simulation; the flux-focusing area is drawn to scale but not tabulated or checked (Topic 4).
- No uncertainties or selection rule (Topic 5); numbers mostly recompute (Topic 6); the supplement is detailed but there is no data statement (Topic 7); the null result lacks a sensitivity estimate (Topic 8).

## 8. What would settle the open questions

Smallest set for the Major findings, most decisive first:
1. Devices with M varied at fixed N and N at fixed M, with extracted periods and uncertainties (I-3, I-1).
2. The unrescaled simulation of each measured device next to the data, with the rescaling factor and modulation depth, and Eq. (1) evaluated for the simulated geometries (I-1).
3. The lead dimensions, angle and A_ff for each device, checked against the COMSOL map (I-1).
4. One table of all devices with periods and uncertainties, reconciling Fig. 3c with Suppl. Fig. S7 (I-2).
5. Per-junction Ic and the inductance used, with beta_L (I-4).
6. The expected 4 Phi0 signature for the TI geometries with an upper limit from the data, and TI and Au measured at the same temperature where Ic allows (I-5).
7. A different array shape or hole position as a test of the framework (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: "we find a good correspondence between the experimental and theoretical oscillation periods, where for the latter we find 0.42 Gauss." | established in part |
| C-05: "The extracted experimental oscillation period matches well with the theoretically predicted period for all devices except for the outlier…" | established in part |
| C-06: "We find that the oscillation period does not directly scale with the hole size, but it rather requires the concept of an effective hole size…" | established in part |
| C-08: "We carefully investigate oscillations in different magnetic field regimes and attribute them to the different geometric areas of our samples." | established in part |
| E-01: "While the devices do not show signs of any topological signals" | established in part |
| E-02: "the results provide a framework for the analysis of complex-shaped Josephson junction array devices." | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ring-shaped Josephson junction arrays can be used as… | 2 | Partially Supported | Minor | Medium |
| A-02 | we demonstrated how vortices occupying the central hole… | 1 | Supported | none | Medium |
| A-07 | The device fabrication with topological flakes hampered the… | 1 | Supported | none | Medium |
| A-03 | we fabricate Josephson junction arrays of different sizes… | 1 | Supported | none | High |
| A-04 | For TI-based devices the measurements were performed at… | 1 | Supported | none | High |
| A-05 | In our devices, we kept the number of… | 1 | Supported | none | High |
| A-06 | we choose to focus on a single device… | 2 | Partially Supported | Minor | Medium |
| B-01 | Hence, if for f = 1 all plaquettes… | 1 | Partially Supported | Minor | Medium |
| B-02 | the black curve shows that one might expect… | 2 | Supported | none | Medium |
| B-03 | We observe a crossover between oscillations due to… | 2 | Supported | none | Medium |
| B-04 | the oscillation period only scales with the inverse… | 2 | Supported | none | Medium |
| C-01 | the periodicity of the oscillations, ∆B = 0.44… | 2 | Supported | none | Medium |
| C-02 | This effective area can be described by treating… | 2 | Contradicted | Major | Medium |
| C-03 | The first term denotes flux focusing effects that… | 2 | Partially Supported | Minor | Medium |
| C-04 | we find a good correspondence between the experimental… | 2 | Partially Supported | Major | Medium |
| C-05 | The extracted experimental oscillation period matches well with… | 2 | Partially Supported | Major | Medium |
| C-06 | We find that the oscillation period does not… | 2 | Partially Supported | Major | Medium |
| C-07 | the periodicity observed in the low-field regime can… | 2 | Partially Supported | Minor | Medium |
| C-08 | We carefully investigate oscillations in different magnetic field… | 2 | Partially Supported | Major | Medium |
| D-01 | The critical current decreases as a function of… | 1 | Partially Supported | Minor | Medium |
| D-02 | This physics remains unchanged for our devices. | 2 | Partially Supported | Minor | High |
| D-03 | Once vortices enter the array itself the periodicity… | 1 | Supported | none | Medium |
| D-04 | The plateau can arise when arrays have a… | 2 | Supported | none | Medium |
| D-05 | If we consider the Au devices with their… | 2 | Partially Supported | Minor | Medium |
| D-06 | We therefore think that within this regime, there… | 2 | Unsupported | Minor | Medium |
| D-07 | in the intermediate field regime we showed how… | 2 | Partially Supported | Minor | Medium |
| D-08 | A value of βL > 1 is also… | 2 | Contradicted | Major | Medium |
| E-01 | While the devices do not show signs of… | 2 | Partially Supported | Major | Medium |
| E-02 | the results provide a framework for the analysis… | 2 | Partially Supported | Major | Medium |
| E-03 | The present work hereby forms a benchmark for… | 2 | Unsupported | Minor | Medium |
| E-04 | These findings are crucial to understand the applicability… | 2 | Unsupported | Minor | Medium |
| E-05 | which leads to an oscillation period of 4Φ0… | 2 | Partially Supported | Minor | Medium |
| E-06 | Such experiments were firstly introduced for Corbino-disk geometries… | 1 | Supported | none | Medium |
| E-07 | the framework of axion electrodynamics was employed to… | 2 | Supported | none | High |
| E-08 | a plateau-like feature has been observed before in… | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. S. Nogueira, Z. Nussinov, J. van den Brink, Josephson Currents Induced by the Witten Effect, Phys. Rev. Lett. 117, 16 | full_text | confirmed |
| C-002 | F. S. Nogueira, Z. Nussinov, J. van den Brink, Fractional Angular Momentum at Topological Insulator Interfaces, Phys. Re | full_text | corrected |
| C-003 | S. R. de Wit, E. Duman, A. M. Bozkurt, A. Brinkman, I. Adagideli, Manipulating the topological spin of Majoranas, arXiv: | full_text | confirmed |
| C-004 | J. M. Brevoord et al., Phase interference for probing topological fractional charge in a BiSbTeSe2-based Josephson junct | abstract | corrected |
| C-005 | B. J. van Wees, Aharonov-Bohm-type effect for vortices in Josephson-junction arrays, Phys. Rev. Lett. 65, 255 (1990) | abstract | confirmed |
| C-006 | L. Kasaei et al., Reduced Critical Current Spread in Planar MgB2 Josephson Junction Array Made by Focused Helium Ion Bea | abstract | unverified |
| C-007 | Elion et al., Observation of the Aharonov-Casher effect for vortices in Josephson-junction arrays, Phys. Rev. Lett. 71,  | abstract | corrected |
| C-008 | R. Fazio, H. van der Zant, Quantum phase transitions and vortex dynamics in superconducting networks, Physics Reports 35 | metadata | unverified |
| C-009 | M. Tinkham, D. W. Abraham, C. J. Lobb, Periodic flux dependence of the resistive transition in two-dimensional supercond | abstract | confirmed |

## Appendix C: Limits of this review

- Not opened: the full text of [18], [14] (abstracts only), [27] (abstract only, paywalled); the full text and content of [19], [20], [S6] and the background references.
- Values read off plots (Figs. 2, 3, S1, S7, S10, S11) carry reading uncertainties of about +-0.01 G for periods in Fig. 3c, +-0.0001 (5%) for the S10 ripple spacing, +-0.00002 for the S11b ripple spacing, +-0.02 in the prefactor of the S1 dots (the fit line: 0.892); the calculations that rest on them (C-02, C-03, C-06, C-07, D-08) are stated with those ranges and are set out in 07_verification.md.
- Raw measurement data, the simulation inputs, the per-device lead dimensions and the rescaling factor of Fig. 3b were not available; the normalisation of the Ic axes of Figs. S10 and S11b is assumed to be that of Fig. 2.
- The effective-area derivation (Suppl. Sec. D) was checked by recomputation and by comparison with the paper's simulations, not by a new simulation.
- The review judges the paper's evidence; it does not re-simulate the arrays.
