# Review of "Direct observation of reversible ionic polarization at a buried solid-state battery interface"

| | |
|---|---|
| Paper | arXiv:2609.12626, v1 (11 September 2026) |
| Notices on the paper | none found (arXiv page read 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures lithium depth profiles in a thin-film LCO/LAGP/Fe2O3 stack by ToF-ERDA at 0, +1, 0 and −1 V, sets the absolute scale by neutron depth profiling (NDP), and concludes that the buried LCO/LAGP interface shows reversible ionic polarization. Fig. 3 supports the core observation: at +1 V about 9% of the Li leaves the cathode for deeper layers, the total is conserved, and the profile recovers at 0 V. The mechanism is not established. The charge the paper states would need far more than 1 V if no other charge balanced it, no current was measured, and ordinary partial charging of the cell is not excluded. The absolute numbers also fail an internal check: the ERDA profiles contain 16 to 23 times more Li than the NDP value used to scale them.

**In plain language.** The authors watched lithium move inside a very thin battery when a small voltage was applied, and move back when it was removed. That part is visible in their data. They say the movement is a special property of the hidden boundary between two layers. The same data could come from a battery that is simply charging a little, which was not tested, and the count of how many lithium atoms moved does not agree with their own graphs.

## 2. What the paper establishes

- At +1 V the Li level in the cathode falls from about 21 to 18 at.%, well outside the spread of the other three runs (C-01).
- The total Li in the profiled depth is the same in all four states within about 3% (B-05). The change is therefore a redistribution and not a loss.
- After the bias is removed the profile returns close to its starting shape (C-04). Measuring at 0 V between the two polarities is what makes this visible.
- The layer sequence is resolved (A-05), and the thickness of about 450 nm agrees with the ERDA depth scale (A-02).
- NDP is correctly described as a measure of Li inventory without nanometre resolution (A-04), and it was calibrated with a certified standard.
- The statement that these data do not require a new interphase is fair (D-07), and the theory cited for background says what the paper reports (E-03, E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The polarization mechanism is not established (D-01, D-03, D-06, E-02)

The abstract infers "reversible interfacial ionic polarization", and p. 8 calls the data "direct evidence" for it. Three points leave that open.

- **Size.** The stated 2.06 × 10^15 Li+/cm2 is 3.3 C/m2. Not balanced by electrons, and displaced by 50 nm in a medium with εr = 100, it would need about 190 V, or 19 V for εr = 1000. The applied voltage was 1 V. Another charge must therefore compensate the Li, most simply electrons, which means that the electrodes react, as in ordinary charging. One optical study does report layers 190 to 320 nm wide at 1 V in another electrolyte, with a fitted Li change as large as that in Fig. 3 [C-003]. It could not confirm the amount from the current, but it keeps a wide space-charge response open.
- **Sign.** With +1 V on the anode the field pushes Li+ into the cathode, but the paper reports Li leaving it (p. 4). The voltage reference is not defined, so this may be a labelling matter. As labelled, it is equally at odds with charging and does not favour either mechanism.
- **Untested alternative.** Partial charging of the LCO/LAGP/Fe2O3 cell, followed by relaxation at 0 V, would give conservation, recovery and loss from the whole cathode. Whether 1 V is enough to charge this cell is not known. No current, open-circuit voltage or impedance is reported.

The text says that the microscopic origin "remains unresolved" (p. 7); the title, abstract and conclusion do not keep that qualification. A narrower claim does stand: a reversible, Li-conserving change of the Li profile under +1 V, in one stack and one cycle. **To resolve it:** current against time during each bias step, with the voltage reference defined.

### 3.2 Major

#### I-2: The absolute Li numbers disagree with the paper's own profiles (B-01, B-02, B-03, B-06)

NDP gives 2.21 × 10^16 Li/cm2 (p. 4). Integrating the ERDA profiles gives about 3.5 × 10^17 (Fig. 2) and 5.1 × 10^17 (Fig. 3). The Li leaving the cathode at +1 V, about 4.7 × 10^16 in Fig. 3, is by itself twice the whole NDP inventory. So 2.06 × 10^15 Li/cm2, 1 × 10^14 atoms and 1.7 × 10^-5 C are uncertain by a factor of about 20. One hypothesis is a missing 6Li abundance correction, which would bring NDP to about 2.9 × 10^17; the paper gives no information on it. NDP was also not repeated under bias, so it does not confirm the redistribution. **To resolve it:** the isotope correction, and both totals on the same sample.

#### I-3: The change is not shown to be at the interface (A-03, C-02)

In Fig. 3 the loss covers the whole cathode, and more than half of the gain lies deeper than 4500 × 10^15 at/cm2, about 90 nm or more past the falling edge of the Li profile. No interface position is marked. Fig. 2 cannot supply one, because its pristine Li peak is near 1900 and that of Fig. 3 near 2500. Layer edges in Fig. 2 are spread over about 100 nm, and no Li depth resolution is stated. Ref. [13] gives about 12 nm as achievable, with a different beam [C-001]. **To resolve it:** Co, P, Ge and Fe profiles at each bias on the same depth scale, with the resolution.

#### I-4: "±1 V", "completely reversed" and the precision of 9.3% go beyond Fig. 3 (B-04, C-03, C-05)

Only +1 V produces the redistribution; the −1 V curve is close to the 0 V curves. The recovery happens on removing the bias, before the polarity is reversed. The end state holds about 6% of the total Li less on the deep side than the start, in a single cycle. The 9.3% itself can be reproduced from Fig. 3 (about 9.2% lost from the shallow side), but the same calculation on the two 0 V runs gives about 4 to 5%, and no uncertainty is quoted. **To resolve it:** repeated cycles on one spot, with uncertainties, and wording limited to +1 V.

#### I-5: Earlier direct evidence is not cited (E-01)

The paper says that no direct evidence of reversible, field-driven Li redistribution at buried solid-state interfaces existed (p. 3). Zhu et al. (2025) reported voltage-driven Li redistribution at a buried LPO/LCO interface, by operando nuclear reaction analysis with Kelvin probe microscopy, with a fully reversible potential evolution [C-002]. Other direct studies of Li at such interfaces came earlier still [C-004, C-005]. A narrower statement, for this material pair and method, is not affected. **To resolve it:** cite this work and state what is new.

## 4. Minor and cosmetic points

- A-06: the text places the pristine Li at the cathode/electrolyte interface; Fig. 2 shows it following Co inside the cathode.
- A-01: no structural data support "amorphous".
- D-02: beam-induced motion and a thin interphase are not tested; the ion fluence and the measured spots should be stated.
- D-04, D-05: a net 9% at one voltage and an unstated hold time does not give the number of mobile ions or test a site-energy model.
- E-05: the link to impedance and capacitance is a suggestion without electrical data.
- Ref. [1] has no venue and ref. [13] no article number. The inner title of Fig. 3 overlaps the frame.

## 6. References

- Ref. [13] supports its use in part: it gives about 12 nm as achievable for conventional ToF-ERDA with light ions, and warns of beam damage, which the paper does not mention (abstract read).
- Refs. [6] and [7] support the background statements they are cited for (abstracts read).
- Zhu et al. (2025), not cited by the paper, contradicts its novelty statement (full text read).
- All 23 records match. No retraction or correction was found.

## 7. Methods

Combining a depth-resolving method with an inventory method is a sound idea, and so is returning to 0 V between polarities. The gaps are the unreconciled totals, the missing electrical data, the unstated resolution, fluence, hold time and spot, the unexplained difference between the pristine profiles of Figs. 2 and 3, the undefined 9.3%, and the unstated number of samples.

## 8. What would settle the open questions

1. Current and charge during each bias step, with the voltage reference defined (I-1). This is the smallest set for the Critical finding.
2. The NDP isotope correction, and NDP and ERDA totals on the same sample, ideally with NDP repeated under bias (I-2).
3. All elemental profiles at each bias, with the Li resolution at the interface (I-3).
4. Repeated cycles and samples with uncertainties, including two 0 V runs on one spot at known fluence (I-4, D-02).
5. A blocking-electrode or cathode-free stack, to isolate the interface (D-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: nanometre-scale resolution | established in part |
| B-04: about 9.3% redistributed | established in part |
| B-05: total Li conserved | established |
| C-02: change localized at the interface | established in part |
| C-03: ±1 V gives a redistribution | established in part (+1 V only) |
| C-05: completely reversed on polarity reversal | established in part (recovers at 0 V) |
| D-01: direct observation of ionic polarization | established in part (redistribution seen) |
| D-03: mechanism is interfacial ionic polarization | not established |
| D-06: electrically reconfigurable ionic regions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Amorphous layers | 2 | Unsupported | Minor | High |
| A-02 | Stack thickness | 1 | Supported | none | High |
| A-03 | Nanometre-scale resolution of ToF-ERDA | 2 | Partially Supported | Major | Medium |
| A-04 | NDP is suited to the Li inventory, not to nanometre depth | 1 | Supported | none | High |
| A-05 | Fig. 2 resolves the layer sequence | 1 | Supported | none | High |
| A-06 | Where the Li sits in the pristine state | 1 | Contradicted | Minor | High |
| B-01 | Total Li from NDP | 2 | Contradicted | Major | High |
| B-02 | Absolute amount of redistributed Li | 2 | Contradicted | Major | High |
| B-03 | Number of atoms and charge | 2 | Unsupported | Major | High |
| B-04 | The 9.3% fraction | 2 | Partially Supported | Major | Medium |
| B-05 | Total Li is conserved | 2 | Supported | none | High |
| B-06 | NDP and ERDA are linked | 2 | Unsupported | Major | High |
| C-01 | +1 V lowers Li in the cathode | 2 | Supported | none | High |
| C-02 | The change is localized at the interface | 2 | Partially Supported | Major | High |
| C-03 | ±1 V gives a redistribution | 2 | Partially Supported | Major | High |
| C-04 | Return on removing the bias | 2 | Supported | none | Medium |
| C-05 | Complete reversal on polarity reversal | 2 | Partially Supported | Major | High |
| D-01 | Direct observation of ionic polarization | 3 | Partially Supported | Major | High |
| D-02 | Irreversible processes are excluded | 2 | Partially Supported | Minor | Medium |
| D-03 | Mechanism: interfacial ionic polarization | 3 | Unsupported | Critical | Medium |
| D-04 | Most Li is immobile | 2 | Unsupported | Minor | High |
| D-05 | Site-energy picture | 2 | Unsupported | Minor | Medium |
| D-06 | Reconfigurable ionic regions | 3 | Partially Supported | Major | Medium |
| D-07 | No interphase is required | 1 | Supported | none | High |
| E-01 | No earlier direct evidence | 3 | Contradicted | Major | Medium |
| E-02 | Insight into space-charge physics | 2 | Unsupported | Major | High |
| E-03 | Theory predicts space-charge layers | 1 | Supported | none | Medium |
| E-04 | Transition between capacitive and battery-like storage | 1 | Supported | none | Medium |
| E-05 | Role in impedance and capacitance | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mathayan et al., J. Appl. Phys. 130, 125306 (2021), ref. [13] | abstract | confirmed |
| C-002 | Zhu et al., ACS Nano 19, 39062 (2025) | full_text | confirmed |
| C-003 | Katzenmeier et al., Adv. Mater. (2021) | full_text | corrected |
| C-004 | Tsuchiya et al., Adv. Mater. Interfaces (2019) | abstract | confirmed |
| C-005 | Wang et al., Nat. Commun. 11, 5889 (2020) | abstract | confirmed |
| C-006 | Nomura et al., Angew. Chem. Int. Ed. 58, 5292 (2019) | abstract | confirmed |
| C-007 | Swift and Qi, Phys. Rev. Lett. 122, 167701 (2019), ref. [6] | abstract | confirmed |
| C-008 | Zhukovskii et al., Phys. Rev. Lett. 96, 058302 (2006), ref. [7] | abstract | confirmed |
| C-009 | Liu et al., Angew. Chem. Int. Ed. 53, 9498 (2014), ref. [8] | abstract | confirmed |

## Appendix C: Limits of this review

- Fig. 2 and Fig. 3 values were read from low-resolution images with overlapping curves. Totals carry about ±3% (Fig. 3) and ±10% (Fig. 2) reading uncertainty, far less than the disagreements reported.
- Raw spectra, counts and other elements under bias are not available.
- Most sources were read as abstracts. The full texts of refs. [11], [14]-[16] and [23] were not read.
- The 6Li explanation for the NDP value is a hypothesis; the abundance used is recalled, not looked up.
- No person has checked this review.
