# Review of "Tunable coupling between valley and magnetic excitons in WS2/CrSBr heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.18187, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magneto-photoluminescence, gating and twist-angle measurements on monolayer WS2 on few-layer CrSBr. The data show quenching, a shift of WS2 toward p-doping, a WS2 valley splitting about twice the bare-monolayer slope below the CrSBr saturation field, and a larger circular polarization that follows the CrSBr magnetization. The mechanism claims go further than the data. Spin-selective charge transfer and spin preservation across the interface are not separated from the population imbalance that the enlarged splitting itself produces. The quoted 2.4 T proximity field does not follow from Fig. 2d with the paper's g factor (about 1.5-1.9 T). The momentum-mismatch explanation of the twist dependence leaves out folding by the CrSBr reciprocal lattice, which changes its conclusion at 30°. The single most important gap is that no measurement isolates charge transfer or its spin.

**In plain language.** Two atom-thin crystals are stacked, one of them magnetic. The measurements show that the magnet changes the light coming from the other layer. They do not yet show the specific way in which it does so, such as electrons crossing over while keeping their spin.

## 2. What the paper establishes

- The device and its three regions, and quenching of both emission windows in the stack (A-01, A-02).
- A shift of the WS2 doping toward p-type, and alignment consistent with type-II, with the offsets coming from calculation (A-06, A-07).
- Canting of CrSBr to saturation near 2 T seen in its exciton energy (B-01, B-05).
- A two-slope WS2 valley splitting against a monolayer control on the same device, supporting an interfacial proximity effect (B-03, B-04). Digitized slopes give g = 8.8 ± 0.3 below 2 T and 4.9 for the monolayer (fit scatter only).
- A larger HS circular polarization that follows the CrSBr state (C-01, C-02), and hence a possible magnetization readout (E-02).
- Lattice and band-anisotropy background (D-01, D-07), and no resolved twist dependence of CrSBr quenching within large errors (D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Spin-selective transfer and spin preservation are not isolated (C-03, C-04, C-07)

The argument is that the HS polarization minus the monolayer polarization is the charge-transfer part (p. 5). That needs the two regions to differ only in transfer. They do not: at ±3 T the HS valley splitting is 1.5-1.7 times the monolayer one (Fig. 2d). Population relaxing toward the lower Zeeman level then gives more polarization with the same sign, including the observation that the weaker valley is the higher one. Scaling the monolayer polarization by the splitting ratio gives +12.6 % and -10.3 % against +17 % and -19.5 % measured, so this effect could account for roughly 40 % of the subtracted signal on average. That linear estimate assumes equal lifetimes and doping, which are not shown; a different lifetime could move it either way. The excess that remains is compatible with spin-selective transfer but does not identify it.

Only co-polarized spectra are shown. Their equality at 0 T follows from symmetry and does not show that the excitation writes any valley polarization. No time-resolved or spin-resolved measurement follows carriers into CrSBr. A related study of MoSe2/CrSBr attributes similar behaviour to spin-dependent transfer [C-004], so the mechanism is plausible; it is not shown here.

What would resolve it: co- and cross-polarized spectra, valley-resolved lifetimes, an hBN-spaced control, and spin-resolved detection in CrSBr.

### 3.2 Major

#### I-2: The 2.4 T effective field does not follow from the plotted data (B-06)

Extra splitting (HS minus monolayer, averaged over field signs): 0.43 meV at 2 T and 0.51 meV at 3 T. With g = 4.8 and mu_B = 0.0579 meV/T this is 1.55 T and 1.85 T. A g of about 3.1-3.7 would be needed for 2.4 T. No formula is given. A proximity field of order 1.5-2 T survives.

#### I-3: The twist dependence and its explanation (D-02, D-05, D-06)

Fig. 4c has six WS2 points between 7.8° and 26.7°, error bars on two, an undefined quenching factor, about one device per angle, and the statement that most (not all) devices follow the trend. The correlation holds for the plotted devices; control of the coupling by CrSBr band anisotropy is not shown.

The explanation says carriers at 30° must overcome a large K to Γ mismatch (p. 7). Crystal momentum is conserved up to a reciprocal-lattice vector of either layer. |K| of WS2 is 4π/(3a) = 1.329 per Å (a = 3.153 Å [C-011]); the CrSBr vector 2π/b is 1.323 per Å (b = 4.75 Å [C-006]). At 30° one K corner lies along b and folds to within 0.006 per Å of Γ. The interlayer matrix element for this process has not been computed here, so the calculation removes the stated reason but does not predict the rate.

What would resolve it: rate calculations including folding, and several devices per angle including near 0° and 30°.

#### I-4: Charge-transfer direction and speed (A-09)

Quick electron transfer to CrSBr and hole transfer to WS2 are permitted by the alignment, but steady-state quenching cannot separate them from energy transfer, which is reported in WSe2/CrSBr [C-003]. Time-resolved data would.

#### I-5: Robustness across alignments is asserted without data (C-06)

Consistent spin-dependent quenching at different twist angles is stated, but no such data are shown.

#### I-6: Title-level coupling goes beyond the experiments (E-01)

The measured coupling is between WS2 valleys and CrSBr magnetic order; no exciton-exciton coupling is probed.

## 4. Minor and cosmetic points

- Prior work is summarized inaccurately (A-10): ref 24 reports type-II alignment and spin-dependent charge transfer following the CrSBr order in MoSe2/CrSBr [C-004], and ref 22 a proximity splitting of a few meV [C-002], against the "limited" coupling and possible type-III alignment given for refs 21-24. What is new relative to ref 24 should be stated.
- No magnon is measured and nothing is manipulated optically; the Discussion's "possibilities" of all-optical manipulation are an outlook (E-03).
- Quenching alone does not single out type-II alignment (A-03).
- DFT shows one alignment, not several magnetization states (A-05).
- Monolayer g = 4.9 is above common values of about 4, and "previous reports" are uncited (B-02).
- "Remain elusive" understates results in refs 22 and 24 (B-07).
- The sign check does not discriminate between mechanisms (C-05).
- Twist angles are stated as 0-30° but plotted over 8-27°; other devices may be in the unavailable supplement (D-03).
- Γ-Γ transfer independent of angle is consistent with the data, not shown by them (D-08).
- The data for below-gap excitation and the inputs of the 1 × 10^12 per cm2 estimate are missing (A-04, A-08).
- Fig. 4d quotes 3.1 and 0.2 m_e without a source (D-07 note).
- p. 7 says K-K' of WS2 aligns with "Γ − K" of CrSBr at 0°; CrSBr has a rectangular zone and Γ-X is meant. Typing errors include "magentic", "willrequire" and "density function theory".

## 6. References

Refs 21 and 23 support their use. Ref 22 supports the type-III statement, but its reported exchange splitting does not fit "limited" coupling. Ref 24 reports type-II alignment, against the summary given. Ref 25 supports the identification of WS2 complexes. All 37 records were looked up: refs 28 and 32 differ only in year. Other references were not read.

## 7. Methods

The same-device monolayer control, both field signs and the kink at the CrSBr saturation field are sound. Gaps: no spectral fit model or uncertainties for shifts about 1/15 of the linewidth; no cross-polarized or time-resolved data; gate voltage and doping during magneto-PL not stated; excitation power not stated; twist-series metric and selection undefined; momentum model without folding; supplement not available.

## 8. What would settle the open questions

1. Time-resolved, co/cross-polarized measurements on HS and monolayer, plus an hBN-spaced stack (smallest set for I-1, with item 2).
2. Spin-resolved detection of transferred carriers in CrSBr.
3. The formula, fits and uncertainties behind the 2.4 T value.
4. All twist devices with thickness, doping and power, and a rate calculation with folding.
5. The supplementary information and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: type-II band alignment | established |
| B-04: proximity effect seen as enhanced splitting | established |
| C-04: strongly spin-selective charge transfer | not established |
| C-07: spin polarization preserved in transfer | not established |
| D-02: WS2 quenching rises toward small twist angle | established in part |
| D-05: anisotropic dispersion enables stacking control | established in part |
| E-01: tunable system joining valleytronics and magnetic excitons | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | device stack | 1 | Supported | none | High |
| A-02 | quenching in both windows | 1 | Supported | none | High |
| A-03 | quenching as a hallmark of type-II alignment | 2 | Partially Supported | Minor | High |
| A-04 | quenching independent of excitation above or below the gap | 2 | Cannot Evaluate | Minor | High |
| A-05 | DFT confirms type-II in different magnetization states | 2 | Partially Supported | Minor | High |
| A-06 | type-II band alignment identified | 2 | Supported | none | Medium |
| A-07 | p-doping shift observed | 1 | Supported | none | High |
| A-08 | doping shift of about 1e12 per cm2 | 1 | Cannot Evaluate | Minor | High |
| A-09 | electrons and holes transfer quickly | 2 | Partially Supported | Major | Medium |
| A-10 | prior CrSBr heterostructures: limited coupling, type-III | 2 | Contradicted | Minor | High |
| B-01 | CrSBr redshift to about 1.8 T | 1 | Supported | none | High |
| B-02 | monolayer g about 4.8, consistent with previous reports | 2 | Partially Supported | Minor | High |
| B-03 | larger HS slope below saturation | 2 | Supported | none | Medium |
| B-04 | proximity effect seen as enhanced Zeeman splitting | 2 | Supported | none | Medium |
| B-05 | canting law | 1 | Supported | none | High |
| B-06 | effective proximity field about 2.4 T | 2 | Contradicted | Major | Medium |
| B-07 | MoSe2 and WSe2 proximity effects elusive | 2 | Partially Supported | Minor | Medium |
| C-01 | larger polarization in the HS | 2 | Supported | none | High |
| C-02 | subtracted polarization follows CrSBr magnetization | 2 | Supported | none | Medium |
| C-03 | subtraction isolates the charge-transfer contribution | 2 | Unsupported | Major | High |
| C-04 | charge transfer strongly spin selective and governed by alignment | 2 | Unsupported | Critical | Medium |
| C-05 | sign agrees with expectation | 2 | Partially Supported | Minor | High |
| C-06 | consistent behaviour across alignments | 2 | Cannot Evaluate | Major | High |
| C-07 | spin polarization preserved in transfer | 2 | Unsupported | Critical | High |
| D-01 | no commensurate moiré expected | 1 | Supported | none | Medium |
| D-02 | WS2 quenching increases as twist angle decreases | 2 | Partially Supported | Major | Medium |
| D-03 | devices from 0 to 30 degrees | 1 | Partially Supported | Minor | Medium |
| D-04 | no obvious twist dependence in CrSBr | 1 | Supported | none | High |
| D-05 | anisotropic dispersion enables stacking control | 2 | Partially Supported | Major | Medium |
| D-06 | large K to Γ mismatch at 30 degrees | 2 | Contradicted | Major | Medium |
| D-07 | flat CrSBr conduction band | 1 | Supported | none | High |
| D-08 | efficient Γ-Γ hole transfer regardless of twist | 2 | Partially Supported | Minor | Medium |
| E-01 | tunable system integrating valleytronics and magnetic excitons | 2 | Partially Supported | Major | High |
| E-02 | magnetization sensing possible | 1 | Supported | none | Medium |
| E-03 | all-optical manipulation of spin and magnon demonstrated | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Serati de Brito et al., doi:10.1021/acs.nanolett.3c03431 | full_text | confirmed |
| C-002 | Beer et al., doi:10.1021/acsnano.4c07336 | full_text | confirmed |
| C-003 | Roberto de Toledo et al., doi:10.1021/acs.nanolett.5c03150 | full_text | confirmed |
| C-004 | Huang et al., doi:10.1002/adma.202413438 | full_text | confirmed |
| C-005 | Klein et al., arXiv:2205.13456 | full_text | confirmed |
| C-006 | Smolenski et al., arXiv:2403.13897 | full_text | confirmed |
| C-007 | Wilson et al., doi:10.1038/s41563-021-01070-8 | full_text | confirmed |
| C-008 | Stier et al., doi:10.1038/ncomms10643 | full_text | confirmed |
| C-009 | Zinkiewicz et al., doi:10.1021/acs.nanolett.0c05021 | full_text | confirmed |
| C-010 | Jin et al., arXiv:1406.4569 | full_text | confirmed |
| C-011 | Khalid et al., arXiv:2309.14544 | full_text | confirmed |
| C-012 | Das et al., doi:10.1021/acsnano.4c11080 | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material was available, and no published version was found.
- Refs 21, 23, 24, 25 and several review sources were read as preprints; ref 24's published abstract agrees with its preprint.
- Plot values were read or digitized from the embedded figure images; the underlying data are not available, and fit uncertainties quoted here reflect scatter only.
- The zone-folding argument is a kinematic calculation; no tunnelling matrix elements were computed.
- Background references were checked for record only.
