# Review of "The first precursor shapes the buried interfaces in ultrathin hafnium zirconate"

| | |
|---|---|
| Paper | arXiv:2612.33576v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses operando ambient-pressure XPS to compare the first ALD half-cycles of TDMAZr and TDMAHf on oxidised TiN, and compares capacitors grown in the two orders. The observations that stand are substantial: in these runs the Zr precursor built a much more strongly attenuating, oxide-like layer without water, left a nitrogen species that survived later half-cycles, and Zr-first capacitors leaked more and showed more hysteresis. The explanations go further than the data: the two runs are unreplicated and poorly specified, the native oxide is not shown to supply the oxygen (the third-cycle figure shows the opposite of what the text describes), and the devices do not connect the leakage to the TiN interface. No headline claim was found to fail outright, so no finding is rated Critical; several need narrowing.

**In plain language.** The authors watched how two very similar chemicals start a very thin insulating film on a metal. They behaved differently, and capacitors made in the two orders also behaved differently. Why they differ, and whether the first difference causes the second, is not yet shown.

## 2. What the paper establishes

- Time-resolved spectra follow single precursor pulses (A-01), and the Zr signal steps up over the first pulses (B-01).
- TiN native oxide is partly reduced on first precursor exposure (B-05).
- An oxygen-containing Zr layer keeps building during TDMAZr pulses before any water (B-08, B-09).
- TDMAHf leaves amido ligands on Hf that water removes (C-02, C-03), with a larger non-oxide Hf component than Zr (D-02); the chemical shifts fit M-O bond formation (B-04).
- After the first TDMAZr dose little nitrogen remains as amido ligand on Zr, although nitrogen stays on the surface (C-04).
- A nitrogen species from the TZ first half-cycle remains through the second cycle (C-05).
- Zr-first capacitors leak about 6-8 times more at ±5 MV/cm and have larger hysteresis under positive bias, on five devices per film (E-02, E-03). Plotting all five devices is a strength, as is showing fits for every half-cycle (Supp. Figs. 5, 6).
- The Poole-Frenkel inset fit (E-07) and the cited effect of ZrO2 seed layers (F-04) are in order.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The oxygen source for the extended Zr growth is not established, and the one test offered contradicts its description (B-10, B-11)

Partial loss of Ti-oxide signal shows that *some* oxygen leaves the native oxide (B-05). Two things stand against its being the main supply.

**Budget (review estimate, not a measurement).** 28.7 Å (Supp. Note 2; the main text says 28 Å) of ZrO2 at 5.68 g/cm3 holds about 1.6×10^16 O/cm2 (1.1×10^16 for 23 Å at 5.0 g/cm3). TiO2 holds about 6×10^15 O/cm2 per nm. The paper's own band model assumes 2 nm of TiO2 (Supp. Table 3): all of its oxygen, or more, would be needed, yet substantial oxide remains afterwards (Supp. Note 1). At half removal the shortfall is about a factor of 2 to 3. A much thicker native oxide (4-5 nm) or a much thinner Zr layer would remove the objection; neither is measured.

**Third-cycle test.** The text says the cycle-3 TDMAZr dose adds Zr mainly at the first pulse, with little or nothing afterwards, and reads this as oxygen supply being cut off. The paper's own figure shows the integrated Zr 3d signal climbing through every later pulse, with about half the total gain after the first pulse interval.

![Zr 3d map and integrated trace for the cycle-3 TDMAZr dose; the trace keeps rising through the later pulses](figures/supp-fig4a-zr-cycle3.png)

*Look at the green trace to the right of the map: it does not level off after the first pulse (dashed lines). From Supplementary Fig. 4a of Wikare et al., arXiv:2612.33576v1; cropped, otherwise unchanged; reproduced for comment.*

If Zr keeps arriving without water on a surface already covered by two cycles of oxide, precursor decomposition, background water or beam-assisted reaction become more likely sources (speculation; none was tested). **To resolve:** an 18O-labelled native oxide or a measured oxygen budget; a TDMAZr dose on an oxygen-free surface; per-pulse Zr areas for cycles 1 and 3 on one absolute scale.

#### I-2: The difference between the runs is not isolated to precursor chemistry (B-12, F-01)

There is one operando run per precursor. The starting Ti 2p spectra differ visibly (TZ peaks near 457 eV, TH near 458.1 eV; Fig. 2; A-02). Precursor pressures, pulse lengths, cell background, beam handling and run order are not reported, and no blank is shown. A related operando study, made at another synchrotron (SOLEIL), moved the sample under the beam to limit photon-induced effects [C-003]. Oxide remaining after both runs does argue that depletion is not the cause, but it does not exclude unequal dose, water, decomposition or beam effects. **To resolve:** replicated runs with matched, logged dose and a beam-off control.

#### I-3: Monolayer-like, self-limiting growth and the absolute thicknesses are not shown (B-03, B-06, B-07, F-02)

TH: the text says Hf rises significantly only at the first pulse, but it keeps rising substantially through later ones. The 28 Å and 7.7 Å values come from a uniform-layer model whose input intensities are not given; the quoted 15-20% is attributed mainly to the IMFP. A rough reading of Supp. Fig. 1b gives about 2.5 Å for the Hf layer instead of 7.7 Å (a poor reading, offered as a check to make). No expected monolayer value is stated, and 7.7 Å of dense HfO2 would be about 2.3 monolayers. What stands: the Zr overlayer attenuates much more than the Hf one, and TDMAHf behaves much more like ordinary ligand-exchange ALD than TDMAZr did. **To resolve:** dose to a flat signal; publish areas at both photon energies; measure thickness independently.

#### I-4: Incorporation of the nitrogen species into the oxide is not shown (C-06)

A nitrogen species formed in the first TDMAZr dose survives water and evacuation (C-05). That shows it stays within the probing depth, not that it is buried. In Supp. Fig. 4b the TDMAHf dose of cycle 2 raises the same 401.6 eV peak strongly and water lowers it again, so the signal after cycle 2 can be newly formed and surface-accessible. The paper words incorporation as a possibility; no measurement separates it from surface residence. **To resolve:** depth-resolved N 1s or a ToF-SIMS profile, and N 1s fits with N:metal ratios.

#### I-5: Stoichiometric ZrO2 is inferred from a binding energy (D-01)

About 97% of Zr 3d sits in an oxide-like component after the first dose. That indicates a Zr(IV)-like environment, not an O:Zr ratio of 2, while a large nitrogen signal is present in the same spectra set. **To resolve:** O:Zr and N:Zr atomic ratios from calibrated areas.

#### I-6: The capacitor results are not linked to the operando interface (E-09, F-03)

The leakage and hysteresis differences are clear (E-02, E-03). The capacitors were grown in a different reactor, and no thickness, phase, composition or interface was measured. If the precursors alternate over the 50 cycles, as in the AP-XPS runs, reversing the order also swaps the last metal, so the W interface differs too. Leakage is about 6-8 times higher for Zr-first even at -5 MV/cm, where the paper has electrons injected from W and fits a bulk-limited law. **To resolve:** swap only the first cycle, keep the rest identical, measure the films, repeat depositions.

## 4. Minor and cosmetic points

- A-02: the common etch does not show equal starting oxides.
- B-02: the Zr signal slows after the third pulse but is still rising at the end of the record (Fig. 1a, Supp. Fig. 1a); "saturates" is not shown.
- C-01: N 1s energies are 399.2 (DMA-) and 401.6 eV (DMA) in the text, "399.2 and 400.7 eV" in Methods, with labels swapped in Supp. Table 2. Molecular dimethylamine at 200 °C under vacuum is doubtful: at 280 °C it was not seen on oxidised Si [C-001]; one cited study reports it at 110 °C [C-015], and on TiO2 another names a dimethylammonium ion [C-002]. Call it a nitrogen species of uncertain identity and fit N 1s.
- E-04: Supp. Fig. 8 gives about 1.6 eV at 1.0 MV/cm and 0.88 eV at 2 MV/cm; 0.75 eV holds only near 3.5-4.5 MV/cm. Quote the field range.
- C-07: the cited DFT abstract describes an HfO2 slab for all precursors, not HfO2 and ZrO2 surfaces.
- C-08: both quoted third-step free energies are positive and on another surface.
- E-01: similar low-field current holds for outbound sweeps only.
- E-05: the trap energies could not be checked in [10].
- E-06: the 0.75 eV match applies to particular charge states and phases.
- E-08: the 5 nm thickness is nominal.
- F-05: [31] reports scavenging by Al2O3; [20] concerns TiO2.
- F-06: no code link.
- Supp. Fig. 1 pulse times disagree with Fig. 1 and Supp. Fig. 3. Supp. Note 4.1 cites a nonexistent main-text Fig. 6 and the wrong table. Main text cites Supp. Fig. 7/Note 5 for the Arrhenius plot (Supp. Fig. 8). "Zr rd", "Fig. 3c" for Fig. 5c, "TZ 5nm", "hafnia zirconate"; a placeholder "online version DOI".
- C 1s spectra are said to be recorded but are not shown.

## 6. References

[35] supports ligand retention, and also reports multilayer growth the paper does not mention (C-001). [20] supports reduction of TiO2 and extra growth, for Hf on TiO2 (C-002). [23] reports adsorbed dimethylamine, at 110 °C (C-015). [28] supports the direction of the Hf 4f shift (C-012). [38] supports the Hf/Zr ordering; its abstract shows no ZrO2 surface (C-004). [39]-[41] support the barrier comparison only for some charge states. [31] supports scavenging for Al2O3 (C-009). [15], [16] support the seed-layer statement. [10] could not be checked (C-008); [36] was confirmed as a record only (C-014).

## 7. Methods

Operando AP-XPS is well suited to the question; missing are dose, background, beam and repeat information. The attenuation thickness lacks inputs and a full uncertainty. Peak fits are shown for metal levels but not N 1s or Ti 2p, and the N 1s peak table conflicts with itself. The capacitor comparison shows device spread but not film properties. Time bases disagree between figures. Data are on request and the code link is missing.

## 8. What would settle the open questions

The first three would resolve most Major findings.

1. Replicated operando runs with logged dose and background, plus a beam-unexposed spot and a blank on an oxygen-free surface.
2. An oxygen budget: measured native-oxide thickness before and after, or 18O labelling, with layer thickness measured independently.
3. Capacitors that differ only in the first cycle, with measured thickness, phase and composition.
4. N 1s and C 1s fits with N:metal ratios; depth-resolved N.
5. Dosing to saturation, and per-pulse areas on one absolute scale.
6. A corrected peak table, time bases, and a repository link.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: Native TiN oxide is partly removed | established |
| B-06: Layer thickness after the first half-cycle: 28 Å vs 7.7 Å | established in part |
| B-09: Zr oxide keeps growing before any water | established |
| B-10: The oxygen comes from the TiN native oxide | established in part |
| C-04: TDMAZr loses its ligands far more than TDMAHf | established |
| C-05: TDMAZr products remain after later half-cycles | established |
| C-06: The products may be incorporated into the oxide | established in part |
| D-01: Zr is mostly stoichiometric ZrO2 before water | established in part |
| E-02: Zr-first capacitors leak more | established |
| E-03: Zr-first devices show more temperature-dependent hysteresis | established |
| F-01: The two precursors react differently on TiN | established in part |
| F-02: TDMAHf behaves as conventional self-limiting ALD | established in part |
| F-03: Starting-precursor choice controls buried interfaces | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Operando AP-XPS follows individual pulses | 1 | Supported | none | High |
| A-02 | Both TiN surfaces start in the same oxidation state | 1 | Partially Supported | Minor | Medium |
| B-01 | Zr appears at pulse 1 and steps up at pulses 2 and 3 | 1 | Supported | none | High |
| B-02 | TZ growth saturates after the third pulse | 2 | Partially Supported | Minor | High |
| B-03 | TH Hf signal rises significantly only at pulse 1 | 1 | Partially Supported | Major | Medium |
| B-04 | Binding-energy shifts show M-N replaced by M-O | 1 | Supported | none | Medium |
| B-05 | Native TiN oxide is partly removed | 2 | Supported | none | Medium |
| B-06 | Layer thickness after the first half-cycle: 28 Å vs 7.7 Å | 2 | Partially Supported | Major | Medium |
| B-07 | 7.7 Å matches conventional monolayer-limited adsorption | 2 | Unsupported | Major | Medium |
| B-08 | Constant O 1s intensity shows oxygen entering the TZ layer | 1 | Supported | none | Medium |
| B-09 | Zr oxide keeps growing before any water | 2 | Supported | none | Medium |
| B-10 | The oxygen comes from the TiN native oxide | 3 | Partially Supported | Major | Medium |
| B-11 | No extended growth in the third-cycle TDMAZr dose | 2 | Contradicted | Major | High |
| B-12 | Difference is not oxide depletion but precursor chemistry | 2 | Unsupported | Major | Medium |
| C-01 | The 401.6 eV peak is molecular dimethylamine | 2 | Unsupported | Minor | Medium |
| C-02 | Amido ligands stay on Hf after the first TDMAHf dose | 1 | Supported | none | Medium |
| C-03 | Water removes the remaining amido ligands on TH | 1 | Supported | none | Medium |
| C-04 | TDMAZr loses its ligands far more than TDMAHf | 2 | Supported | none | Medium |
| C-05 | TDMAZr products remain after later half-cycles | 2 | Supported | none | Medium |
| C-06 | The products may be incorporated into the oxide | 3 | Partially Supported | Major | Medium |
| C-07 | The cited DFT covers HfO2 and ZrO2 surfaces | 1 | Contradicted | Minor | Medium |
| C-08 | DFT may explain the Hf/Zr difference | 2 | Unsupported | Minor | Medium |
| D-01 | Zr is mostly stoichiometric ZrO2 before water | 2 | Partially Supported | Major | Medium |
| D-02 | Hf keeps a large non-oxide component after TDMAHf | 1 | Supported | none | Medium |
| E-01 | Similar current at low fields | 1 | Partially Supported | Minor | High |
| E-02 | Zr-first capacitors leak more | 2 | Supported | none | High |
| E-03 | Zr-first devices show more temperature-dependent hysteresis | 2 | Supported | none | High |
| E-04 | 0.75 eV activation energy at all fields with hysteresis | 2 | Contradicted | Minor | High |
| E-05 | Earlier work found traps 0.17-0.27 eV above the TiN Fermi level | 1 | Cannot Evaluate | Minor | Low |
| E-06 | 0.75 eV matches oxygen-vacancy migration | 2 | Partially Supported | Minor | Medium |
| E-07 | Negative-bias current fits Poole-Frenkel with permittivity 5.11 | 1 | Supported | none | Low |
| E-08 | The device films are about 5 nm thick | 1 | Unsupported | Minor | High |
| E-09 | Leakage differences come from the TiN/HZO interface | 2 | Unsupported | Major | Medium |
| F-01 | The two precursors react differently on TiN | 2 | Partially Supported | Major | Medium |
| F-02 | TDMAHf behaves as conventional self-limiting ALD | 2 | Partially Supported | Major | Medium |
| F-03 | Starting-precursor choice controls buried interfaces | 2 | Partially Supported | Major | Medium |
| F-04 | Earlier work: ZrO2 nucleation layers change HZO | 1 | Supported | none | Medium |
| F-05 | Reduction of oxidised TiN was attributed to scavenging | 1 | Partially Supported | Minor | Medium |
| F-06 | Analysis code is public | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D'Acunto et al., Bimolecular Reaction Mechanism in the Amido Complex-Based Atomic Layer Deposition of HfO2, Chem. Mater. 35, 529-538 (2023) | full_text | confirmed |
| C-002 | D'Acunto et al., Role of Temperature, Pressure, and Surface Oxygen Migration in the Initial Atomic Layer Deposition of HfO2 on Anatase TiO2(101), J. Phys. Chem. C 126, 12210-12221 (2022) | abstract | confirmed |
| C-003 | Jones et al., Operando study of HfO2 atomic layer deposition on partially hydroxylated Si(111), J. Vac. Sci. Technol. A 42, 022404 (2024) | full_text | confirmed |
| C-004 | Sriwijaya et al., Chemisorption of tetrakis(dimethylamido)hafnium on hydroxylated HfO2: A comparative theoretical study with Zr and Ti precursors, J. Vac. Sci. Technol. A 44 (2026) | abstract | confirmed |
| C-005 | Capron, Broqvist, Pasquarello, Migration of oxygen vacancy in HfO2 and across the HfO2/SiO2 interface, Appl. Phys. Lett. 91, 192905 (2007) | abstract | confirmed |
| C-006 | Sklénard et al., Oxygen vacancy and hydrogen in amorphous HfO2, J. Phys. D: Appl. Phys. 56, 245301 (2023) | abstract | confirmed |
| C-007 | Hur, First principles study of oxygen vacancy activation energy barrier in zirconia-based resistive memory, Sci. Rep. 10, 5405 (2020) | abstract | confirmed |
| C-008 | Athle et al., Top electrode engineering for freedom in design and implementation of ferroelectric tunnel junctions based on Hf1-xZrxO2, ACS Appl. Electron. Mater. 4, 1002-1009 (2022) | abstract | unverified |
| C-009 | Filatova et al., Control of TiN oxidation upon atomic layer deposition of oxides, Phys. Chem. Chem. Phys. 20, 27975-27982 (2018) | abstract | confirmed |
| C-010 | Onaya et al., Improvement in ferroelectricity of HfxZr1-xO2 thin films using top- and bottom-ZrO2 nucleation layers, APL Materials 7, 061107 (2019) | abstract | confirmed |
| C-011 | Song, Oh, Yoon, Effect of a ZrO2 Seed Layer on an Hf0.5Zr0.5O2 Ferroelectric Device Fabricated via Plasma Enhanced Atomic Layer Deposition, Materials 16, 1959 (2023) | abstract | confirmed |
| C-012 | Timm et al., Self-cleaning and surface chemical reactions during hafnium dioxide atomic layer deposition on indium arsenide, Nat. Commun. 9, 1412 (2018) | full_text | confirmed |
| C-013 | Hausmann et al., Atomic Layer Deposition of Hafnium and Zirconium Oxides Using Metal Amide Precursors, Chem. Mater. 14, 4350-4358 (2002) | abstract | confirmed |
| C-014 | Bakradze et al., Atomic transport mechanisms in thin oxide films grown on zirconium by thermal oxidation, as-derived from 18O-tracer experiments, Acta Materialia 59, 7498-7507 (2011) | metadata | unverified |
| C-015 | Head et al., Near Ambient Pressure X-ray Photoelectron Spectroscopy Study of the Atomic Layer Deposition of TiO2 on RuO2(110), J. Phys. Chem. C 120, 243-251 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

- Most sources were read at abstract level. Publisher pages refused access, and several repositories (including hal.science, infoscience.epfl.ch and lup.lub.lu.se) were blocked by the session's network settings.
- [10] and [36] remain unverified. The numbers quoted from [38] could not be checked.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- The oxygen budget and monolayer estimates use assumed bulk densities.
- No thermal-decomposition reference for TDMAZr at 200 °C was found; decomposition is listed as an untested alternative, not as a finding.
