# Review of "Direct observation of reversible ionic polarization at a buried solid-state battery interface"

| | |
|---|---|
| Paper | arXiv:2609.12626, version v1 (11 Sep 2026) |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-20) |
| Review | standard; 2026-12-20 to 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial: 11 of 13 outside sources were opened and confirmed (2 as full text, 9 as abstracts only); 2 could not be opened and remain unverified |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Access was limited in this run: publisher sites could not be reached, so nine of the outside sources were read as abstracts only and two not at all (Appendix C). The main findings rest on the paper's own figures and text.

## 1. Summary

The paper reports ion-beam depth profiles (ToF-ERDA) of lithium in a 450 nm Cu/LiCoO2/LAGP/Fe2O3/Cu thin-film stack under a bias of 0, +1, 0 and −1 V, with one neutron depth profiling (NDP) measurement of the lithium inventory beforehand. It claims a direct observation of reversible ionic polarization at the buried cathode/electrolyte interface, involving about 9.3 % of the lithium. The observation itself holds: at +1 V the lithium in the cathode layer drops by about 14 %, the total is conserved within about 5 %, and the profile returns when the bias is removed. The interpretation does not follow from it. The displaced lithium is not shown to sit at the interface, the response occurs for one polarity only, and nothing separates it from ordinary partial charging of the cell followed by relaxation, because no current, charge or voltage was recorded. In addition, the NDP lithium inventory is 14 to 23 times smaller than the lithium the paper's own ERDA profiles contain, so the absolute numbers are in doubt, and the statement that no such redistribution had been seen directly is contradicted by earlier operando work, some of it cited in the paper.

**In plain language.** The authors put one volt across a thin solid-state battery and saw, with an ion beam, about a tenth of the lithium move out of the positive electrode and come back when the voltage was removed. That measurement looks sound. They describe it as a special effect confined to the boundary between two layers, but their own graph shows the lithium leaving the whole electrode and spreading far past the boundary, which is what an ordinary battery does when it charges a little and then discharges. Two of their own lithium counts also disagree by a factor of about twenty, and similar measurements have been published before.

## 2. What the paper establishes

- **The layer sequence of the stack** (B-01, B-04). Fig. 2 resolves Cu, then Co with Li, then P and Ge, then Fe, then Cu, then the substrate, in the order of the schematic. In the cathode, lithium follows cobalt at about one Li per Co.
- **A bias-induced change in the lithium profile** (C-01, C-03). In Fig. 3 the cathode-region lithium falls from about 20.0 to 17.2 at.% at +1 V, several times the scatter between the two 0 V profiles, and the profile changes shape; it does not shift rigidly.
- **Conservation of lithium within the profiled depth** (C-04). The four profiles integrate to 499–525 ×10^15 Li/cm², equal within about 5 %.
- **The size of the redistribution as a fraction** (C-06). Digitizing Fig. 3 gives about 8.5 % lost from the cathode region and about 10.5 % gained beyond it, bracketing the stated 9.3 %.
- **Return to the starting profile when the bias is removed** (C-09). The second 0 V profile agrees with the first within the point scatter of about 1 at.%.
- **Background statements** (A-01, A-02, A-04): the cited theory does predict space-charge layers at solid-state battery interfaces; the cited work does describe interfacial storage between capacitive and electrode behaviour; NDP is a quantitative, non-destructive lithium probe.
- **A signal of 1–2 at.% Li at the depth of the Fe2O3 layer** in the as-deposited stack (B-06).

As methods, the sequence 0 V, +1 V, 0 V, −1 V gives a baseline before and after the effect within one sample; a non-destructive measurement was made before the ion beam was used; and the ERDA beam and geometry are stated. The arithmetic from the fraction to atoms and coulombs is correct.

Taken together: ToF-ERDA can follow a reversible, bias-driven, lithium-conserving redistribution of about a tenth of the lithium in a buried thin-film stack. That is a useful demonstration of the technique.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The redistribution is not shown to be interfacial, or to be a polarization as distinct from ordinary charging of the cell (D-01, C-02, C-05, D-02, A-05, E-02)

The title and abstract call the effect "reversible interfacial ionic polarization" over "a nanometer-scale region". The paper's Fig. 3 shows otherwise on the question of place. At +1 V lithium is lost between depths of about 1400 and 3300 ×10^15 at/cm², the full width of the lithium-bearing cathode layer, and gained from about 3350 to the end of the axis at 6500. Of the 54 ×10^15 Li/cm² gained, 31 lie beyond 4500, where the pristine profile is a flat 2.4 at.% and the +1 V profile averages 4.3 at.%. On the paper's own thickness scale these ranges are about 180 nm of loss and at least 280 nm of gain. Fig. 3 shows lithium only, with no layer markers, and its pristine profile does not coincide with the lithium profile of Fig. 2, so the interface cannot be located in it; read against Fig. 2, the excess lies at depths of the anode, the lower collector and the substrate (C-02, C-05, D-02).

The resolution claimed for the method does not rescue this. No depth resolution is stated. The pristine Li edges in Fig. 2 are 60–100 nm wide, and the paper's ref. [13] gives about 120 ×10^15 atoms/cm² as the best Li depth resolution for conventional ToF-ERDA in thin-film batteries, which is about 11 nm here [C-003, abstract] (A-05). If the long tail in Fig. 3 is instrumental, the resolution at that depth is too coarse to localize anything.

On the question of mechanism, three first-principles checks point the same way (D-01). The lithium moves toward the anode although the text says the anode was made positive, which is against the field on a positive ion and is the direction of ordinary charging. The amount moved, 2.06 ×10^15 Li/cm² by the paper's figure and (4.3–5.7) ×10^16 by its ERDA profiles, is at or far above what an interface can hold electrostatically at 1 V (about 5.5 ×10^13 to 1.8 ×10^15 ions/cm² for a capacitance of 9 to 295 µF/cm², an estimate linear in the assumed permittivity and inverse thickness). And only one polarity produces a response. Partial charging of the Fe2O3/LAGP/LCO cell, relaxing at 0 V, accounts for all of this and for the reversal. The paper reports no current, charge or open-circuit voltage, and does not define "0 V", so it cannot be excluded. The paper's ref. [11] describes the same kind of profile change in a thin-film cell as a dependence on state of charge [C-006, abstract].

The general conclusion (E-02), that buried interfaces are "electrically reconfigurable ionic regions" with "intrinsic" reversibility and that this gives insight into space-charge formation, rests on this interpretation, on one stack and one cycle, and on no measurement of potential, width or capacitance.

What would resolve it: the current and charge for each bias step with the wiring stated; the Co, P, Ge, Fe and Cu profiles for each bias state on the axis of Fig. 3; and the depth resolution for Li at the interface depth.

#### I-2: The NDP lithium inventory disagrees with the ERDA profiles by a factor of 14 to 23 (B-03, C-08, D-07)

NDP gave "2.21 ± 0.08 × 10^16 atoms cm−2" (p. 4). The area under an ERDA lithium profile is the same quantity. It is about 5.1 ×10^17 Li/cm² for the pristine curve of Fig. 3 and (3.0–3.5) ×10^17 for Fig. 2; a 20 at.% peak about 2000 ×10^15 at/cm² wide makes the scale plain without digitizing. The paper does not compare the two values (B-03). The absolute numbers derived on p. 5 take the fraction from ERDA and the scale from NDP: 2.06 ×10^15 Li/cm², about 1 ×10^14 atoms and 1.7 ×10^-5 C. The ERDA profiles themselves give (4.3–5.7) ×10^16 Li/cm² displaced, 21 to 28 times more, or (3.4–4.6) ×10^-4 C on 5 mm² (C-08). The review cannot say which scale is right. The abstract's claim that the combination of the two methods establishes the result (D-07) also fails on its own terms: NDP was measured once, before biasing, so conservation and reversal rest on ERDA alone.

What would resolve it: the NDP spectrum and its conversion to lithium, the ERDA-integrated Li areal density beside it, and an NDP measurement in each bias state. One thing to check in the conversion is whether the stated value counts only the isotope 6Li, which is what the NDP reaction detects: 2.21 ×10^16 divided by a natural 6Li abundance of about 7.6 % is 2.9 ×10^17, close to the Fig. 2 integral. The abundance is this review's recollection, not a source opened in this run, and the paper says nothing on the point.

#### I-3: The response is to one polarity, and the reversal follows removal of the bias, not its reversal (C-07, C-10)

The abstract says "an applied bias of ±1 V results in a reversible redistribution" and that "Upon polarity reversal, the lithium redistribution is completely reversed". In Fig. 3 only +1 V changes the profile. The second 0 V profile, taken before −1 V was applied, is already back at the pristine one, and −1 V leaves the cathode region where it was (20.5 against 20.4 at.%). The body of the paper says both things on p. 6. "Completely" is shown once and only to about 5 % of the lithium, roughly half the size of the effect; the −1 V profile is about 24 ×10^15 Li/cm² below the pristine one between depths 3300 and 4500. The abstract also gives the 9.3 % as a fraction "of lithium in the interface region", where the body gives it as a fraction of all the lithium.

What would resolve it: difference profiles and residuals with uncertainties for each step, over several cycles, and an abstract that states what Fig. 3 shows.

#### I-4: The novelty statement is contradicted by earlier operando work (E-01)

The paper states that "no direct experimental evidence has yet been found showing that buried solid-state interfaces can reversibly redistribute lithium under the influence of an electric field". Spatially resolved measurements of voltage-driven lithium redistribution inside solid-state cells, most of them thin-film, were published earlier: by NDP ([C-006], the paper's ref. [11]; [C-007]; [C-005], the paper's ref. [9]), by ion-beam analysis during charging and discharging [C-004], and by operando STEM-EELS [C-008]. All five were read as abstracts only. A narrower novelty, heavy-ion ToF-ERDA on an LCO/LAGP stack at ±1 V, is not contradicted.

What would resolve it: a statement of what is new relative to those studies.

## 4. Minor and cosmetic points

- B-02 (Minor): the films are called amorphous with no structural measurement.
- B-05 (Minor): "Lithium is concentrated primarily at the cathode/electrolyte interface" is not what Fig. 2 shows; lithium follows cobalt through the cathode layer.
- A-03 (Minor): the statement that electron and X-ray methods cannot quantify lithium distributions is contradicted by operando STEM-EELS work [C-008]; the real advantage of NDP and ERDA is absolute, non-destructive profiling of the intact stack.
- D-03 (Minor): recovery excludes irreversible changes above about 5 % of the lithium; beam-induced effects below that are untested, no fluence is given, and the paper's ref. [13] warns of beam damage with ToF-ERDA [C-003].
- D-04 (Minor): interphase formation is not tested by an elemental profile at this resolution; the paper says so itself.
- D-05 (Minor): a fixed "mobile population" is inferred from one fraction at one voltage and an unstated time.
- D-06 (Minor): ref. [23] could not be opened, so the site-energy statement could not be evaluated.
- E-03 (Minor): the suggested link to impedance and capacitance has no electrical measurement behind it.
- Fig. 2 and the "0 V, 1st" curve of Fig. 3 are both presented as the pristine state but differ in position, width and integral; the paper should say whether they are the same sample, spot and analysis.
- Fig. 2 shows 4–6 at.% hydrogen through the stack, which the text does not mention.
- "2.06 × 10^15 Li atoms per cm−2" (p. 5): the unit should be cm−2 or per cm2.
- Ref. [1] has no venue, volume or page; ref. [13] lacks its article number.
- The first page carries the template marker "APS/123-QED".

## 5. Concerns raised at intake

None; this is a standard review. The intake question was not asked because the run was automated.

## 6. References

All 23 reference records match and carry no notices. Eight sources were examined in detail.

- [6] Swift and Qi [C-001], full text: supports its use; it is theory at open-circuit equilibrium and gives no width or amount to compare Fig. 3 with.
- [13] Mathayan et al. 2021 [C-003], abstract: supports in part. It supports ion-beam Li profiling of thin-film batteries, but reports depth resolutions of 120 ×10^15 atoms/cm² and up, and more beam damage with ToF-ERDA than with other methods.
- [9] Fuller et al. [C-005] and [11] Tomandl et al. [C-006], abstracts: support their use as NDP references; both also report earlier depth profiling of Li in solid-state cells under electrical operation, which the novelty statement overlooks.
- [15] Dobrovodský et al. [C-013]: could not be opened; only the record was confirmed.
- Not cited by the paper: Mathayan et al. 2020 [C-004], Oudenhoven et al. 2011 [C-007] and Nomura et al. 2018 [C-008], all read as abstracts, all prior operando Li profiling in solid-state cells.
- [7] [C-002], [8] [C-011], [17] [C-010] (abstracts) and [18] [C-009] (full text) support their uses. [23] [C-012] could not be opened.

## 7. Methods

- Sample (Topic 1): the layer order is shown; thicknesses, cell geometry, structure and the number of samples are not.
- NDP (Topic 2): a certified standard and a non-destructive first measurement are sound; no spectrum or conversion is shown, the value conflicts with ERDA, and NDP was not repeated under bias.
- ToF-ERDA (Topic 3): beam and geometry are stated and Fig. 2 is a clear multi-element profile; depth resolution, fluence, spot and marker elements for Fig. 3 are missing.
- Biasing (Topic 4): the 0/+1/0/−1 V sequence is a sound within-sample design; no current, charge, duration or wiring is given, which is the gap that matters most.
- Processing (Topic 5): the integrals and the 9.3 % can be reproduced from Fig. 3 but are not tabulated or defined.
- Statistics (Topic 6): one sample, one cycle, no uncertainties; the central effect is well above the scatter, the "complete" and "conserved" statements are good to about 5 %.
- Consistency (Topic 7): NDP against ERDA, and Fig. 2 against Fig. 3, do not agree.
- Availability (Topic 8): no data or code.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that would resolve the main problems (there are no Critical findings).

1. The electrical record: current against time and charge passed for each bias step, the open-circuit voltage after each, the wiring and the meaning of "0 V" (I-1, I-3; D-01, C-08).
2. All elements (Co, P, Ge, Fe, Cu, Al) for each bias state on the axis of Fig. 3, with the Li depth resolution at the interface depth (I-1; C-02, C-05, D-02, A-05).
3. The NDP spectrum and its conversion to lithium beside the ERDA-integrated Li areal density, and NDP in each bias state (I-2; B-03, C-08, D-07).
4. Several bias cycles on one spot and on a second sample, with integrals, residuals and uncertainties per step, and the ion fluence per profile (I-3; C-10, D-03).
5. The displaced fraction against voltage and against time under bias (D-05).
6. A structural measurement of the films and a chemical-state probe of the interface before and after cycling (B-02, D-04).
7. A potential profile or impedance measurement on the same stack (E-02, E-03).
8. A novelty statement set against the earlier operando NDP, ion-beam and STEM-EELS studies (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: +1 V lowers the lithium concentration in the cathode | established |
| C-02: the lithium is redistributed locally toward the LCO/LAGP interface | established in part |
| C-04: total lithium is constant within experimental uncertainty | established |
| C-07: ±1 V reversibly redistributes about 9.3 % of lithium in the interface region | established in part |
| C-10: on polarity reversal the redistribution is completely reversed | established in part |
| D-01: the effect is reversible interfacial ionic polarization | established in part |
| D-07: combining NDP and ToF-ERDA links local changes to the total inventory | established in part |
| E-02: buried interfaces can behave as electrically reconfigurable ionic regions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Theory predicts space-charge layers at such interfaces [6] | 1 | Supported | none | High |
| A-02 | Earlier work: transition between capacitive and battery-like storage [7] | 1 | Supported | none | Medium |
| A-03 | Electron and X-ray methods cannot quantify Li distributions | 1 | Contradicted | Minor | Medium |
| A-04 | NDP is Li-sensitive, state-independent and absolute | 1 | Supported | none | Medium |
| A-05 | ToF-ERDA gives nanometre-scale resolution | 2 | Partially Supported | Major | Medium |
| B-01 | Stack architecture | 1 | Supported | none | High |
| B-02 | Room-temperature deposition ensures amorphous layers | 1 | Unsupported | Minor | Medium |
| B-03 | NDP total Li areal density 2.21 ×10^16 cm−2 | 2 | Contradicted | Major | Medium |
| B-04 | Fig. 2 resolves the multilayer | 1 | Supported | none | High |
| B-05 | Li concentrated at the cathode/electrolyte interface | 1 | Contradicted | Minor | High |
| B-06 | Li signal extends into the Fe2O3 layer | 1 | Supported | none | Medium |
| C-01 | +1 V lowers Li in the cathode | 2 | Supported | none | Medium |
| C-02 | Localized redistribution toward the LCO/LAGP interface | 2 | Partially Supported | Major | Medium |
| C-03 | Not a uniform shift of the profile | 1 | Supported | none | High |
| C-04 | Total Li constant within uncertainty | 2 | Supported | none | Medium |
| C-05 | No Li into current collector or substrate | 2 | Partially Supported | Major | Medium |
| C-06 | About 9.3 % of total Li redistributed | 2 | Supported | none | Medium |
| C-07 | ±1 V, 9.3 % of Li in the interface region, reversible, conserved | 2 | Partially Supported | Major | Medium |
| C-08 | 2.06 ×10^15 Li/cm², 1 ×10^14 atoms, 1.7 ×10^-5 C | 2 | Contradicted | Major | Medium |
| C-09 | Profile returns close to original at 0 V | 2 | Supported | none | Medium |
| C-10 | Completely reversed on polarity reversal | 2 | Partially Supported | Major | Medium |
| D-01 | Reversible interfacial ionic polarization | 3 | Partially Supported | Major | Medium |
| D-02 | Redistribution over a nanometre-scale region | 2 | Partially Supported | Major | Medium |
| D-03 | Recovery excludes trapping, decomposition, beam effects | 2 | Partially Supported | Minor | Medium |
| D-04 | Not interphase growth | 2 | Partially Supported | Minor | Medium |
| D-05 | Limited mobile population, majority immobile | 2 | Unsupported | Minor | Medium |
| D-06 | Heterogeneous Li energy landscape of amorphous LCO/LAGP [23] | 1 | Cannot Evaluate | Minor | Low |
| D-07 | NDP/ToF-ERDA combination links local changes to total inventory | 2 | Partially Supported | Major | Medium |
| E-01 | No earlier direct evidence of reversible field-driven redistribution | 2 | Contradicted | Major | Medium |
| E-02 | Buried interfaces as electrically reconfigurable ionic regions | 3 | Partially Supported | Major | Medium |
| E-03 | May contribute to impedance, capacitance, voltage response | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. W. Swift and Y. Qi, Phys. Rev. Lett. 122, 167701 (2019); paper's ref. [6] | full_text | confirmed |
| C-002 | Y. F. Zhukovskii et al., Phys. Rev. Lett. 96, 058302 (2006); paper's ref. [7] | abstract | confirmed |
| C-003 | V. Mathayan et al., J. Appl. Phys. 130, 125306 (2021); paper's ref. [13] | abstract | confirmed |
| C-004 | V. Mathayan et al., Appl. Phys. Lett. 117, 023902 (2020) | abstract | confirmed |
| C-005 | E. J. Fuller et al., ACS Energy Lett. 6, 3944 (2021); paper's ref. [9] | abstract | confirmed |
| C-006 | I. Tomandl et al., Radiat. Eff. Defects Solids 175, 394 (2020); paper's ref. [11] | abstract | confirmed |
| C-007 | J. F. M. Oudenhoven et al., Adv. Mater. 23, 4103 (2011) | abstract | confirmed |
| C-008 | Y. Nomura et al., Nano Lett. 18, 5892 (2018) | abstract | confirmed |
| C-009 | G. Ceccio et al., J. Phys. Mater. 9, 025005 (2026); paper's ref. [18] | full_text | confirmed |
| C-010 | G. Ceccio et al., Appl. Radiat. Isot. 225, 111980 (2025); paper's ref. [17] | abstract | confirmed |
| C-011 | D. X. Liu et al., Angew. Chem. Int. Ed. 53, 9498 (2014); paper's ref. [8] | abstract | confirmed |
| C-012 | M. Schäfer and K.-M. Weitzel, Mater. Today Phys. 5, 12 (2018); paper's ref. [23] | metadata | unverified |
| C-013 | J. Dobrovodský et al., Nucl. Instrum. Methods Phys. Res. B 575, 166118 (2026); paper's ref. [15] | metadata | unverified |

## Appendix C: Limits of this review

- Network access was restricted. arXiv, Crossref and OpenAlex could be reached; publisher sites, OSTI, Zenodo, NIST and the DiVA repository could not. Nine sources were read as abstracts only, through OpenAlex; two ([C-001], [C-009]) as full text from arXiv.
- Two sources could not be opened and remain unverified: ref. [23] [C-012], so D-06 could not be evaluated; and ref. [15] [C-013], the description of the ToF-ERDA set-up, whose stated depth resolution is therefore unknown to this review. No finding rests on either.
- The findings on E-01 and A-03 rest on abstracts. The full texts might qualify what the abstracts say.
- All values from Figs. 2 and 3 were digitized from bitmap figures; integrals carry a reading uncertainty of about 3 %. The Fig. 2 lithium integral has a larger uncertainty (3.0–3.5 ×10^17 Li/cm²). In Phase 7 the values behind the Major findings were digitized a second time, independently; they agreed within the reading uncertainty except for one edge position, which was corrected (`07_verification.md`).
- The NIST certificate for SRM 2137 was not opened, so the NDP calibration reference was not checked.
- The estimate of electrostatic interfacial charge in D-01 uses assumed ranges of permittivity (10–100) and charge separation (0.3–1 nm); it is an order-of-magnitude argument.
- Refs. [9], [10], [12], [14], [16] and [19]–[22] were checked as records only, or as abstracts where noted.
- No supplementary material exists for the paper, and no data files were available.
