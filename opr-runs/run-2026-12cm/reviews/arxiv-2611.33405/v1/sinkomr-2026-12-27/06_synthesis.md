# Review of "Unveiling ferroelectricity in wafer-scale beta-phase In2Se3"

| | |
|---|---|
| Paper | arXiv:2611.33405v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper claims that MOCVD-grown β-In2Se3, usually classed as centrosymmetric, is ferroelectric down to two layers, with a coercive field of 0.9 MV/cm, an apparent remanent polarization of 11 µC/cm2, 10^7-cycle endurance and ten-year retention. The growth, the octahedral quintuple-layer structure and the calculation of a polar local minimum hold; that the films are ferroelectric is not shown. The quantitative electrical claims do not hold. The switched charge is many times what the 29.7 nm SiO2 layer in series with the film can hold (about 1.4 µC/cm2 at 12 V from the paper's reference capacitor), so it is mostly charge conducted through the oxide, and the capacitive voltage divider behind the coercive field then does not apply. The structural evidence is suggestive for the out-of-plane direction only, and the in-plane reversal drawn in Fig. 1e is not in the supplementary numbers.

**In plain language.** The authors report a very thin material that can store information by flipping an internal electric dipole. The electrical measurements used to show and size this are dominated by current leaking through an added glass-like layer, so they do not measure the dipole. The microscope images hint at a tiny flip but do not yet prove it. The material might still be ferroelectric.

## 2. What the paper establishes

- Films grown by the stated recipe on 2-inch sapphire, with AFM thicknesses down to 1.88 nm (A-01, A-05), showing octahedrally coordinated quintuple layers in cross-section (A-03).
- Under the imposed cell, so that β-In2Se3 can in calculation host a bistable polar order (G-01, in part), DFT finds a polar Cm minimum 127 meV per formula unit below the centrosymmetric reference, with computed polarizations of 1.87 (out of plane) and 21.1 µC/cm2 (in plane) (C-01 to C-04). Competing phases are not addressed.
- The β phase has conventionally been treated as non-ferroelectric, and earlier work has reported switching behaviour in β-like films (G-03, G-04).
- The leakage at the end of 12 V cycling and the FET short-pulse data are reported consistently (E-02, F-03).
- Sound practice: all four bond-length histograms are shown with N; fast-scan direction was matched to the measured component; PFM is not used to quote coercive fields; the dependence of the coercive field on the assumed dielectric constant is stated; 100 capacitors are compared.

## 3. Main problems

### 3.1 Critical

#### I-1: The switched charge is conduction, not polarization (D-05, D-06, D-07, D-04)

The reference capacitor gives Cox = 3.29 pF on a 30 µm radius pad, 0.116 µF/cm2 (Supp. Fig. 17). An insulating 29.7 nm SiO2 layer can therefore hold 1.4 µC/cm2 at 12 V and 2.0 µC/cm2 at 17 V, and breaks down near 3–4 µC/cm2. The device loops carry a zero-volt current that would correspond to about 6 pF, four times the reference-derived value and unexplained; even on that figure (6–8 µC/cm2 at 13–17 V) the charges below are too large. The reported P − U charge is about 23 µC/cm2 at 13 V and 123 µC/cm2 at 16 V (Fig. 2e). The currents persist for the whole pulse (Fig. 2d, Supp. Fig. 21). Carriers screening the polarization cannot add charge at the top electrode without crossing the oxide, and the charge needed to screen 1.87 µC/cm2 is a few µC/cm2. The bilayer 11.0 µC/cm2 is, in addition, half of one isolated point: the positive-branch series reads about 6, 4, 3, 13, 22 and 6 µC/cm2 from 9 to 14 V (Supp. Fig. 20f). PUND removes only repeatable non-switching current, so history-dependent leakage survives it; a model of leaky dielectrics also produces ferroelectric-like hysteresis [C-001]. The paper calls the values apparent upper bounds and attributes the excess to screening carriers (p.11), which does not answer the charge balance. To resolve: a stack whose charge obeys these bounds, or a bare-SiO2 control swept identically.

#### I-2: Coercive field, bilayer switching and thickness independence rest on an inapplicable divider (D-09, D-10, D-08, G-07)

The field is computed as V_sw/(t + 129.5 nm). With 94–99% of the voltage assigned to SiO2, near-equal peak voltages (11.93, 12.98, 13.13 V) necessarily give near-equal fields, so the measurement has almost no sensitivity to the film. The divider also assumes no conduction, which I-1 rules out. The bilayer device shows the same kind of current features as the thicker ones, with no oxide-only control, so switching at two layers is not shown. The benchmark statement of the lowest coercive field below 3 nm falls with it. To resolve: capacitors without the thick oxide, several per thickness.

#### I-3: Endurance, retention and the low-power platform (E-01, E-04, E-03, G-06)

The quantities cycled and retained mostly exceed the reference-capacitor limit, by up to more than ten times, so they are not shown to track a stored polarization. On the 6 pF figure of I-1 the negative-branch retention and the end of the adjusted-voltage run still exceed it several times, but the 8 V run and the positive-branch retention do not clearly. The endurance run re-adjusts the voltage between 10 and 13.4 V on one device; the retained negative-branch value grows about 30% with delay; the ten-year figure extrapolates 3.4 decades with no fit. Operation needs 10–17 V across the stack. To resolve: the same tests on a verified switched charge, with the retention read-out formula stated.

#### I-4: Field reversal of the polar state is not yet shown (G-02)

That a vertical field switches both components draws on STEM, PFM, capacitor and transistor data, and each has an untested ordinary explanation (I-1, I-5, I-6, I-7). The in-plane offsets do not reverse, and the out-of-plane reversal rests on one image per state. It would be tested by second-harmonic or in situ STEM reversal on poling of one region.

### 3.2 Major

#### I-5: STEM evidence (B-01, B-02, B-03, B-05)

The out-of-plane means do reverse (+3.0 and −2.4 pm), from one image per state, with errors that count only within-image scatter. Specimen tilt and other whole-image offsets do not average out, and no unpoled region is shown. In plane, the offsets are +9 pm (Program) and +1 pm (Erase) by Supp. Figs. 7 and 8: no reversal. Fig. 1e nevertheless draws opposite arrows. Its arrows are all aligned although the per-sequence scatter (about 6–9 pm) implies only 60–70% should share the mean sign, and its length formula draws a zero displacement at two thirds of full length. Poling conditions are not stated. To resolve: the per-sequence vectors, repeat lamellae and in situ biasing.

#### I-6: PFM does not discriminate (D-01, D-03)

Off-field butterfly loops, 180° phase steps and poled contrast also occur on non-ferroelectric films [C-002, C-011]; no test that separates them is shown. On the 5 nm film the amplitude loop reaches about 1.8 nm, implausible for a piezoresponse, and the phase image shows no domain contrast (Supp. Fig. 14).

#### I-7: Transistor evidence (F-01)

The counterclockwise ZrO2 loop excludes electron trapping from the channel but not ions or gate-side charge, and no non-polar channel control exists.

#### I-8: Polarization estimate of 1–2 µC/cm2 (C-05)

The value holds as a calculated one. Of the two further routes, one rescales the DFT value by the STEM offsets, so it is not independent; the other reads a polarization from a transistor memory window that grows with sweep range.

#### I-9: Uniformity and "one film" (D-11, G-05)

The 4.3% spread is correct for 100 pads in 4.0 × 1.5 mm2 and reflects a voltage dropped mostly on SiO2; it is not a wafer-scale statistic of ferroelectric switching. Capacitors and transistors use different films of one recipe.

#### I-10: The polar order is established in calculation, not yet in the films (G-01)

DFT finds two degenerate polar minima 127 meV per formula unit below the centrosymmetric reference at the imposed cell, so a narrower, computational form of the headline claim stands. The DFT result makes polar order in the films a reasonable hypothesis; STEM suggests it (I-5) but does not show it.

## 4. Minor and cosmetic points

- XPS accuracy is given as ±2%; 4–15% is typical [C-010] (A-02).
- β′ exclusion rests on two small cross-sections; plan-view diffraction would settle it (A-04).
- Scan geometry suppresses but does not exclude image artefacts (B-04).
- The PFM offset attribution is not tested by the capacitor comparison (D-02).
- The HfO2 FET keeps two states, of unestablished origin (F-02); the Fig. 5g legend (±10 V) and the text (±8 V) differ.
- The "not so far reported" combination could not be checked (G-08).
- "Positive-branch 2Pr" is called "apparent Pr" (p.11), while the plotted values are half of it.
- Lateral device: its hysteresis is compatible with in-plane switching but equally with trapping or ion motion, and the charge is about 1000 times the expected polarization charge, as the paper says (D-12). Sub-millisecond reversal argues against slow drift only (D-13).
- The text says the switched charge increased with voltage for each thickness; the bilayer positive branch does not (Supp. Fig. 20f).
- DFT c = 2.85 nm against 3 × 0.9443 nm.

## 6. References

[16], [20], [25] and [32] support their use. [8], [19] and [29] support it in part: [29] supplies the PUND and endurance protocol but not its validity for a leaky series stack. [14] and [18] could not be read. Records of 87 references were checked; flagged items are minor (a diacritic, two years, one Zenodo DOI not in the registry).

## 7. Methods

Electrometry: the central gap (I-1). STEM: careful scan geometry and full histograms; no experimental null or repeats. PFM: no artefact controls. DFT: adequately described; no competing phases or phonons. Growth: recipe and AFM sound; no diffraction. Statistics: good for the 100-device voltage; elsewhere single units. Data and code: on request only.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Sweep and PUND a bare 29.7 nm SiO2 capacitor under identical conditions.
2. Make capacitors whose switched charge is within C·V bounds; report pulse-width and amplitude saturation, then coercive voltage against thickness.
3. Show polarization reversal on one region: polarization-resolved SHG or in situ biasing STEM.
4. Repeat STEM on several lamellae with unpoled controls; deposit images and vectors.
5. PFM with AC-amplitude series, cKPFM and a non-ferroelectric control.
6. Endurance and retention on the verified charge, several devices.
7. Plan-view diffraction; phonons and β′ energies in DFT.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: host of bistable polar order | established in part (in calculation only) |
| G-02: both components, switched by vertical field | not established |
| D-08: persists to the bilayer | not established |
| D-09: coercive field 0.9 MV/cm | not established |
| D-07: apparent Pr 11.0 µC/cm2 | contradicted |
| D-10: coercive field independent of thickness | not established |
| D-11: spread below 5% over 100 devices | established in part |
| E-01: endurance 10^7 cycles | not established |
| E-04: retention without loss and ten-year projection | not established |
| G-05: one film for capacitor and transistor | established in part |
| G-06: scalable low-power non-volatile platform | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Wafer-scale MOCVD films | 1 | Supported | none | Medium |
| A-02 | XPS composition and its accuracy | 1 | Contradicted | Minor | Medium |
| A-03 | Phase and epitaxy from cross-sectional STEM | 2 | Supported | none | Medium |
| A-04 | Exclusion of β′ | 2 | Partially Supported | Minor | Medium |
| A-05 | Film thickness by AFM | 1 | Supported | none | High |
| B-01 | Opposite out-of-plane asymmetry after Program and Erase | 3 | Partially Supported | Major | Medium |
| B-02 | The offsets exceed measurement error | 3 | Unsupported | Major | High |
| B-03 | Uniformly aligned displacement vector maps | 3 | Contradicted | Major | High |
| B-04 | Scan distortion cannot produce the sign change | 2 | Partially Supported | Minor | Medium |
| B-05 | In-plane difference explained by variants | 3 | Unsupported | Major | High |
| C-01 | Relaxed polar Cm structure | 2 | Supported | none | Medium |
| C-02 | Double well; centrosymmetric structure is a barrier | 2 | Supported | none | Medium |
| C-03 | Computed polarization and gap | 2 | Supported | none | Medium |
| C-04 | Comparable to α with much smaller motion | 1 | Supported | none | High |
| C-05 | Lattice polarization of 1–2 µC/cm2 | 3 | Partially Supported | Major | Medium |
| D-01 | PFM loops show switching | 3 | Unsupported | Major | High |
| D-02 | PFM loop offset is a tip effect | 1 | Partially Supported | Minor | Medium |
| D-03 | Out-of-plane ferroelectricity at 5 nm by PFM | 3 | Unsupported | Major | High |
| D-04 | I–V peaks indicate polarization switching | 2 | Unsupported | Major | High |
| D-05 | PUND isolates the ferroelectric charge | 3 | Contradicted | Critical | High |
| D-06 | Excess charge is screening charge | 2 | Contradicted | Major | High |
| D-07 | Apparent remanent polarization 11.0 µC/cm2 | 3 | Contradicted | Critical | High |
| D-08 | Switching persists to the bilayer | 3 | Unsupported | Critical | High |
| D-09 | Coercive field of 0.9 MV/cm | 3 | Unsupported | Critical | High |
| D-10 | Coercive field independent of thickness | 3 | Unsupported | Critical | High |
| D-11 | Device-to-device spread below 5% | 2 | Partially Supported | Major | High |
| D-12 | Lateral hysteresis from in-plane switching | 3 | Partially Supported | Minor | High |
| D-13 | Ionic drift argued against | 2 | Partially Supported | Minor | Medium |
| E-01 | Endurance of 10^7 cycles | 2 | Unsupported | Critical | High |
| E-02 | Fatigue then leakage at 12 V | 1 | Supported | none | Medium |
| E-03 | Stable partial switching at 8 V | 2 | Unsupported | Major | Medium |
| E-04 | No loss and ten-year retention | 2 | Unsupported | Critical | High |
| F-01 | ZrO2 counterclockwise loop implies a ferroelectric channel | 2 | Partially Supported | Major | Medium |
| F-02 | Two-state memory operation of the HfO2 FeS-FET | 2 | Partially Supported | Minor | High |
| F-03 | Response to short pulses | 1 | Supported | none | High |
| G-01 | β-In2Se3 hosts a bistable polar order | 3 | Partially Supported | Major | Medium |
| G-02 | Both components, switched by a vertical field | 3 | Unsupported | Critical | High |
| G-03 | β conventionally classed paraelectric; question open | 1 | Supported | none | Medium |
| G-04 | Prior MBE work lacks reversal and quantified values | 1 | Supported | none | Medium |
| G-05 | One film serves as capacitor layer and transistor channel | 2 | Partially Supported | Major | High |
| G-06 | Scalable platform for low-power non-volatile electronics | 3 | Unsupported | Critical | High |
| G-07 | Lowest coercive field below 3 nm | 3 | Unsupported | Major | High |
| G-08 | Combination not reported for other 2D ferroelectrics | 2 | Cannot Evaluate | Minor | Low |
| G-09 | 3D ferroelectrics degrade when thinned | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Filgueira e Silva et al., arXiv:2410.16084 | full_text | confirmed |
| C-002 | Balke et al., ACS Nano 9, 6484 (2015) | full_text | confirmed |
| C-003 | Wu et al. [32] | full_text | confirmed |
| C-004 | Si et al. [8] | full_text | confirmed |
| C-005 | Cho et al. [29] | full_text | confirmed |
| C-006 | Athena et al. [20] | full_text | confirmed |
| C-007 | Wu et al. [25] | full_text | confirmed |
| C-008 | Lee et al. [19] | abstract | confirmed |
| C-009 | Lee et al. [16] | full_text | confirmed |
| C-010 | Čechal, arXiv:2512.24756 | full_text | confirmed |
| C-011 | Miao et al., arXiv:1408.5982 | full_text | confirmed |
| C-012 | Han et al. [14] | none | unverified |
| C-013 | Xu et al. [18] | none | unverified |

## Appendix C: Limits of this review

- [14] and [18] were not reached; [22], [23], [28], [55], [69], [70] and the benchmark references of Fig. 3 and Fig. 4f were not opened.
- [8], [20], [29] and [32] were read as preprints.
- Checklist benchmarks for STEM and DFT practice are unverified judgement.
- No raw data or code were available; plot values were read from the PDF figures.
- The charge-bound argument takes the SiO2 capacitance from the paper's reference capacitor and a typical SiO2 breakdown field of about 10 MV/cm (recalled, not from a source opened here); it holds against the paper's own capacitance without the breakdown figure. The device I–V loops suggest a capacitance up to about 6 pF, which the review cannot explain. On that figure the findings on the switched charge and the bilayer value stand, while the bound on its own no longer decides the 8 V endurance run, most of the adjusted-voltage run or the positive-branch retention.
