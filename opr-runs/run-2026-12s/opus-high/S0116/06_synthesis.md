# Review of "Hydrogen-induced modification of the local charge density in MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2611.04649, version v1 (3 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21: v1 only, no journal reference, no comments, no withdrawal) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high (phases 0–6). Phase 7 sub-agent: claude-opus-5-5; effort: not stated to the sub-agent (Agent tool default, no effort override passed) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares as-grown and hydrogenated MnSb2Te4 crystals of two compositions (FM Mn0.93Sb2.07Te4, AFM Mn0.77Sb2.25Te4) by synchrotron ARPES, Mn L3 resonant photoemission, trARPES and µ-XPS, and concludes that hydrogen binds to Mn- and Te-related acceptor-like defects, redistributing local charge density, with a stoichiometry-dependent conduction-band response. What holds: the spectra do change after hydrogenation. Valence-band weight is redistributed by ≈10–25 % (B-04, B-10), the AFM sample shows a large, conduction-band-specific gain in transient population (E-02), high-binding-energy components in the Te 3d and Sb 3d core levels largely disappear (F-01, F-05), and the changes in E2 − E1 and in decay times are small in absolute terms (D-09, D-12). What does not hold: no measurement locates hydrogen, identifies defects, or separates a hydrogen effect from sample-to-sample variation, dose (46 h vs 93 h) or pump fluence; the argument that H+ can bond only at acceptor-like defects is contradicted by the protocol paper the authors cite [26] (G-01), whose XPS signature of hydrogen on Te is also the opposite of the Te 3d change seen here (F-07). The single most important reason is that each comparison is one untreated and one treated sample, with no control and with unstated normalizations, so the mechanistic conclusions (G-09, G-10) rest on interpretation rather than on measurement.

**In plain language.** The authors soaked crystals of a layered magnetic material in dilute acid to load them with hydrogen and then used several kinds of photoemission (which measure the energies of electrons in the material) to see what changed. Their spectra do change, and in one of the two crystals the change in the excited electrons is large. But each comparison uses one treated and one untreated piece, measured once, so the changes cannot yet be pinned on hydrogen rather than on differences between pieces or measurement settings. The claim that hydrogen sits at particular defects in the crystal is an interpretation; nothing in the paper measures where the hydrogen is.

## 2. What the paper establishes

- The basic electronic structure of FM MST is reproduced and sensibly analysed: the valence band reaches EF, as for a p-type crystal (B-01); polarization-dependent matrix-element contrast separates bands of different orbital symmetry (B-02); the Mn 3d flat band sits at ≈3.2–3.3 eV (B-03); resonant photoemission at the Mn L3 edge identifies Mn 3d weight at −3.2 and −0.4 eV (B-07, in part).
- trARPES resolves an excited population at E1 near EF and at the conduction-band minimum E2 ≈0.5–0.55 eV above EF (D-01, D-02 in part), with fitted decay times that carry uncertainties: ≈2.4 ps for the conduction band of both as-grown samples (D-03).
- In the AFM sample, the transient conduction-band signal is about threefold larger after hydrogenation, relative to E1, in both Fig. 3 and Fig. 4 (E-02, Supported). This is the most robust hydrogenation effect in the paper.
- Hydrogenation is accompanied by a ≈10–25 % redistribution of valence-band weight in single pairs of spectra (B-04, B-10, in part), by an E2 − E1 decrease of 20–30 meV (D-12, in part) and longer conduction-band decays (+0.25 ± 0.12 ps FM, +0.70 ± 0.21 ps AFM; D-09, in part), and by clear core-level line-shape changes: a ≈+1 eV Te 3d shoulder and a +1.2 eV Sb 3d component, both strong in the as-grown FM sample, are much weaker after hydrogenation (F-01, F-05, in part).
- Imported statements checked against opened sources stand: [18] reports the hole-density reduction and the FM→AFM switch on hydrogenation (A-02, A-03); [9] lists VMn, VSb and MnSb as acceptors (G-02, G-03); bulk electron doping is expected to move the chemical potential ([32], [26]; C-02).
- The paper states the limit of its own model, that the proposed mechanism does not explain the opposite FM/AFM trends (G-06).
- The raw spectra, not only differences, are shown for every comparison (P-11), and the trARPES fits come with uncertainties consistent with the scatter of the traces (P-23).

## 3. Main problems

### 3.1 Critical

#### I-1: Hydrogen at acceptor-like, Mn- and Te-related defects is inferred, not measured, and the acceptor-only premise is contradicted by the cited work (G-09, G-10, G-01, G-04, G-05, G-08)

The conclusions say "we showed that hydrogen interacts with the acceptor-like defects in MST" (G-09) and "our results reveal that hydrogen preferably binds to defects related to Mn and Te lattice sites" (G-10). No measurement in the paper detects hydrogen, locates it, or resolves a defect: ARPES and resPES are not site-resolved (B-06, B-08), the conduction-band transients measure population, not states (E-04), and the XPS changes are not tied to hydrogen at sites (F-01). The link to defects is an argument (p. 4): "Bond formation is possible only at negatively-charged sites, i.e. at acceptor-like defects" (G-01). The protocol paper the authors cite finds by DFT that hydrogen forms stable H–Te bonds at regular lattice Te in the vdW gap of Bi2Te3, with n-type doping "independent of whether H+ goes in interstitially or into the vdW gaps" ([26], C-002). The only defect-assigned spectral feature, the Sb 3d component attributed to SbMn, belongs to a donor defect according to the paper's own source ([9], C-003; F-09), which the acceptor-only argument would not let hydrogen passivate (this reads SbMn in the paper's own notation, Mn at an Sb site being MnSb, p. 5; [18] uses the reverse notation). The authors' strongest reply is the earlier work on MST [18], which reports from XPS that "hydrogen mainly binds to Mn on the vacant Sb sites", an acceptor in [9], and that hydrogen lowers the hole density (C-001). That makes the mechanism a plausible hypothesis, and it supports a preference for defect sites, but not that bonding is possible only there; and it is [18]'s result, from supplementary data not reproduced here, whereas the conclusions present it as what "we showed" and what "our results reveal". This paper's spectra do not test it. G-04 and G-05 restate the defect picture as "strong evidence" and as what ARPES "demonstrates", and G-08 (abstract) as what the findings "indicate"; G-08 survives only in the weaker form that hydrogenation changes the spectra differently in two samples. Basis: paper pp. 4–6, Figs. 1g, 4, 5; C-002; C-003; C-001. What would resolve it: a site-sensitive measurement on the same crystals, or DFT spectra for H at defect and non-defect sites compared with Figs. 1g and 5, plus a dose series showing the changes track hydrogen content.

### 3.2 Major

#### I-2: The core-level changes are not shown to be hydrogen at specific sites, and the Te 3d change is opposite to the cited Te–H signature (F-01, F-07)

Fig. 5 shows real line-shape changes between one as-grown and one hydrogenated FM sample, but no energy reference, normalization or fits are given (Topic 5). In the as-grown sample both Te 3d and Sb 3d carry a component ≈1.1–1.2 eV above the main line that is largely gone after hydrogenation; the same shift on two elements is as consistent with an electrostatic or second-phase effect as with site chemistry, and nothing tests it. The paper cites [18, 26] for H+ near Te (F-07), but [26] identifies H on Te by a 1 eV upshifted Te 3d component that appears on hydrogenation (C-002), whereas here a ≈1 eV upshifted component disappears. What would resolve it: the same crystal before, after hydrogenation and after annealing, Fermi-edge referencing, constrained fits, and a test of the common-shift hypothesis.

#### I-3: The valence-band "reshaping" rests on single spectra with unstated normalization and no control (B-04, B-06, B-10, G-07)

Fig. 1g and Fig. 4a, b each compare one as-grown with one hydrogenated spectrum. The changes are ≈10–25 % (read from the 400-dpi crops), the normalization is not stated and appears to differ between Fig. 4a and 4b, no uncertainty or spot-to-spot spread is given, and with a 5 µm beam on crystals with tens of percent antisite disorder, sample variation of that size is the first alternative to exclude (Topic 1, Topic 3; C-008). The "conservation of the total spectral weight" (B-05) may follow from the normalization. The abstract's "hydrogen binds near specific lattice sites, locally redistributing charge density" (G-07) and its body version (B-06) add a site-specific interpretation the spectra cannot carry. What would resolve it: several spots and cleaves per condition (or one crystal before and after), the normalization stated and varied.

#### I-4: The Mn 3d attribution rests on partial energy coincidence (B-08)

The weight changes in Fig. 1g are at −0.7, −1.8 and −8.8 eV; the Mn-resonant features of Fig. 2 are at −0.4, −3.2 and −5 to −10 eV. The largest positive change (−1.8 eV) has no Mn counterpart, the Te p states dominate near the VBM ([9], C-003), and resPES was measured only on the as-grown sample. What would resolve it: on- and off-resonance spectra of the hydrogenated sample.

#### I-5: trARPES comparisons are made at an undisclosed as-grown fluence and with undefined normalization; the "band gap" includes the chemical potential (D-13, E-01, E-04)

Hydrogenated samples were measured at 20 µJ/cm²; the as-grown fluence is not stated, and the setup also ran at 400 µJ/cm² (p. 2). ΔI/I0 is plotted above EF with I0 undefined. Transient amplitudes, decay times and band positions (via surface photovoltage) all depend on excitation (C-009). For FM, Fig. 3 shows E1 and E2 both halving (E2/E1 0.62 → 0.61), so the "decrease of spectral weight at E2 by half" (E-01) is not shown to be specific to the conduction band, while Fig. 4c shows a ≈1/3 decrease relative to E1. A change in transient population is in any case not a change in the number of states (E-04). The "band gap" is E2 − E1 with E1 at EF in a p-type sample, so it includes the VBM–EF offset; its 20–30 meV decrease (D-12) has the size expected for the electron doping that static ARPES does not resolve (Group C estimate: 5–75 meV for a 20 % drop in hole density over p = 3×10^19–3×10^20 cm⁻³, m* = 0.3–1.0 m0). The abstract's "only minor changes" (D-13) holds in absolute size, but the AFM conduction-band decay is 29 % longer and the FM E1 decay 70 % longer (D-09). What would resolve it: all four samples at one stated fluence, I0 defined, the photovoltage shift reported, and the static VBM position.

#### I-6: "Stoichiometry-dependent" is confounded with hydrogenation dose and rests on one crystal per composition (E-03, G-11)

The FM sample was immersed for 46 h and the AFM sample for 93 h (A-01); the different conduction-band responses (E-01, E-02) are therefore as consistent with dose as with composition, and the saturation that would remove the dose dependence is assumed (D-11), not shown. The statement that stoichiometry is "the only distinction" (E-05) is true of the as-grown crystals but not of the comparison drawn. What would resolve it: both compositions hydrogenated for equal times, at one fluence, with more than one crystal each.

#### I-7: The significance claims go beyond what was measured (G-13)

The abstract offers "a spectroscopic basis for using hydrogen as a tool for the control of the electronic and magnetic properties in layered 2D materials". No magnetic property, no dose dependence and no reversibility is measured here, and one bulk compound is studied; these parts rest on [18] (C-001). What would resolve it: spectra measured over a hydrogenation–annealing cycle and at several doses on one crystal.

## 4. Minor and cosmetic points

- A-04: antisite concentrations cited to [10], [11], which could not be opened (Cannot Evaluate).
- B-05: A1 + A2 + A3 = 0 may follow from the normalization and is not a sum rule for one cut.
- B-07: the 6–9 eV resonant feature is not separated from Auger emission; "partial DOS" is approximate.
- B-09: the paper calls the Mn 3d band "slightly broader" (p. 2) and then "not affected" (p. 3); Fig. 1g shows broadening.
- B-11: only the VBM part of the DOS statement could be confirmed ([9]).
- C-01: "no evident shift" is given without a fitted bound; shifts of ≈30 meV would not be visible by eye.
- C-03: the explanation "H+ is distributed into the bulk … keeping the chemical potential pinned" is contradicted by [26] and [32], where bulk doping without a surface dipole moves EF; a small fractional change in hole density ([18]: self-limiting, stays p-type) explains the null instead.
- D-02: "thermalises within ≈ 150 fs" is not extracted; the E2 traces peak at ≈0.5 ps; unoccupied states are called "binding energy".
- D-04: faster E1 decay is equally explained by intraband relaxation in the valence band that crosses EF.
- D-05, D-12: E2 − E1 values to 1 meV without uncertainty at 100 meV resolution.
- D-06: comparison with [35] not checkable (source not reachable).
- D-07: "100 meV difference" against the paper's own 0.554 − 0.487 = 0.067 eV.
- D-08: the FM–AFM gap difference attributed to Mn content from two samples, confounded with hole density.
- D-09: "unchanged" (FM, +0.25 ± 0.12 ps) and "slower by 1 ps" (AFM, +0.70 ± 0.21 ps) do not match the fits; the 70 % slower FM E1 decay is not discussed.
- D-10, D-11: the defect-healing argument for slower decay conflates elastic scattering with population decay; no reason is given why the AFM effect "should be substantially larger".
- E-05: stoichiometry is not the only distinction in the hydrogenation comparison (dose differs).
- F-02 to F-06, F-08 to F-10: Mn 2p shift without value or fit; electron-density, satellite and two-Te-site interpretations without fits; SbMn assignment tentative and unsupported, and passivating a donor conflicts with G-01; the 3d/4d depth argument cannot resolve a 1.2 eV component under the 1.3 eV Sb 4d spin-orbit partner.
- F-11 (cosmetic): Fig. 5 caption panel letters do not match the figure or text.
- G-12: "never been directly observed" is asserted without a survey; plausible for MST.
- G-14: "establish how … through its interaction with the intrinsic defects" overstates; reversibility comes from [18].
- Presentation: Fig. 3 legend labels blue as E1 and black as E2, the reverse of the brackets and text; "Coming back to Fig. 1c" where Fig. 1g is meant; 77 K (Fig. 1 caption) against 75 K (methods); Δk = 0.3 Å⁻¹ (Fig. 3 caption) against ±0.17 Å⁻¹ (text); "8.5 eV" against an arrow at −8.8 ± 0.2 eV; reference list errors ([2], [4] volume "91" for Phys. Rev. X 9; [22] venue "New Series" for Science; missing article numbers).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given (the run was not interactive).

## 6. References

- [18] Tamanna et al. 2024 (full text, C-001): supports the uses in A-02, A-03, C-02 and G-03; it also says the hole reduction is self-limiting and the crystal stays p-type, which the paper does not mention and which bears on C-03. Its main text states that hydrogen "mainly binds to Mn on the vacant Sb sites", which supports the paper's defect picture as a hypothesis (G-01, G-09, G-10); its XPS and DFT details are in supplementary material not read (in Phase 7 the PMC copy could not be downloaded).
- [26] Deng et al. 2022 (full text, C-002): supports in part. It supports H+ bonding to Te in tellurides, but its XPS signature (a new +1 eV Te 3d component) is the opposite of this paper's Te 3d change (F-07), and its DFT finds H–Te bonds at non-defect sites (against G-01) and an EF shift from bulk doping (against C-03).
- [9] Xiong et al. 2023 (full text, C-003): supports G-02 and G-03; supports B-11 for the VBM only; lists SbMn as a donor (F-09).
- [32] Zhao et al. 2016 (full text, C-004): supports C-02, and shows the bulk-doping EF shift that C-03 says should not occur.
- [10] Liu et al. 2021 and [35] Xi et al. 2022: could not be accessed (publisher refused; records only). A-04 and D-06 are Cannot Evaluate.
- All 34 reference records with identifiers match on first author and year; no notices found. [17] was not checked.

## 7. Methods

- Topic 1, sample design: one sample per condition, compositions confounded with a twofold dose difference (gap).
- Topic 2, hydrogenation: no verification of hydrogen uptake, no control for acid exposure or reversal (gap).
- Topic 3, static ARPES: polarization analysis sound; spectral-weight comparison without stated normalization or replication (gap).
- Topic 4, trARPES: fits with uncertainties (sound); as-grown fluence undisclosed, I0 undefined, photovoltage unquantified, E2 − E1 mixes gap and chemical potential (gap).
- Topic 5, XPS: raw line shapes shown and Shirley background stated (sound); no energy reference, normalization or fits; common Te/Sb shift not addressed (gap).
- Topic 6, consistency: no-shift versus 20–30 meV E2 − E1 decrease; several mismatched numbers and labels (gap).
- Topic 7, availability: no data or code statement (gap).

## 8. What would settle the open questions

1. **(Resolves the Critical findings, with 2.)** A site- or hydrogen-sensitive measurement on the same crystals, or DFT spectra for H at defect and non-defect sites (VMn, VSb, MnSb, regular Te in the vdW gap) compared with Figs. 1g and 5.
2. **(Resolves the Critical findings, with 1.)** One crystal measured as-grown, hydrogenated and after hydrogen release by annealing, with ARPES, resPES and XPS at several spots, normalizations stated, XPS referenced to the Fermi edge and fitted.
3. Both compositions hydrogenated for equal times (and one at two times), with trARPES of all samples at one stated fluence and I0 defined.
4. Hall measurements of hole density before and after hydrogenation on the measured crystals, with fitted static band positions and the static VBM–EF offset.
5. Corrections: the 100 meV figure, the "unchanged"/"1 ps" description, the Fig. 3 legend and the Fig. 5 caption.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: spectral weight transferred from ≈8.5 eV towards EF (Fig. 1g) | established in part |
| B-08: the affected bands are the Mn 3d-related ones | established in part |
| B-10: more weight at V1, V2 in FM and AFM (Fig. 4a, b) | established in part |
| D-13: band gap and ps dynamics change only slightly (abstract) | established in part |
| E-01: FM conduction-band weight halves | established in part |
| E-02: AFM conduction-band weight about triples | established |
| E-03: stoichiometry-dependent conduction-band response (abstract) | established in part |
| F-01: XPS gives direct evidence of site-specific modification | established in part |
| G-07: hydrogen binds near specific sites, reshaping the valence band (abstract) | established in part |
| G-08: hydrogen interacts strongly with intrinsic defects, a selective dopant (abstract) | established in part |
| G-09: hydrogen compensates acceptor-like defects (conclusion) | not established |
| G-10: hydrogen preferably binds to Mn- and Te-related defects (conclusion) | not established |
| G-11: opposing FM/AFM conduction-band trends (conclusion) | established in part |
| G-13: a spectroscopic basis for hydrogen as a control tool (abstract) | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | hydrogenation times and compositions | 1 | Supported | none | High |
| A-02 | Tamanna et al. showed reversible tuning | 1 | Supported | none | High |
| A-03 | hydrogen reduces hole density and switches FM to AFM | 1 | Supported | none | High |
| A-04 | antisite concentrations in MBT and MST | 1 | Cannot Evaluate | Minor | Low |
| B-01 | p-type valence band crossing EF | 1 | Supported | none | High |
| B-02 | polarization dependence from matrix elements | 1 | Supported | none | High |
| B-03 | no striking differences at 95 eV; Mn 3d flat band at 3.2 eV | 1 | Supported | none | High |
| B-04 | transfer of spectral weight from 8.5 eV towards EF | 2 | Partially Supported | Major | Medium |
| B-05 | A1 + A2 + A3 = 0 means conservation of spectral weight | 2 | Unsupported | Minor | Medium |
| B-06 | hydrogen modifies charge density at specific lattice sites | 2 | Unsupported | Major | Medium |
| B-07 | resPES gives the Mn 3d partial DOS at 0.5, 3.2 and 6–9 eV | 1 | Partially Supported | Minor | Medium |
| B-08 | the bands affected by hydrogen are the Mn 3d-related ones | 2 | Partially Supported | Major | Medium |
| B-09 | the flat band at −3.2 eV is not affected | 2 | Contradicted | Minor | Medium |
| B-10 | increased weight at V1 and V2 in both FM and AFM | 2 | Partially Supported | Major | Medium |
| B-11 | orbital character of VBM and CBM from DOS calculations | 1 | Partially Supported | Minor | Low |
| C-01 | no evident shift of the valence band | 1 | Partially Supported | Minor | Medium |
| C-02 | electron doping is expected to shift the chemical potential | 1 | Supported | none | High |
| C-03 | bulk H+ distribution keeps the chemical potential pinned | 2 | Contradicted | Minor | Medium |
| D-01 | two excited regions, E1 above EF and E2 in the conduction band | 1 | Supported | none | High |
| D-02 | thermalization within 150 fs; CBM at 0.55 and 0.5 eV | 1 | Partially Supported | Minor | Medium |
| D-03 | recombination on ≈2.4 ps in both as-grown samples | 1 | Supported | none | Medium |
| D-04 | faster E1 decay because E1 is near the valence states | 1 | Partially Supported | Minor | Medium |
| D-05 | band gap 0.554 and 0.487 eV, defined as E2 − E1 | 2 | Partially Supported | Minor | Medium |
| D-06 | consistent with Xi et al. | 1 | Cannot Evaluate | Minor | Low |
| D-07 | 100 meV difference between FM and AFM gaps | 1 | Contradicted | Minor | High |
| D-08 | the gap difference reflects Mn content and antisite density | 2 | Unsupported | Minor | Medium |
| D-09 | dynamics unchanged in FM, 1 ps slower in AFM | 2 | Partially Supported | Minor | High |
| D-10 | healed defects mean slower decay | 2 | Unsupported | Minor | Medium |
| D-11 | the effect should be larger in AFM, as observed | 2 | Unsupported | Minor | High |
| D-12 | gap reduced by ≈30 meV in both cases | 2 | Partially Supported | Minor | Medium |
| D-13 | band gap and picosecond dynamics change only slightly (abstract) | 2 | Partially Supported | Major | Medium |
| E-01 | FM conduction-band weight halves | 2 | Partially Supported | Major | Medium |
| E-02 | AFM conduction-band weight triples | 2 | Supported | none | Medium |
| E-03 | stoichiometry-dependent conduction-band response (abstract) | 2 | Partially Supported | Major | Medium |
| E-04 | the transient changes indicate a change in the number of states | 2 | Unsupported | Major | Medium |
| E-05 | the only distinction between the as-grown samples is stoichiometry | 2 | Partially Supported | Minor | High |
| F-01 | XPS gives direct evidence of site-specific modification | 2 | Partially Supported | Major | Medium |
| F-02 | Mn 2p main components shift to lower binding energy | 1 | Partially Supported | Minor | Medium |
| F-03 | the shift means more electron density on Mn | 2 | Unsupported | Minor | Medium |
| F-04 | more pronounced satellites mean changed Mn–Te hybridization | 2 | Unsupported | Minor | Medium |
| F-05 | Te 3d components shift relative to each other, narrowing the line | 1 | Partially Supported | Minor | Medium |
| F-06 | hydrogen changes the two Te sites in a site-dependent way | 2 | Unsupported | Minor | Medium |
| F-07 | consistent with H+ coordinating near Te, as in [18, 26] | 2 | Contradicted | Major | Medium |
| F-08 | the high-BE Sb component is SbMn antisites, not oxide | 2 | Unsupported | Minor | Medium |
| F-09 | hydrogen passivates the SbMn environment | 2 | Unsupported | Minor | Medium |
| F-10 | 3d versus 4d shows the double features are bulk effects | 2 | Unsupported | Minor | Medium |
| F-11 | Fig. 5 caption panel assignment | 1 | Contradicted | Cosmetic | High |
| G-01 | H+ can bond only at negatively charged, acceptor-like defects | 2 | Contradicted | Major | Medium |
| G-02 | acceptor-like defects in MST are VMn, VSb and MnSb | 1 | Supported | none | High |
| G-03 | dangling Mn–Te bonds at MnSb antisites, as proposed in [18] | 1 | Supported | none | Medium |
| G-04 | strong evidence that H+ modifies the Sb–Te–Mn chain and sits near Te | 2 | Unsupported | Major | Medium |
| G-05 | static ARPES demonstrates H+ interacting with negatively charged defects | 2 | Unsupported | Major | Medium |
| G-06 | this mechanism alone cannot explain the opposite trends | 1 | Supported | none | High |
| G-07 | hydrogen binds near specific sites, redistributing charge and reshaping the valence band (abstract) | 2 | Partially Supported | Major | Medium |
| G-08 | hydrogen interacts strongly with intrinsic defects, acting as a selective dopant (abstract) | 2 | Partially Supported | Major | Medium |
| G-09 | hydrogen interacts with acceptor-like defects, compensating their charge (conclusion) | 2 | Unsupported | Critical | Medium |
| G-10 | hydrogen preferably binds to Mn- and Te-related defects (conclusion) | 2 | Unsupported | Critical | Medium |
| G-11 | opposing trends in FM and AFM conduction bands (conclusion) | 2 | Partially Supported | Major | Medium |
| G-12 | first spectroscopic study; never directly observed before | 2 | Unsupported | Minor | Low |
| G-13 | a spectroscopic basis for hydrogen as a control tool (abstract) | 2 | Partially Supported | Major | Medium |
| G-14 | these results establish how hydrogen reshapes the electronic structure; a reversible tool | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tamanna et al., Nat. Commun. 15, 9830 (2024), doi:10.1038/s41467-024-53319-w (paper's [18]) | full_text | confirmed |
| C-002 | Deng et al., Nat. Commun. 13, 2308 (2022), doi:10.1038/s41467-022-29957-3 (paper's [26]) | full_text | confirmed |
| C-003 | Xiong et al., Materials 16, 5496 (2023), doi:10.3390/ma16155496 (paper's [9]) | full_text | confirmed |
| C-004 | Zhao et al., Nat. Commun. 7, 10957 (2016), doi:10.1038/ncomms10957 (paper's [32]) | full_text | confirmed |
| C-005 | Liu et al., Phys. Rev. X 11, 021033 (2021), doi:10.1103/PhysRevX.11.021033 (paper's [10]) | metadata | unverified |
| C-006 | Xi et al., J. Phys. Chem. Lett. 13, 10897 (2022), doi:10.1021/acs.jpclett.2c02775 (paper's [35]) | metadata | unverified |
| C-007 | Hu et al., ACS Nano 18, 738 (2024), doi:10.1021/acsnano.3c09064 (paper's [11]) | metadata | unverified |
| C-008 | Damascelli, Hussain and Shen, Rev. Mod. Phys. 75, 473 (2003), doi:10.1103/RevModPhys.75.473 | full_text | confirmed |
| C-009 | Boschini, Zonno and Damascelli, Rev. Mod. Phys. 96, 015003 (2024), doi:10.1103/RevModPhys.96.015003 | full_text | confirmed |
| C-010 | Greczynski and Hultman, Prog. Mater. Sci. 107, 100591 (2020), doi:10.1016/j.pmatsci.2019.100591 | metadata | unverified |
| C-011 | Shirley, Phys. Rev. B 5, 4709 (1972), doi:10.1103/PhysRevB.5.4709 | metadata | unverified |
| C-012 | Seah and Dench, Surf. Interface Anal. 1, 2 (1979), doi:10.1002/sia.740010103 | metadata | unverified |
| C-013 | Myers et al., Rev. Mod. Phys. 64, 559 (1992), doi:10.1103/RevModPhys.64.559 (paper's [20]) | metadata | unverified |
| C-014 | Yan et al., Phys. Rev. B 100, 104409 (2019), doi:10.1103/PhysRevB.100.104409 (paper's [30]) | metadata | unverified |
| C-015 | Eremeev, Otrokov and Chulkov, J. Alloys Compd. 709, 172 (2017), doi:10.1016/j.jallcom.2017.03.121 (paper's [31]) | metadata | unverified |
| C-016 | Iwanowski, Heinonen and Witkowska, J. Alloys Compd. 491, 13 (2010), doi:10.1016/j.jallcom.2009.10.223 (paper's [36]) | metadata | unverified |
| C-017 | Li et al., Sci. China Mater. 65, 477 (2022), doi:10.1007/s40843-021-1738-9 (paper's [8]) | metadata | unverified |

Status is final after Phase 7 verification (see `07_verification.md` and `citations.json`).

## Appendix C: Limits of this review

- No supplementary material exists for the paper, and there is no data or code statement; normalizations, integration windows and fits could not be re-done from data.
- References [10] and [35] could not be opened (publisher pages refused, arXiv rate-limited); A-04 and D-06 are therefore Cannot Evaluate. [11], [8], [30], [31], [36] were checked only as records; claims citing them were judged on the paper's own evidence and on the sources that were opened.
- The supplementary information of [18], which holds its XPS and DFT evidence for hydrogen sites in MST, was not read.
- Benchmark sources C-010 to C-013 were not opened; checklist items relying on them are marked as unverified judgement. The inelastic-mean-free-path comparison in F-10 rests partly on recollection of the universal curve (C-012, unverified); the Sb 4d spin-orbit argument in the same block rests on Fig. 5d alone.
- Values read from plots carry the reading uncertainties stated in `00_extraction.md`; all were read from 400-dpi crops.
- The chemical-potential estimates (Group C, D-12) use a single parabolic band with assumed m* and hole densities, because the paper gives neither; they bracket the expected shift, they do not predict it.
- The priority claim (G-12) was checked by one web search, not a survey.
