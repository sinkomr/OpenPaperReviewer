# Review of "Substrate-controlled nucleation and growth kinetics in ultrathin Bi2Te3 films"

| | |
|---|---|
| Paper | arXiv:2603.17868v1 |
| Notices on the paper | none found (arXiv abstract page, checked 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Bi2Te3 by pulsed laser deposition on mica, BaF2, SrTiO3 and amorphous Si3N4 and links substrate properties to nucleation, defects and transport. The morphology survey stands: the films grown with one recipe differ clearly in thickness, coverage and surface structure, the 50-pulse films are c-axis oriented, all four are degenerately n-type, and the two films measured show weak anti-localization. The explanations do not stand as written. The central one, that substrate roughness rather than lattice match governs terrace growth, rests on bare-substrate roughness data that are referred to but not included, and on four substrates that differ in many ways at once. Early Te depletion has no composition measurement, surface-state transport is not separated from bulk, and several numbers in the text, Table 1 and Fig. 5b do not agree with the paper's other values; the prefactor in Fig. 6b depends on a fit window that is not stated.

**In plain language.** The authors made very thin films of a material on four different surfaces and the films clearly came out differently. The paper says why, mainly that rougher surfaces give worse films, but it never shows how rough the bare surfaces were or changes only the roughness. Some stated numbers also disagree with the paper's own tables and graphs.

## 2. What the paper establishes

- 50-pulse films on all four substrates show Bi2Te3 Raman modes and c-axis XRD reflections (A-07); the 10-pulse SrTiO3 film does not show the crystalline Raman signature (A-05).
- Per pulse, SrTiO3 accumulates much more material than mica, and grows faster vertically at first (B-01, C-08, SI Table 2). At higher pulse numbers the rates of mica, SrTiO3 and Si3N4 converge (C-10).
- 50-pulse mica has flat terraces with quintuple-layer steps and 98 % coverage; BaF2 and Si3N4 films are rougher and more porous (B-03, B-07, B-08).
- With a common plume, the one-pulse difference between mica and SrTiO3 is a substrate effect (C-03).
- All films are n-type with 4e19 to 1.5e20 cm-3 and are bulk-conducting; Table 2 is internally consistent (D-01, D-02, D-04).
- Mica and SrTiO3 films show clear WAL cusps and phase coherence; the fitted lφ values reproduce in an independent refit, and their temperature dependence is consistent with two-dimensional interference (E-01, E-02, E-09).

Done well: a common growth recipe across four substrates with a pulse series; a compact table of thickness, coverage and roughness for twelve films; magnetoresistance at nine temperatures with low noise.

## 3. Main problems

### 3.1 Critical

#### I-1: Roughness is not shown to control the growth (B-10, B-11, F-02)

No bare-substrate AFM image or roughness value appears in the paper or its Supporting Information, although Sec. 3.1.4 says supplementary measurements show them. All roughness values given are of films. Mica, BaF2, SrTiO3 and Si3N4 differ at once in chemistry, polarity, symmetry, preparation and mismatch, so the split into two smooth and two rough substrates is also a split in all of these. The text describes BaF2 as step-terraced like SrTiO3, with added particulates. What survives is that near lattice match (BaF2) did not by itself give a terraced film. To resolve: publish the bare-substrate scans, and vary roughness on one material.

#### I-2: Early Te depletion rests on a band that may be the substrate's (A-06, F-01)

The evidence is the broad band near 80 cm-1 in the 10-pulse film on SrTiO3. The same band is present at 25 pulses and gone at 50, which is what a substrate signal does under a thickening absorber. No bare-SrTiO3 spectrum and no composition measurement are shown. SrTiO3 is a strongly scattering Raman substrate [C-010, measured above 100 cm-1]; bare SrTiO3 also has a second-order peak at about this position (near 90 cm-1 at 1.7 GPa, shifting down at lower pressure) [C-020], sharper than the band here. Disorder without any composition change is a further explanation, consistent with the absence of film XRD peaks at 10 pulses. The body text hedges ("may arise") and cites [10], not opened, for the Te-poor reading; the abstract does not hedge. To resolve: a bare-substrate spectrum and XPS or RBS.

![Raman spectra on SrTiO3 at 10, 25 and 50 pulses](figures/fig1_srtio3_raman.png)

*Look at the broad hump near 80 cm-1 in the lower two traces (10 and 25 pulses). From Fig. 1 of Brzozowski et al., arXiv:2603.17868v1; cropped to the SrTiO3 panel.*

#### I-3: Surface-state transport is not demonstrated (E-07, F-03)

WAL is expected from bulk states with strong spin-orbit coupling as well as from surface states, as the introduction itself says. There is no gate, tilted-field, quantum-oscillation or thickness test. The only input, α, depends on the fit window (I-4). So neither the conclusion's suggestion that "surface-state contributions remain observable up to 50 K" nor the abstract's "strengthening topological surface transport" is shown. The films are bulk-conducting, as the paper states. To resolve: dual-gate and tilted-field magnetotransport.

### 3.2 Major

#### I-4: α depends on an unstated fit window (E-04)

A refit of the curves in Fig. 6a with the paper's ρ and thickness reproduces lφ but gives α = -0.63 to -0.70 over ±1 T. A hand check at 5 K and 1 T: measured ΔG = -1.64e-5 S, while α = -0.89 and lφ = 88 nm predict -2.19e-5 S. HLN is a low-field form, and narrower windows give values nearer -1 (-0.75 to -0.93 over ±0.3 T up to 30 K), but they scatter and become unstable, and no one window tried gives Fig. 6b. What survives is that |α| is of order one. This assumes the 5 K resistivity at all temperatures. To resolve: state the window and show the fits.

#### I-5: The nucleation comparison does not show what is drawn from it (C-05, C-06)

- The paper normalises to 30 % coverage to compare substrates. After that step SrTiO3 (5e11) is not higher than mica (7e11 printed, 5.3e11 from the inputs). Only the raw count after one pulse is higher on SrTiO3.
- The MBE, MOVPE and CVE ranges come from a benchmark for transition-metal dichalcogenides (as in the review [C-003]; the 2020 paper itself was not read). Sec. 3.2 names that material class and says the values exceed most vdW ranges; the conclusion drops both points. In Fig. 5a the mica point lies above the vdW MBE range.

To resolve: island density against coverage, and a Bi2Te3 benchmark.

#### I-6: The higher uptake is not tied to surface energy (C-07)

SrTiO3 does collect more material, but no surface energy is measured or cited; the phrase appears only in the abstract. The body (Sec. 3.2) offers instead charged, chemically active SrTiO3 terminations, also untested. The substrate effect itself stands (C-03).

#### I-7: Defect identity and carrier-density mechanism (D-03, D-11)

Donor doping is implied by n-type degenerate transport. Naming Te vacancies from Te deficiency runs against Bi2Te3 defect chemistry: Te-poor growth favours Bi_Te acceptors (p-type) and Te-rich growth Te_Bi donors [C-001], also stated in the paper's reference [31] [C-002]. V_Te donors under non-equilibrium PLD are not excluded, but nothing measures them. The density on SrTiO3 exceeds those on BaF2 and Si3N4 by 30-50 % and that on mica 3.5 times (single films, no uncertainty), and no link to nucleation is measured. To resolve: composition of the 50-pulse films and replicates.

#### I-8: Mobility against structure (D-09, D-10)

The smoothest film has the highest mobility and the porous Si3N4 film the lowest; the two in between differ by 23 % with no uncertainty, and thickness varies twofold. Grain boundaries are not shown to dominate: by the paper's own grain sizes, Si3N4 (100-200 nm) has 7.5 times lower mobility than SrTiO3 (50-80 nm).

#### I-9: Scope of the morphology statements (A-08, B-09)

Phase purity is shown for 50-pulse films only; 10-pulse films show no XRD film peaks. The paper notes the 10-pulse SrTiO3 deviation, but the abstract and conclusion state phase purity without that limit. "Continuous terraces" fits mica; the SrTiO3 film shows small stacked mounds (Fig. 3c,g).

## 4. Minor and cosmetic points

- A-02: the A1g(2) mode is at about 135.4 cm-1 at 50 pulses in Fig. 1, not 133; only the 10-pulse shift is resolved.
- A-03: phonon confinement is asserted without excluding alternatives.
- A-04: the Eg/A1g trend reverses for SrTiO3 between 25 and 50 pulses.
- A-01, A-09: Raman does not measure stoichiometry.
- B-02: SI AFM cannot confirm thickness (no step edges).
- B-04, B-05, B-06: in-plane coalescence and layer-by-layer growth are inferred.
- C-02: 10 and 1.5 formula units per nm2 after one pulse are AFM estimates without tip correction or uncertainty; the contrast between substrates is independently seen at 10 pulses (36 against 5).
- C-01, C-09, C-12, C-13: tip size; the one-pulse mica rate breaks the described trend; conditions were not varied.
- C-04: Table 1's inputs give 5.3e11 for mica, not 7e11.
- C-11: Fig. 5b values are ten times below SI Table 2 (unit or factor on the axis).
- D-06: SrTiO3, not mica, has the lowest resistivity.
- D-07: text mobilities 21.7 and 16.7 should read 26.7 (SrTiO3) and 21.7 (BaF2); "2.4 Ω m" lacks 1e-5.
- D-08: the Si3N4 mobility differs from mica by 24 times, not about ten.
- D-05: the typical PLD range is not quoted and its source was not read.
- E-03: Eq. 3 has the wrong overall sign; Eq. 5 is a sheet conductance.
- E-05, E-06: channel assignments are not measured; [39] reports α near -1/2, not -1 ([37] does read α near -1 as one surface plus the rest of the film, established by gating).
- E-08: by Eq. 7 the data give p ≈ 1, not 0.49 and 0.56; the conclusion (2D electron-electron dephasing) survives.
- Reference [40] concerns dephasing in quantum many-body lattice systems, not electron phase coherence.

## 6. References

Supports its use: [26], [33]. Supports in part: [15], [30], [31], [36], [37]. Does not support: [39], [40]. Could not access: [10], [13], [17], [29]. Also not opened: [25], [27], [28].

## 7. Methods

Sound: common growth recipe and pulse series; 50-pulse orientation by XRD; self-consistent Hall table; clean magnetoresistance and reproducible lφ. Gaps: confounded substrate comparison without replicates; AFM counting without tip or threshold treatment; XRR without fits; Raman without substrate reference or composition; HLN without window or plotted fits; no numerical data deposited.

## 8. What would settle the open questions

Smallest set for the Critical findings: (a) bare-substrate AFM and a roughness series on one substrate material; (b) bare-SrTiO3 Raman and composition of the 10-pulse film; (c) gated or tilted-field magnetotransport.

Then: stated HLN window with plotted fits; RBS areal densities; replicate films with uncertainties; composition of 50-pulse films; Bi2Te3 nucleation benchmark; corrected Fig. 5b, Table 1 and text numbers.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: Early Te depletion on SrTiO3 | not established |
| A-08: Phase purity on all substrates | established in part |
| B-09: Terraces on mica and SrTiO3, islands on BaF2 and Si3N4 | established in part |
| B-10: Roughness, not lattice match, governs | not established |
| C-05: PLD densities comparable to MBE | established in part |
| C-06: Higher nucleation density on SrTiO3 | established in part |
| C-07: Surface energy as the cause | established in part |
| D-02: Carrier density range | established |
| D-03: Te vacancies as the donors | established in part |
| D-09: Mobility follows structure | established in part |
| D-11: Highest density on SrTiO3 from nucleation defects | established in part |
| E-02: Phase-coherent transport | established |
| E-07: Surface states observable to 50 K | not established |
| F-03: Levers for topological surface transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Raman and 2:3 stoichiometry | 1 | Partially Supported | Minor | Medium |
| A-02 | A1g(2) positions against thickness | 1 | Contradicted | Minor | High |
| A-03 | Phonon confinement | 2 | Unsupported | Minor | Medium |
| A-04 | Eg/A1g ratio against thickness | 1 | Partially Supported | Minor | High |
| A-05 | Missing modes at 10 pulses on SrTiO3 | 2 | Supported | none | High |
| A-06 | Early Te depletion on SrTiO3 | 2 | Unsupported | Critical | Medium |
| A-07 | c-axis orientation at 50 pulses | 1 | Supported | none | High |
| A-08 | Phase purity on all substrates | 2 | Partially Supported | Major | Medium |
| A-09 | Stoichiometry restored on thickening | 2 | Partially Supported | Minor | Medium |
| B-01 | XRR thickness at 50 pulses | 1 | Supported | none | Medium |
| B-02 | Thickness of the thinnest mica films | 1 | Unsupported | Minor | High |
| B-03 | Terraces on 50-pulse mica | 2 | Supported | none | High |
| B-04 | Twin orientations and coalescence | 2 | Partially Supported | Minor | Medium |
| B-05 | Layer-by-layer growth | 2 | Unsupported | Minor | Medium |
| B-06 | SrTiO3 surface at 50 pulses | 2 | Partially Supported | Minor | Medium |
| B-07 | BaF2 and Si3N4 surfaces | 1 | Supported | none | High |
| B-08 | Coverage at 10 pulses | 1 | Supported | none | Medium |
| B-09 | Terraces on mica and SrTiO3, islands on BaF2 and Si3N4 | 2 | Partially Supported | Major | Medium |
| B-10 | Roughness, not lattice match, governs | 2 | Unsupported | Critical | High |
| B-11 | Bare-substrate roughness | 1 | Cannot Evaluate | Major | High |
| C-01 | One-pulse islands | 2 | Partially Supported | Minor | Medium |
| C-02 | Material adsorbed after one pulse | 2 | Partially Supported | Minor | Medium |
| C-03 | Cause of the one-pulse difference | 2 | Supported | none | Medium |
| C-04 | Normalised nucleation densities | 2 | Partially Supported | Minor | High |
| C-05 | PLD densities comparable to MBE | 2 | Partially Supported | Major | Medium |
| C-06 | Higher nucleation density on SrTiO3 | 2 | Partially Supported | Major | Medium |
| C-07 | Surface energy as the cause | 2 | Partially Supported | Major | Medium |
| C-08 | Rapid vertical growth on SrTiO3 | 1 | Supported | none | Medium |
| C-09 | Growth-rate trend on mica | 2 | Partially Supported | Minor | Medium |
| C-10 | Rates converge at larger thickness | 1 | Supported | none | Medium |
| C-11 | Units of Fig. 5b | 1 | Contradicted | Minor | High |
| C-12 | Deposition conditions set nucleation | 2 | Unsupported | Minor | High |
| C-13 | Single-QL against multi-QL nuclei | 2 | Partially Supported | Minor | Medium |
| D-01 | n-type conduction | 1 | Supported | none | Medium |
| D-02 | Carrier density range | 1 | Supported | none | Medium |
| D-03 | Te vacancies as the donors | 2 | Partially Supported | Major | Medium |
| D-04 | Bulk-conducting regime | 1 | Supported | none | High |
| D-05 | Typical PLD transport values | 1 | Cannot Evaluate | Minor | Low |
| D-06 | Mica has the lowest resistivity | 1 | Contradicted | Minor | High |
| D-07 | SrTiO3 and BaF2 numbers | 1 | Contradicted | Minor | High |
| D-08 | Si3N4 transport | 1 | Partially Supported | Minor | High |
| D-09 | Mobility follows structure | 2 | Partially Supported | Major | Medium |
| D-10 | Grain boundaries limit mobility | 2 | Partially Supported | Major | Medium |
| D-11 | Highest density on SrTiO3 from nucleation defects | 2 | Partially Supported | Major | Medium |
| E-01 | WAL cusps | 1 | Supported | none | High |
| E-02 | Phase-coherent transport | 1 | Supported | none | High |
| E-03 | HLN formula as printed | 1 | Partially Supported | Minor | High |
| E-04 | Mica α close to -1 | 2 | Partially Supported | Major | Medium |
| E-05 | SrTiO3 α trend and channels | 2 | Unsupported | Minor | Medium |
| E-06 | α ≈ -1 as bulk plus surface | 2 | Unsupported | Minor | Medium |
| E-07 | Surface states observable to 50 K | 3 | Unsupported | Critical | High |
| E-08 | Dephasing exponent p | 2 | Contradicted | Minor | High |
| E-09 | 2D coherent channels from lφ(T) | 2 | Supported | none | Medium |
| F-01 | Surface chemistry controls carrier density | 2 | Unsupported | Major | High |
| F-02 | Roughness and kinetics dominate over lattice mismatch | 2 | Partially Supported | Major | High |
| F-03 | Levers for topological surface transport | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Scanlon et al., Adv. Mater. 24, 2154 (2012) | full_text | confirmed |
| C-002 | Ngabonziza, Nanotechnology 33, 192001 (2022) | full_text | confirmed |
| C-003 | Mortelmans et al., Appl. Mater. Today 22, 100975 (2021) | full_text | confirmed |
| C-004 | Chiu and Lin, PRB 87, 035122 (2013) | full_text | confirmed |
| C-005 | Steinberg et al., PRB 84, 233101 (2011) | full_text | confirmed |
| C-006 | Taskin et al., PRL 109, 066803 (2012) | full_text | confirmed |
| C-007 | Shahil et al., APL 96, 153103 (2010) | full_text | confirmed |
| C-008 | Barthel and Schollwöck, PRL 100, 100601 (2008) | full_text | confirmed |
| C-009 | He et al., PRL 106, 166805 (2011) | full_text | confirmed |
| C-010 | Gasparov et al., arXiv:1310.7966 | full_text | confirmed |
| C-011 | Rabuffetti et al., Chem. Mater. 20, 5628 (2008) | metadata | removed |
| C-012 | Analytis et al., PRB 81, 205407 (2010) | full_text | confirmed |
| C-013 | Mortelmans et al., ACS AMI 12, 27508 (2020) | metadata | unverified |
| C-014 | Tang et al., Interdiscip. Mater. 1, 88 (2022) | metadata | unverified |
| C-015 | Concepción et al., Inorg. Chem. 57, 10090 (2018) | metadata | unverified |
| C-016 | Netsou et al., ACS Nano 14, 13172 (2020) | metadata | unverified |
| C-017 | Rodrigues et al., J. Appl. Phys. 134, 085301 (2023) | metadata | unverified |
| C-018 | Liu et al., PRL 108, 115501 (2012) | metadata | unverified |
| C-019 | Ferhat et al., J. Cryst. Growth 218, 250 (2000) | metadata | unverified |
| C-020 | Guennou et al., PRB 81, 054115 (2010) | full_text | confirmed |

## Appendix C: Limits of this review

- Not opened: [10], [13], [17], [25], [27], [28], [29]. Some hosts holding open copies were refused by this session's network policy.
- Sources read as arXiv versions, not published versions: C-001 to C-007, C-008, C-009, C-012, C-020.
- Refits and peak positions use curves extracted from the figures' vector paths, not raw data.
- AFM and SEM images were inspected visually; no image analysis was repeated.
- No bare-substrate data were available. Only DOI records, not volume and page fields, were checked for references.
