# Review of "Intrinsically stretchable radiofrequency carbon nanotube transistors and integrated circuits"

| | |
|---|---|
| Paper | arXiv:2612.40218v1 |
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

The paper reports dual-gated carbon nanotube transistors built from a soft material stack, with large on-current and transconductance, a subthreshold swing down to 67 mV/dec, low-voltage inverters, ring oscillators and measured cutoff frequencies of hundreds of MHz. The device advance over the plotted stretchable work is large and visible in the figures. Several headline statements go further than the data: no circuit operates at 13.56 MHz (the highest oscillation frequency is 2.6 MHz), the radiofrequency transistors are never strained, 536 MHz and 1.2 GHz are the best of 16 devices, nothing is shown at 110 mV or for picowatt power, and several text ratios disagree with the paper's own figures. There is no Methods section.

**In plain language.** The team made small, soft-material transistors that perform much better than earlier stretchable ones. They have not shown that their circuits can run at the radio frequency used by contactless tags, or that the fastest transistors still work when stretched. Some numbers in the text do not match the graphs.

## 2. What the paper establishes

- Dual gating lowers both channel and contact resistance in TLM data (A-05).
- One 700 nm device reaches about 94 µA/µm and 22 µS/µm, and these agree with each other on integration (B-01); gm is well above the plotted stretchable devices and close to the plotted flexible ones (B-02, B-11).
- Mobility averages with device counts (B-07); total resistance over ten times below the plotted prior stretchable values (D-10).
- Submicrometre RF test structures (D-01), with a best f_T,ext near 536 MHz unstrained (D-03).
- Intrinsic gain about 1500 at low current in one 10 µm device (E-02).
- Oscillation at 0.3 V (E-11), inverse stage delays of 18 MHz at 4 V and about 26 MHz at 7 V (E-14), and inverter gain and supply voltage far better than the plotted stretchable inverters (E-17).

Methods done well: per-length device counts with standard errors, a three-way gating comparison in TLM, sixteen RF devices shown individually with f_max as well as f_T, and a 56-site inverter map.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: No circuit operates at the RFID carrier frequency (E-15)

The abstract's "26.3-MHz switching frequencies meeting RFID requirements" is the inverse stage delay, 2N times the oscillation frequency. Fig. 3L gives f_o = 1.84 MHz and 18.4 MHz at 4 V; Fig. 3M gives 2.6 MHz at 7 V, hence about 26 MHz for five stages. No shown circuit signal exceeds 2.6 MHz, and nothing is clocked at, divided from or demodulated from 13.56 MHz. The abstract gives no supply voltage and the body text does not state the 26.3 MHz figure. The narrower statement that stands: stage-switching frequencies exceed 13.56 MHz at 4 V and above (the paper's own definition of the threshold, pp. 2 and 6; E-14), which is necessary for HF RFID logic but does not show it. The wording "operating above" the carrier (section title, p. 6; conclusion) should go unless a frequency divider or demodulator is driven at 13.56 MHz at a stated supply and power.

![Ring-oscillator output spectra: the highest fundamental is 2.6 MHz at 7 V](figures/fig3M_ro_spectra.png)

*The strongest peak at each supply is the oscillation frequency; none is near 13.56 MHz. From Fig. 3M (with L) of Nishio et al., arXiv:2612.40218v1; cropped.*

#### I-2: The RF transistors are not shown to be stretchable, and headline values are best devices (D-05, D-06)

No S-parameter measurement is made under or after strain (Fig. 4; Fig. 2K concerns other measurements at VDS −0.5 V). "Beyond 536 MHz/1.2 GHz" are the maxima of 16 devices: medians read from Fig. 4H, I are about 450 MHz and 0.7 GHz, and one device reaches 1.2 GHz after a de-embedding that is not described. The narrower statement that stands: CNT transistors made from a stretchable-material stack reach f_T,ext up to about 540 MHz unstrained. f_T and f_max versus strain would settle it.

#### I-3: RF comparison and "circuits in the RF regime" (D-09, F-01)

Fig. 4J places this work at the low end of the plotted flexible RF transistors, above only the IGZO points. f_max,ext is about 50–110 MHz (Fig. 4H) and is not quoted. Flexible carbon nanotube transistors with f_T 152 GHz and f_max 102 GHz have been reported [C-004]. RF data exist for single transistors only; no integrated circuit works at RF.

#### I-4: The lowest-voltage and power claims lack data or disagree with Fig. 3H (E-05, E-06, E-07)

The text gives gain above 60 at 200 mV; Fig. 3H shows about 23 there and exceeds 60 only from 0.4 V, and the slope of the 200 mV curve in Fig. 3G (about 25–40) agrees. No curve at 110 mV is shown, no rail current or condition supports 5.2 pW and 164.8 pW, and the VSS voltage of the pseudo-CMOS circuit is never given. Inverter operation with positive noise margins at VDD 200 mV is shown (Fig. 3G). The 110 mV curves, VSS and measured rail currents would settle it.

![Inverter gain against supply voltage: about 23 at 0.2 V](figures/fig3H_gain_vs_vdd.png)

*The lowest red star, at 0.2 V, lies near 23, not above 60. From Fig. 3H of Nishio et al., arXiv:2612.40218v1; cropped.*

#### I-5: The steep-swing and "subthreshold" operating points (B-06, E-01)

67 mV/dec is read between about 3×10⁻¹³ and 3×10⁻¹² A/µm (Fig. 2F), where Fig. 2B shows gate current of the same size; one curve is shown. Separately, the bias points labelled subthreshold in Fig. 3D, E draw 30–60 nA/µm and change by only a factor of two over 0.3 V of gate voltage; gm/I_D there is about 4.6 V⁻¹ (equivalent to about 500 mV/dec). The high gain is real at those points, but it is not shown to come from the steep-swing regime. Transfer curves of the gain device with the points marked, and SS statistics with both sweep directions, would settle it.

#### I-6: Text comparisons that the paper's own figures do not support (B-05, E-03, E-16)

| Text | Figure shows |
|---|---|
| on-current 47×, gm 28× the previous best | about 14× and 10× (Fig. 2G, H); [15] abstract gives about 2 µA/µm [C-001] |
| intrinsic gain several orders above stretchable devices | about 5× the best plotted one (Fig. 3F) |
| ring oscillators on par with flexible ones | best flexible about 100× faster (Fig. 3N) |

In each case the work remains better than prior stretchable devices; the size of the margin, or parity with flexible circuits, is what changes.

#### I-7: Strain claims without data (C-01, E-08)

Operation to 75 % strain and stable inverters under strain are stated with no figure or number. Cycling data at 50 % exist for transistors only (C-02). Strain-series curves would settle it.

#### I-8: Channel-resistance dominance stops short of the submicrometre devices (A-04)

TLM covers 2–20 µm. Extrapolating Fig. 2E to 0.7 µm gives channel and contact contributions of roughly 0.06–0.10 and 0.07 MΩ·µm, so contacts are about 40–55 %. Dominance holds for lengths of 2 µm and above. TLM including 0.5–1 µm channels would settle it.

## 4. Minor and cosmetic points

- **A-01** (Partially Supported): Dual-gate devices are evidenced; the process cannot be reproduced from the text.
- **A-02** (Cannot Evaluate): The C–V measurement said to give CET is not shown.
- **A-03** (Cannot Evaluate): The full text needed to check the universal statement was not read.
- **A-06** (Partially Supported): The figure is at 3 V while the text quotes 4 V; no uncertainty.
- **A-07** (Cannot Evaluate): The comparison value is not given and the source text was not accessible.
- **A-08** (Unsupported): The mechanism is proposed, not tested.
- **A-09** (Unsupported): Nothing shown reaches the stated density.
- **B-03** (Contradicted): Fig. 2C exceeds the stated maximum.
- **B-04** (Partially Supported): The plotted value is below the quoted average.
- **B-08** (Contradicted): The paper's own trace exceeds the bound.
- **B-09** (Cannot Evaluate): No data for hysteresis are shown.
- **B-10** (Contradicted): Intrinsic delay improves about 50×, not over 100×; the energy-delay product does improve over 100× (Fig. 2J).
- **B-12** (Partially Supported): The stability gain is shown; its cause is not isolated.
- **C-02** (Partially Supported): Shown for on-current and leakage, one strain direction, n = 3.
- **D-02** (Partially Supported): The slope holds only over part of the band.
- **D-04** (Partially Supported): Best of 16, extrapolated, with de-embedding not described.
- **D-07** (Unsupported): No channel-length data for RF are shown.
- **D-08** (Contradicted): The numbers differ by more than a factor of 20.
- **E-04** (Unsupported): Neither mechanism is measured.
- **E-09** (Unsupported): The transistor figure does not follow from the inverter count.
- **E-10** (Cannot Evaluate): Neither inverter's size can be checked.
- **E-12** (Cannot Evaluate): Priority could not be checked.
- **E-13** (Unsupported): The shown output swing does not demonstrate robust switching.
- **F-02** (Contradicted): Stretchable diodes at 13.56 MHz were already reported.
- **F-03** (Unsupported): Outlook not tested by any demonstration.
- Fig. 3N legend numbers [29]–[37] are offset by one from the reference list; [38] lacks a page number and [44] a title.
- Possible further check, not given a verdict: gm at |VDS| 0.1 V for the 700 nm device (≈0.55 µS/µm, Fig. 4E) is about five times the 1 µm value (≈0.1, Fig. 2H), more than the length ratio explains.

## 6. References

[15] (Zhong et al. 2024) is the relevant prior work; its abstract gives about 2 µA/µm, which does not support the 47× ratio [C-001]. It carries an Author Correction [C-005] that was not read. [21] could only be read in abstract, which settles neither use [C-002]. Two works the paper does not cite bear on its comparisons: stretchable diodes at 13.56 MHz [C-003] and flexible CNT transistors with f_T 152 GHz [C-004]. References [37]–[46] and [28]–[35] were not opened.

## 7. Methods

No Methods section, supplement or data statement is provided, and references [47]–[70] are uncited in the main text. DC statistics and TLM comparisons are sound as far as shown; extraction formulae, C–V, de-embedding, rail voltages, power conditions and strain protocols are absent [C-006].

## 8. What would settle the open questions

Most decisive first: (1) a circuit demonstration at 13.56 MHz, or narrower RFID wording; (2) RF measurements under strain with medians reported; (3) 110 mV curves, VSS and rail currents; (4) the transfer curve of the gain device; (5) corrected ratios with the reference values; (6) strain series; (7) posting the methods, de-embedding structures and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: first in subthreshold and RF regimes, transistors and ICs | established in part |
| A-04: channel-resistance-dominated down to submicron | established in part |
| E-06: 110-mV picowatt-level logic | established in part (200 mV operation only) |
| E-14: 26.3 MHz stage switching frequency | established |
| E-15: ring oscillators meet RFID requirements | established in part (stage delay only) |
| D-05: first stretchable RF transistors beyond 536 MHz / 1.2 GHz | established in part |
| D-06: RF transistors intrinsically stretchable | established in part |
| B-06: SS down to 67 mV/dec | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dual-gate soft stack | 2 | Partially Supported | Minor | Medium |
| A-02 | CET of 18.3 nm | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | No earlier EOT below 60 nm | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Channel-resistance-dominated down to submicron | 2 | Partially Supported | Major | Medium |
| A-05 | Dual gating lowers both resistances | 2 | Supported |  | High |
| A-06 | Effective contact resistance below 36 kΩ·µm | 2 | Partially Supported | Minor | Medium |
| A-07 | Contact resistance ten times better than [15] | 2 | Cannot Evaluate | Minor | Low |
| A-08 | Mechanism: electrostatic contact doping | 2 | Unsupported | Minor | Medium |
| A-09 | 700,000 transistors per cm² | 3 | Unsupported | Minor | Medium |
| B-01 | Submicron on-current and transconductance | 2 | Supported |  | Medium |
| B-02 | gm comparable to flexible, above stretchable | 2 | Supported |  | Medium |
| B-03 | 1 µm on-current, average and maximum | 2 | Contradicted | Minor | High |
| B-04 | 1 µm transconductance | 2 | Partially Supported | Minor | Medium |
| B-05 | 47× and 28× over the previous best | 3 | Contradicted | Major | High |
| B-06 | Subthreshold swing of 67 mV/dec | 2 | Partially Supported | Major | Medium |
| B-07 | Field-effect mobility | 2 | Supported |  | Medium |
| B-08 | Gate leakage below 100 fA/µm | 1 | Contradicted | Minor | High |
| B-09 | Hysteresis of 4.9 mV | 1 | Cannot Evaluate | Minor | Medium |
| B-10 | Delay and EDP over 100× better | 3 | Contradicted | Minor | High |
| B-11 | Record DC performance among stretchable transistors | 3 | Supported |  | Medium |
| B-12 | EGaIn improves bias stability | 2 | Partially Supported | Minor | Medium |
| C-01 | Operation up to 75 % strain | 2 | Unsupported | Major | High |
| C-02 | Cycling and deformation | 2 | Partially Supported | Minor | Medium |
| D-01 | RF device layout | 1 | Supported |  | Medium |
| D-02 | −20 dB/dec roll-off | 2 | Partially Supported | Minor | Medium |
| D-03 | Extrinsic f_T of 536 MHz (best device) | 2 | Supported |  | Medium |
| D-04 | Intrinsic f_T of 1.2 GHz | 2 | Partially Supported | Minor | Medium |
| D-05 | First stretchable RF transistors beyond 536 MHz / 1.2 GHz | 3 | Partially Supported | Major | Medium |
| D-06 | RF transistors are intrinsically stretchable | 3 | Partially Supported | Major | High |
| D-07 | f_T and f_max scale with channel length | 2 | Unsupported | Minor | High |
| D-08 | f_T agrees with RO frequencies | 1 | Contradicted | Minor | High |
| D-09 | Comparable to flexible RF transistors | 3 | Partially Supported | Major | High |
| D-10 | Total resistance 58 kΩ·µm | 2 | Supported |  | Medium |
| E-01 | Highest gain in the 'subthreshold region' | 2 | Partially Supported | Major | Medium |
| E-02 | Intrinsic gain above 1,000 | 2 | Supported |  | Medium |
| E-03 | Several orders above stretchable devices | 3 | Contradicted | Major | High |
| E-04 | CLM and DIBL limit output resistance | 2 | Unsupported | Minor | Medium |
| E-05 | 200 mV inverters with gain above 60 | 3 | Contradicted | Major | High |
| E-06 | 110 mV logic | 3 | Partially Supported | Major | High |
| E-07 | Picowatt static and dynamic power | 3 | Unsupported | Major | High |
| E-08 | Inverters stable under strain | 2 | Unsupported | Major | High |
| E-09 | Inverter and transistor yield | 2 | Unsupported | Minor | High |
| E-10 | Footprint nine times smaller | 2 | Cannot Evaluate | Minor | Low |
| E-11 | Oscillation at 0.3 V | 2 | Supported |  | Medium |
| E-12 | Lowest-voltage flexible or stretchable RO | 3 | Cannot Evaluate | Minor | Low |
| E-13 | Robust switching at 0.3 V | 2 | Unsupported | Minor | Medium |
| E-14 | Stage switching frequency up to 26 MHz | 2 | Supported |  | Medium |
| E-15 | ROs meet RFID requirements | 3 | Partially Supported | Major | Medium |
| E-16 | On par with flexible ROs | 3 | Contradicted | Major | High |
| E-17 | Inverter limitations overcome | 2 | Supported |  | Medium |
| F-01 | First in both subthreshold and RF regimes | 3 | Partially Supported | Major | Medium |
| F-02 | Prior stretchable devices were low-frequency | 1 | Contradicted | Minor | Medium |
| F-03 | Foundation for integrated skin systems | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhong et al. 2024, Nature | abstract | confirmed |
| C-002 | Wang et al. 2023, Science | abstract | confirmed |
| C-003 | Matsuhisa et al. 2021, Nature | abstract | confirmed |
| C-004 | Xia et al., flexible CNT RF transistors (arXiv version) | full_text | confirmed |
| C-005 | Author Correction to Zhong et al. | metadata | unverified |
| C-006 | Cheng et al. 2022, FET reporting guidelines (arXiv version) | full_text | corrected |

## Appendix C: Limits of this review

No supplementary material or methods were available. [15], [21] and [C-003] were read in abstract only; the content of the Author Correction was not read; the benchmark references in Figs. 3 and 4 were not opened. Priority claims were tested only by a few web searches. Values read from figures carry the reading uncertainties given in 00_extraction.md. The core checklist benchmark sources were not opened.

