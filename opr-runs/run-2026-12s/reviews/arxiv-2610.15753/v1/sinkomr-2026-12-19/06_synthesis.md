# Review of "Approaching Irrational Quantization"

| | |
|---|---|
| Paper | arXiv:2610.15753, v1 (11 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no correction, withdrawal or retraction listed) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper designs a ladder-shaped network of ohmic contacts joined by quantum Hall bars whose ideal resistance converges rapidly, with network size L, to the irrational number √3 (in units of h/(νe²)), builds a four-section (L = 4) version, and reports a measured resistance of 1.735 ± 0.001 h/e² at ν = 1, with 1/ν scaling over ν = 1 to 4 and temperature-independent plateaus. The mathematics is correct: every formula the review recomputed (Eqs. S11, S12, S14, S15 and Table S1) reproduces, and the point that every finite ideal network is rational is right. The experiment shows a quantum Hall network resistance near √3 h/(νe²): 0.2 to 0.6 % above at ν = 1, 2, and 2 to 4 % above at ν = 3, 4, with 6 to 10 % discrepancy at the fractional states, which the paper reports. The claims that this demonstrates an irrational quantized response, that the data agree with √3 within experimental accuracy, and that the 1/ν scaling is a quantitative verification, do not stand as written. The offset at ν = 1 is 2.9 times the paper's own uncertainty; the uncertainty has no stated basis; the explanation (contact resistance) is untested; only one network size was measured; and a measurement of this precision cannot distinguish √3 from nearby rationals, including the designed L = 4 value 362/209. The paper's conclusion itself calls it "an open question" whether such responses are a distinct form of quantization.

**In plain language.** The authors built an electrical circuit out of quantum Hall resistors whose total resistance should come out very close to the square root of three, a number that is not a fraction, and they measured about 0.2 % above it. The circuit design is clever and the mathematics checks out. But any real circuit of this kind has a resistance that is an exact fraction, and a measurement cannot tell a fraction from an irrational number at this precision, so the experiment shows that such a circuit works roughly as designed, not that an irrational number has been "quantized". The size of the measured difference from the target is also larger than the authors' stated error, and its cause is not measured.

## 2. What the paper establishes

- The network theory and finite-size analysis (A-02, A-03, B-01 to B-06, B-09): the Brillouin-zone formalism, the closed forms for ring ladders, the √3 limit of the Fig. 3a ladder, the L = 4 finite-size error of 3.8×10⁻⁶, and the family of √rational designs (Eq. S15) were all reproduced by direct recomputation. The point that finite ideal networks are rational (B-09) is correct and is the paper's own honest statement of what the experiment can test.
- The finite-size error does not cause the offset: it is about 450 times smaller than the observed difference (D-03).
- The ν = 2 plateau of the network is flat from about 3.1 to 3.4 T and has the same value at 0.3, 0.6 and 1.2 K to within about 0.003 (E-01).
- The ratio of network to Hall-bar resistance is near √3 at ν = 1 to 4 (E-04), so the coefficient belongs to the network and not to one plateau.
- The paper reports, without hiding it, that the network does not reach the designed values at the fractional states ν = 4/3 and 5/3 (6 and 10 % above; E-06, Fig. S1).
- The Supplementary Material, including Fig. S1 and Table S1, is complete for the quantities discussed.

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

#### I-1: The experiment does not demonstrate an irrational quantized response (F-01, F-02)

The title and abstract assert that the measurement shows quantization of an irrational value and extends the concept of quantization beyond rational values. What the data show is (i) a network designed to have an ideal resistance within 4×10⁻⁶ of √3 h/(νe²), which is the rational number 362/209 h/e² at L = 4 (B-09), (ii) a flat quantum Hall plateau at ν = 2 with unchanged value from 0.3 to 1.2 K (E-01, Fig. 4a), and (iii) a resistance 0.2 % above √3 at ν = 1 (D-01). Only L = 4 was measured, so nothing of the convergence toward an infinite limit is observed (L = 1 to 3 would differ from √3 by 1×10⁻², 7×10⁻⁴ and 5×10⁻⁵, Table S1). The quoted precision, 6×10⁻⁴, and the 1.7×10⁻³ offset cannot separate √3 from the designed rational value or from nearby rationals such as 26/15 = 1.7333. The conclusion (p. 9) states that whether these responses are a distinct form of quantization "remains an open question", which differs from the abstract. The robustness of the plateau is the ordinary quantum Hall effect combined with a chosen network. A narrower claim stands: a quantum Hall network can be designed so that its ideal resistance approaches √3, and the measured network resistance at ν = 1, 2 lies within about 0.2 to 0.6 % of it. What would resolve it: networks with L = 1, 2, 3, 4 measured with contact effects rejected and a combined uncertainty below 10⁻⁴, and a statement of which observable would count as irrational quantization (F-01, F-02; C-001 for existing rational-valued quantum Hall networks).

#### I-2: Agreement with √3 and its uncertainty are overstated (C-04, D-01, D-04, E-03)

The measured ν = 1 value 1.735 ± 0.001 (D-01) is 0.0029 above √3, 2.9 times the quoted uncertainty, yet the paper calls it "consistent with the predicted limiting value with experimental accuracy" (D-04, p. 2). The ±0.001 has no stated basis, no ν = 1 trace is shown (Fig. 4a is ν = 2 plotted as 2R, reading 1.740 ± 0.003, which is 0.005 away from the ν = 1 value although an ideal network should give the same number; a series contact resistance, the paper's own explanation, would produce such a difference, so this shows the value depends on the contacts at the 10⁻³ level rather than that ±0.001 is wrong), and the Hall-bar control (C-04) is shown only as points on Fig. 4b whose plot resolution (about 0.1 to 0.4 %) is much coarser than the 0.06 % the claim needs. The multi-ν test (E-03) shows offsets of about 0.2, 0.5, 1.8 and 3.7 % at ν = 1 to 4 with no error bars; also, for ideal contacts every network resistance scales exactly with 1/ν, so the 1/ν scaling tests the ideality of the contacts, not the coefficient √3. The text also states that the slope is smaller by √3, while the figure shows larger (E-02). What the data establish: agreement within about 0.2 % at ν = 1 and 0.6 % at ν = 2. What would resolve it: an uncertainty budget, the ν = 1 trace, control values with uncertainty in the same configuration, and repeat cooldowns or a second device.

#### I-3: The contact-resistance explanation is untested and does not fit a fixed series resistance (D-02)

The offset is attributed to ohmic contact resistance (p. 7, p. 9) with no measurement of contact resistance and no statement whether the measurement is two- or four-terminal. Converted to ohms the offsets are about 76 Ω (from the stated 1.735), 108 Ω (Fig. 4a plateau), 275 Ω and 418 Ω (Fig. 4b, ± about 100 Ω for the figure readings) at ν = 1 to 4; a fixed series resistance would give the same value at each ν. The values at ν = 1, 2 would fit one resistance of about 100 Ω, but those at ν = 3, 4 are three to five times larger (ν = 4 differs from ν = 1 by about 3 times the combined reading uncertainty). Contact resistance can depend on field, so this is a mismatch with the simplest model, not a refutation. Other ordinary causes (incomplete edge equilibration, back-scattering in narrow links, less developed plateaus at ν = 3, 4, a layout differing from the design) are not excluded. Established quantum Hall networks use connection schemes designed to reject contact and wiring resistance (C-001). What would resolve it: contact resistances measured separately, or four-terminal data for the same network.

## 4. Minor and cosmetic points

- C-01 (Minor): The L = 4 pattern's mapping to Eq. S14 (resistor values, number of sections, measured contact pair) is not documented; the Fig. 3a design needs R0 and 2R0 elements, Fig. 2 uses 3R0.
- C-02 (Minor): "High-precision geometric control" is not supported by any fabrication data; for ideal quantum Hall bars geometry does not set the value.
- C-03 (Minor): The Hall-bar plateaus are said to be "shown in Fig. 4b", which is a 1/ν plot with no field sweep.
- E-02 (Minor): Slope direction in the text ("smaller by a factor of √3") is the reverse of Fig. 4b.
- E-05 (Minor): "Acceptable experimental uncertainty" for the fractional Hall resistances is undefined (1 to 2.5 % read).
- E-07 (Minor): The explanations for the fractional-state discrepancy are untested.
- B-07, B-08 (Minor): The statements that a rational limit can be reached exactly at finite size and that higher dimension widens the accessible set are given without example or analysis.
- F-04 (Minor): No non-periodic structure is analysed, though a framework for such structures is claimed.
- F-05 (Minor): The cited density-mismatch junctions equilibrate only fractional modes (C-003), so the proposed contact replacement does not apply to the integer networks of the paper.
- Not cited: existing work on quantum Hall element networks and contact-resistance rejection (C-001), and the original source of the square-lattice values (C-004).
- No Methods section, wafer parameters, or data availability statement.

## 5. Concerns raised at intake

Not applicable (standard review; the intake question was not asked because the run was automated).

## 6. References

Reference 20 (Cserti et al.) supports its use (C-002). Reference 21 (Yan et al.) supports in part (C-003): the junctions it reports are artificial contacts for fractional modes only. Two outside sources opened in this run bear on the review: C-001 (quantum Hall element networks with contact rejection) and C-004 (square-lattice resistances). References 9 and 10 (Landauer; Büttiker et al.), on which the treatment of the links as circuit elements rests, were checked only at the record level (C-006, C-005) and remain unverified; the remaining references are background and were checked at the record level by Crossref where an identifier could be formed.

## 7. Methods

The network theory is sound and reproducible from the printed equations. The experiment lacks a Methods section; the terminal configuration, calibration, uncertainty budget, contact resistance and control values are missing; one device and one control were measured, with the temperature series at ν = 2 only; text and figures disagree in places (slope direction, plateaus said to be in Fig. 4b); no data or code are available.

## 8. What would settle the open questions

1. Smallest set that resolves I-1 to I-3: the ν = 1 trace with an uncertainty budget; four-terminal or contact-rejected measurements of the same network at ν = 1 to 4 (or measured contact resistances); the Hall-bar control values with uncertainty in the same configuration; and L = 1 to 4 networks showing convergence at an uncertainty below 10⁻⁴.
2. A statement of which observable counts as an irrational quantized response, and a test against nearby rationals.
3. A second device or cooldown, and the raw data for Fig. 4 and Fig. S1.
4. A labelled layout of the measured device with a circuit-model value.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: a planar network whose normalized resistance converges to √3 | established |
| D-01: measured resistance 1.735 ± 0.001 h/e² at ν = 1 | established in part |
| D-04: consistent with the predicted limiting value with experimental accuracy | established in part |
| E-03: quantitative verification of the predicted irrational scaling | established in part |
| F-01: a quantized response can emerge from the limit of a finite network | established in part |
| F-02: extends quantization beyond rational values and demonstrates an irrational quantized response can be approached | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thus, the established mechanisms of quantum Hall quantization are intr… | 1 | Supported | none | Medium |
| A-02 | the resulting value need not be rational even when all local circuit p… | 1 | Supported | none | High |
| A-03 | the equivalent resistance between two nodes can be written as (a + b/π… | 1 | Supported | none | High |
| A-04 | The corresponding quantized resistances provide experimentally accessi… | 2 | Supported | none | Medium |
| B-01 | the leading finite-size error is exponentially small | 1 | Supported | none | High |
| B-02 | Although the configuration shown in Fig. 2b exhibits power-law converg… | 1 | Supported | none | High |
| B-03 | The convergence is even faster than that described by Eq. S11. | 1 | Supported | none | Medium |
| B-04 | we identify a planar network whose normalized resistance converges to … | 1 | Supported | none | High |
| B-05 | The calculated resistance of this finite network differs from the infi… | 1 | Supported | none | High |
| B-06 | irrational forms involving the square root of any rational number can … | 1 | Supported | none | High |
| B-07 | when the limiting value is rational, a well-designed network can conve… | 1 | Unsupported | Minor | Medium |
| B-08 | Our results suggest that increasing the dimensionality of the structur… | 2 | Unsupported | Minor | Medium |
| B-09 | A sequence of finite systems may possess rational or otherwise convent… | 1 | Supported | none | High |
| C-01 | As illustrated in Fig. 3a, we implement a finite network with L = 4 | 2 | Partially Supported | Minor | Medium |
| C-02 | realize a finite approximation with high-precision geometric control | 2 | Unsupported | Minor | Medium |
| C-03 | At 300 mK, several well-developed IQH plateaus are observed, as shown … | 1 | Partially Supported | Minor | High |
| C-04 | This establishes the accuracy of the measurement system and provides a… | 2 | Partially Supported | Major | Medium |
| D-01 | The measured normalized resistance is 1.735 ± 0.001 … for a fully occu… | 2 | Partially Supported | Major | Medium |
| D-02 | The measured value is slightly higher than the theoretical value, as e… | 2 | Unsupported | Major | Medium |
| D-03 | the observed deviation from the ideal value is dominated by experiment… | 1 | Supported | none | High |
| D-04 | The measured quantized resistance is consistent with the predicted lim… | 2 | Partially Supported | Major | High |
| E-01 | the quantized network resistance remains essentially unchanged over th… | 1 | Supported | none | High |
| E-02 | the network resistance for the IQH states follows the same dependence … | 2 | Partially Supported | Minor | High |
| E-03 | The agreement across multiple integer filling factors provides a quant… | 2 | Partially Supported | Major | Medium |
| E-04 | demonstrating that the irrational coefficient is a systematic conseque… | 1 | Supported | none | Medium |
| E-05 | indicating that the fractional states themselves are quantized with ac… | 1 | Partially Supported | Minor | Medium |
| E-06 | the network resistances at these fractional filling factors deviate fr… | 1 | Supported | none | High |
| E-07 | the finite contact resistance and reduced contact quality may have a s… | 1 | Unsupported | Minor | Medium |
| F-01 | Here we show that such a quantized response can emerge from the limiti… | 3 | Partially Supported | Major | Medium |
| F-02 | Our experimental results extend the concept of quantization beyond rat… | 3 | Partially Supported | Major | Medium |
| F-03 | Whether such asymptotic responses constitute a distinct form of quanti… | 1 | Supported | none | High |
| F-04 | our approach shows how the limiting properties of geometric networks c… | 2 | Partially Supported | Minor | High |
| F-05 | If contact resistance could be eliminated by replacing conventional oh… | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Callegaro and Ortolano, Bridge connection of quantum Hall elementary devices, arXiv:1310.5583 (2013) | full text | confirmed |
| C-002 | Cserti, Széchenyi, Dávid, Uniform tiling with electrical resistors, J. Phys. A 44, 215201 (2011) (ref. 20) | full text | confirmed |
| C-003 | Yan et al., Anomalous quantized plateaus in two-dimensional electron gas with gate confinement, Nat. Commun. 14, 1758 (2023) (ref. 21) | full text | confirmed |
| C-004 | Cserti, Application of the lattice Green's function for calculating the resistance of an infinite network of resistors, Am. J. Phys. 68, 896 (2000); arXiv:cond-mat/9909120 (posted 1999) | full text | corrected |
| C-005 | Büttiker, Imry, Landauer, Pinhas, Phys. Rev. B 31, 6207 (1985) (ref. 10) | metadata | unverified |
| C-006 | Landauer, IBM J. Res. Dev. 1, 223 (1957) (ref. 9) | metadata | unverified |

## Appendix C: Limits of this review

- References 9 and 10 (paywalled) were not opened; the statements that rest on them (treatment of the links as ideal circuit elements, Eq. 2) are marked unverified (C-005, C-006).
- The measurement data are not available; values from Fig. 4 and Fig. S1 were read from plots (reading uncertainty about ±0.004 h/e²) and the ν = 1 value cannot be checked against any trace.
- Whether the fabricated device is the L = 4 pattern of Eq. S14 could not be checked; the paper gives no layout dimensions or contact assignment.
- No source opened here sets the accuracy a Hall bar can reach; no claim relies on that.
- Phase 7 was done by a fresh sub-agent (see `07_verification.md`).
