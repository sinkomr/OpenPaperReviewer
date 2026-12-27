# Review of "Device contacts as spin-state selectors for silicon vacancies in 4H-SiC"

| | |
|---|---|
| Paper | arXiv:2609.22845, v2 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares Al, Ti, Pd and Ni contacts on 4H-SiC containing silicon vacancies (VSi) using ODMR, photoluminescence, low-energy muon spin rotation, cathodoluminescence and device simulation. It shows that emission and resonance signal depend strongly on the contact, and that muonium precession disappears under Ni. It does not show that Ni's magnetism changes the VSi spin state. The proposed mechanism fails on the field scale involved, the 1708 nm line offered as doublet emission is not established, and non-magnetic contacts in the paper's own data also produce large losses, in places larger than Ni's.

**In plain language.** Metal contacts on this material clearly affect how much light its defects give off. The paper says nickel's magnetism switches the defects into a different quantum state. The data shown do not establish that: other, non-magnetic metals can dim the defects too, and the key new spectral signal is very weak.

## 2. What the paper establishes

- Companion diodes of all four metals rectify, with the tabulated barrier heights (A-01).
- For 100 nm contacts on the higher-density samples, Ti and Al give clear 70 MHz resonances and Pd and Ni do not; integrated PL orders Al, Ti, Pd, Ni (B-01, B-03, B-05, B-06).
- Under Ni the diamagnetic fraction near the interface is low and muonium precession is not seen, while it survives under Pd and Ti (C-01, C-04, C-05, C-08). Using muons as a depth-resolved probe of the contact is a well-chosen method.
- VSi emission under 100 nm Ni is much weaker than under Ti and Al (B-09).
- The quoted 1708 nm doublet energy matches the cited work (F-02).
- Cathodoluminescence profiles depend on the contact: Ni rises 2.5-fold with depth, contacted profiles converge beyond 2.5 µm, and Ti and Al exceed the uncontacted reference (D-03, D-06, D-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The doublet-state signature is not established (F-01, F-03)

In Fig. 4C the 1708 nm feature in the Ni trace is a bump about a quarter the height of the 1706.3 nm peak, among several unassigned peaks, next to the second order of the 852 nm laser. The traces are separately normalised, and the reference trace itself has a peak at 1707.8 nm. Al and Pd traces are not shown, although the abstract says the signature was absent in other stacks. The cited source observes this energy as absorption between doublet states, about 1.5 meV wide, not as emission [C-001]. It also reaches the doublet by ordinary optical cycling, so no magnet is required. This would be resolved by repeated order-sorted spectra and a time- or spin-resolved assignment.

#### I-2: The magnetic mechanism is not supported (F-04, F-05, B-07, E-04, G-01)

The 2.5 mT scale governs mixing of sublevels within the spin quartet. Quartet ODMR is measured up to 30 mT [C-002]; derivation: the 0.29 µeV Zeeman energy cannot mix quartet with doublet states separated by order 0.1 eV. No stray field is measured, and a uniform continuous film has none outside it. The text calls the mechanism likely and leaves it to future work, but the title, abstract and conclusion state it. Loss of signal is not specific to Ni: the 20 nm Ti sample has near-zero PL and no ODMR, the 100 nm Pd sample has no ODMR (Fig. S7), and Pd CL lies below Ni from about 0.4 to 2 µm (Fig. 3C), although the dip within the Ni profile is deeper. Band bending is not excluded: the paper's own high-density simulation (Fig. S10) leaves Ni bright only to about 0.1 µm, far less than Ti or Al. What survives is that emission depends on the contact; the spin configuration is not shown to change. Field-dependent or spacer controls under Ni would test the hypothesis, and unchanged emission would falsify it.

### 3.2 Major

#### I-3: Extent of the magnetic perturbation and the Al comparison (C-02, C-06)

Above 80 nm the diamagnetic fractions of Ni, Pd and Ti agree within about 0.02. The evidence at 110 nm is the loss of muonium lines, which a field spread of order 0.1 mT would cause (derivation: about 14 MHz per mT). Al was not measured; the cited Al data have an oxide between metal and SiC [C-004]. Al is non-magnetic and is compared with Ni optically, but the muon contrast stated in the abstract was measured for Ti and Pd only. Established: a perturbation of unknown, possibly very small, size under Ni.

#### I-4: Cathodoluminescence statements against the reference (D-01, D-02)

Under Ni and Pd the normalised intensity is above the uncontacted reference at all depths, so "almost completely quenched" does not describe Fig. 3C. The suppression is relative to Ti and Al (about 1.6 to 4 times in the top 0.5 µm), and relative to each profile's own maximum. Each profile is a single location without uncertainties.

#### I-5: Simulations account for the profiles only qualitatively (E-02, E-03)

Both densities give a dark layer at the Pd interface (about 0.1 and 0.4 to 0.5 µm), but neither explains Pd staying below Ti and Al to about 2 µm. The preferred low-density case gives Pd more bright occupation than Ti or Al, so only the high-density case agrees with lower Pd emission. Modelling with excitation and diffusion, overlaid on the data, would settle it.

#### I-6: What the Ni suppression shows (B-04, B-09)

The Ni ODMR noise (±0.1 to ±0.2 %) exceeds the 0.13 % resonance sought. The PL loss is shown, so there is no usable signal; loss of spin contrast, and so an effect on the spin properties, is not. The emission is weaker than under 100 nm Ti and Al, but in CL it exceeds the uncontacted reference and it is not shown to be specific to Ni.

## 4. Minor and cosmetic points

- VSi densities are SRIM estimates (A-02).
- Fig. 1G/Table I and Fig. S8 give different linewidths (B-02, B-08).
- "4× at 150 nm" is about 3× from Fig. 3C (D-04); Ti and Ni bright-state depths in the text differ from Fig. 4B (E-01).
- The diamagnetic fraction is not a purely magnetic measure in SiC (C-03); the Al citation omits the oxide (C-07).
- The Pd comparison (D-05) holds for dip depth, not for level: Pd is darker than Ni from about 0.4 to 2 µm. Damage beyond the box profile (D-08), divacancy quenching (F-06) and the explanation of Ref. [33] (F-07) are not established.
- Fig. 2A is labelled 0.5 mT but captioned 10 mT; the Fig. 2 caption gives a fluence in cm-3.

## 6. References

The doublet source supports the energy, not an emission line; the Al source supports a narrower statement (oxide present); the muonium source was read at abstract level and supports its use; the theory source gives background. A source the paper does not cite, on VSi ODMR against magnetic field, bears against the 2.5 mT inference.

## 7. Methods

Sound: several complementary probes, an uncontacted CL reference, Pd and Ti muon controls, disclosed compensation choice in the model. Gaps: no replicates or uncertainties for CL and muon values, no sensitivity limit for non-detections, no order-sorting for the infrared line, no control varying magnetisation alone, no data repository.

## 8. What would settle the open questions

Smallest set for the Critical findings: the first two.

1. CL or PL under Ni with an applied saturating field, above the Curie point, or with a thin non-magnetic spacer, on several devices.
2. Order-sorted, repeated infrared spectra at two excitation wavelengths for all contacts, with lifetime or spin-resolved data.
3. Fitted muon depolarisation rates and a field width; an Al/SiC muon run.
4. ODMR noise limits in absolute units for Ni and Pd.
5. Replicate CL profiles with unnormalised data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Ni fully suppresses the spin-optical response | established in part |
| B-07: Ni intrinsically perturbs the spin state | not established |
| B-09: Ni quenches the quartet emission | established in part |
| C-02: contaminated region of at least 110 nm | established in part |
| C-06: contrast with Ti and Al | established in part |
| D-02: suppressed CL to 500 nm under Ni | established in part |
| F-01: new 1708 nm line | not established |
| F-03: Ni drives VSi into the doublet channel | not established |
| F-05: cause is Ni magnetisation | not established |
| G-01: devices drive unwanted charge and spin states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Barrier heights | 1 | Supported | none | Medium |
| A-02 | Defect density of the ODMR samples | 1 | Partially Supported | Minor | High |
| B-01 | ODMR seen only for Ti and Al (Fig. 1) | 1 | Supported | none | High |
| B-02 | Linewidths of Ti and Al | 1 | Partially Supported | Minor | High |
| B-03 | Ordering of integrated PL | 1 | Supported | none | Medium |
| B-04 | Ni fully suppresses the spin-optical response | 2 | Partially Supported | Major | High |
| B-05 | Pd keeps weak PL, no ODMR | 1 | Supported | none | High |
| B-06 | Ni samples across the series | 1 | Supported | none | Medium |
| B-07 | Ni intrinsically perturbs the spin state | 3 | Unsupported | Critical | High |
| B-08 | Al is the best contact for ODMR | 1 | Partially Supported | Minor | Medium |
| B-09 | Ni quenches the quartet emission | 2 | Partially Supported | Major | High |
| C-01 | Lower diamagnetic fraction with Ni | 1 | Supported | none | High |
| C-02 | Magnetically contaminated region of at least 110 nm | 2 | Partially Supported | Major | Medium |
| C-03 | Diamagnetic fraction as a magnetic measure | 1 | Partially Supported | Minor | Medium |
| C-04 | Muonium signal absent under Ni | 1 | Supported | none | Medium |
| C-05 | Pd does not disturb the magnetic environment | 1 | Supported | none | Medium |
| C-06 | Ni contrasts with Ti and Al | 2 | Partially Supported | Major | High |
| C-07 | Earlier Al data | 1 | Partially Supported | Minor | Medium |
| C-08 | VSi lowers the diamagnetic fraction | 1 | Supported | none | Medium |
| D-01 | Luminescence almost completely quenched under Ni and Pd | 2 | Contradicted | Major | High |
| D-02 | Suppressed luminescence to 500 nm under Ni | 2 | Partially Supported | Major | Medium |
| D-03 | 2.5-fold rise under Ni | 1 | Supported | none | High |
| D-04 | Ti four times Ni at 150 nm | 1 | Contradicted | Minor | High |
| D-05 | Pd reduces less than Ni | 2 | Partially Supported | Minor | High |
| D-06 | Profiles converge at depth | 1 | Supported | none | High |
| D-07 | Ti and Al enhance emission over bare SiC | 2 | Supported | none | Medium |
| D-08 | Damage beyond the box profile | 2 | Unsupported | Minor | Medium |
| E-01 | Simulated bright-state ranges | 1 | Partially Supported | Minor | High |
| E-02 | Band bending explains the Pd dip | 2 | Partially Supported | Major | Medium |
| E-03 | Simulations agree with lower Pd emission | 2 | Partially Supported | Major | High |
| E-04 | Ni behaviour cannot come from band bending | 3 | Unsupported | Major | Medium |
| F-01 | New 1708 nm line under Ni | 3 | Unsupported | Critical | Medium |
| F-02 | 1708 nm equals the doublet transition | 2 | Supported | none | High |
| F-03 | Ni drives VSi into the doublet channel | 3 | Unsupported | Critical | High |
| F-04 | Fields above 2.5 mT mix the states strongly | 3 | Partially Supported | Critical | High |
| F-05 | Effect attributed to Ni magnetization | 3 | Unsupported | Critical | High |
| F-06 | Divacancy PL4 quenched under Ni | 1 | Unsupported | Minor | Medium |
| F-07 | Explains an earlier missing enhancement | 2 | Unsupported | Minor | Low |
| G-01 | Devices drive defects into unwanted charge and spin states | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Younesi et al., Adv. Funct. Mater. (2026) | full_text (preprint) | confirmed |
| C-002 | Simin et al., Phys. Rev. X 6, 031014 (2016) | full_text (preprint) | confirmed |
| C-004 | Kumar et al., Phys. Rev. Applied 19, 054025 (2023) | full_text (preprint v1) | corrected |
| C-005 | Woerle et al., Phys. Rev. Applied 14, 054053 (2020) | abstract | confirmed |
| C-006 | Ousdal et al., Mater. Sci. Semicond. Process. 201, 110097 (2026) | metadata | unverified |
| C-007 | Soykal et al., Phys. Rev. B 93, 081207 (2016) | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

No raw data or source-data files were available. Preprint versions were read for the outside sources; published versions were not compared. The muonium source was read only as a repository summary; Ref. [33] and Ref. [21] were not opened. Checklist benchmark sources on the core cards were not opened and no finding rests on them. Plot values carry the reading uncertainties stated. No expert has checked this draft.
