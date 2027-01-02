# Review of "Domain Dynamics in Ultra-thin van der Waals Layered Ferroelectric CuInP2S6"

| | |
|---|---|
| Paper | arXiv:2612.23610v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports PFM domain imaging of exfoliated Cu-deficient CuInP2S6 (CIPS) on Au and few-layer graphene, and P–E, J–E and PUND measurements on parallel-plate devices. It concludes that domains shrink with thickness with an exponent above the Landau–Lifshitz–Kittel (LLK) value, and that the electrical data show reversible switching governed by Cu+ migration. The first part holds in outline: mean domain width clearly falls with thickness, and the quoted exponent can be reproduced from the plotted points. The second part does not. The charge differences said to confirm reversible switching are unequal for the two polarities and do not saturate, the remanent value from the loops exceeds the maximum value, the current peaks carry far more charge than switching can supply, and the frequency and pulse-width dependences are what a leakage or ionic current would give. No domain is observed during or after switching. The supplement (S1–S10) and the Methods section referred to in the text are absent.

**In plain language.** The microscope pictures support the simple statement that thinner flakes have smaller ferroelectric domains. The electrical measurements mostly look like current leaking through the flake, not like the material's polarization flipping. So the paper does not show how domains move or that they can be controlled.

## 2. What the paper establishes

- Mean domain width decreases from a few hundred nanometres at 33–70 nm thickness to roughly 60–160 nm below 13 nm (B-01), with more domains per area by implication (B-02).
- The power-law fit, n = 0.723 ± 0.154, follows from the plotted points (B-04) and is of the same size as earlier CIPS values (B-06).
- Domain-like PFM contrast is confined to parts of the FLG-supported flakes, as expected for CIPS/IPS segregation (A-02), and flake thicknesses are documented by AFM step profiles (C-02).
- The electrical traces themselves show loops that widen with field (C-03), an unsaturated shape that the paper correctly says includes leakage and capacitance (C-06), rising Pmax and Pr with field (C-07), falling Pr with frequency (C-10), narrow current spikes in the 21 nm device at 20 Hz (D-01), peak currents rising with frequency (D-04), and PUND differences that grow with voltage and width (E-03, E-06). These are sound as observations of charge and current. What they mean is the subject of section 3.

## 3. Main problems

### 3.1 Critical

#### I-1: The electrical data do not show polarization switching (E-02, E-01, E-04, E-07, E-05, D-02, C-04, C-05, C-08)

The paper says symmetric ±dP values confirm reversible switching and exclude leakage. The known polarization of CIPS is about 2.5–4 µC/cm², or about 11 to 12 µC/cm² for the interlayer high-polarization state (Brehm et al.; review by Zhou et al.), so full reversal carries about 5 to 24 µC/cm².

- **Symmetry.** dP is +13 and −6 µC/cm² in Fig. 3d, and +27 and −18 at 6 V and 200 µs in Fig. 3e.
- **Size.** The +27 is above what full reversal carries even in the high-polarization state, and 3 to 5 times that of the ground state.
- **Time dependence.** Switching saturates. dP at 6 V grows from about 5 to 27 µC/cm² between 60 and 200 µs and is still rising.
- **Fig. 3f.** It plots "Pr", up to +52 and −37 µC/cm², without defining it. These are close to the unsubtracted Pr* of Fig. 3d (+50, −31), so they are probably raw charge including leakage, although the text reads them as switched polarization.
- **Subtraction.** In Fig. 3d about 90% of the first pulse recurs in the second, so the result is a small difference of large numbers; no preset or control pulse is described. The saturating device (S10) is not supplied.
- **J–E peaks.** Each spike in the 20 Hz sweep to 320 MV/m rises about 1 to 3 A/cm² above its surroundings and is about 10 to 15 MV/m wide; it carries about 700 to 1200 µC/cm², about 30 to 150 times 2Ps. This estimate assumes a triangular sweep; the waveform is not stated, and another shape changes it by a factor of order one.
- **P–E loops.** They are rounded ellipses. Pr (about 6.7 µC/cm²) exceeds Pmax (about 3.9) in Fig. 2f, which switching does not produce and continuing conduction does. Digitized Fig. 2g gives Pr ∝ f^-0.98, the law for an ohmic leak (Pr = σE0/8f for a triangular drive; σ of order 10⁻⁸ S/cm would suffice).

A small switching contribution could be present under the leakage. The data do not isolate it. What would resolve it: PUND with preset and delay series that saturates in width and amplitude at or below 2Ps with equal polarities, current transients, electrode area, and the same protocol on an IPS or h-BN control.

#### I-2: Cu+ migration is assigned without a test (C-12, C-01, C-11)

The loop widths are read as intralayer against interlayer Cu+ motion, and AC driving is said to separate domain-wall motion from ion diffusion. No separation is carried out, and no temperature, composition, blocking-electrode or time-constant analysis is given. Cu+ migration in CIPS is established in tip-based studies (Jiang et al.), so it is a reasonable candidate for the current. That does not show that it sets the switching kinetics here, and electronic leakage gives the same trends. A temperature series with an ion-blocking control would separate them.

#### I-3: No domain dynamics, control or thickness–kinetics link is shown (F-01, F-02, F-04)

The abstract says domain dynamics and the evolution of domain distributions were tracked during switching, and the introduction says stable nanoscale control is demonstrated. All domain images in the paper are static. None is taken before and after a bias pulse, nothing is written, and no time series or retention test appears. The electrical data come from 21–65 nm devices and are not compared with domain width. PFM on the device flakes before and after pulses, a written pattern imaged over time, and a switching quantity plotted against thickness would be needed.

#### I-4: The exponent does not show a distinct 2D physics (B-07, B-05, B-09)

n = 0.723 ± 0.154 is 1.45 uncertainties above 0.5. Refits of the digitized points give 0.70 ± 0.07 for all 14 and 0.69 ± 0.09 for the ten on Au, so an excess is suggested and is not an effect of mixing substrates. It is not firmly established: the slope within the thin or thick group alone is poorly constrained (0.49 ± 0.18 and 0.04 ± 0.34) and there are no flakes from 13 to 33 nm. Chen et al. found about 0.65 in CIPS and concluded that it shows no essential difference between 2D and 3D systems (abstract read). Catalan et al. found an exponent near 3/4 in thin films of the 3D perovskite BiFeO3 (preprint), tied to fractal walls that they measured. The present paper invokes wandering, fractal walls without measuring a fractal dimension. A denser series on one substrate and a perimeter–area analysis would test both statements.

### 3.2 Major

#### I-5: The PFM signal is not separated from background (A-05, A-06, A-04)

In Fig. 1c the non-piezoelectric Au reads a higher amplitude (about 195 pm) than the thin flake areas (about 165 pm). The quoted phase contrasts, 110°, 80° and 40°, are far from the 180° of antiparallel domains, which earlier CIPS work reports (Liu et al.); a shortfall of this kind indicates a background in the lock-in signal. The S4 values and the S3 switching loops are not supplied. Weaker domain contrast on thinner steps is visible; a decrease of the piezoresponse itself is not calibrated. Background-corrected vector PFM with stated drive conditions and off-field loops would settle it.

#### I-6: Domains are not shown down to 2 nm (A-08)

The introduction says FLG support enables domains to be seen down to 2 nm, and the conclusion repeats "down to 2 nm"; p.4 says the 2 nm flake shows no clear domain morphology. Domain contrast is supported down to about 6 nm on FLG. An image with resolved domains at 2 nm, or a restated limit, is needed.

#### I-7: A cited figure does not show the claim (D-05)

The text says Fig. 3c shows a similar frequency-dependent evolution in four flakes, and concludes that the behaviour is intrinsic and not limited to one device. Fig. 3c is at a single frequency, 20 Hz. The frequency series for each thickness is needed.

## 4. Minor and cosmetic points

- The statement that roughness of the Au substrate, through a depolarization field, prevented clear images below 10 nm has no roughness data, and its images (S5) are not supplied. Fig. 1i plots Au points at about 3 to 7 nm, which p.5 suggests were read from those unclear images (A-07).
- The text refers to a Methods section that is not there (A-11).
- Composition is given as Cu0.4In1.3P2S6 and Cu0.3In1.3P2S6; neither balances charge (A-01).
- Fig. 1g is from the flake labelled 6 nm, while the text assigns g and h to 8 and 7 nm (A-09). Fig. 1a labels R1 ">80 nm" and the text "~80 nm".
- The quoted 2–80 nm range is wider than the plotted data, about 3–70 nm (A-10). Devices "from 21 nm to 95 nm" are mentioned; no 95 nm data appear.
- Intercept-method details and the meaning of the error bars are in missing material (B-03); the 8 nm images and S2 cannot be assessed (A-03).
- The statements on Cu+ screening and on wall broadening have no data or model (B-08, B-10).
- Fig. 2g Pmax rises about 60% from 400 Hz to 2 kHz; it is flat only above about 600 Hz (C-09). The narrowing of J–E hysteresis with frequency is not quantified (D-03).
- The Fig. 2d legend (70–150 MV/m) does not match the loop half-widths or the Fig. 2f positions (about 43–142 MV/m); Fig. 2f has a negative Pr at the lowest field.
- The device outlook is not backed by a device metric (F-05).
- On p.2, refs 3 (In2Se3) and 8 (ZrI2) are cited for the origin of ferroelectricity in CIPS; judged from their titles.

## 6. References

Liu et al. supports the weakening of PFM amplitude with thickness, and reports 180° contrast and sub-10 nm imaging without graphene. Brehm et al. supports CIPS/IPS segregation. Chen et al. (abstract) supports a larger exponent but not a fundamental 2D–3D difference. The Zhou review supports earlier exponents above 0.5 and gives the polarization values used here. Catalan et al. supports the fractal-wall mechanism as a possibility in another material. Jiang et al. supports Cu+ involvement in conduction, in tip geometry. Chyasnavichyus et al. supports substrate screening effects in part. Refs 3, 8, 22, 23, 38 to 41 and 43 were not read; no verdict rests on them.

## 7. Methods

Sound: AFM thickness measurement, the built-in IPS contrast, a reproducible fit, and the plain statement that P–E loops contain leakage. Gaps: no Methods section or supplement; PFM without background separation or calibration; electrical extraction without leakage separation, control device or stated waveform and area; figure panels that disagree in field values or plot undefined quantities.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. Leakage-resolved switching: current transients and PUND with preset, delay, width and amplitude series on a stated electrode area, with an IPS or h-BN control and a low-temperature repeat.
2. PFM on the device flakes before and after pulses, and written domains imaged over time.
3. A thickness series on one substrate filling 13–33 nm, with standard errors and fractal-dimension analysis.
4. Background-corrected vector PFM with drive conditions; supply S1–S10.
5. The Methods section, sweep waveforms, raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: PFM amplitude and phase decrease with thickness | established in part |
| A-08: domains visualized down to 2 nm | established in part (to about 6 nm) |
| B-01: domain size decreases with thickness | established |
| B-05: exponent exceeds the LLK value | established in part |
| B-07: distinct 2D domain thermodynamics | not established |
| C-12: kinetics governed by Cu+ migration | not established |
| E-02: PUND confirms reversible switching, not leakage | contradicted |
| F-01: domain dynamics tracked during switching | not established |
| F-02: stable nanoscale domain control | not established |
| F-04: morphology connected to switching kinetics | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition of the crystals | 1 | Partially Supported | Minor | High |
| A-02 | Domains only in CIPS regions | 1 | Supported | none | Medium |
| A-03 | 8 nm flake domain images | 1 | Cannot Evaluate | Minor | High |
| A-04 | Switching-spectroscopy loops | 1 | Cannot Evaluate | Major | High |
| A-05 | Amplitude and phase fall with thickness | 1 | Partially Supported | Major | High |
| A-06 | Phase contrast 110°, 80°, 40° | 2 | Cannot Evaluate | Major | High |
| A-07 | No clear images below 10 nm on Au | 2 | Unsupported | Minor | Medium |
| A-08 | Domains visualized down to 2 nm | 2 | Partially Supported | Major | High |
| A-09 | Clear domains at 8 and 7 nm | 1 | Partially Supported | Minor | Medium |
| A-10 | Thickness range 2 to 80 nm | 1 | Partially Supported | Minor | High |
| A-11 | Transfer detailed in Methods | 1 | Contradicted | Minor | High |
| B-01 | Domain size falls with thickness | 1 | Supported | none | High |
| B-02 | Domain density rises | 1 | Supported | none | Medium |
| B-03 | Intercept-method analysis | 1 | Cannot Evaluate | Minor | High |
| B-04 | Fitted exponent 0.723 ± 0.154 | 2 | Supported | none | High |
| B-05 | Exponent exceeds LLK value | 2 | Partially Supported | Major | Medium |
| B-06 | Consistency with earlier CIPS exponents | 1 | Supported | none | Medium |
| B-07 | Fundamental 2D–3D difference | 2 | Unsupported | Critical | Medium |
| B-08 | Cu+ screening cannot explain it | 2 | Unsupported | Minor | Medium |
| B-09 | Wandering, fractal walls | 2 | Unsupported | Major | Medium |
| B-10 | Cheaper to proliferate and broaden walls | 2 | Unsupported | Minor | High |
| C-01 | AC fields decouple walls from Cu diffusion | 2 | Unsupported | Major | High |
| C-02 | Flake thicknesses | 1 | Supported | none | High |
| C-03 | Loops widen with field | 1 | Supported | none | High |
| C-04 | Widening as ferroelectric hysteresis | 2 | Unsupported | Major | High |
| C-05 | Frequency drop as ferroelectric hallmark | 2 | Unsupported | Major | High |
| C-06 | Unsaturated loop includes leakage | 1 | Supported | none | High |
| C-07 | Pmax and Pr rise with field | 1 | Supported | none | High |
| C-08 | Retention of switchable polarization | 2 | Unsupported | Major | High |
| C-09 | Pmax nearly independent of frequency | 1 | Partially Supported | Minor | High |
| C-10 | Pr falls with frequency | 1 | Supported | none | High |
| C-11 | Better domain-wall motion at low frequency | 2 | Unsupported | Major | High |
| C-12 | Kinetics governed by Cu+ migration | 2 | Unsupported | Critical | High |
| D-01 | Two current peaks | 1 | Supported | none | Medium |
| D-02 | Peaks are switching displacement current | 2 | Contradicted | Major | High |
| D-03 | Hysteresis shrinks with frequency | 1 | Partially Supported | Minor | Medium |
| D-04 | Peak current 15 to 45 A/cm² | 1 | Supported | none | High |
| D-05 | Same frequency trend in four flakes | 1 | Unsupported | Major | High |
| E-01 | PUND separates switching from background | 1 | Unsupported | Major | Medium |
| E-02 | dP confirms reversible switching | 2 | Contradicted | Critical | High |
| E-03 | dP rises with pulse width | 1 | Supported | none | High |
| E-04 | Pulse-width growth as ferroelectric signature | 2 | Unsupported | Major | High |
| E-05 | Saturated dP in another device | 2 | Cannot Evaluate | Major | High |
| E-06 | Pr rises with field and width | 1 | Supported | none | High |
| E-07 | Switching activates toward coercive field | 2 | Unsupported | Major | High |
| F-01 | Domain dynamics tracked | 2 | Unsupported | Critical | High |
| F-02 | Stable nanoscale domain control | 2 | Unsupported | Critical | High |
| F-04 | Morphology connected to kinetics | 2 | Unsupported | Critical | High |
| F-05 | Foundation for devices | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Nat. Commun. 2016 | full_text | confirmed |
| C-002 | Brehm et al., Nat. Mater. 2020 (manuscript) | full_text | confirmed |
| C-003 | Zhou et al., Front. Phys. 2021 (arXiv) | full_text | confirmed |
| C-004 | Chen et al., AIP Adv. 2019 | abstract | confirmed |
| C-005 | Catalan et al., Phys. Rev. Lett. 2008 (arXiv) | full_text | confirmed |
| C-006 | Jiang et al., Nat. Commun. 2024 | full_text | confirmed |
| C-007 | Chyasnavichyus et al., Appl. Phys. Lett. 2016 (manuscript) | full_text | confirmed |
| C-008 | Balke et al., ACS Nano 2015 (manuscript) | full_text | confirmed |
| C-009 | Vasudevan et al., Appl. Phys. Rev. 2017 (arXiv) | full_text | confirmed |
| C-010 | Sarkar et al., Nano Lett. 2024 (arXiv) | full_text | corrected |
| C-011 | Zhou et al., Mater. Horiz. 2020 | metadata | unverified |
| C-012 | Ming et al., Nano Lett. 2025 | metadata | unverified |
| C-013 | Zhang et al., Microstructures 2023 | metadata | unverified |
| C-014 | Zhou et al., Nat. Commun. 2023 | metadata | unverified |
| C-015 | Ding et al., Nat. Commun. 2017 (paper's ref. 3) | metadata | unverified |
| C-016 | Ding et al., Phys. Rev. Mater. 2021 (ref. 8) | metadata | unverified |
| C-017 | Yuan et al., Nat. Mater. 2026 (ref. 22) | metadata | unverified |
| C-018 | Padhan et al., ACS Appl. Electron. Mater. 2026 (ref. 23) | metadata | unverified |
| C-019 | Io et al., Nat. Commun. 2023 (ref. 39) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figures S1–S10 are not in the posting; arXiv lists no ancillary files and no published version exists to search. Claims resting on them are Cannot Evaluate.
- No Methods section: waveform, electrode area, compensation and PFM settings are unknown. The charge and conductivity estimates assume a triangular drive.
- Values from plots were digitized by eye and pixel reading (about ±1 nm and ±5 nm in Fig. 1i; ±0.1 µC/cm² in Fig. 2). No raw data were available.
- Ref 28 was read as an abstract only. A download of a third-party copy was refused by the session permission check and not retried; the same command included J. F. Scott, "Ferroelectrics go bananas", which is therefore not used.
- Refs 3, 8, 22, 23, 38 to 41 and 43 were not read; no verdict rests on them. Several Phase 1 background references were checked for their record only.
- Ref 30 was read as a preprint; its exponent may differ from the published value.
- The benchmarks for the core checklist cards were not opened; no finding rests on them.
