# Review of "Fabrication of ultra-small magnetic tunnel junctions enabled by electrodeposition"

| | |
|---|---|
| Paper | arXiv:2612.28240v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Pt by electrodeposition inside electron-beam-defined resist vias on a perpendicular magnetic tunnel junction stack and uses the pillars as etch masks. The demonstration holds: vias fill, the pillars survive etching, many junctions are contacted with tunnel magnetoresistance (TMR) up to above 100 %, and one is switched by spin-transfer torque. What is not established is how small the junctions are. The "electrical diameters below 10 nm" are resistances converted to area with the blanket-film resistance-area product, with no independent size measurement on those devices, and the median of this quantity does not grow with the lithographic via size. No finding is Critical.

**In plain language.** The authors grew tiny platinum pillars in holes in a plastic film and used them as stencils to carve magnetic memory elements. This works. The smallest sizes quoted are worked out from electrical resistance, not seen or measured directly, so the elements may not be as small as stated.

## 2. What the paper establishes

- Vias filled from the conductive underlayer, with a useful deposition window near 6 to 7 s at -0.55 V (A-04, A-05, A-06, A-08).
- Electrodeposited Pt masks reach about 19 nm after a 1 min trim, shown for one labelled pillar with similar neighbours (B-02), and survive etching and contacting (B-03).
- Working junctions through this flow, many with TMR above 100 % (C-05, E-04), and bipolar spin-transfer-torque switching in one 45 nm (electrical) device (D-01).
- The TMR of the electrodeposited devices falls as resistance rises (C-07).
- Limits in yield and spread are stated plainly (E-06). Plotting every screened device (Fig. 5e) lets a reader see the spread.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The sub-10 nm size is inferred from resistance and not tested (C-02, C-03)

**Established from the paper.** D_elec = sqrt(4 R.A / (pi R_min)) with blanket R.A = 5.1 +/- 0.3 ohm um2 (pp. 3-4). D_elec below 10 nm means R_min above 65 kohm. The paper states that R.A is assumed unchanged. The conversion also needs negligible series resistance, yet the paper says the electrodeposition process has a contact resistance (p. 5), and the abstract and conclusion quote the diameters without either condition.

**Calculation from values read off Fig. 5.** ECD median D_elec is about 10.2, 8.0, 8.0 and 8.3 nm (+/- 0.5 nm) for vias of 28, 30, 32 and 34 nm. A junction that followed its via with a fixed offset would grow by 6 nm over this range. R_min spans about 1 to 500 kohm at these nearly equal sizes. Selection through yield could affect the medians, above all at 28 nm, where few devices survive.

**Outside evidence.** A TEM-calibrated electrically dead edge of 2.5 +/- 0.7 nm in radius in another MTJ process [C-001] supports D_elec being somewhat smaller than the physical diameter. An offset of that size would put the medians near 13 to 15 nm, if it applied here (hypothesis).

**Weaker consideration (order of magnitude).** The plotted devices passed a coercivity screen above 1 mT. A 10 nm macrospin disc has a stability factor of about 4 to 19 for an assumed K_eff t of 0.2 to 1.0 mJ/m2, while coercivity on a second-scale sweep needs roughly 20. The sweep rate and the anisotropy are not given, so this does not decide anything alone.

So the data show many junctions whose resistance is *equivalent* to a sub-10 nm disc. They do not show that the junction is that small. Series resistance, a changed R.A or partial contact would each raise R_min. TEM on devices with known R_min would settle it; a measured diameter that tracks D_elec within a few nm would remove this finding.

![Fig. 5e-g: TMR against minimum resistance, electrical diameter by via size, and switching](figures/fig5_ef.jpg)

*What to look at: in the lower left panel the ECD medians stay near 8-10 nm while the via diameter rises from 28 to 34 nm; in the upper left panel, points at R_min near zero have no counterpart below it; the switched device is 45 nm. From Fig. 5 of Cacoilo et al., arXiv:2612.28240v1; CC BY 4.0; cropped to panels e to g and resized.*

## 4. Minor and cosmetic points

- A-02: the reverse-scan voltammogram peak is a positive current, so it is not hydrogen evolution current; re-oxidation of evolved or adsorbed hydrogen is the likely reading (hypothesis; pH not given).
- D-05: "does not affect the transport properties" has no matched control (the reference differs in via size, mask and trim, as the paper says, p. 5). Working junctions with high TMR and switching are shown; unchanged R.A, anisotropy or switching voltage are not. A split wafer at matched size, with and without the electrolyte, would test it.
- A-07, B-05: yields and the 6 s against 7 s comparison have no counts.
- B-04: that yield limits are specific to this flow is untested.
- C-06: "while maintaining a TMR above 100 %" holds for a few sub-10 nm devices, not typically.
- C-08: the Pt-redeposition shunt is not identified by any measurement.
- C-09: contact resistance as the cause of low TMR in the reference devices is not established; a sidewall shunt needs fewer assumptions.
- C-10: Fig. 5f (ECD) omits the devices at R_min of about 2 kohm or less seen in Fig. 5e (D_elec about 57 nm or more); no extra cut is stated.
- D-02: the switched device (45 nm) is larger than every ECD point in Fig. 5f and than the 28-34 nm vias; its via size is not given.
- D-03: the fit giving Delta = 43 and V_c0 = 0.68 V is not stated; a squared-barrier model reproduces the plotted 0.46 V, a linear one would give Delta near 15.
- D-04: superparamagnetism of small devices is asserted without data.
- E-02: the cited abstract does not address electrodeposition reliability.
- Wording: the abstract says "devices" for the switching result; one device is shown. The nominal storage layer FeCo(B)(5) is 0.5 nm thick; please confirm (question, not a finding).

## 6. References

[4] supports its use (read as preprint). [2] supports its use (abstract). [30], [31], [14] and [24] could not be judged: abstract only, or a preprint lacking the statement. Other references were checked for record only where a DOI was at hand, or not checked (Phase 1 table).

## 7. Methods

Deposition-time bracketing with SEM is sound for showing via filling. The switching measurement is sound, though its fit is not described. Gaps: junction size calibration (Topic 2), device counts and one stated screen (Topic 3), a matched control (Topic 4), device-level data (Topic 6).

## 8. What would settle the open questions

1. TEM diameter of devices with known R_min, including several with D_elec below 10 nm; plot conductance against measured area. (smallest set for I-1)
2. Matched-size split wafer with and without the electrolyte step. (D-05)
3. Counts of vias, measured, screened and plotted devices per size; one screen for all panels.
4. Switching fit equation and pulse-width dependence; via size of the switched device.
5. R(V), R(T) and elemental maps on low-TMR devices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: vias fill from the underlayer | established |
| B-02: below 20 nm without aggressive trimming | established |
| C-03: electrical diameters below 10 nm | established in part |
| C-05: some devices with TMR above 100 % | established |
| D-01: spin-transfer-torque current control | established |
| E-04: electrochemical step implemented in an MTJ flow | established |
| E-05: possible route to electrodeposited layers (outlook) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pt onset potential | 1 | Supported |  | Medium |
| A-02 | Reverse-scan peak | 1 | Partially Supported | Minor | Medium |
| A-03 | Current rise and overgrowth | 1 | Supported |  | Medium |
| A-04 | Vias fill from the underlayer | 1 | Supported |  | High |
| A-05 | Resist thickness | 1 | Supported |  | Medium |
| A-06 | 6 s filling | 1 | Supported |  | High |
| A-07 | Yield at 6 s against 7 s | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | Resist residues | 1 | Supported |  | Medium |
| A-09 | Blanket R·A | 1 | Supported |  | Medium |
| B-01 | Current transient on the MTJ wafer | 1 | Supported |  | Medium |
| B-02 | Below 20 nm with a light trim | 2 | Supported |  | Medium |
| B-03 | Mask survives etching and contacting | 1 | Supported |  | High |
| B-04 | Limits are flow-specific | 1 | Unsupported | Minor | Medium |
| B-05 | Yield by via size | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Device screen | 1 | Supported |  | Medium |
| C-02 | Reading R_min as size | 2 | Unsupported | Major | Medium |
| C-03 | Electrical diameters below 10 nm | 2 | Partially Supported | Major | Medium |
| C-04 | Electrical versus SEM diameter | 1 | Supported |  | Medium |
| C-05 | TMR above 100 % | 2 | Supported |  | High |
| C-06 | TMR maintained below 10 nm | 2 | Partially Supported | Minor | Medium |
| C-07 | ECD TMR trend | 1 | Supported |  | High |
| C-08 | Pt shunt | 2 | Unsupported | Minor | Medium |
| C-09 | Contact resistance in the reference | 1 | Unsupported | Minor | Medium |
| C-10 | Completeness of the dispersion plot | 1 | Partially Supported | Minor | Medium |
| D-01 | STT switching | 1 | Supported |  | High |
| D-02 | Which device was switched | 2 | Partially Supported | Minor | Medium |
| D-03 | Δ and Vc0 | 1 | Partially Supported | Minor | Medium |
| D-04 | Superparamagnetism of small devices | 2 | Unsupported | Minor | Medium |
| D-05 | No effect of electrodeposition on transport | 2 | Partially Supported | Minor | Medium |
| E-01 | Stability below 20 nm | 1 | Supported |  | Medium |
| E-02 | Filling scalable to 10 nm | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Novelty | 2 | Supported |  | Low |
| E-04 | Integration demonstrated | 2 | Supported |  | High |
| E-05 | Outlook | 1 | Supported |  | Medium |
| E-06 | Stated limits | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Watanabe et al., Nat. Commun. 9, 663 (2018) | full_text (preprint) | confirmed |
| C-002 | Sato et al., Appl. Phys. Lett. 105, 062403 (2014) | abstract | confirmed |
| C-003 | van der Veen et al., IITC 2018 | abstract | unverified |
| C-004 | Kobayashi et al., Appl. Phys. Lett. 119, 132406 (2021) | abstract | unverified |
| C-005 | Almeida et al., Nano Lett. 22, 4000 (2022) | full_text (preprint) | unverified |
| C-006 | Jyoko et al., Electrochem. Solid-State Lett. 2, 67 (1999) | abstract | unverified |

## Appendix C: Limits of this review

- Published versions of [4] and [31] were not opened; open copies of [31] at two repository hosts were refused by the network policy. [30], [2], [14], [24] were read as abstracts only.
- References [26] and [27], and most background references, were not opened.
- Device-level data are not available; values from Fig. 5 were read from the embedded figure, and dense regions overlap.
- The stability-factor estimate uses an assumed anisotropy range.
- The novelty search (E-03) was limited to OpenAlex and arXiv abstract searches.
