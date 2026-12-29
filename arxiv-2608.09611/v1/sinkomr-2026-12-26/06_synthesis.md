# Review of "Buried germanium quantum well proximitised by magnetic field-resilient superconducting platinum iridium germanosilicide"

| | |
|---|---|
| Paper | arXiv:2608.09611v1 |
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

The paper reports a PtIr germanosilicide (PtIrSiGe) superconductor made on Ge/SiGe heterostructures by a 500 °C anneal, with a high out-of-plane critical field, a high-mobility hole gas, and gate-controlled Josephson junctions and a SQUID. The central demonstration holds: films stay superconducting to large fields, a Hall bar with these contacts reaches a mobility of order 10⁶ cm²/Vs, and the buried quantum well is proximitised. Three statements go further than the evidence. The abstract's 1.9 T and 1.85 K come from a test film on a silicon-substrate wafer, not from the germanium-substrate wafer that carries the devices (the film on the device chip has a midpoint field of 1.65 T). Mobility and density are called "preserved" with no reference device to compare against. One STEM section cannot show a "structurally pristine" well or the claimed metal–well contact. There are also checkable errors: the quoted maximum mobility (1.3 × 10⁶) is above the highest point in Fig. 2b (1.23 × 10⁶), and the archived probe currents are about 10 and 100 nA, not the stated 1 nA.

**In plain language.** The authors made a new superconducting contact to a thin germanium layer used in quantum devices, and showed that supercurrent passes through that layer and can be switched by a voltage. The superconductor survives strong magnetic fields. The best field number, however, comes from a separate test piece, and the paper does not show that the germanium is as good after processing as it was before.

## 2. What the paper establishes

- **Proximity effect (D-01, D-02, D-04, D-06, D-07).** Switching current in two junctions is tuned by separate gates and vanishes near −1.75 V; interference patterns and SQUID oscillations follow. The gate dependence is a built-in control against a metallic short. The SQUID loop area agrees with the oscillation period (D-09), and an estimate supports neglecting self-inductance (D-11).
- **Field-resilient films (B-03, B-04, B-05).** Raw data [C-001] give a midpoint out-of-plane critical field of 1.92 T at 84 mK on the test film, zero resistance to 1 T in both in-plane directions on the device-chip film, and a transition near 1.85 K (±0.1 K).
- **High mobility after processing (C-02).** A Hall bar with PtIrSiGe contacts reaches 1.2 × 10⁶ cm²/Vs.
- **Redistribution of elements (A-04, A-07).** EDX shows Pt and Ir moving down and Ge up, without visible voids in the section shown.
- **Literature statements (B-07, B-08, C-04, E-02, E-03, E-05)** agree with the sources opened, within the notes in their blocks.
- The simple process (A-01) and public raw data with analysis notebooks for the transport figures are strengths.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The headline field and Tc are not from the device wafer (B-06)

The abstract joins "up to 1.9 T" and Tc with germanium of high mobility. The two numbers come from sample b, "a separate test thin film" on a Si-substrate heterostructure, measured in other cryostats (p. 2); its archived sample name and dates also differ from the device-chip runs [C-001]. The Hall bar and SQUID are on a Ge-substrate wafer. The film on the SQUID chip (sample a) has a midpoint field of 1.65 T at 50 mK, and its Tc was not measured. The narrower statement that stands: about 1.65–1.7 T on the device chip, 1.9 T on a test film. The paper does say that sample b is a separate film made by the same process, and it is also on a Ge/SiGe heterostructure; the Abstract nevertheless joins its values to a mobility from another wafer. *Resolves it:* R(T) and Bc of the film on a device chip.

#### I-2: "Mobility and density preserved" has no comparison (C-03)

One Hall bar, made only with the annealed contacts, shows high mobility (Fig. 2b). No device from the same wafer without the anneal, or with ordinary contacts, is shown. The paper's comparisons are other depths and substrates: 55 nm on Ge, 3.4 × 10⁶ [C-005]; 22 nm on Si, 5 × 10⁵ [C-006]. A loss of part of the mobility would not be seen. Li et al. state that their anneals did not degrade quantum-well mobility [C-002], which makes preservation plausible, but it is not a measurement on this stack. *Resolves it:* µ and p versus gate voltage, and percolation density, for same-wafer Hall bars with and without the anneal.

#### I-3: The microscopy cannot show a structurally pristine well (A-06)

The Si EDX map shows an unbroken Si-free well under the contact, so gross intermixing is not seen. There is no lattice-resolved image and only one section, so dislocations, interface roughness and damage elsewhere are not tested. The Hall-bar mobility argues against severe damage to the channel but does not probe the structure under the contacts. The same images do not settle whether the alloy touches the well at the red arrow (A-05, Minor): the visible edge of the alloy is about 5 nm above the upper well interface, but a faint bright tail reaches about that depth and the panel is blurred on a similar scale. The proximity effect (D-01) does not depend on contact, since it can act through a thin spacer [C-008]. *Resolves it:* high-resolution STEM and Pt, Ir, Si line profiles through several contact points.

![HAADF panel of Fig. 2d with reference lines](figures/fig2d_annotated.png)

*Yellow: SiGe surface away from the contact. Cyan: middle of the upper quantum-well interface, taken from the unmetallised left side. Red circle: tip of the paper's arrow. Positions are read to about ±2 nm, and the image is blurred over about 5 nm, so the gap between circle and cyan line does not show that a barrier remains. From Fig. 2d of Viswanathan et al., arXiv:2608.09611v1: the image embedded in the PDF, without the paper's false colour, labels, arrow and scale bar, enlarged about four times without smoothing or contrast change; lines and circle added by this review.*

## 4. Minor and cosmetic points

- C-01: text and abstract give µ = 1.3 × 10⁶ at 4.3 × 10¹¹; the vector points of Fig. 2b top out at 1.23 × 10⁶ at 4.23 × 10¹¹.
- B-01: stated probe current 1 nA at 7.777 Hz; the archived data, and the plotted resistances, use 10 nA (sample a) and about 100 nA (sample b), and the 84–540 mK sweeps record 17 Hz [C-001].
- A-05: contact between alloy and well at the red arrow is neither shown nor excluded by Fig. 2d, e; the paper's conclusions do not depend on it.
- B-02, B-04: no criterion for Bc. Sample a "1.7 T" lies between the midpoint (1.65 T) and 0.75 Rn; zero resistance ends at 1.50 T.
- B-05 (methods note): no R(T) curve; two archive file titles are swapped relative to the plot labels.
- D-08: the junction areas come from the single-junction fits, but both critical currents are refitted on the SQUID data (14.8, 32.6 nA, against 13.0, 21.9 nA) [C-001]; this should be stated. SQUID gate voltages are not given in the paper (D-07).
- D-05, D-10: the causes offered for the irregular Fraunhofer pattern and the 5 % extra loop area are not tested.
- D-03: no data at zero gate voltage.
- A-02: no calibration behind "likely below 500 °C".
- A-03, A-08, B-09: rest on supplementary material that was not supplied.
- E-01: the "> 1 T" requirement is not derived or cited.
- E-04: PtIrSiGe (1.9 T, 1.85 K) is 30–45 % below IrSiGe and IrGe in Li et al. [C-002].
- E-06: the cited grAl preprint does not state > 1 T out of plane or Tc near 2 K [C-008].
- E-07: "ultra-low-disorder" rests on one mobility curve; the induced superconductivity was not tested beyond about ±15 mT.
- E-08: the data deposit lacks Hall-bar and microscopy data; Ref. [35] prints no DOI.
- Cosmetic (Topic 6 and extraction): "Vg = −1.9 mV" in the Fig. 3 caption should be V; "cm²" for cm⁻² on p. 3; ref. [16] has no authors.

## 6. References

Opened and supporting their use: [4], [22], [26], [30]; [6] apart from the 40 nm width, not found in the preprint; [27] for the values it is quoted for, which do not bear out "comparable" (E-04). [21] does not state the numbers attributed to it in the version read (E-06). [28], [29], [31], [32] were not opened.

## 7. Methods

Transport sweeps and gate-controlled junction measurements are sound for showing superconductivity and proximity coupling, and most processing can be recovered from the public notebooks. Gaps: no criterion for Bc and Tc, smoothing and offset corrections not stated in the paper, no Hall-bar reference or percolation density, one STEM section at modest resolution, one device of each kind, no uncertainties.

## 8. What would settle the open questions

1. R(T) and Bc of the film on a chip that carries devices (resolves I-1).
2. Same-wafer Hall bars with and without the anneal (resolves I-2).
3. High-resolution STEM with line profiles at several contacts (resolves I-3).
4. Junction or tunnelling data in fields approaching 1 T.
5. Corrected mobility value and probe currents; deposit of Hall-bar, STEM and supplementary data.

No Critical finding exists; items 1–3 are the smallest set for the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: quantum well structurally pristine | established in part |
| B-04: critical field 1.9 T (test film) | established |
| B-05: Tc ≈ 1.85 K (test film) | established |
| B-06: such a film integrated with high-mobility Ge | established in part |
| C-02: mobility of order 10⁶ retained | established |
| C-03: mobility and density preserved | established in part |
| D-01: buried well proximitised | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No extra etch or tools | 1 | Supported | — | Medium |
| A-02 | Anneal temperature below 500 °C | 1 | Unsupported | Minor | High |
| A-03 | IrSiGe trials: 1.2 T, damage | 2 | Cannot Evaluate | Minor | High |
| A-04 | Pt, Ir down; Ge, Si up | 1 | Supported | — | Medium |
| A-05 | Alloy contacts the well | 2 | Unsupported | Minor | Medium |
| A-06 | Well structurally pristine | 2 | Partially Supported | Major | Medium |
| A-07 | No voids visible | 1 | Supported | — | Medium |
| A-08 | AFM morphology | 1 | Cannot Evaluate | Minor | High |
| B-01 | Probe current 1 nA | 1 | Contradicted | Minor | High |
| B-02 | Sample a 1.7 T | 1 | Partially Supported | Minor | High |
| B-03 | 1 T in plane | 1 | Supported | — | High |
| B-04 | Sample b 1.9 T | 2 | Supported | — | High |
| B-05 | Tc 1.85 K | 2 | Supported | — | Medium |
| B-06 | Film integrated with high-mobility Ge | 2 | Partially Supported | Major | Medium |
| B-07 | SC due to the alloy | 1 | Supported | — | Medium |
| B-08 | PtSiGe device near 1 T | 1 | Supported | — | Medium |
| B-09 | 550 °C breakdown | 1 | Cannot Evaluate | Minor | High |
| C-01 | Maximum mobility 1.3e6 | 2 | Contradicted | Minor | High |
| C-02 | Mobility of order 1e6 | 2 | Supported | — | High |
| C-03 | Mobility, density preserved | 2 | Partially Supported | Major | High |
| C-04 | Literature mobilities | 1 | Supported | — | High |
| D-01 | Buried well proximitised | 2 | Supported | — | High |
| D-02 | Gate control | 1 | Supported | — | High |
| D-03 | No transport at zero gate | 1 | Cannot Evaluate | Minor | High |
| D-04 | Fraunhofer-like, symmetric | 1 | Supported | — | High |
| D-05 | Cause of irregular pattern | 2 | Unsupported | Minor | High |
| D-06 | Period vs width | 1 | Supported | — | High |
| D-07 | Asymmetric SQUID | 1 | Supported | — | High |
| D-08 | Ic1,2 from single fits | 1 | Partially Supported | Minor | High |
| D-09 | SQUID area | 1 | Supported | — | High |
| D-10 | Flux focusing | 1 | Unsupported | Minor | Medium |
| D-11 | Self-inductance negligible | 1 | Supported | — | Medium |
| E-01 | Need above 1 T | 1 | Unsupported | Minor | Low |
| E-02 | PtSiGe fields | 1 | Supported | — | High |
| E-03 | IrSiGe of Li et al. | 1 | Supported | — | High |
| E-04 | Comparable to IrGe, IrSiGe | 1 | Partially Supported | Minor | High |
| E-05 | Comparable to TaGe | 1 | Supported | — | High |
| E-06 | grAl above 1 T | 1 | Unsupported | Minor | Medium |
| E-07 | Technological milestone | 2 | Partially Supported | Minor | High |
| E-08 | Data openly available | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Viswanathan and K. L. Hudson, doi:10.5281/zenodo.21808899 | full_text | confirmed |
| C-002 | H. Li et al., doi:10.1063/5.0301077 | full_text | confirmed |
| C-003 | A. Tosato et al., doi:10.1038/s43246-023-00351-w | full_text | confirmed |
| C-004 | L. Lakic et al., doi:10.1038/s41563-024-02095-5 | full_text | confirmed |
| C-005 | L. E. A. Stehouwer et al., doi:10.1063/5.0158262 | full_text | confirmed |
| C-006 | A. Sammak et al., doi:10.1002/adfm.201807613 | full_text | confirmed |
| C-007 | P. J. Strohbeen et al., doi:10.1063/5.0189597 | full_text | confirmed |
| C-008 | G. Fabris et al., arXiv:2602.21364 | full_text | confirmed |
| C-009 | D. Costa et al., doi:10.1063/5.0242746 | full_text | confirmed |
| C-010 | D. U. Gubser and R. J. Soulen et al., doi:10.1007/BF00654062 | metadata | unverified |
| C-011 | C. Raub et al., doi:10.1016/0261-3069(84)90081-5 | metadata | unverified |
| C-012 | S. Morgan et al., doi:10.1016/0169-4332(92)90277-5 | metadata | unverified |
| C-013 | Md. A. Rahman et al., doi:10.1063/1.2120902 | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Material (additional characterisation, AFM, Fraunhofer fits, 550 °C data) was not available.
- No Hall-bar or STEM/EDX data are deposited; the mobility check uses the vector figure and the depth estimate uses the images embedded in the PDF.
- Sources [4], [6], [22], [23], [26], [27], [30] were read as arXiv preprints; [21] as arXiv v4.
- [28], [29], [31], [32] were not opened; the statements on elemental Pt and Ir and on the diffusion mechanism resting on them are unverified.
- References [11], [12], [14], [15], [17], [18], [25] were not record-checked.
