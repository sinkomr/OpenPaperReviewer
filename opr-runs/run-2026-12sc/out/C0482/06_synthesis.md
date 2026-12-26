# Review of "Localized Thermometry via Dayem Bridges Integrated on Superconducting Qubit Chips"

| | |
|---|---|
| Paper | arXiv:2607.06670, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Pd/Ti Dayem-bridge thermometers fabricated on a transmon chip, read out by switching current, and compared with the mixing-chamber (MXC) thermometer and qubit temperatures. The bridges work as on-chip indicators: their critical current falls monotonically above about 50 mK, the sweeps are clean and one bridge is stable over 28 minutes. The claim of validated quantitative thermometry holds only in part. By the paper's own Fig. 4, two of the three thermometers read 15–22 mK below the qubit reference between 75 and 100 mK; only Thermometer 3, whose data Fig. 2 appears to show, stays within about 8 mK from 45 to 120 mK. The likely reason is that one calibration curve, built from constants measured on other devices, is applied to all three; why the devices differ is not established.

**In plain language.** The authors put tiny thermometers on a quantum-computer chip. The thermometers respond to temperature, but two of the three disagree with the reference by about a fifth of its value. Below about 50 thousandths of a degree above absolute zero they stop responding, which is where qubits usually operate.

## 2. What the paper establishes

- Co-fabricated bridges give sharp switching steps readable through a SQUID array with a simple bias line (B-01, F-02), and Ic saturates below about 50 mK (C-01).
- One bridge repeats to within one current step, about 1.5 mK, over 28 minutes (C-04); the caption's temperature conversion recomputes (C-07).
- The maximum-slope point of the model curve is stated correctly (A-03).
- The calibration curve in Fig. 2b is not fitted to the data plotted with it, so the agreement shown for that bridge is a genuine comparison (C-03).
- A preliminary test finds no significant T2 Ramsey change on one qubit during thermometer sweeps, and says it is preliminary (E-06).
- Background and outlook statements on the difficulty of millikelvin thermometry and on pulsed readout stand (F-05, F-06).

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Agreement with qubit and MXC thermometry holds for one bridge of three (D-02, D-03, C-03, C-08)

The abstract claims agreement "over the relevant temperature range", and p. 4 says the bridges "capture the correct temperature". From the vector coordinates of Fig. 4, qubit median minus reading at 75–100 mK is 18–22 mK for Thermometer 1, 16–22 mK for Thermometer 2 and 4–8 mK for Thermometer 3. Against MXC, Thermometers 1 and 2 are 11–17 mK low. All three read 44–49 mK when the MXC is at 15–30 mK, and about 20 mK low at 150 mK. No uncertainty or agreement criterion is stated. Fig. 2b shows one unnamed bridge; inverting Eq. 1 on its points reproduces the Thermometer 3 values. What stands: a monotonic on-chip response from about 50 to 120 mK with absolute error up to about 20 mK.

![Offsets between bridge readings and the qubit reference](figures/fig4_offsets.png)

*Thermometers 1 and 2 dip to about −20 mK near 95 mK while Thermometer 3 stays within 8 mK. Redrawn from the data of Fig. 4 of Lachman et al., arXiv:2607.06670v1, as differences from the qubit median; 45–120 mK only.*

#### I-2: The calibration law and constants are not established for these devices (A-04, B-03; see also A-01)

Eq. 1 is introduced as the law for a short weak link. Opened papers on Dayem bridges use that (1−t²)^(3/2) form for wire-like bridges [C-002] and Kulik–Omelyanchuk theory for short ones [C-003]; Bardeen's review itself was not opened [C-006, unverified]. No bridge dimensions are given. Tc = 166 mK is the midpoint of a resistive transition running from about 115 to 225 mK on a similar device, still about 20 Ω at 120 mK. Ic(0) was fitted, on another similar device, against the MXC temperature. A per-bridge measured calibration would replace all of this.

#### I-3: The sensitive range is only partly below 100 mK (C-09)

By the paper's criterion (0.55–0.95 Tc) the range is 91–158 mK. The response is useful from about 50 mK, and absent below, where qubits normally operate.

#### I-4: Correlation with coherence does not yet show diagnostic value (E-03)

Bridge reading and T2 Ramsey both follow the swept MXC temperature, which would be true of any thermometer. T2 already falls from about 11 to 8 µs below 45 mK where the bridges are flat. No mechanism is identified.

#### I-5: "Non-invasive" rests on one qubit at one temperature (E-05)

With n = 15 and 8 and a spread of about 1.1 µs (estimated from the plot), the detectable T2 change is about 1.35 µs, a third of the value. T1, excited-state population and base temperature are untested.

#### I-6: Scalability is not demonstrated (F-01)

Three bridges at one chip edge are shown. Bias and SQUID channels and pad area for many bridges are not addressed.

## 4. Minor and cosmetic points

- A-01: the (1−t²)^(3/2) law is not the accepted law for a short link (opened sources use it for wire-like bridges [C-002] and Kulik–Omelyanchuk theory for short ones [C-003]); the unfitted curve still follows the bridge shown.
- A-02: two constants fix T only if Eq. 1 holds for the measured switching current.
- A-05: the titanium data are not shown.
- A-06: the film is a Pd/Ti bilayer added by a separate liftoff.
- A-07, A-08: robustness and absence of decoherence are asserted without a with/without test.
- B-02: plotted Ic values sit on the 0.2525 µA sweep grid; the fit procedure described would not by itself give that.
- C-02: the saturation is observed, but electron decoupling as its cause is not tested (phase slips, noise, the calibration law); p. 4 and p. 6 present causes as to be explored, while the conclusion calls the decoupling observed.
- C-05: "long-term" stability is 28 minutes.
- C-06: no temperature resolution is stated, although the abstract says it is characterized.
- D-01: the abstract says simultaneous; the methods say sequential.
- D-04: the qubit medians at 15 and 30 mK (16 and 14.5 mK) are not resolvable as described: for an assumed 3–6 GHz the thermal population is below 10⁻⁴, and the estimated floor with about 75 % fidelity is 25–55 mK (frequencies and protocol are not given; elsewhere a dedicated measurement saturated at 0.1 %, 35 mK [C-001]). The comparison from 45 mK up is less affected.
- D-05: the 75 % and 10,000-shot requirements are choices, not results.
- D-06: the offered reason for Thermometer 3 does not work. Room-temperature resistances differ by 0.1 %, worth about 0.1 mK near 82 mK; the observed 13 mK would need about 15 % in Ic. The cause of the spread is open.
- D-07: device spread reaches 23 mK, not only "on the order of 10 mK".
- E-01: T1 shows no clear trend.
- E-02 (cosmetic): the 15 mK T2 median plots as about 11.0 µs, text 11.5.
- E-04: the proxy use is shown only above about 60 mK in one package.
- E-07: "no dissipative elements" conflicts with the self-heating discussion.
- F-03 (cosmetic): reference [13] is a GaAs photocathode paper, not Coulomb blockade thermometry.
- F-04: larger pads in earlier work are not quantified or cited at that sentence.
- The arXiv comment field reads 18 pages; the PDF has 7.

## 6. References

[6] Jin et al. supports its use [C-001, corrected in verification: the review had misstated the source's measurement error]. [18] Zgirski et al. supports the pulsed scheme and e-beam fabrication, and mentions large pads without a size [C-004]. [10] Lvov et al. supports the stated limits of qubit thermometry [C-007]. [13] does not support Coulomb blockade thermometry [C-005, abstract]. [21] Bardeen could not be accessed [C-006]. [25] could not be confirmed: its preprint does not describe the series-array readout [C-008]. Other records match.

## 7. Methods

Sound: raw switching curves are shown, the Fig. 2b curve is independent of the plotted points, distributions are shown for qubit data, and the crosstalk test is labelled preliminary. Gaps: sweep parameters and switching statistics; per-device calibration and uncertainties; qubit-population protocol, frequencies and floor; intervals on the crosstalk test; identity of the bridge in Fig. 2; no data statement.

## 8. What would settle the open questions

1. **Calibrate each of the three bridges** against a reference thermometer, with a filtered, stated sweep, and show residuals and uncertainties (I-1, I-2, D-06).
2. **State the qubit-thermometry protocol**, frequencies, assignment errors and resolution floor (D-04).
3. Give bridge geometry and coherence length, and compare Eq. 1 with a short-link model (I-2, A-01).
4. Vary ramp rate, duty cycle, filtering and pad size at base temperature (C-02).
5. Show a case where the chip temperature differs from the MXC and the bridge detects it (I-1, I-4).
6. Interleaved on/off T1, T2 and population at base temperature on several qubits, with an equivalence margin (I-5).

Item 1 is the smallest step that would resolve the largest findings (I-1, I-2); none is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-08: local, quantitative on-chip temperature | established in part |
| C-09: sensitive range moved into the sub-100 mK regime | established in part |
| C-03: follows the Bardeen relation down to about 50 mK | established in part |
| D-02: agreement validates against qubit thermometry | established in part |
| E-03: utility for diagnosing decoherence | established in part |
| E-05: simple and non-invasive | established in part |
| F-01: scalable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bardeen law for a short weak link | 1 | Contradicted | Minor | Medium |
| A-02 | Tc and Ic(0) suffice | 1 | Partially Supported | Minor | Medium |
| A-03 | Sensitive range and maximum | 1 | Supported |  | High |
| A-04 | Tc of 166 mK | 2 | Partially Supported | Major | High |
| A-05 | Titanium range | 1 | Cannot Evaluate | Minor | High |
| A-06 | One lithography step, one film | 1 | Partially Supported | Minor | Medium |
| A-07 | Robustness to processing and discharge | 1 | Unsupported | Minor | Medium |
| A-08 | Superconducting, so no decoherence channel | 2 | Unsupported | Minor | Medium |
| B-01 | SQUID-array readout | 1 | Supported |  | Medium |
| B-02 | Ic from intersecting fits | 1 | Unsupported | Minor | Medium |
| B-03 | Independent of the MXC thermometer | 2 | Partially Supported | Major | High |
| C-01 | Saturation below 50 mK | 1 | Supported |  | High |
| C-02 | Electron decoupling as the cause | 2 | Unsupported | Minor | Medium |
| C-03 | Bardeen relation down to 50 mK | 2 | Partially Supported | Major | High |
| C-04 | Stable over half an hour | 1 | Supported |  | High |
| C-05 | Excellent long-term stability | 2 | Partially Supported | Minor | High |
| C-06 | Resolution and stability characterized | 2 | Partially Supported | Minor | High |
| C-07 | Outliers correspond to 1.5 mK | 1 | Supported |  | High |
| C-08 | Quantitative local thermometry demonstrated | 2 | Partially Supported | Major | High |
| C-09 | Sensitive range moved below 100 mK | 2 | Partially Supported | Major | High |
| D-01 | Simultaneous measurement | 2 | Contradicted | Minor | High |
| D-02 | Agreement validates the method | 2 | Partially Supported | Major | High |
| D-03 | Bridges capture the correct temperature | 2 | Contradicted | Major | High |
| D-04 | Qubits match MXC; package thermalizes well | 2 | Partially Supported | Minor | Medium |
| D-05 | Readout demands | 1 | Unsupported | Minor | Medium |
| D-06 | Why Thermometer 3 does better | 2 | Contradicted | Minor | High |
| D-07 | Size and cause of device spread | 2 | Partially Supported | Minor | High |
| E-01 | T1 and T2 affected | 1 | Partially Supported | Minor | High |
| E-02 | T2 medians | 1 | Partially Supported | Cosmetic | High |
| E-03 | Diagnosing decoherence mechanisms | 2 | Partially Supported | Major | High |
| E-04 | Proxy for coherence | 2 | Partially Supported | Minor | Medium |
| E-05 | Non-invasive | 2 | Partially Supported | Major | High |
| E-06 | No significant T2 change | 1 | Supported |  | Medium |
| E-07 | No dissipative elements | 2 | Contradicted | Minor | High |
| F-01 | Scalable | 2 | Partially Supported | Major | High |
| F-02 | Less hardware than qubit measurements | 1 | Supported |  | Medium |
| F-03 | Coulomb blockade thermometry citations | 1 | Partially Supported | Cosmetic | Medium |
| F-04 | Larger pads in earlier work | 1 | Cannot Evaluate | Minor | Medium |
| F-05 | Direct mK thermometry is challenging | 1 | Supported |  | High |
| F-06 | Pulsed readout would reduce self-heating | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Y. Jin et al., Thermal and Residual Excited-State Population in a 3D Transmon Qubit, Phys. Rev. Lett. 114, 240501 (2015) | full_text | corrected |
| C-002 | S. Battisti et al., Demonstration of high-impedance superconducting NbRe Dayem bridges, arXiv:2312.04331 (2023) | full_text | confirmed |
| C-003 | A. Greco, Q. Pichard, F. Giazotto, Josephson diode effect in monolithic dc-SQUIDs based on 3D Dayem nanobridges, arXiv:2306.12765 (2023) | full_text | confirmed |
| C-004 | M. Zgirski et al., Nanosecond Thermometry with Josephson Junctions, Phys. Rev. Applied 10, 044068 (2018) | full_text | confirmed |
| C-005 | S. Karkare et al., Monte Carlo charge transport and photoemission from negative electron affinity GaAs photocathodes, J. Appl. Phys. 113, 104904 (2013) | abstract | confirmed |
| C-006 | J. Bardeen, Critical Fields and Currents in Superconductors, Rev. Mod. Phys. 34, 667 (1962) | metadata | unverified |
| C-007 | D. S. Lvov et al., Thermometry based on a superconducting qubit, Phys. Rev. Applied 23, 054079 (2025) | full_text | confirmed |
| C-008 | E. O. Lachman et al., Visualization of superparamagnetic dynamics in magnetic topological insulators, Science Advances 1, e1500740 (2015) | full_text | unverified |

## Appendix C: Limits of this review

- The published version of [25] could not be reached (only its preprint was read).
- Bardeen (1962) was not opened; the statement about which regime Eq. 1 applies to rests on two Dayem-bridge preprints.
- Sources [6], [10], [18] were read as preprints; [13] as an abstract.
- Raw data are not available. Values were taken from the vector graphics of the PDF; the Fig. 2b inset and Fig. 5 were read by eye.
- The qubit resolution floor and the crosstalk detection limit are estimates that assume qubit frequencies (3–6 GHz), a misassignment fraction and a T2 spread that the paper does not give.
- That Fig. 2 shows Thermometer 3 is an inference from matching values.
- The checklist benchmark papers of the core cards were not opened in this run.
