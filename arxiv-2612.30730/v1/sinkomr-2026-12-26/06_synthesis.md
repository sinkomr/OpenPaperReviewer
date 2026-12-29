# Review of "Chemical Control of Competing Electronic Orders through Dilute Chain Substitution in ZrTe3"

| | |
|---|---|
| Paper | arXiv:2612.30730v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a ZrTe3 crystal with nominally 0.5% of Te replaced by Se shows a weak diamagnetic onset near 4 K and large shielding at 3 K while a charge-density wave (CDW) and its 0.5 THz amplitude mode persist. The measurements on that crystal largely stand. The explanation is weaker than presented: no Se-free crystal was measured and published Se-free crystals grown at high temperature, and thereby disordered, reach bulk superconductivity near 4 K; the 10% lowering of the amplitude-mode softening temperature comes from a comparison with another laboratory's data, not with a parent measured in the same setup; and coupling of superconducting filaments is inferred by exclusion, without a measurement that probes it. The most important single gap is the missing parent control.

**In plain language.** The crystal clearly becomes superconducting over much of its volume at around 3 K, and its competing electronic pattern is still there. It is not yet shown that the tiny amount of selenium is the reason, or how it would work.

## 2. What the paper establishes

- A diamagnetic onset near 4 K and large shielding at 3 K in the measured crystal (A-01, A-04, A-05).
- A CDW modulation with the parent period, continuing over several periods, with persisting gap signatures (carried by Raman and published photoemission more than by the tunneling spectrum) and no suppression resolved at 5 nm (B-01, B-02, B-05, B-10).
- A low-energy superconducting gap of about 0.54 meV at the surface (B-06, B-08).
- DFT favours Se on the chain sites and predicts a shorter bond there, with the dense-cell limitation stated (C-03, C-04, C-06).
- Strong mode-selective phonon narrowing as in the parent (D-01 to D-03).
- A coherent amplitude mode near 0.5 THz with a softening scale far below the gap scale (E-01, E-05, E-08, E-09, E-10).
- Within a homogeneous partial-gapping model, the small drop of the CDW temperature cannot account for the rise in Tc (F-01, F-02); the arithmetic reproduces.

Done well: the same crystal for magnetization and pump-probe, a reference spectrum for the Nb tip, stated limits of Fourier filtering, a test of how damping alone would hide the mode, and labelling the scenario sketches hypothetical.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No parent control, and the baseline for pristine crystals is incomplete (A-02, A-03)

The abstract says pristine single crystals show only filamentary superconductivity at 3 K. Zhu, Lei and Petrovic (Phys. Rev. B 87, 024508, 2013; abstract read) report bulk superconductivity up to 4 K in Se-free single crystals grown at high temperature [C-003]; the paper does not cite it. That growth disorders the Zr and Te1 sites, so the paper's statement holds for conventionally grown crystals (A-03), and the same report shows that disorder alone can produce bulk superconductivity. No Se-free crystal from the same supplier was measured, so growth disorder or Te deficiency is not separated from Se. The published Se series [C-001] does support a role for Se. Resolve with parent crystals grown and measured identically, with analysed Se and Te contents.

#### I-2: The amplitude-mode softening comparison (E-04; also E-02, E-03, both Minor)

The abstract's "approximately 10%" rests on parent data from Yue et al. [C-002] taken with another setup, a much higher fluence and Fourier-peak rather than damped-cosine analysis, and this paper does not state its probe polarization. Sec. 2.5 states the setup and fluence difference; the abstract does not. The source's error bars, about ±0.03 THz, are omitted from Fig. 5d. Their meaning is not defined, and the parent points scatter far less (0.003 THz about a mean-field curve), so the statistical weakness is probably small; taken at face value they would give a ratio of 0.87 ± 0.05. A small change is supported; its exact size needs a parent measured in the same setup.

Separately, Sec. 2.5 and the Fig. 5 caption give f(50 K) = 0.390 THz, a ratio of 0.77 and Q = 1.9, while Fig. 5d prints 0.71 and Fig. 5e plots Q near 1.75. One of them needs correcting.

![Fig. 5d, e](figures/fig5de.png)

*What to look at: the printed ratio 0.71 and the 50 K points, against 0.77 and Q = 1.9 in the text. From Fig. 5 of Abdul-Aziz et al., arXiv:2612.30730v1; cropped to panels d to f.*

#### I-3: The alternative route through returned states is not measured (F-03)

The argument against a return of gapped states rests on the period, gap signatures, the softening scale and real-space amplitude statistics. None measures the low-energy density of states, which is what that scenario changes. The paper says redistribution by scattering remains possible (Sec. 2.7), yet the abstract turns to coupled filaments. Specific heat at this composition against a parent would settle it. The tunneling suppression has no reference spectrum, and the 5 nm defect test is coarser than the 4.2 nm defect spacing (caveats to B-05 and B-10).

#### I-4: Coupled filaments and the design conclusion are proposals (F-04, G-03)

No measurement probes filaments, phase stiffness, anisotropy or coupling. Sublattice selectivity is never varied, and the paper's own Fig. 6d shows similar transition temperatures from modifications that do not substitute on the chains. Supported form: dilute Se substitution accompanies strong shielding while the CDW mode survives; coupled filaments is one viable explanation.

#### I-5: Chain-site preference rests on the calculation (C-05)

STM does not identify the dark defects, the count (0.0055 to 0.0069 per Te) lies between chain-only (0.0075) and random (0.005) occupation, and simulated depths are several times the measured ones. DFT favours the chain sites. A site-specific probe of Se would settle it.

## 4. Minor and cosmetic points

- B-07: the BCS temperature of a 0.53-0.55 meV gap is 3.5-3.6 K, not 3.7-3.9 K; Sec. 2.7 gives 3.4-3.7 K.
- A-07: Fig. 1d labels the whole Zhu series as susceptibility; the arXiv version of that paper says Tc came from resistivity and shows susceptibility only at x >= 0.04.
- A-04: the uncorrected susceptibility reaches -1.32; give dimensions or a demagnetizing factor.
- A-08, B-09: the XRF value and the photoemission gap inputs could not be checked.
- C-02: state the random-occupation density too.
- C-08: three STM regions cannot bound bulk inhomogeneity.
- D-04, D-05, E-06: the 50-55 K linewidth step is matched by one at 90-100 K; peak height is not an order parameter; the 50-60 K interval rests on individually weak markers.
- E-11: a shared activation energy is allowed by the data, not demonstrated.
- B-03, B-04, C-07, E-07: rest on the missing Supporting Information.
- F-05: the Hc2-anisotropy link could not be checked.

## 6. References

Zhu et al. 2016 and Hu et al. 2015 support their use apart from the probe label (A-07). Yue et al. supports the parent values but the paper drops their uncertainties. Nomura, Zhang, Yamaya and Bilbro-McMillan were read only as abstracts. Also opened for background uses, with no problem found at the level read: Hoesch et al. [C-009], Chinotti et al. [C-010], Leroux et al. [C-011], Cho et al. [C-012], Yue et al. 2020 [C-013], Lei et al. [C-014], Nogueira et al. [C-015], Manna et al. [C-016], Zhu et al. 2011 [C-017], Cui et al. [C-019]. The main omission is the 2013 report of bulk superconductivity in Se-free crystals [C-003].

## 7. Methods

Commercial crystals without a parent control (gap). Magnetometry shows ZFC and FC and claims no volume fraction (sound), without demagnetization (gap). STM uses a tip reference and cautious filtering (sound), with coarse resolution for the defect question (gap). Pump-probe analysis is thorough for one crystal; the cross-study comparison is weak. Raman narrowing is robust. DFT states its limits. Data are on request and the supplement is absent.

## 8. What would settle the open questions

1. Magnetization and specific heat of Se-free crystals from the same growth route, with analysed compositions (smallest set for I-1).
2. A parent pump-probe temperature series on the same setup, and the corrected 50 K value.
3. Specific heat at x = 0.015 for the gapped fraction.
4. Superfluid density or anisotropic transport and Hc2 across compositions to test filament coupling.
5. Tunneling spectra above the CDW temperature; higher-resolution defect maps.
6. Site-specific spectroscopy of Se.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: onset near 4 K and shielding at 3 K | established |
| A-02: Se substitution produces the enhancement | established in part |
| B-01: CDW period retained | established |
| B-02: phase correlation over several periods | established |
| B-05: gap signatures retained | established |
| B-10: no resolved local response at defects | established, at the stated 5 nm resolution |
| C-05: preferential chain substitution | established in part |
| E-01: coherent 0.5 THz amplitude mode | established |
| E-04: softening temperature lowered about 10% | established in part |
| E-08: optically accessible mode retained | established |
| F-01: model predicts 5-6% | established |
| F-02: CDW temperature alone cannot account | established |
| F-04: coupled filaments favoured | established in part |
| G-03: design strategy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Onset near 4 K and shielding at 3 K | 2 | Supported | none | High |
| A-02 | Se substitution produces the enhancement | 2 | Partially Supported | Major | Medium |
| A-03 | Pristine crystals superconduct only in filaments | 2 | Partially Supported | Major | Medium |
| A-04 | Shielding comparable to perfect diamagnetism | 1 | Supported | none | Medium |
| A-05 | FC to ZFC ratio | 1 | Supported | none | High |
| A-06 | Consistency with the series interpolation | 1 | Supported | none | Medium |
| A-07 | Series labelled as susceptibility | 1 | Partially Supported | Minor | Medium |
| A-08 | Composition confirmed by XRF | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | CDW period retained | 1 | Supported | none | High |
| B-02 | Phase correlation over several periods | 2 | Supported | none | Medium |
| B-03 | Correlation at least four to six periods | 2 | Cannot Evaluate | Minor | Medium |
| B-04 | Amplitude suppression limited to a tenth of the area | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | CDW gap signatures retained | 2 | Supported | none | Medium |
| B-06 | Superconducting gap on the sample | 1 | Supported | none | Medium |
| B-07 | BCS temperature of the gap | 1 | Contradicted | Minor | High |
| B-08 | The surface is superconducting | 1 | Supported | none | High |
| B-09 | Gap-to-temperature ratio | 1 | Cannot Evaluate | Minor | Medium |
| B-10 | No resolved local response at defects | 2 | Supported | none | Medium |
| B-11 | Weak collective pinning | 2 | Supported | none | Medium |
| C-01 | Defect density | 1 | Supported | none | Medium |
| C-02 | Density matches chain-only occupation | 1 | Partially Supported | Minor | High |
| C-03 | Calculated site energies | 2 | Supported | none | Medium |
| C-04 | Se distorts its own chain | 1 | Supported | none | Medium |
| C-05 | Preferential substitution on the CDW chains | 2 | Partially Supported | Major | Medium |
| C-06 | Quasi-1D sheets preserved | 1 | Supported | none | Medium |
| C-07 | Coherence length estimate | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | No sign of Se-content spread | 2 | Partially Supported | Minor | Medium |
| D-01 | Mode-selective narrowing | 1 | Supported | none | High |
| D-02 | Narrowing reflects opening of the CDW gap | 2 | Supported | none | Medium |
| D-03 | Onset well above the ordering interval | 1 | Supported | none | Medium |
| D-04 | Linewidth step at 50-55 K | 2 | Partially Supported | Minor | Medium |
| D-05 | Peak height resembles an order parameter | 2 | Partially Supported | Minor | Medium |
| E-01 | Coherent 0.5 THz amplitude mode | 2 | Supported | none | High |
| E-02 | Softening ratio and quality factor | 2 | Contradicted | Minor | High |
| E-03 | Downshift at 35 and 40 K | 2 | Partially Supported | Minor | Medium |
| E-04 | Softening temperature lowered by about 10% | 2 | Partially Supported | Major | Medium |
| E-05 | Softening scale tracks T_CDW, not the gap | 2 | Supported | none | Medium |
| E-06 | CDW-related interval of 50 to 60 K | 2 | Partially Supported | Minor | Medium |
| E-07 | No pump-density dependence | 1 | Cannot Evaluate | Minor | Medium |
| E-08 | Optically accessible collective mode | 2 | Supported | none | High |
| E-09 | Thermal damping negligible in the superconducting state | 1 | Supported | none | Medium |
| E-10 | A common activation energy | 2 | Supported | none | Medium |
| E-11 | Shared scale belongs to CDW-coupled excitations | 2 | Partially Supported | Minor | Medium |
| E-12 | Parent-only previous characterisation | 1 | Supported | none | Low |
| F-01 | Predicted Tc enhancement of 5-6% | 2 | Supported | none | High |
| F-02 | CDW temperature reduction alone cannot account | 2 | Supported | none | Medium |
| F-03 | Scenario 1 needs a large return of states | 2 | Partially Supported | Major | Medium |
| F-04 | Findings favor coupled filaments | 2 | Partially Supported | Major | Medium |
| F-05 | Hc2 anisotropy links to filaments | 2 | Cannot Evaluate | Minor | Medium |
| F-06 | Onset relative to filament range and gap | 1 | Supported | none | High |
| G-01 | Modified ZrTe3 transition temperatures cluster | 2 | Supported | none | Medium |
| G-02 | Temperature scale inherited from filaments | 2 | Supported | none | Low |
| G-03 | Design strategy | 2 | Partially Supported | Major | Medium |
| G-04 | Comparison with NbSe2 mode energies | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhu et al., Sci. Rep. 6, 26974 (2016), doi:10.1038/srep26974 (read as arXiv:1606.02284) | full_text | confirmed |
| C-002 | Yue et al., Phys. Rev. B 107, 165115 (2023), doi:10.1103/PhysRevB.107.165115 (read as arXiv:2212.12367) | full_text | confirmed |
| C-003 | Zhu et al., Phys. Rev. B 87, 024508 (2013), doi:10.1103/PhysRevB.87.024508 | abstract | confirmed |
| C-004 | Nomura et al., EPL 133, 37003 (2021), doi:10.1209/0295-5075/133/37003 | abstract | confirmed |
| C-005 | Zhang et al., Chin. Phys. B 34, 077106 (2025), doi:10.1088/1674-1056/addcc5 | abstract | confirmed |
| C-006 | Yamaya et al., Phys. Rev. B 85, 184513 (2012), doi:10.1103/PhysRevB.85.184513 | abstract | confirmed |
| C-007 | Yadav and Paulose, J. Phys.: Condens. Matter 24, 235702 (2012), doi:10.1088/0953-8984/24/23/235702 (arXiv:1206.1700) | full_text | confirmed |
| C-008 | Hu et al., Phys. Rev. B 91, 144502 (2015), doi:10.1103/PhysRevB.91.144502 (arXiv:1502.02118) | full_text | confirmed |
| C-009 | Hoesch et al., Phys. Rev. Lett. 122, 017601 (2019), doi:10.1103/PhysRevLett.122.017601 | abstract | corrected |
| C-010 | Chinotti et al., Phys. Rev. B 97, 045117 (2018), doi:10.1103/PhysRevB.97.045117 | abstract | confirmed |
| C-011 | Leroux et al., Proc. Natl. Acad. Sci. USA 116, 10691 (2019), doi:10.1073/pnas.1817134116 (arXiv:1808.05984) | full_text | confirmed |
| C-012 | Cho et al., Nat. Commun. 9, 2796 (2018), doi:10.1038/s41467-018-05153-0 | abstract | confirmed |
| C-013 | Yue et al., Nat. Commun. 11, 98 (2020), doi:10.1038/s41467-019-13813-y (PMC6946692) | full_text | confirmed |
| C-014 | Lei, Zhu, Petrovic, EPL 95, 17011 (2011), doi:10.1209/0295-5075/95/17011 (arXiv:1107.4355) | full_text | confirmed |
| C-015 | Nogueira et al., arXiv:2606.12598 (2026) | abstract | confirmed |
| C-016 | Manna et al., arXiv:2601.01815 (2026) | abstract | confirmed |
| C-017 | Zhu, Lei, Petrovic, Phys. Rev. Lett. 106, 246404 (2011), doi:10.1103/PhysRevLett.106.246404 | abstract | confirmed |
| C-018 | Bilbro and McMillan, Phys. Rev. B 14, 1887 (1976), doi:10.1103/PhysRevB.14.1887 | abstract | confirmed |
| C-019 | Cui et al., Chin. Phys. B 25, 077403 (2016), doi:10.1088/1674-1056/25/7/077403 | abstract | confirmed |
| C-020 | Prozorov and Kogan, Phys. Rev. Applied 10, 014030 (2018), doi:10.1103/PhysRevApplied.10.014030 | abstract | confirmed |
| C-021 | Demsar et al., Phys. Rev. Lett. 83, 800 (1999), doi:10.1103/PhysRevLett.83.800 | abstract | confirmed |

Status as checked in Phase 7. Checklist card sources (in the method's core cards) were not opened in this run.

## Appendix C: Limits of this review

- The Supporting Information was not available (no published version or arXiv ancillary files found).
- Several publisher hosts were refused by the network settings; Nomura, Zhang, Yamaya, the 2013 growth-control paper and others were read only as abstracts.
- References cited only as background were not checked.
- Values read from figures carry reading uncertainty; the refit is approximate and statistical only.
- "Citation verification: all" means each cited source was opened at least as an abstract and supports what it is cited for; several were not read in full.
- No raw data were available.
