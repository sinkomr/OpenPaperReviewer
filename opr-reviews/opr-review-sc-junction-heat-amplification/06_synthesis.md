# Review of "Heat-Driven Voltage Amplification in a Superconducting Tunnel Junction"

| | |
|---|---|
| Paper | arXiv:2612.11548, v1 (7 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that heating the larger-gap side of an asymmetric Al / Cu-Al tunnel junction at a 25 mK bath produces negative differential resistance and absolute negative conductance, and that with a series load this gives quasi-static voltage gain of up to about 15 dB, above 10 dB for a 1 µV input, persisting to 200 mK and seen in a second device. These results are well supported: the heater on/off comparison, the antisymmetric characteristic, a load-line construction that reproduces the measured gain, and gain that follows the circuit formula 1/(1 - x) over many operating points. What is not established is the stronger reading that this is already a viable mixing-chamber amplifier: noise, bandwidth and total heat budget are not measured, as the paper itself says (E-05, Major). The link to bipolar thermoelectricity is qualitative, since no electrode temperature is measured or fitted, and the abstract's 100 pW heating power disagrees with the 68 pW used in the body (B-05).

**In plain language.** The authors warm one side of a tiny superconducting junction and find that, over a small voltage range, current flows "backwards" and falls as voltage rises. Placing a resistor in series turns this into an amplifier for very slow signals: a 1 microvolt input comes out three to four times larger. The effect is real in their data and behaves as a simple circuit model predicts. Whether it can become a practical amplifier inside a refrigerator depends on noise, speed and heat measurements that have not yet been made.

## 2. What the paper establishes

- **Heat-induced NDR and absolute negative conductance (B-01, B-02, E-01).** Fig. 6(a) compares the same junction with and without heating: the negative-current, negative-slope branch between about 10 and 85 µV appears only with heating, and Fig. 1(c) shows the antisymmetric counterpart at negative bias. The current at the operating point (about -1.3 nA at 42 µV) is an order of magnitude larger than the apparent offset in the unheated trace. The junction therefore delivers DC power (B-03), about 55 fW at the operating point, consistent with the theory of nonlinear bipolar thermoelectricity [C-003] and the earlier engine experiment [C-002].
- **Voltage gain controlled by the load (C-01, C-02, C-12).** Gains of 7.7, 9.8 and 11.4 dB at 11, 12.5 and 14 kΩ for a 1 µV peak input (Fig. 3), with many further points above 10 dB in Fig. 5(a) and 12.8-14.2 dB in Device B.
- **Internal consistency of the gain.** The load-line construction from the DC curve gives 7.78 dB against 7.7 dB measured (C-04); the measured gains lie just below the small-signal prediction (8.2, 10.1, 12.6 dB), as compression would make them (C-02); and about a hundred points follow 1/(1 - x) up to x ≈ 0.8 (C-07). G and rd come from separate measurements, so this agreement is a real test of the circuit picture.
- **Temperature and device range (C-05, C-08, C-09).** Gain at 100 and 200 mK, and the same load dependence in Device B.
- **Distortion trade-off (D-01 to D-03).** Distortion grows with gain, with a disclosed rule for which points are included.
- **Device parameters (A-01 to A-04).** Gaps of 87 and 185 µeV (ratio 0.47, within the optimal range of [17]); the quoted 3.4 µA critical current agrees with the Ambegaokar-Baratoff value for these gaps and RT = 57 Ω (A-05), which cross-checks the device parameters.
- **Methods done well.** A direct heater-off control; the quasi-static acquisition with adjacent reference points to reject drift; ten-cycle statistics on each gain; a stated selection rule for distortion points; and the paper's own statement of what it has not measured.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Viability as a mixing-chamber amplifier is not yet shown (E-05; also E-06, Minor).** The introduction says the result establishes "its viability for direct voltage-to-voltage amplification at mixing-chamber temperatures". The paper itself states that "the electrical bandwidth and input-referred noise remain to be measured", that 68 pW is not the total power or heat budget, and that load and heater bias resistor were at room temperature (Sec. II, p. 5). In addition, the stage has a high output impedance (about 63 kΩ at the 14 kΩ point, recomputed), presents a negative series resistance to its source, and needs a finite DC bias rather than the zero-bias point of the proposal. The proposal [24] lists noise, compression and bandwidth as the figures of merit [C-001]; only gain and distortion are measured. What stands: quasi-static gain above 10 dB with the junction at a 25 mK bath and about 68 pW of local heating. What would resolve it: noise and small-signal bandwidth with the load at the mixing chamber, and the total dissipated power.

## 4. Minor and cosmetic points

- **B-05 (Contradicted, Minor).** The abstract says "an estimated heating power of 100 pW"; the body, Fig. 1(c) and Fig. 6 give 68 pW, Fig. 4 about 70 pW. No 100 pW characteristic is shown.
- **B-08 (Unsupported, Minor).** The insensitivity of the response between 22 and 73 pW is attributed to thermal anchoring of the cold electrode; no electrode temperature is measured or fitted, and other explanations (a weak dependence of the current on TH, steep hot-electrode cooling, an inaccurate power estimate) are not excluded.
- **C-06 (Unsupported, Minor).** "approximately 70 pW" heating at 100 and 200 mK is stated without values.
- **A-05 (Partially Supported, Minor).** The statement on residual current covers "both devices", but no Device B characteristic is shown.
- **Quantitative link to bipolar thermoelectricity (E-01, B-03; confidence Medium).** The earlier experiment deduced the temperature bias by fitting the I-V with theory [C-002]; doing so here would make the mechanism quantitative and explain B-06.
- **Output reconstructed from current (C-10).** Gains come from Eq. A2, not from the measured VT; a direct comparison is not shown, and uncertainties of RL,eff, Rseries and the divider are not propagated (a 5 % error in RL,eff moves 11.4 dB by about ±0.3 dB).
- **Offsets and processing.** The PH = 0 trace shows an apparent -0.15 nA offset; offset handling and the meaning of "smoothed" (Fig. 1c) are not stated. Too small to affect B-02.
- **Unstated setup details.** Magnetic-field value; thermometry; amplifier calibration; grounding of the heater circuit; number of devices made and measured.
- **Gap extraction.** Matching-peak points at 25-100 mK (Fig. 2a inset), where the equilibrium matching peak should be very weak, are not explained; no fit uncertainties.
- **No data or code availability statement.**

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

All four deep-dived references support their use: [24] gives the gain formula, the 0.5 gap ratio and a cutoff around 180 MHz (C-001; "of order 100 MHz" in the paper is fair, though it applies to the proposal's parameters rather than this device); [17] gives the 0.2-0.5 optimal ratio range (C-002); [14] predicts ANC and thermoelectric power at finite bias (C-003); [25] names and motivates the S/I/NS configuration (C-004). The abstract of [1] supports the background on mixing-chamber amplifier dissipation (C-005). All 24 references with identifiers matched their records; no notices. [7] and [26] (books) were not checked; [15], [16], [19] were not read (low priority, no verdict rests on them).

## 7. Methods

Fabrication is described well enough to repeat, and the device parameters are mutually consistent (Topic 1). The thermal driving includes the essential heater-off control but no electrode temperatures (Topic 2, gap). Electrical calibration, offsets, field and grounding are not disclosed (Topic 3). Gain extraction is sound and statistically documented, but lacks systematic uncertainty and a direct-VT cross-check (Topic 4). Gap fits are adequate for their purpose (Topic 5). Replication in a second device is partial (Topic 6). Amplifier figures of merit beyond gain and distortion are missing, as stated (Topic 7). No data availability statement (Topic 8).

## 8. What would settle the open questions

1. Input-referred noise and small-signal bandwidth with the load at the mixing chamber, plus total dissipated power (E-05, E-06). No Critical finding exists; this is the smallest set for the one Major finding.
2. Fits of the Fig. 6 I-V curves with Eq. B1 giving TH and TC for each heating power (E-01, B-03, B-08).
3. Correct the abstract heating power (B-05) and give PH for the 100 and 200 mK data (C-06).
4. Device B's heated and unheated DC characteristics (A-05, C-08, C-09).
5. Directly measured δVT overlaid on Fig. 3, and calibration uncertainties propagated into G and x (C-10, C-07).
6. Field value, offset handling, the meaning of "smoothed", and a heater-polarity-reversal check against leakage (B-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-12: quasi-static thermoelectric voltage amplification at 25 mK | established |
| E-01: heating the larger-gap electrode drives current against the voltage | established |
| B-02: absolute negative conductance at the operating point | established |
| B-03: junction delivers DC electrical power | established |
| B-01: NDR in the heated DC characteristic | established |
| C-01: gains exceeding 10 dB for a 1 µV input | established |
| C-05: amplification up to 200 mK | established |
| C-07: gain follows the differential circuit prediction | established |
| E-03: first experimental demonstration | established |
| E-04: establishes bipolar thermoelectricity as an amplification mechanism at mixing-chamber temperatures | established |
| E-05: viability for direct amplification at mixing-chamber temperatures | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Area ≈ 50 µm², RT ≈ 57 Ω | 1 | Supported | none | High |
| A-02 | Gaps 87 and 185 µeV | 1 | Supported | none | High |
| A-03 | Ratio 0.47 near 0.5 and in optimal range | 1 | Supported | none | High |
| A-04 | S/I/NS configuration | 1 | Supported | none | High |
| A-05 | Residual current ≪ 1 nA in both devices | 1 | Partially Supported | Minor | High |
| B-01 | NDR in heated characteristic | 2 | Supported | none | High |
| B-02 | Absolute negative conductance at operating point | 2 | Supported | none | High |
| B-03 | Junction delivers DC power | 2 | Supported | none | Medium |
| B-04 | PH ≈ 68 pW | 1 | Supported | none | Medium |
| B-05 | Heating power 100 pW (abstract) | 1 | Contradicted | Minor | High |
| B-06 | Little change 22-73 pW | 1 | Supported | none | High |
| B-07 | Stronger heating weakens branch | 1 | Supported | none | High |
| B-08 | Stability due to cold-electrode anchoring | 2 | Unsupported | Minor | Medium |
| C-01 | Gains > 10 dB for 1 µV input | 2 | Supported | none | High |
| C-02 | 7.7, 9.8, 11.4 dB at three loads | 2 | Supported | none | Medium |
| C-03 | Vq ≈ 42 µV, \|rd\| ≈ 19.2 kΩ | 1 | Supported | none | High |
| C-04 | Construction 7.8 dB vs measured 7.7 dB | 1 | Supported | none | High |
| C-05 | Amplification up to 200 mK | 2 | Supported | none | High |
| C-06 | ≈ 70 pW at all temperatures | 1 | Unsupported | Minor | High |
| C-07 | Gain follows 1/(1 - x) | 2 | Supported | none | Medium |
| C-08 | Device B gain increases with x | 2 | Supported | none | High |
| C-09 | Device B supports circuit mechanism | 2 | Supported | none | Medium |
| C-10 | Output from circuit law (Eq. A2) | 1 | Supported | none | High |
| C-11 | Stability 0 < RL,eff < \|rd\|, gain > 1 | 1 | Supported | none | High |
| C-12 | Quasi-static amplification at 25 mK | 2 | Supported | none | High |
| D-01 | LTHD 33, 30, 23 dB | 1 | Supported | none | Medium |
| D-02 | LTHD falls with gain | 1 | Supported | none | Medium |
| D-03 | NDR extent and uniformity limit usable gain | 2 | Supported | none | Medium |
| E-01 | Heating drives current against voltage | 2 | Supported | none | Medium |
| E-02 | Simultaneous power delivery and gain | 2 | Supported | none | High |
| E-03 | First experimental demonstration | 2 | Supported | none | Medium |
| E-04 | Establishes the amplification mechanism | 2 | Supported | none | Medium |
| E-05 | Viability at mixing-chamber temperatures | 2 | Partially Supported | Major | Medium |
| E-06 | Particularly attractive for integration | 1 | Partially Supported | Minor | Medium |
| E-07 | [24] predicts ≈ 100 MHz cutoff | 1 | Supported | none | High |
| E-08 | Amplification limited by cooling power | 1 | Supported | none | Medium |

Totals: 30 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Trupiano, De Simoni, Giazotto, arXiv:2603.23400 (2026) [ref. 24] | full_text | confirmed |
| C-002 | Germanese et al., Nat. Nanotechnol. 17, 1084 (2022) [ref. 17] | full_text | confirmed |
| C-003 | Marchegiani, Braggio, Giazotto, PRL 124, 106801 (2020) [ref. 14] | full_text | confirmed |
| C-004 | Hijano et al., APL 122, 242603 (2023) [ref. 25] | full_text | confirmed |
| C-005 | Curry et al., Sci. Rep. 9, 16976 (2019) [ref. 1] | abstract | confirmed |

## Appendix C: Limits of this review

- No data or code were available; harmonic amplitudes, offsets and the smoothing of Fig. 1(c) could not be checked, and values were read from figures.
- No supplementary material is missing: the appendices are in the PDF and the arXiv page lists no ancillary files.
- References [15], [16], [19] and the books [7], [26] were not read; no verdict rests on them.
- The novelty check (E-03) was an arXiv keyword search, not a full literature search.
- Phases 1 and 7 were done by the same agent that wrote the review; no sub-agent tool was available in this run.
