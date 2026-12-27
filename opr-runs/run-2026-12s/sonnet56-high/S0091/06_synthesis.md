# Review of "Operando Surface Probe Microscopy Reveals Electrochemical Origins of Reliability Variability in Hafnia Ferroelectrics"

| | |
|---|---|
| Paper | arXiv:2609.37516, v1 |
| Notices on the paper | none found (arXiv abstract page, opened 22 December 2026) |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that repeated biased scanning of Y:HfO2 films on La0.67Sr0.33MnO3 (LSMO) makes regions near leaky electrodes roughen and blister, while regions near ferroelectric electrodes stay smooth and rise by 2 to 3 nm. It explains this by oxygen exchange between LSMO and Y:HfO2, attributes leakage to electrons from oxygen evolution, and reports that changed cooling conditions give 100 % ferroelectric capacitors. The topographic contrast, the blisters and the height rise are shown in the specimens examined. The mechanism and the processing fix are not. The most important reason is that nothing but a device count is shown for the optimized film, so what the change did to it is unknown (G-02, G-06). Two further problems are as serious: oxidizing a manganite contracts its lattice, so LSMO oxidation cannot by itself produce the rise (F-02), and the measured current would use far more oxygen than the volume holds unless tip speeds were unusually high (F-06).

**In plain language.** The authors poked thin ferroelectric films with a sharp conducting tip while applying a voltage and watched the surface change. Good-behaving areas swelled slightly and bad-behaving areas bubbled, and that difference is visible in their images. Their explanation in terms of oxygen moving between layers is only partly supported and in one step points the wrong way. They say a changed cooling recipe made every device work, but they report only one film and no measurement of what changed in it.

## 2. What the paper establishes

- **Films and devices.** The reported surface is smooth, with 2.4 Å RMS roughness (A-04). The ferroelectric and leaky films give very similar diffraction scans (A-06). Capacitor behaviour differs widely between these similar films (B-01, B-04), and the ferroelectric ones needed some cycling or a large first voltage (B-03).
- **Biased scanning.** In a region near a leaky electrode, roughness jumps from about 2 Å to about 1.5 nm (C-01), and scanning an area that had been left out reproduces the deformation, which ties it to the biased scan (C-03). In the current map shown, current sits mainly in the newly deforming strip (C-04).
- **The contrasting region.** Near a ferroelectric electrode roughness stays below 4 Å over 14 scans (C-06), including voltages above those used on the leaky region (C-09), and no current is seen above the picoampere floor (C-08). The scanned square is raised by about 2 nm (D-01), and no 180° phase reversal appears in the pristine PFM spectrum (D-05).
- **Cross-sections.** A dark interfacial layer of about 2 nm appears in the scanned half of a lamella (E-01), and its size agrees with the AFM height change (E-02), a useful independent check. Blisters and interfacial cavities are clearly imaged in the leaky specimen (E-03). The Mn L3/L2 ratios of the pristine leaky specimen vary strongly between regions (E-10).
- **Processed film.** One film gave 10 ferroelectric capacitors out of 10 (G-03).

Taken together: under the same kind of biased scanning, the regions examined from leaky and ferroelectric films behave very differently. That contrast is a real observation and worth following up.

## 3. Main problems

### 3.1 Critical

#### I-1: The processing fix is not documented or examined (G-01, G-02, G-05, G-06)

The paper states that optimizing the cooling rate and pressure homogenized the Mn oxidation state, kept the ferroelectric phase, and suppressed the competing electrochemical pathways. Neither the main text nor Figs. S1–S7 show any XRD, P–E, PUND, EELS, lattice map or biased-AFM data of the optimized film (G-02, G-05, G-06). The starting conditions and any series of conditions are also absent: the Methods give one recipe (cooling at 6 °C/min under 10 mbar), and p. 5 says all three film types were "processed under identical optimized conditions" (G-01). The only result is the device count. *What would resolve it:* a table of growth conditions and yields for every film, and the same XRD, PUND, EELS and biased-scanning measurements on the optimized film.

#### I-2: LSMO oxidation cannot by itself give the height rise (F-02)

Oxygen vacancies expand perovskite manganites [C-001], and the LSMO out-of-plane parameter grows when LSMO loses oxygen under bias [C-002]. Oxidation therefore shrinks it. Calculation, using the values of [C-002]: going from the as-grown 384 pm to the brownmillerite mean of 410 pm is +6.8 %, or +2.0 nm on 30 nm. The observed 2 to 2.8 nm is about what nearly complete reduction would give, with the sign opposite to the claim; an oxidation of 0.1 oxygen per formula unit would give about −0.4 nm. Fig. 6B draws the LSMO itself thickening as it loses vacancies. In Fig. S6 the YHO keeps its thickness and the added thickness lies below it, where a dark layer of unreported composition appears. *What would resolve it:* layer-by-layer thickness, LSMO c-parameter and O K and Mn L spectra across that layer, pristine and scanned halves of one lamella.

#### I-3: The oxygen-evolution reaction and its current are not demonstrated (E-04, F-05, F-06)

The cavities under the domed film are consistent with gas, but no gas or reaction product is detected (E-04, F-05). Lattice-oxygen oxidation at this interface needs positive LSMO, while roughening begins during a scan labelled −9 V sample voltage (C-02), although the largest jump, at +9 V, does fit; the Methods leave the bias convention unclear (p. 14) (F-05). The only support for the electron current is that current and roughening coincide (F-06). Calculation: all the lattice oxygen under an assumed 0.3 µm × 20 nm current streak (10 nm YHO plus 30 nm LSMO, about 1.3 × 10⁷ atoms) supplies about 4 pC, which 50 nA delivers in about 80 µs; for streak times of 1 to 30 ms the measured charge is 12 to 370 times larger. The scan rate is not stated, and the conclusion would weaken if streaks lasted well under 1 ms. *What would resolve it:* the acquisition settings, current against time at a point, gas or isotope detection, and single-polarity scans on fresh areas in vacuum or dry gas.

### 3.2 Major

#### I-4: The oxygen-exchange account rests on mismatched numbers and an unstated direction (E-07, F-01, F-03)

The text gives Mn L3/L2 falling from 3.45 ± 0.22 to 2.91 ± 0.07 (p. 10); Fig. 5D shows about 2.78 (SD 0.09) falling to about 2.39 (SD 0.27), with no point at 3.45 (E-07). On a literature scale 3.45 would put manganese well below 3+ [C-004]. The figure does support a more oxidized average in one scanned lamella, but not homogeneity or an amount (F-01). The abstract has oxygen migrating into the ferroelectric layer after LSMO oxidation, while the Discussion's oxidation of LSMO with vacancies moving into YHO sends oxygen the other way, unless the abstract means later to-and-fro exchange during switching; oxygen in YHO is not measured (F-03). Exchange of this kind is reported for Hf0.5Zr0.5O2 on LSMO [C-002, C-011]. *What would resolve it:* calibrated, tabulated ratios from several lamellae, O K or iDPC data for both layers, and one stated direction of oxygen transfer.

#### I-5: Inhomogeneous LSMO is not shown to cause leakage or device variability (F-04, F-09)

One pristine leaky lamella has a wider spread of Mn ratios than one pristine ferroelectric lamella, and also a different mean. That is a correlation between two specimens, not an origin (F-04). No capacitor's outcome is linked to the LSMO beneath it, and capacitors 30 to 150 µm across would average over fine-scale variation (F-09). *What would resolve it:* valence maps under tested leaky and ferroelectric capacitors from several films.

#### I-6: Tip-scanned bare regions are reported as device behaviour (C-05, C-10, D-02, G-07)

Roughening, blistering, uniform uplift and transient current are each seen in single tip-scanned regions of bare film. No capacitor was examined before and after electrical stress (C-10, D-02). A biased tip in air can drive surface reactions that a buried stack need not show; hafnia's PFM response is known to depend on the surface electrochemical state [C-006]. Transience rests on one c-AFM frame, contact loss or delamination could produce it, and the leaky capacitors stay leaky in Fig. S2A (C-05). The general statement that scanning probes local electrochemistry holds as a topographic contrast, not as an identification of particular reactions in devices (G-07). *What would resolve it:* several regions and films, controls at zero bias and in dry gas, and cross-sections of stressed capacitors.

#### I-7: The height rise is not traced to wake-up (D-08)

PFM loops are shown only for the pristine and finally cycled states, so switching cannot be matched to the rise between scans 2 and 4. Capacitor wake-up is a separate experiment with a different electrode and field history. *What would resolve it:* PFM loops after each biased scan on one spot.

#### I-8: One film does not show reproducible 100 % yield (G-04)

Ten of ten on one film has an exact 95 % interval of 69 to 100 %. Against the best earlier film (6 of 8) Fisher's exact test gives p about 0.18; against the leaky film (0 of 9) the difference is clear. Capacitors on one film share a growth, so the process has been sampled once. *What would resolve it:* yields from several independent growths with the stated recipe.

## 4. Minor and cosmetic points

- A-01: a specular scan alone cannot show a single phase.
- A-02: the {111} data show a distortion that a strained orthorhombic cell also produces [C-003].
- A-03: 2θ = 29.80° gives d = 3.00 Å, not 2.98 Å; the inequality still holds.
- A-05: the image shown cannot establish atomically abrupt, unmixed interfaces.
- B-02: one PUND device, garbled polarization labels, a doubtful current unit, no spread.
- C-02: roughening starts during scan 5 (−9 V), not at scan 6.
- C-07: Fig. 3H starts near 1.25 Å, not 1.8 Å.
- Fig. 3I: its ferroelectric points are scans 1–4 and 7–11 of Fig. 3H renumbered 1–9, which the paper does not say (the contrast it shows still holds, C-09).
- D-03: the height still rises by about 40 % after scan 4; no plateau is shown.
- D-04: attributing later roughening to leakage has no current data behind it.
- D-06: the Fig. 4C caption says switching occurs in the pristine region; the text and data say it does not.
- D-07: one loop pair cannot exclude charging or electrochemical hysteresis [C-005].
- E-05: Mn is faintly visible in the blister; an Sr signal is not clear in the map.
- E-06: Joule heating is asserted without evidence.
- E-08: one of nine scanned points deviates strongly and is not discussed.
- E-09: the histogram centre is near 3.945 Å, not 3.92 Å, and XRD gives 3.857 Å.
- E-11: the wider lattice spread is shown; that it comes from oxygen content is not.
- F-07: reversible exchange is reported for a related stack but not tested here.
- F-08: LSMO oxygen deficiency is plausible but not measured against a calibration.
- G-08: the methods are combined, but the link to electrochemistry is after-the-fact correlation.
- G-09: a practical route is suggested, not yet shown to be general.
- Reference list: entries 1 and 7, 16 and 32, and 28 and 29 are duplicates; entry 2 lacks a title and entry 25 is incomplete. Fig. 6 has a panel labelled F and none labelled E.

## 6. References

- [25] (Nukala et al., Science 2021) supports in part: oxygen exchange and phase changes are reported for Hf0.5Zr0.5O2 on LSMO, read in its preprint form; its lattice data run against reading oxidation as the source of a rise (C-002).
- [8] (Yun et al.) supports in part: ferroelectric Y:HfO2 on LSMO, assigned there to an orthorhombic phase with rhombohedral distortion; no wake-up-free statement was found in the preprint (C-003).
- [10] and [11] support their use for the rhombohedral signature and wake-up-free switching, in Hf0.5Zr0.5O2 (C-008, C-007).
- [34] and [37] could not be accessed (C-010, C-009). A related preprint by the authors of [34] was read (C-011).
- Not cited, and relevant: the known ways in which charging mimics PFM hysteresis (C-005), and the control of hafnia ferroelectric response by surface electrochemical state (C-006).
- Reference [14] has a publisher correction that swaps back two curves in its Fig. 5 (C-012); it does not affect the paper's use of it.
- The paper cites a News and Views (reference [35], C-013), read as a publisher preview, but not the study by Kelley et al. (C-006).

## 7. Methods

- **Biased scanning.** The write-and-rescan control is good practice. Scan rate, pixel number, tip force, ambient and a zero-bias control are missing, and the two regions saw different sequences.
- **c-AFM.** Current and deformation coincide in the map shown. Range, compliance, scan rate and a clear bias convention are missing.
- **PFM.** The change in loop shape is large; off-field or on-field, drive dependence and repeat points are not given. Capacitor data independently show switching.
- **STEM-EELS.** Several regions are shown individually. There is no valence calibration, text and figure disagree, and lattice maps lack a stated internal reference.
- **Samples and statistics.** Diffraction of the two film types is compared directly. Films are not replicated or counted, and the optimized film is not characterized.
- **Consistency.** AFM and cross-section thickness agree; lattice parameters from XRD, histogram and text do not, and the sign of chemical expansion conflicts with the mechanism.
- **Availability.** Figures S1–S7 are included. No data or code statement is given.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1 to 3):

1. Growth conditions of all films, and XRD, PUND, EELS and biased-scanning data of the optimized film (G-01, G-02, G-05, G-06).
2. Layer-resolved thickness, LSMO c-parameter and O K and Mn L spectra across the dark layer, pristine against scanned on one lamella (F-02).
3. Scan rate and current-amplifier settings, current against time at a point, and gas detection under bias (F-06, F-05, E-04).

Then:

4. Mn ratios with fitting windows and standards, on several lamellae (E-07, F-01, F-04).
5. Matched voltage sequences on several regions and films, with zero-bias and dry-gas controls (C-05, C-10, D-02).
6. PFM after each scan on one spot (D-08).
7. Yields from several independent optimized films (G-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: leakage is transient | established in part |
| C-10: leaky devices roughen and blister | established in part |
| D-02: wake-up devices rise uniformly | established in part |
| F-01: homogeneous LSMO oxidation | established in part |
| F-02: that oxidation produces the height rise | contradicted |
| F-03: oxygen then migrates into the ferroelectric | established in part |
| F-04: leakage originates in inhomogeneous pristine LSMO | established in part |
| F-05: it promotes oxygen evolution at the interface | established in part |
| F-06: reaction electrons produce the leakage | not established |
| G-02: the processing change homogenized Mn valence | not established |
| G-04: reproducibly 100 % ferroelectric devices | established in part |
| G-06: the change suppresses the competing pathways | not established |
| G-07: surface scanning probes local electrochemistry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity from θ–2θ | 1 | Partially Supported | Minor | Medium |
| A-02 | Rhombohedral assignment | 2 | Partially Supported | Minor | Medium |
| A-03 | d-spacings | 1 | Partially Supported | Cosmetic | High |
| A-04 | Pristine roughness | 1 | Supported | none | High |
| A-05 | Sharp interfaces | 1 | Partially Supported | Minor | Medium |
| A-06 | Similar diffraction of the two kinds of film | 1 | Supported | none | High |
| B-01 | Leaky films | 1 | Supported | none | Medium |
| B-02 | Remanent polarization | 1 | Partially Supported | Minor | Medium |
| B-03 | A few cycles or a high field are needed | 1 | Supported | none | Medium |
| B-04 | Nominally identical films behave differently | 1 | Supported | none | Medium |
| C-01 | Sharp roughening of the leaky region | 2 | Supported | none | High |
| C-02 | No change up to scan 5 | 1 | Contradicted | Minor | High |
| C-03 | The unscanned strip deforms when scanned | 2 | Supported | none | High |
| C-04 | Current only where the surface is deforming | 2 | Supported | none | Medium |
| C-05 | Leakage is transient | 2 | Partially Supported | Major | Medium |
| C-06 | Ferroelectric region stays at the ångström scale | 2 | Supported | none | High |
| C-07 | Starting and end roughness | 1 | Contradicted | Minor | High |
| C-08 | No current on the ferroelectric region | 1 | Supported | none | Medium |
| C-09 | Contrast under a similar protocol | 2 | Supported | none | High |
| C-10 | Leaky devices roughen and blister | 2 | Partially Supported | Major | Medium |
| D-01 | About 2 nm elevation | 2 | Supported | none | High |
| D-02 | Uniform rise in wake-up devices | 2 | Partially Supported | Major | Medium |
| D-03 | Shape of the height curve | 1 | Partially Supported | Minor | High |
| D-04 | Later roughening is leakage | 2 | Unsupported | Minor | Medium |
| D-05 | Pristine region does not switch | 1 | Supported | none | Medium |
| D-06 | Caption says the pristine region switches | 1 | Contradicted | Cosmetic | High |
| D-07 | PFM confirms switchable polarization | 2 | Partially Supported | Minor | Medium |
| D-08 | The height rise is the wake-up | 2 | Partially Supported | Major | Medium |
| E-01 | A dark interfacial layer after scanning | 1 | Supported | none | High |
| E-02 | The layer matches the height change | 2 | Supported | none | Medium |
| E-03 | Blisters in the leaky region | 1 | Supported | none | High |
| E-04 | Blisters show electrochemical gas evolution | 2 | Partially Supported | Major | Medium |
| E-05 | Mn and Sr in the blister | 1 | Partially Supported | Minor | Medium |
| E-06 | Joule heating moved the cations | 2 | Unsupported | Minor | High |
| E-07 | Mn L3/L2 values | 2 | Contradicted | Major | High |
| E-08 | Uniform ratio, hence homogeneous oxidation | 2 | Partially Supported | Minor | High |
| E-09 | Lattice parameter of the ferroelectric sample | 2 | Contradicted | Minor | High |
| E-10 | Variable Mn ratio in the leaky sample | 2 | Supported | none | Medium |
| E-11 | Lattice spread reflects oxidation-state spread | 2 | Partially Supported | Minor | Medium |
| F-01 | LSMO is homogeneously oxidized during wake-up | 2 | Partially Supported | Major | Medium |
| F-02 | The oxidation produces the height increase | 2 | Contradicted | Critical | Medium |
| F-03 | Oxygen then migrates into the ferroelectric layer | 2 | Partially Supported | Major | Medium |
| F-04 | Leakage originates in inhomogeneous pristine LSMO | 2 | Partially Supported | Major | Medium |
| F-05 | Oxygen evolution at the LSMO/YHO interface | 2 | Partially Supported | Major | Medium |
| F-06 | Electrons from the reaction carry the leakage | 2 | Unsupported | Critical | Medium |
| F-07 | LSMO is a reversible reservoir | 2 | Partially Supported | Minor | Medium |
| F-08 | As-grown LSMO is oxygen deficient | 2 | Partially Supported | Minor | Low |
| F-09 | Inhomogeneity explains device-to-device variability | 2 | Unsupported | Major | Medium |
| G-01 | Systematic optimization of the cooling profile | 1 | Unsupported | Major | High |
| G-02 | The change homogenized the Mn oxidation state | 2 | Unsupported | Critical | High |
| G-03 | Ten of ten capacitors on one film | 1 | Supported | none | Medium |
| G-04 | Reproducibly 100 % ferroelectric devices | 2 | Partially Supported | Major | High |
| G-05 | Without altering the ferroelectric phase | 1 | Unsupported | Major | High |
| G-06 | The change suppresses the competing pathways | 2 | Unsupported | Critical | High |
| G-07 | Surface evolution is a probe of local electrochemistry | 2 | Partially Supported | Major | Medium |
| G-08 | Methods combined to link surface and interface | 2 | Partially Supported | Minor | High |
| G-09 | A practical route to reliability | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yao et al., Nat. Commun. 8, 14544 (2017) | full text | confirmed |
| C-002 | Nukala et al., Science 372, 630 (2021), preprint | full text | confirmed |
| C-003 | Yun et al., Nat. Mater. 21, 903 (2022), preprint | full text | confirmed |
| C-004 | Beekman et al., arXiv:1102.4004 | full text | confirmed |
| C-005 | Balke et al., ACS Nano 9, 6484 (2015), accepted manuscript | full text | confirmed |
| C-006 | Kelley et al., Nat. Mater. 22, 1144 (2023), preprint | full text | corrected |
| C-007 | Nukala et al., Ferroelectrics 569, 148 (2020) | full text | confirmed |
| C-008 | Wei et al., Nat. Mater. 17, 1095 (2018), preprint | full text | confirmed |
| C-009 | Varela et al., Phys. Rev. B 79, 085117 (2009) | metadata | unverified |
| C-010 | Shao et al., Nano Lett. 24, 1231 (2024) | metadata | unverified |
| C-011 | Shao et al., arXiv:2106.10837 | full text | confirmed |
| C-012 | Schroeder et al., publisher correction, Nat. Rev. Mater. 7, 670 (2022) | full text | confirmed |
| C-013 | Hong, News and Views, Nat. Mater. 22, 1049 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- The journal versions behind C-002, C-003, C-006 and C-008 were not read; preprints were used. The cited articles behind C-009 and C-010 were not reached, and only the publisher preview of C-013.
- Only a small part of the reference list was read in depth; the other references were not checked against their use beyond their records.
- Plot values were read by eye from renderings of the PDF, with the tolerances given in the claim blocks; the layer thicknesses read from Fig. S6 (F-02) and the matching of Fig. 3I to Fig. 3H are of the same kind. No raw data or code are available.
- Scan rate, current-amplifier settings and the bias convention are not stated, which limits the charge estimate (F-06) and the polarity argument (F-05).
- The chemical-expansion estimate (F-02) uses lattice values of one related study and linear scaling.
- No image forensics was carried out; panel independence was judged by eye.
