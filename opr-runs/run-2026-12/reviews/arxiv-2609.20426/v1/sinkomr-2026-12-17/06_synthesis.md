# Review of "Coplanar Lateral Gating MoS2 on SrTiO3: A Unified Platform for Classical and Quantum Devices"

| | |
|---|---|
| Paper | arXiv:2609.20426, version v1 (17 Sep 2026), main text and Supporting Information in one PDF |
| Notices on the paper | none found (arXiv abstract page opened in this review; no correction, withdrawal or journal reference listed) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper fabricates a MoS2 flake (42 nm, about 60 layers) on a bare SrTiO3 (STO) substrate with in-plane (lateral) metal gates 1.5 µm from the channel, and reports room-temperature transistor characteristics (SS of 641 mV/dec, mobility of about 50 cm2/Vs) and a cooling series from 300 to 20 K in which the threshold voltage reverses near 60-70 K and the SS falls to 135 mV/dec. These are attributed to the rise of the STO permittivity on cooling, and the platform is proposed for low-power electronics and quantum devices. What holds: the device is as described, the lateral gates control the channel far more strongly than the 500 µm back gate, the calculated gate-channel capacitance rises in proportion to the STO permittivity, and Vth passes through a maximum near 60 K in one device. What does not: the comparison with other devices (the paper's own refs 61 and 62 give SS of 11.7 and 66 mV/dec, against 641), the attribution of the SS decrease and Vth reversal to the permittivity (the SS fall is what temperature scaling gives, and the SS/(ln10 kT/q) ratio rises from 10.8 to 34), the interface claims, which are not measured, and "high carrier mobility across the entire temperature range studied" (3.19 cm2/Vs at 40 K). The single most important reason is that the headline comparison and the headline mechanism are asserted, while the paper's own data and cited sources do not support them.

**In plain language.** The authors put a thin flake of a semiconductor (MoS2) on a crystal (SrTiO3) whose ability to concentrate electric fields grows enormously when it is cooled, and switched the flake with metal side electrodes on the same crystal. The device does switch, from room temperature down to 20 K, and the side electrodes work much better than an electrode far below the crystal. But the numbers they report are ordinary for this type of device, not better than the best, and the claim that the improvements on cooling come from the crystal's special properties is not demonstrated: the same trends would appear in any transistor as it cools, and only one device was followed over temperature. The claims about quantum devices are not tested.

## 2. What the paper establishes

- **The device and its basic characterisation** (A-01, A-02, A-03, A-06, B-02): a 42 ± 2 nm MoS2 flake with the Raman signature of a bulk-like lattice, n-type, on 500 µm STO with Cr/Au lateral gates, with three devices made.
- **Strong lateral gating at room temperature** (B-04, B-05, B-06, C-05): lateral gates of 1.5-2.5 V change the current by a factor of several, the side gates dominate, and the SS is about 640 mV/dec. The coupling corresponds to a gate capacitance of about 26-77 nF/cm2 (the equivalent of 45-135 nm of SiO2), far above that of the 500 µm STO back gate (0.54 nF/cm2).
- **The permittivity trend and its effect on the calculated capacitance** (D-07, D-09, D-11, F-01): the STO permittivity rises from about 300 to above 20,000 on cooling (SI-3 and the authors' ref 34), the calculated gate-channel capacitance rises about 80-fold between 300 and 10 K, and the SS values read from Fig. 3d agree with the quoted 641 and 135.3 mV/dec. No gate insulator is deposited.
- **The observed shift of Vth** (D-01, D-04): in one device, the I-V turns non-linear below about 60 K, and the transfer curves move to lower gate voltage below 70 K, a Vth change of about 0.35 V from 60 K to 20 K.
- **Methods done well:** a documented finite-element model (SI-3) with stated equations, parameters and solvers, and an analytic cross-check of the capacitance; the dimensions, the temperature range and the supporting room-temperature data of two further devices are shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The comparison with other devices is contradicted by the paper's own sources (G-02, G-01, B-10)

The conclusion says the device metrics "surpass most reported MoS2 FETs on SiO2 or STO" and that the electrostatic control and switching "rival or exceed devices built with ultrahigh-k or ferroelectric top gates" (p. 12). No device or table is given. The paper's own refs 61 and 62, cited on p. 11 for these approaches, report SS of 11.7 mV/dec with a ferroelectric polymer top gate [C-003] and 66 mV/dec with an STO dielectric (on/off 1e8 at 1 V) [C-004], against 641 mV/dec (and an on/off ratio of about 500, Fig. 2c) here. The mobility is called "by far enhanced compared to previous reports on SiO2" (p. 7), but multilayer MoS2 on SiO2 gives 30-60 cm2/Vs [C-001] and tens of cm2/Vs in the paper's own ref 44 [C-002]; and the 50 cm2/Vs itself is 17 cm2/Vs if the paper's simulated capacitance is used in place of the analytic one (B-09). A lower SS than for 300 nm SiO2 back gates follows from capacitance alone (B-07). The claim that stands is that the SS and mobility are comparable to or better than SiO2 back-gated devices, as the larger gate capacitance predicts. What would resolve it: a benchmark table at equal capacitance or supply voltage.

### 3.2 Major

#### I-2: The attribution of the Vth turnaround and the SS decrease to the STO permittivity is not shown (D-06, D-10, D-12, D-05, G-03)

The mechanism is the paper's central claim (Abstract 6, p. 10-12). The evidence is a 0.35 V (about ±0.2 V) Vth change in one device and a calculated capacitance. (i) The simulation shares its permittivity input with the analytic calculation, so their agreement does not test the interpretation, and no simulated Vth or transfer curve is compared with measurement (D-06, G-03). (ii) The SS falls from 641 to 135 mV/dec, but SS/(ln10 kT/q) rises from 10.8 (300 K) to 34 (20 K): the fall is smaller than the temperature scaling alone gives (43 mV/dec), while the calculated capacitance rises 80-fold; the on-current at VLG = +2 V falls about 250 times, from about 5e-8 A at 300 K to about 2e-10 A at 20 K (D-10). (iii) The permittivity is said to be unaffected above 110 K, but SI-3 gives a 3.4-fold rise (D-08). (iv) The low-temperature transfer curves are taken at 10 mV, in the flat region of a Schottky-like I-V (D-02). (v) There is no conventional-substrate comparison (D-05, D-12), the temperature series is one device, the back-gate turnaround is at 110-120 K (SI-4), and the permittivity is field-dependent (the authors' ref 34 [C-007]) whereas the model is not. The narrower statement that stands: in one device Vth has a maximum near 60 K and the calculated capacitance rises with the permittivity; the SS fall is as thermal scaling gives. What would resolve it: Vth(T) predicted by the model, several devices, a conventional control, SS shown as an ideality factor.

#### I-3: The role of the permittivity at room temperature is not isolated (C-01, C-06, F-04)

The SiO2/Si control (SI-2) has a doped silicon plane 300 nm below the channel that can screen the lateral gates whatever the permittivity, and its flake and gap are not given (C-06). The back-gate comparison with SiO2 shows the opposite ordering to the text (B-03). The coupling achieved corresponds to a 45-135 nm SiO2 oxide, with SS 10.8 times the thermal value, which does not support "excellent electrostatic control" (F-04) [C-004 shows what a high-permittivity dielectric reaches]. The narrower statement that stands: the calculated capacitance scales with permittivity, and the lateral gates are far stronger than the back gate (C-01). What would resolve it: matched devices on STO and an insulator of low permittivity without a conducting plane, or a simulation of both.

#### I-4: The interface claims are not measured (F-02, F-03)

The abstract says the coplanar geometry reduces interface disorder, and p. 3 says the interface "remains pristine and defect-free". No trap density, hysteresis, noise or reference substrate is shown; an HMDS layer lies between STO and MoS2 (the cited HMDS result is on SiO2 [C-017]); the mobility analysis on p. 11 invokes defects; and the SS ideality factor of 10.8 leaves a large trap or depletion contribution possible. The channel is a 42 nm flake, so the interface argument made for atomically thin channels does not transfer. What stands: no gate dielectric is deposited (F-01). What would resolve it: hysteresis, trap and noise comparisons with a matched SiO2 device.

#### I-5: Mobility across the temperature range (E-05)

The paper says the architecture is "preserving high carrier mobility across the entire temperature range studied". Its own Fig. 3e gives 71 cm2/Vs at 150 K and 3.19 cm2/Vs at 40 K, a 22-fold fall, together with Schottky-like I-V below 60 K, and a roll-over of the 20-30 K transfer curves. The mobility values below 150 K depend on a capacitance that grows 20-fold and on a two-terminal measurement. What stands: the mobility is 50-70 cm2/Vs from 300 K to about 90 K, and one device conducts and is gated between 300 and 20 K. What would resolve it: four-probe mobility.

#### I-6: Low-power and quantum-device claims are not tested (G-05, G-06)

The conclusion says the architecture "is directly extensible to quantum device applications", the abstract calls it a "promising platform for low-power ... and cryogenic quantum devices", and the title says "Unified Platform". No quantum-regime measurement, power analysis or charge-noise data are given, the paper itself lists gate-defined confinement as future work, and the STO permittivity is field dependent. What stands: the lateral-gate geometry is the one used in gate-defined devices and the design may be worth exploring. What would resolve it: a gate-defined constriction on STO with confinement and noise measurements, and a power benchmark.

## 4. Minor and cosmetic points

- A-04: Raman shows a bulk-like lattice and cannot show that the substrate left the electronic properties unchanged. A-05: the HMDS effect is cited from SiO2 [C-017].
- B-01: linear I-V at 300 K does not make the contacts Ohmic, and they are Schottky-like below 60 K. B-03: the SiO2 back gate modulates the current more than the STO one in SI-2 (a different device; capacitances differ by 21 times). B-07: SS compared against refs 44-46 whose SS values were not reachable (ref 46 is titled as a photodetector paper; record only, C-012 unverified). B-08: the plotted trace extrapolates nearer -4.2 V than -3.39 V. B-09: mobility is between about 17 and 50 cm2/Vs depending on the capacitance used. B-11: the capacitance model does not define k and differs from the simulation by 2-3 times at 300 K.
- C-02, C-03, C-04: the lateral-versus-back-gate difference is explained by distance; the quoted channel potentials (0.056 and -0.031 V) are not defined, differ in sign, and do not match the colour map; the model has 100 µm STO and 1 µm gaps against 500 µm and 1.5 µm. C-07: the low-temperature permittivity of 25,000-30,000 is not what the authors' ref 34 or SI-3 give.
- D-02: the Schottky explanation of the low-temperature non-linearity conflicts with the caption's "increasingly insulating nature of MoS2". D-03: Vth falls from 300 to 250 K before rising. D-08: "relatively unaffected" above 110 K contradicts SI-3. D-09: the two capacitances differ by 2-3 times at 300 K and share an input. D-13: "Curie temperature Tc ~ 30" conflicts with the quantum-paraelectric description and T0 = 38.6 K.
- E-01 to E-04: fitted exponents are over 30-50 K ranges without uncertainties; the expected value of 1.5 is a single-layer calculation giving 1.5-1.7 [C-006]; the interpretation of the low-temperature fall as charged-impurity scattering is not shown, and the text gives both this and "phonons and long-range Coulomb impurities".
- G-04: "operate reliably from room temperature down to the cryogenic regime" is a hedged conclusion ("offers a potential route to"), and one device is gated down to 20 K; reliability needs a second device and repeat cool-downs, and the mobility loss is E-05.
- G-07: "broadly applicable", "fabrication-friendly" and "readily extensible" are not tested. G-08: of the refs given for quantum transport in MoS2, [9] is Bi2Se3, [15] bilayer graphene, [16] and [17] WSe2 and [10] a web page; [3] (cited for monolayer MoS2 MOSFETs) is a WSi2N4 calculation. Ref [53] is an incomplete duplicate of [36].
- Cosmetic: SS axis in Fig. 3d labelled mV/dec for V/dec values; SI-4 axes labelled V_SD and µA for back-gate voltage and amperes; lowest temperature 10 K in the text against 20 K in the data; the Fig. 3d temperature axis has uneven spacing (labels 40, 80, 150, 250 K on equally spaced points); the Fig. 2a inset current matches VSD = 0.5 V, not the stated 10 mV; "approaching 50" against 71.44 and 50.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Opened in full text: [34] (the authors' own paper, which supports a permittivity above 20,000 and shows its field dependence) [C-007], [38] (HMDS on SiO2, not STO) [C-017], [65] (single-layer theory with an exponent of 1.5-1.7) [C-006]. Opened at abstract level: [44] and [45] (no SS values) [C-002] [C-010], [49] [C-005], [61] and [62] (SS of 11.7 and 66 mV/dec, contradicting the use made of them in the conclusion) [C-003] [C-004], [54] [C-016], [63] [C-011]. Not reached (publisher pages refused automated access, record only): [32] and [33] (and their repeats [58], [59]), [46], [53], [55]. Outside sources used as benchmarks and opened: [C-001] (full text; multilayer MoS2 on SiO2 30-60 cm2/Vs), [C-008] and [C-009] (full text; mobility extraction). The records of all 67 references with identifiers match as cited; the intro refs [3], [9], [10], [15]-[17] do not match the use made of them. Details in 04_references/.

## 7. Methods

Sound: documented fabrication and basic characterisation (Topic 1); a detailed, reimplementable simulation description (Topic 4); room-temperature data on three devices (Topic 6). Gaps: two-terminal parameter extraction without uncertainties or contact analysis, and low-temperature transfer curves in the Schottky-limited regime (Topic 2); no thermometry description and an unstated treatment of the 500 pA offsets (Topic 3); a simulation not validated against a non-input measurement and not including the field dependence of the permittivity (Topic 4); controls that confound permittivity with geometry and no conventional temperature series (Topic 5); one device for the temperature results (Topic 6); no data or code deposited (Topic 8). See 05_methods.md.

## 8. What would settle the open questions

Smallest set that would resolve the Critical finding (I-1): a table of SS, mobility, supply voltage and gate capacitance for the devices compared, including refs 44-46, 49, 61 and 62.

In order of importance for the rest:

1. Temperature series (300 to 10 K) on at least three devices, with raw curves, a four-probe or transfer-length extraction of mobility and contact resistance, and uncertainties (I-2, I-5).
2. A model of Vth(T) and SS(T) from the simulation (with the field-dependent permittivity of STO) compared with measurement; SS shown as an ideality factor (I-2).
3. A matched conventional device (MoS2 on SiO2/Si, or on a low-permittivity insulator without a conducting plane) measured over the same temperatures with the same gate geometry (I-2, I-3).
4. A measured gate-channel capacitance of the lateral geometry (I-2, I-3).
5. Interface characterisation (hysteresis, trap density, noise) against a matched reference (I-4).
6. A gate-defined confinement experiment at millikelvin temperatures, and a power benchmark (I-6).
7. Raw data and simulation inputs deposited.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: "The exceptionally high permittivity of SrTiO₃ enhances gate–channel coupling." | established in part (calculated capacitance scales with permittivity; the measured coupling is not isolated from geometry) |
| D-06: "...an enhancement of the channel gating efficiency and eventually causing a turnaround in the Vth around ~ 70 K." | established in part (a 0.35 V maximum in one device coinciding with the permittivity rise; causation not shown) |
| D-07: "...the SrTiO₃ dielectric constant increases upon cooling" | established |
| D-10: "...a marked reduction in subthreshold swing (SS)... a direct consequence of STO's rising dielectric constant" | established in part (SS falls, as thermal scaling gives; the cause is not shown) |
| D-12: "an effect that contrasts with conventional FET architectures" | established in part (Vth maximum in one device; no conventional device measured) |
| F-01: "The coplanar geometry eliminates the need for a separate gate insulator" | established |
| F-02: "reducing interface disorder" | established in part (no deposited dielectric; disorder not measured) |
| G-01: "device metrics that surpass most reported MoS₂ FETs on SiO₂ or STO..." | established in part (lower SS than typical SiO2 back gates; not better than STO or high-k devices) |
| G-02: "...rival or exceed devices built with ultrahigh-κ or ferroelectric top gates" | contradicted |
| G-03: "a direct, reproducible fingerprint ... independently validated through temperature-dependent capacitance simulations" | established in part (one device; the simulation shares the permittivity input) |
| G-06: "...a promising platform for low-power two-dimensional electronics and cryogenic quantum devices." | established in part (a design worth exploring; low power and quantum use not shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The devices are fabricated on 500 µm thick commercially... | 1 | Supported | none | High |
| A-02 | indicating a thickness of about 42 nm corresponding to... | 1 | Supported | none | High |
| A-03 | with a peak separation of 24.72 cm−1, corresponding to... | 1 | Supported | none | High |
| A-04 | implying that the STO substrate has not modified the... | 1 | Partially Supported | Minor | Medium |
| A-05 | A layer of hexamethyldisilazane (HMDS) was spin coated on... | 1 | Partially Supported | Minor | High |
| A-06 | We have studied a total of three devices with... | 1 | Supported | none | Medium |
| B-01 | The Ohmic nature of the source and drain contact... | 1 | Partially Supported | Minor | High |
| B-02 | The I-V characteristics clearly show an increase in the... | 1 | Supported | none | High |
| B-03 | Even though the back-gate is located ~500 μm below... | 2 | Contradicted | Minor | Medium |
| B-04 | a lateral gate voltage of only 1.5 V results... | 2 | Supported | none | Medium |
| B-05 | suggesting that the dominant role is played by the... | 1 | Supported | none | Medium |
| B-06 | An SS of 641 mV/dec extracted from the semi-log... | 1 | Supported | none | High |
| B-07 | is superior to MoS2 FETs44–46 reported in the literature | 2 | Partially Supported | Minor | Medium |
| B-08 | We also extract a threshold voltage Vth ~ −3.39... | 1 | Partially Supported | Minor | Medium |
| B-09 | From the data shown in Fig. 2 (c) we... | 2 | Partially Supported | Minor | Medium |
| B-10 | which is by far enhanced compared to previous reports... | 2 | Contradicted | Major | Medium |
| B-11 | The Cg is modelled and calculated using coplanar parallel... | 2 | Partially Supported | Minor | Medium |
| C-01 | The exceptionally high permittivity of SrTiO₃ enhances gate–channel coupling. | 2 | Partially Supported | Major | Medium |
| C-02 | This is attributed to the enhanced electric field confinement... | 2 | Partially Supported | Minor | Medium |
| C-03 | Despite the ten-fold applied voltage, the potential induced on... | 1 | Partially Supported | Minor | Low |
| C-04 | The resulting potential map clearly illustrates that the penetration... | 2 | Partially Supported | Minor | Medium |
| C-05 | Unlike for the MoS2 samples on the STO substrate,... | 1 | Supported | none | Medium |
| C-06 | confirming the limited efficiency of the architecture in a... | 2 | Unsupported | Major | Medium |
| C-07 | STO has a high dielectric constant of approximately 300... | 1 | Partially Supported | Minor | Medium |
| D-01 | The device shows linear I-V characteristics at higher temperatures... | 1 | Supported | none | High |
| D-02 | The non-linearity is attributed to the Schottky behavior of... | 1 | Partially Supported | Minor | Medium |
| D-03 | We observe an increase in the threshold voltage, Vth,... | 1 | Partially Supported | Minor | High |
| D-04 | we observe that the transfer characteristic traces are moving... | 2 | Supported | none | Medium |
| D-05 | This turnaround behavior in the Vth is not an... | 2 | Unsupported | Major | Medium |
| D-06 | This results in an enhancement of the channel gating... | 3 | Partially Supported | Major | Medium |
| D-07 | Owing to the quantum paraelectric nature, the SrTiO₃ dielectric... | 1 | Supported | none | Medium |
| D-08 | Between 300 K and ~ 110 K, the dielectric... | 1 | Contradicted | Minor | High |
| D-09 | Both the calculated and simulated capacitance values show excellent... | 1 | Partially Supported | Minor | High |
| D-10 | We further observe a marked reduction in subthreshold swing... | 3 | Partially Supported | Major | High |
| D-11 | We find that the SS exhibits a steady decrease... | 1 | Supported | none | High |
| D-12 | an effect that contrasts with conventional FET architectures | 3 | Partially Supported | Major | Medium |
| D-13 | the dielectric constant of STO increases significantly, particularly below... | 1 | Partially Supported | Minor | Medium |
| E-01 | The mobility gradually increases from ~ 50 cm2/Vs, as... | 2 | Partially Supported | Minor | Medium |
| E-02 | the damping exponent was found to be 0.53, which... | 1 | Partially Supported | Minor | Medium |
| E-03 | In this regime, the damping exponent is found to... | 2 | Unsupported | Minor | Medium |
| E-04 | Hence, in our device, mobility is expected to be... | 1 | Unsupported | Minor | Medium |
| E-05 | preserving high carrier mobility across the entire temperature range... | 2 | Contradicted | Major | High |
| F-01 | The coplanar geometry eliminates the need for a separate... | 1 | Supported | none | High |
| F-02 | reducing interface disorder | 2 | Partially Supported | Major | Medium |
| F-03 | Crucially, because the substrate itself is crystalline and no... | 2 | Unsupported | Major | High |
| F-04 | This architecture delivers excellent electrostatic control over the channel | 2 | Partially Supported | Major | Medium |
| F-05 | The architecture requires no exotic dielectric deposition, no van... | 1 | Supported | none | Medium |
| G-01 | device metrics that surpass most reported MoS₂ FETs on... | 2 | Partially Supported | Major | Medium |
| G-02 | electrostatic control and switching performance that rival or exceed... | 3 | Contradicted | Critical | High |
| G-03 | a direct, reproducible fingerprint of the STO dielectric anomaly,... | 3 | Partially Supported | Major | High |
| G-04 | operate reliably from room temperature down to the cryogenic... | 2 | Partially Supported | Minor | Medium |
| G-05 | the same architecture demonstrated here for classical FET metrics... | 3 | Unsupported | Major | High |
| G-06 | The dielectric-free MoS₂ surface, combined with enhanced electrostatic control,... | 2 | Partially Supported | Major | Medium |
| G-07 | We therefore propose planar lateral gating on STO as... | 2 | Unsupported | Minor | High |
| G-08 | demonstrations of important quantum transport phenomena such as Shubnikov-de... | 1 | Partially Supported | Minor | Low |
| G-09 | Atomically thin transition-metal dichalcogenides, such as MoS₂, offer a... | 1 | Supported | none | Medium |
| G-10 | Realizing this potential depends critically on gate-stack engineering, where... | 1 | Supported | none | Medium |

Counts: 17 Supported, 28 Partially Supported, 7 Unsupported, 5 Contradicted, 0 Cannot Evaluate (57 claims; 1 Critical, 15 Major).

## Appendix B: Sources

Status as set in Phase 7, after the sources were opened again by a separate verifier. Confirmed means the source was opened and supports the statement the review attaches to it; the same list, with quotations, is in `citations.json`.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bao et al., High mobility ambipolar MoS2 field-effect transistors: Substrate and dielectric effects, Appl. Phys. Lett. 102, 042104 (2013), doi:10.1063/1.4789365 | full_text (arXiv:1212.6292) | confirmed |
| C-002 | Ayari et al., J. Appl. Phys. 101, 014507 (2007), doi:10.1063/1.2407388 [ref 44] | abstract | confirmed |
| C-003 | McGuire et al., Appl. Phys. Lett. 109, 093101 (2016), doi:10.1063/1.4961108 [ref 61] | abstract | confirmed |
| C-004 | Yang et al., Nat. Electron. 5, 233 (2022), doi:10.1038/s41928-022-00753-7 [ref 62] | abstract | confirmed |
| C-005 | Radisavljevic et al., Nat. Nanotechnol. 6, 147 (2011), doi:10.1038/nnano.2010.279 [ref 49] | abstract | confirmed |
| C-006 | Kaasbjerg et al., Phys. Rev. B 85, 115317 (2012), doi:10.1103/PhysRevB.85.115317 [ref 65] | full_text (arXiv:1201.5284) | confirmed |
| C-007 | Muragesh et al., arXiv:2605.13571 (2026) [ref 34] | full_text | confirmed |
| C-008 | Fuhrer and Hone, Nat. Nanotechnol. 8, 146 (2013), doi:10.1038/nnano.2013.30 | full_text (arXiv:1301.4288) | confirmed |
| C-009 | Bennett et al., npj 2D Mater. Appl. 9, 13 (2025), doi:10.1038/s41699-024-00506-4 | full_text (arXiv:2404.19022) | confirmed |
| C-010 | Huang et al., Materials 13, 2896 (2020), doi:10.3390/ma13132896 [ref 45] | abstract | confirmed |
| C-011 | Liu et al., J. Appl. Phys. 118, 124506 (2015), doi:10.1063/1.4931617 [ref 63] | abstract | confirmed |
| C-012 | Sun et al., ACS Nano 16, 20272 (2022), doi:10.1021/acsnano.2c06062 [ref 46] | metadata | unverified |
| C-013 | Muller and Burkard, Phys. Rev. B 19, 3593 (1979), doi:10.1103/PhysRevB.19.3593 [refs 33, 58] | metadata | unverified |
| C-014 | Sakudo and Unoki, Phys. Rev. Lett. 26, 851 (1971), doi:10.1103/PhysRevLett.26.851 [refs 32, 59] | metadata | unverified |
| C-015 | Zhou et al., Nanoscale 7, 8695 (2015), doi:10.1039/c5nr01072a [ref 21] | metadata | unverified |
| C-016 | Qiu et al., Appl. Phys. Lett. 100, 123104 (2012), doi:10.1063/1.3696045 [ref 54] | abstract | confirmed (for what the review says: bilayer devices; the abstract gives no mobility) |
| C-017 | Jana et al., arXiv:2403.05885 (2024) [ref 38] | full_text | confirmed |
| C-018 | Late et al., ACS Nano 6, 5635 (2012), doi:10.1021/nn301572c [ref 55] | metadata | unverified |
| C-019 | Novoselov et al., Proc. Natl. Acad. Sci. 102, 10451 (2005), doi:10.1073/pnas.0502848102 [refs 36, 53] | metadata | unverified |

## Appendix C: Limits of this review

- References whose publisher pages refused automated access were reached only by record: refs 32, 33, 58, 59 (the STO permittivity sources), 46, 53, 55; the SS values of refs 44-46 could not be compared. Where abstracts were reached, only the abstract was used (refs 44, 45, 49, 54, 61, 62, 63).
- References [S3], [S7], [S8] (the simulation inputs) and the background references 1-31 were not opened; their records were checked with the verification script (67 of 67 matched as cited).
- The simulation could not be re-run or checked beyond recomputing the Barrett permittivity from the stated parameters; no mesh, code or output was supplied.
- Values read off plots (Figs. 1c, 2a, 2c, 3a-e, SI-1, SI-2, SI-4, SI-5) carry the reading uncertainty stated where they are used; colour-map values in Fig. 2d are indicative only.
- The review did not look for earlier or published work on MoS2 on SrTiO3 beyond the sources named above; novelty was not assessed except against the paper's own refs.
- The Supporting Information was available in the PDF; no ancillary files exist.
- Phase 7 was done by a separate agent: the sources were re-opened, the derived numbers recomputed, the figure readings re-checked at 300-600 dpi, and the quotations compared with the paper text. See 07_verification.md. Sources still unverified: C-012, C-013, C-014, C-015, C-018, C-019.
