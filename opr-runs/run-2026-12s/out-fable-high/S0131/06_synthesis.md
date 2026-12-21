# Review of "Approaching Irrational Quantization"

| | |
|---|---|
| Paper | arXiv:2610.15753v1 (submitted 11 Oct 2026), cond-mat.mes-hall |
| Notices on the paper | none found (arXiv listing checked on 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper asks whether a quantised resistance can take an irrational value. It designs resistor networks whose resistance tends to √3 times the element resistance as the network grows, shows that a ladder with four cells is already within 4 × 10⁻⁶ of that limit, builds the ladder from quantum Hall segments joined by ohmic contacts, and reports 1.735 ± 0.001 h/e² at filling factor ν = 1 against √3 = 1.7320508. The network theory holds: every formula and the convergence table were reproduced independently in this review. The experimental conclusion does not follow from the data shown. The single most important reason is that the device's ideal resistance is itself a rational number, 362/209 h/e², only 3.8 × 10⁻⁶ from √3, while the measurement has a stated relative uncertainty of 6 × 10⁻⁴ and sits 1.7 × 10⁻³ above both: nothing measured distinguishes the irrational limit from the finite, rational device, or from a smaller member of the same family (26/15 is closer to the measured value than √3 is). The paper's own conclusion says that whether such a limit is "a distinct form of quantization remains an open question"; the abstract and the Fig. 4 caption title state it as observed. The agreement that is shown is at the 0.2 % level at ν = 1, loosens to about 0.6 %, 2 % and 4 % at ν = 2, 3 and 4 when the plotted points are read off Fig. 4b, and is attributed to contact resistance that was not measured.

**In plain language.** The authors wired together fourteen identical quantum resistors in a ladder pattern chosen so that, if the ladder were infinitely long, its total resistance would be exactly the square root of three times one resistor. Their short ladder should already be within four parts in a million of that, and they measured it to within about two parts in a thousand. The mathematics is right, and the device behaves roughly as designed. But a ladder of finite length always has a resistance that is an ordinary fraction, and the measurement is far too coarse to tell that fraction from the square root of three, so the experiment does not show a new, "irrational" kind of quantisation.

## 2. What the paper establishes

- **The network theory is correct and reproducible** (A-04, A-05, B-01 to B-06, B-08 to B-11). The response of an infinite periodic network as a Brillouin-zone integral (Eq. 1) is the established lattice Green's function result of the paper's reference 20 [C-002]; the worked square-lattice case gives 2/π, as in [C-003]. The closed forms for the finite rings (Eqs. S11, S12, S13), the ladder (Eq. S14) and the general square-root family (Eq. S15) were each reproduced in this review by algebra and by solving explicit graphs.
- **The design insight holds** (B-03, B-04, B-05). For the two-ring network measured across a radial link, the finite-size error is exponential, 2√3R0(2+√3)^−L, because the k = 0 term of the finite sum equals the continued k ≠ 0 value; for the single ring with next-nearest-neighbour links, and for other node pairs, a term of order 1/L survives. This contrast is shown correctly in Fig. 2c.
- **A planar ladder converges to √3 very quickly** (B-08, B-09). The ladder of Fig. 3a is the continued fraction [1; 1, 2, 1, 2, …]; its truncations are 7/4, 26/15, 97/56, 362/209, 1351/780 for L = 1…5, and Table S1 is reproduced in full. The L = 4 device is 3.8 × 10⁻⁶ above √3.
- **The device was built as designed** (C-02): the pattern in Fig. 4b has eleven contacts and fourteen segments, the L = 4 ladder.
- **The device shows a plateau close to the designed value** (C-09, C-07, and the parts of C-05, C-08 and E-02 that stand). At ν = 1 the reported value is within 0.17 % of √3 h/e²; at ν = 2 the plateau is flat in field, the same within about 0.3 % at 300 mK, 600 mK and 1.2 K, and about 0.5 % above √3. The finite size of the network is not what limits the agreement.
- **The paper reports its negative result** (D-05): at ν = 4/3 and 5/3 the network resistance is 5–10 % above the predicted values, shown in Fig. S1 and stated in the text.
- **A same-wafer Hall bar is plotted alongside the network data** (C-04, in part), which lets a reader see that the Hall resistances stay on the y = x line where the network points drift.

## 3. Main problems

### 3.1 Critical

#### I-1: The experiment cannot tell the irrational limit from the device's own rational value (E-01, E-02)

The abstract says the experimental results "extend the concept of quantization beyond rational values" and "demonstrate that an irrational quantized response can be approached through a finite physical system"; the Fig. 4 caption is titled "Experimental observation of irrational quantization".

What the paper's own content shows:

- The measured device is the L = 4 ladder. By Eq. S14 its ideal resistance is 362/209 h/νe², a rational number that the paper never writes down; it gives only the relative distance from √3, 3.8 × 10⁻⁶ (Table S1). The paper states the general point on p. 9: finite systems "may possess rational or otherwise conventional responses at every finite size".
- The measurement is 1.735 ± 0.001 h/e² (p. 7), 0.0029 above √3 and above 362/209 alike. The L = 2 member of the family, 26/15 = 1.7333, is 0.0017 below the measured value, closer than √3. The data therefore do not separate the limit from the device, or the device from a shorter ladder.
- Only one size was built, so the approach to the limit as the network grows, which is what the method is about, is calculated and not measured.
- The conclusion (p. 9) says: "Whether such asymptotic responses constitute a distinct form of quantization remains an open question." The abstract and the caption title go beyond that sentence.

Outside context, opened in this run: networks of quantum Hall elements with resistance (p/q)·R_H, designed from rational approximations (Stern–Brocot sequences, which include the continued-fraction convergents) of "a generic real number" target, are established in resistance metrology [C-001]. There the real target is approximated and the quantised quantity is the rational network value. The paper does not cite this literature.

What stands: one finite quantum Hall network was measured within 0.2 % (ν = 1) to about 0.6 % (ν = 2) of √3 h/νe², with a plateau stable in temperature. E-02 is therefore Partially Supported (Major). E-01, the extension of the concept of quantisation, is Unsupported (Critical): the claim is not testable until an irrationally quantised response is defined in a way a measurement can address, and no finite-precision measurement on one device can show that a value is irrational.

What would resolve it: a stated criterion for an irrationally quantised response; and devices with L = 1, 2, 3 and 4 (ideal values 1.0 %, 0.074 %, 0.0053 % and 0.00038 % above √3), connected so that contact resistance drops out, showing that the measured sequence follows the convergents. Short of that, the abstract and the caption title would need to match the open question of p. 9.

### 3.2 Major

#### I-2: The headline number's uncertainty has no stated basis, and its agreement with the prediction rests on a contact term that was not measured (C-05, C-06, C-08)

- **The number (C-05).** "1.735 ± 0.001 h/e²" is consistent with the ν = 1 point of Fig. 4b (read 1.7355 ± 0.003). No field sweep at ν = 1 is shown; the paper does not say how a plateau value is extracted or what the ±0.001 represents; one device is reported.
- **The agreement (C-08).** By the paper's numbers the value is 2.9 stated uncertainties above √3. "Consistent with the predicted limiting value with experimental accuracy" (p. 2) therefore holds only if a systematic term of about 0.003 h/e² (76 Ω at ν = 1, about 44 Ω per element if spread evenly) is granted.
- **The explanation (C-06).** The paper attributes the excess to ohmic contact resistance (p. 7, p. 9). No contact resistance is reported. The figures allow one check: a fixed series resistance per element would give the same excess in ohms at every filling, but the excess read from Fig. 4b is 89, 136, 308 and 444 Ω (each ±77 Ω) at ν = 1, 2, 3, 4. Other ordinary causes of a positive excess (dissipation in the electron gas, incomplete equilibration at a three-way contact, lead resistance in a two-lead measurement, a gain error) are not excluded by any measurement. Whether the network was measured with two leads or four is not stated.

Practice for comparison, opened in this run: quantum Hall arrays built for accuracy use multi-terminal elements with multiple connections "to reject the effect of the inevitable contact and wiring resistances" [C-001], and contacts are characterised by a three-terminal measurement, good ones being "usually less than 1 Ω" [C-004]. The paper's elements are two-terminal.

What stands: a measured ν = 1 resistance of about 1.735 h/e², within 0.17 % of √3. What would resolve it: the ν = 1 sweep, an uncertainty budget, and three-terminal contact and longitudinal resistances at each plateau.

#### I-3: The scaling with filling factor deviates systematically from the √3 line (D-02, D-03)

The text says the network data at ν = 1, 2, 3, 4 "consistently follow" the √3 scaling and that this is "a quantitative verification of the predicted irrational scaling" (p. 7). No values, uncertainties or fit are given; the evidence is four points in Fig. 4b. Read at 1200 dpi (±0.003 in R, axis calibration checked against the plotted y = √3x line), the points are 1.7355, 0.8713, 0.5893 and 0.4502 h/e², that is 0.20 %, 0.61 %, 2.1 % and 4.0 % above √3/ν. The coefficient ν·R_n is 1.736, 1.743, 1.768, 1.801. At ν = 3 and 4 the offsets are four and six times the reading uncertainty; the Hall-bar points on the same axes stay within 0.07–0.32 % of y = x. The ν = 2 reading agrees with the plateau of Fig. 4a (2R = 1.741 ± 0.003).

What stands: R_n is proportional to 1/ν to within 4 %, and within 0.2–0.6 % of √3 h/νe² at ν = 1 and 2. A measurement at this level cannot bear on whether the coefficient is irrational. What would resolve it: tabulated plateau values with uncertainties, the sweeps for ν = 1, 3 and 4, and a fit.

These readings are this review's, taken from a figure; they should be checked against the underlying data.

## 4. Minor and cosmetic points

- **A-02 (Unsupported, Minor).** "A fundamentally different mechanism is therefore required" presupposes a definition of irrational quantisation that the paper does not give.
- **A-03 (Partially Supported, Minor).** The "open question" framing omits quantum Hall array resistance standards [C-001] and the known irrational resistances of infinite lattices [C-003].
- **B-07 (Partially Supported, Minor).** "Power-law decay is generally expected in general networks" is shown for two one-dimensional rings; the supplementary text calls the general statement a conjecture.
- **C-01 (Partially Supported, Minor).** "Precisely defined rational values" is true of Hall resistances; the device's two-terminal elements include contact resistance, as the paper later says.
- **C-03 (Unsupported, Minor).** "High-precision geometric control" (abstract) has no supporting data; the phrase does not appear in the body.
- **C-04 (Partially Supported, Minor).** The Hall-bar control is shown only as points; the text's "well-developed IQH plateaus … as shown in Fig. 4b" refers to sweeps that are not shown.
- **D-04 (Partially Supported, Minor).** The Hall plateau at ν = 4/3 is within 1 % of 3/4; at ν = 5/3 the Hall trace has no flat section.
- **E-04 (Partially Supported, Minor).** Reference 21 describes a junction that "only equilibrates fractional modes" at about 12 mK and says nothing about removing contact resistance [C-005].
- **D-01 (Contradicted, Cosmetic).** "a slope smaller by a factor of √3" (p. 7) should read "larger"; Fig. 4b shows it larger.
- Cosmetic, no claim attached: "the 4 × 10⁻⁶ network" (p. 7) appears where "the L = 4 network" is meant; "filing" for "filling" (p. 7, Fig. S1 caption); the sentence ending "is associated with the singular behavior of the integrand in Eq. 1 is singular at k = 0" (p. 6) is garbled; the references carry no DOIs.
- Attribution: Eq. 1 is the central formula of reference 20; the paper cites that reference one sentence earlier, for the Fourier decomposition only (A-04).
- The paper has no methods section and no data availability statement (section 7).

## 5. Concerns raised at intake

Not applicable: this is a standard review, and no concerns were given.

## 6. References

- **[20] Cserti, Széchenyi, Dávid (2011)** [C-002], full text read: supports its use, and contains the paper's Eq. 1 as its central result.
- **[21] Yan et al. (2023)** [C-005], full text read: supports its use in part (E-04).
- Records of 17 further references match their Crossref entries; [8] and [14] could not be checked (no identifier found). No notice was found on any record. These references were not read; they support background statements (A-01).
- Sources brought in by the review, all read in full: Ortolano, Abrate and Callegaro (2015) [C-001] on quantum Hall array design; Cserti (2000) [C-003] on the square lattice; Ahlers et al. (2009) [C-004] on contact characterisation. The first is relevant prior work that the paper does not cite.

## 7. Methods

- **Network theory (Topic 1): sound.** Reproduced in full.
- **Mapping to quantum Hall segments and ohmic nodes (Topic 2): gap.** Two-terminal elements; no contact, longitudinal-resistance or equilibration measurement. This is the largest term in the experiment at every filling.
- **Measurement, calibration, uncertainty (Topic 3): gap.** Configuration, excitation, instrument and the origin of ±0.001 are not stated.
- **Control (Topic 4): sound in design, gap in reporting.** Same-wafer Hall bar; values not given.
- **Data shown against data relied on (Topic 5): gap.** No ν = 1 sweep; plateau-extraction rule not stated. Fig. 4a, Fig. 4b and the text agree with each other where they overlap.
- **Statistics and replication (Topic 6): gap.** One device; no fit.
- **Test of the interpretation (Topic 7): gap.** Stated relative uncertainty 6 × 10⁻⁴ against a 3.8 × 10⁻⁶ difference between the device and the limit; the size L was not varied.
- **Availability (Topic 8): gap for data; supplementary material complete.**

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical finding.

1. A stated, testable criterion for an "irrationally quantised" response, or an abstract and caption title that match the open question stated on p. 9 (E-01).
2. Networks with L = 1, 2, 3, 4 measured with contact-insensitive (multi-terminal, multiple-connection) links, compared with 7/4, 26/15, 97/56 and 362/209 (E-01, E-02).
3. Three-terminal contact resistances and longitudinal resistances on the present device at each plateau, compared with the observed excess (C-06, C-08).
4. The ν = 1 field sweep, the plateau-extraction rule and an uncertainty budget for 1.735 ± 0.001 (C-05).
5. A table of plateau values with uncertainties for ν = 1–4 for both devices, with a fit (D-02, D-03, C-04).
6. A second device (C-05, E-02).
7. A discussion of quantum Hall array resistance standards and what the present device adds (A-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: a method in which finite networks converge rapidly to an infinite limit | established |
| B-08: a planar network whose normalised resistance converges to √3 | established |
| B-09: the L = 4 network differs from the limit by about 4 × 10⁻⁶ | established |
| C-05: measured normalised resistance 1.735 ± 0.001 h/e² at ν = 1 | established in part |
| C-08: measured resistance consistent with the predicted limit with experimental accuracy | established in part |
| E-01: the experimental results extend the concept of quantisation beyond rational values | not established |
| E-02: an irrational quantised response can be approached through a finite physical system | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Established quantum Hall mechanisms give integer or rational values | 1 | Supported | none | Medium |
| A-02 | A fundamentally different mechanism is required | 2 | Unsupported | Minor | Medium |
| A-03 | Irrational response from organised quantised elements is an open question | 2 | Partially Supported | Minor | Medium |
| A-04 | Eq. 1 for the response of a periodic network | 1 | Supported | none | High |
| A-05 | Method: finite networks converge rapidly to an infinite limit | 2 | Supported | none | High |
| B-01 | Square-lattice resistances are (a + b/π)R0 | 1 | Supported | none | High |
| B-02 | The Brillouin-zone integral need not be rational | 1 | Supported | none | High |
| B-03 | Exponential finite-size error for Fig. 2a | 2 | Supported | none | High |
| B-04 | k = 0 contribution suppressed in Fig. 2a | 2 | Supported | none | High |
| B-05 | Error −R0/L for Fig. 2b | 2 | Supported | none | High |
| B-06 | Same-ring measurement on Fig. 2a gives a 1/L term | 2 | Supported | none | High |
| B-07 | Power-law decay is generally expected | 2 | Partially Supported | Minor | Medium |
| B-08 | Planar network converging to √3 | 2 | Supported | none | High |
| B-09 | L = 4 network within about 4 × 10⁻⁶ of the limit | 2 | Supported | none | High |
| B-10 | Square root of any rational obtainable | 2 | Supported | none | High |
| B-11 | Rational limit reached exactly at finite size | 1 | Supported | none | High |
| C-01 | Quantised resistances as precisely rational circuit elements | 1 | Partially Supported | Minor | High |
| C-02 | An L = 4 network was implemented | 1 | Supported | none | High |
| C-03 | High-precision geometric control | 1 | Unsupported | Minor | High |
| C-04 | Hall bar establishes the accuracy of the measurement system | 1 | Partially Supported | Minor | Medium |
| C-05 | Measured 1.735 ± 0.001 h/e² at ν = 1 | 2 | Partially Supported | Major | Medium |
| C-06 | Excess is due to ohmic contact resistance | 2 | Unsupported | Major | Medium |
| C-07 | Deviation not due to finite network size | 1 | Supported | none | High |
| C-08 | Consistent with the predicted limit with experimental accuracy | 2 | Partially Supported | Major | High |
| C-09 | Network resistance unchanged from 300 mK to 1.2 K | 1 | Supported | none | High |
| D-01 | Network slope "smaller by a factor of √3" | 1 | Contradicted | Cosmetic | High |
| D-02 | Network data at ν = 1–4 follow the √3 scaling | 2 | Partially Supported | Major | Medium |
| D-03 | Quantitative verification of the irrational scaling | 2 | Partially Supported | Major | Medium |
| D-04 | Fractional Hall resistances quantised with acceptable uncertainty | 1 | Partially Supported | Minor | High |
| D-05 | Fractional network resistances deviate from the √3 scaling | 1 | Supported | none | High |
| E-01 | Experimental results extend quantisation beyond rational values | 3 | Unsupported | Critical | Medium |
| E-02 | An irrational quantised response approached through a finite system | 3 | Partially Supported | Major | Medium |
| E-03 | Higher dimensionality may widen the range of irrational limits | 1 | Supported | none | High |
| E-04 | Artificial contacts from density-mismatch junctions | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Ortolano, M. Abrate, L. Callegaro, On the synthesis of quantum Hall array resistance standards, Metrologia 52, 31–39 (2015), doi:10.1088/0026-1394/52/1/31 (read as arXiv:1311.0756) | full_text | corrected |
| C-002 | J. Cserti, G. Széchenyi, G. Dávid, Uniform tiling with electrical resistors, J. Phys. A: Math. Theor. 44, 215201 (2011), doi:10.1088/1751-8113/44/21/215201 (read as arXiv:1102.4537); the paper's reference 20 | full_text | confirmed |
| C-003 | J. Cserti, Application of the lattice Green's function for calculating the resistance of an infinite network of resistors, Am. J. Phys. 68, 896–906 (2000), doi:10.1119/1.1285881 (read as arXiv:cond-mat/9909120) | full_text | confirmed |
| C-004 | F. J. Ahlers, B. Jeanneret, F. Overney, J. Schurr, B. M. Wood, Compendium for precise ac measurements of the quantum Hall resistance, Metrologia 46, R1–R11 (2009), doi:10.1088/0026-1394/46/5/R01 (read as arXiv:0903.4389) | full_text | corrected |
| C-005 | J. Yan et al., Anomalous quantized plateaus in two-dimensional electron gas with gate confinement, Nat. Commun. 14, 1758 (2023), doi:10.1038/s41467-023-37495-9 (read as arXiv:2207.06701); the paper's reference 21 | full_text | confirmed |

## Appendix C: Limits of this review

- All plotted values other than the ν = 1 number were read by this review from figures rendered at 1200 dpi; the paper tabulates none of them and provides no data files. The readings carry the stated reading uncertainties and should be checked against the underlying data.
- Nineteen of the paper's 21 references were not read; their records were checked (17 match; [8] and [14] could not be checked). Background statements that rest on them (A-01) were judged from general knowledge of the field and carry Medium confidence.
- No exhaustive literature search was made for earlier experiments on quantum Hall networks aimed at irrational targets; the statement that none was found (A-03) reflects a limited search.
- The published versions of C-001 to C-005 were not opened; each was read as its arXiv preprint, whose listing (except C-001) carries the journal reference and DOI. The 2019 "Update" to C-001 was not opened.
- The published BIPM guidelines for DC quantum Hall resistance measurements could not be reached from this environment and are not cited.
- No statement in this review concerns how any feature of the data came about; where a reading departs from the text, the review reports the reading and what it does to the claim.
- No person has checked this review.
