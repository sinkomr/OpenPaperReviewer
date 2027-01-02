# Review of "Tailoring Emergent Magnetic Moment in La0.7Sr0.3MnO3-Bi2Te3 Heterostructures via Interfacial Reconstructions"

| | |
|---|---|
| Paper | arXiv:2603.19433, v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Bi2Te3 grown on (111) La0.7Sr0.3MnO3 forms an interfacial region which, with or without a Te seed layer, produces self-crossing hysteresis loops that the authors attribute to exchange coupling with an emergent Mn-based phase. The structural comparison between the two growths largely stands: the direct interface is broader in the neutron fits than the seeded one. The magnetic headline does not yet stand. The self-crossing loops are measured against the nominal field of a superconducting magnet with no remanence check, and trapped flux can produce a loop of this sign, size and temperature dependence. The neutron model sequence also does not show that a magnetic interfacial phase is required.

**In plain language.** The authors stacked a magnetic oxide and a topological insulator and saw an unusual magnetization curve. A known quirk of the magnets used to make such measurements can create the same curve, and the paper does not test for it. Until it does, the unusual curve and the explanation built on it are unproven. The finding that a tellurium seed layer gives a cleaner interface is better supported.

## 2. What the paper establishes

- LSMO grows strained on (111) SrTiO3 without visible relaxation (A-01, A-02), and the Bi2Te3 is about 20 nm thick (A-04, B-09).
- The seed-layer sample has a sharper LSMO/Bi2Te3 boundary than the direct-growth one in the neutron fits (B-04), and a larger LSMO magnetization at 300 K (B-07).
- The recorded loops: self-crossing at 300 K for the thick samples, none at 110 K, crossing at 110 K for the thin-LSMO sample, ordinary for the bare film (D-07, D-08, D-10).
- The Mn spectrum of the heterostructure differs from that of the bare film (C-03), and the reference spectrum is as expected (C-02).
- The Te dichroism is rightly called inconclusive, with field reversal shown (C-06).
- The SI shows the neutron model sequence with χ² values, which lets a reader test the modelling.

## 3. Main problems

### 3.1 Critical

#### I-1: The self-crossing loops may come from the magnet (D-01, D-04, D-13, E-06)

The loops (Fig. 5a) have an inverted centre with switching fields of about 5–10 Oe and are plotted against set field after sweeps to ±0.5 T. Superconducting magnets retain trapped flux opposing the last strong field, which gives an apparent clockwise loop in soft ferromagnets; offsets up to 30 Oe are reported for a 7 T MPMS, and several Oe after ±5 kOe sweeps on a 5 T MPMS [C-001]; the 300 K thick-sample loops come from a PPMS, so this is an analogy between superconducting magnets. The crossing disappears at 110 K, where the coercive field (about 40 and 20 Oe) exceeds the offset expected after such a sweep. This is an alternative that is not excluded, not a demonstration that the loops are artifacts: genuine inverted loops exist [C-004] [C-005] [C-006], and the bare LSMO loop at 110 K, on the MPMS, is ordinary while the thin-LSMO heterostructure there is inverted. That control is the authors' best reply; it would fail only if the bare film's true coercivity were well above that of the covered film, which is not tested, and it does not bear directly on the PPMS loops. The paper's four counter-arguments do not settle it; in particular a ±0.5 T range (5 kOe) does not make remanence negligible (D-13), and the seed sample, measured the same way, is not independent evidence (D-04). A Pd reference run with the same field sequence, or a repeat on a magnet with a field sensor, would decide it.

#### I-2: Exchange coupling as the origin is not shown (E-01, E-02)

Fig. 6 is a schematic. Its inverted component has the larger saturation magnetization, yet Table I puts only about 15 % of the areal moment in the interface layer (8.7 against 50 for LSMO, in 10⁻⁴ nm⁻² × nm, 300 K). The seed sample has no interfacial layer and shows the same loop. PNR at 0.7 T reports parallel moments and says nothing about antiferromagnetic coupling near zero field. The thickness argument (E-02) rests on one sample on a different instrument.

#### I-3: The neutron data do not establish a secondary magnetic phase (B-02, B-05, B-06)

In the SI, a nonmagnetic interface (Model 3, χ² = 2.01) fits better than the same stack with a magnetic one (Model 4, 2.27) and than magnetic interface plus dead layer (Model 5, 2.04). The statement that zero-moment alternatives fit worse (B-06) holds only against final models that add further layers, not like for like. Because Model 4, as described, contains Model 3, its higher χ² also indicates unconverged fits. Table I's small uncertainties on the interface ρM hold within the chosen model and do not answer this. The best model (1.69) adds further layers and has no zero-moment counterpart, and the SI says BT is nonmagnetic in it while Table I is not. The enhanced interface magnetization (B-05) inherits these problems. Matched, converged fits with posteriors would resolve this [C-014].

### 3.2 Major

#### I-4: Interfacial layer and moment beyond LSMO are narrower than stated (B-01, B-03, B-08, E-03)

A broad graded boundary is supported; a distinct layer is not, with roughness (9 nm) comparable to thickness (10 nm) and both at the edge of the stated fit ranges. For the seed sample the only moment outside LSMO is in Bi2Te3, 0.16 ± 0.18 ×10⁻⁴ nm⁻² at 300 K, so "in both cases" and persistence into BT are not shown, and neither is the argument that reconstruction rather than sharpness governs coupling.

#### I-5: Mn spectroscopy cannot place the signal at the buried interface (C-04, C-05)

TEY probes a few nm [C-002] [C-009]; Table I puts about 20–30 nm above the interface layer. The interface is the topmost Mn layer, so whatever escapes is weighted towards it; but either a very weak signal is being measured, the Mn seen is closer to the surface than the model allows, or the measured piece differs from the PNR stack, and the paper does not say which. The spectra support some altered Mn, not its location or its magnetism.

#### I-6: Seed-layer enhancement and control of magnetism (D-03, E-05)

The seed sample's higher saturation (1.85 against 1.34 µB/Mn) is a 300 K result; at 110 K and 2 K it is equal or lower (SI Figs. 2, 3). A Curie temperature difference between two single growths could explain this. The conclusion of control through reconstruction holds only as: the two recipes give different interface profiles and 300 K moments.

#### I-7: Controls and reproducibility across instruments (D-11, D-12)

The bare-LSMO control is one film at 110 K, where the thick heterostructures do not cross either, and inverted loops have been reported in a bare LSMO film [C-004]. No sample is shown on both magnetometers.

#### I-8: Loop shifts (D-05, D-06)

Shifts of −1.7 and −1.9 Oe are below the unmeasured field offset and the spacing of field points, with no uncertainty; no shift value is given at 110 K.

## 4. Minor and cosmetic points

- HRXRD thicknesses carry no uncertainty and differ from PNR by about 6 nm in both samples (A-03).
- Text χ² 1.93 against SI 1.69 (B-10).
- Saturation magnetizations lack uncertainty and normalization; PNR implies about 20–35 % more (D-02).
- The thin-LSMO loops go to 10 K, not 2 K (D-09).
- Mn dichroism at 0.7 T shows a net moment; temperature unstated (C-01).
- The 1.6 % Te estimate has no calculation (C-08).
- Bulk forms of the listed candidate phases give no net moment at 300 K (E-04).
- The Te spectrum cannot rank the mechanisms; the better support for "proximity is not dominant" is the small fitted BT moment at 300 K (C-07).
- The QAHE record statement rests on a 2019 paper (F-01).
- From the methods topics: "fixed zero ρN" should read ρM; blank uncertainties in Table I; seed sublayer labels appear exchanged; SI caption calls a sample "S4"; refs. 20 and 33 are duplicates.

## 6. References

Refs. 24 (in part), 40 and 49 support their use. Refs. 42, 43, 44, 46 concern inverted loops from coupling or competing anisotropy; they support that such loops can be intrinsic, not that instrument artifacts are excluded here. Ref. 47 supports only low-temperature order in doped MnO2. Refs. 41, 45, 48, 50 could not be judged; by title, ref. 45 concerns silicon and flexoelectricity. Most were read as abstracts.

## 7. Methods

- Magnetometry: temperature series shown; no field calibration for a feature of a few Oe.
- PNR: stepwise models shown; final bounds missing, convergence doubtful, SI and Table I differ.
- XAS/XMCD: careful Te handling; Mn depth sensitivity not addressed.
- Cross-technique numbers (moment, thickness) differ and are not discussed.
- One sample per condition, no M(T), no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Repeat the 300 K loops with the field measured at the sample (Pd standard under the same sequence, or an electromagnet with a Hall probe), with the bare LSMO film at 300 K in the same session.
2. Refit PNR with interface and BT magnetization fixed to zero and free, same layers and bounds, converged, with posteriors.
3. STEM-EELS on both stacks for interface width and Mn position and valence.
4. M(T) for all films and a second growth of each recipe.
5. State which piece was used for XAS and at what temperature; add Te transport or thin-BT XMCD.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: interfacial layer in direct growth | established in part |
| B-02: secondary magnetic phase coupled to LSMO | not established |
| B-03: moment beyond LSMO in both modes | established in part |
| B-04: seed layer sharpens interface | established |
| D-01: self-crossing loops with reversal at 300 K | not established |
| D-03: seed layer enhances saturation | established in part |
| D-04: anomaly preserved with seed layer | not established |
| C-04: phase originates from Mn reconstruction | established in part |
| E-01: exchange coupling gives the loops | not established |
| E-05: control through reconstruction | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LSMO in tensile strain | 1 | Supported | — | High |
| A-02 | No relaxation | 1 | Supported | — | Medium |
| A-03 | LSMO thickness from HRXRD | 1 | Partially Supported | Minor | Medium |
| A-04 | BT thickness | 1 | Supported | — | High |
| B-01 | Interfacial layer in direct growth | 2 | Partially Supported | Major | Medium |
| B-02 | Secondary magnetic phase from PNR | 2 | Unsupported | Critical | Medium |
| B-03 | Moment beyond LSMO in both modes | 2 | Partially Supported | Major | Medium |
| B-04 | Seed layer sharpens the interface | 2 | Supported | — | Medium |
| B-05 | Interface magnetization exceeds LSMO | 2 | Unsupported | Major | Medium |
| B-06 | Alternative models were worse | 2 | Unsupported | Major | High |
| B-07 | Seed sample magnetization higher | 1 | Supported | — | Medium |
| B-08 | Moment persists into BT (seed) | 3 | Unsupported | Major | High |
| B-09 | BT totals match HRXRD | 1 | Supported | — | High |
| B-10 | Best-fit quality and thickness | 1 | Partially Supported | Minor | High |
| C-01 | Mn dichroism and FM order | 1 | Partially Supported | Minor | High |
| C-02 | Reference LSMO valence | 1 | Supported | — | Medium |
| C-03 | XAS differs from bare film | 1 | Supported | — | High |
| C-04 | XAS ties the phase to Mn reconstruction | 2 | Partially Supported | Major | Medium |
| C-05 | Mn diffused into the interlayer | 2 | Unsupported | Major | Medium |
| C-06 | Te XMCD inconclusive | 1 | Supported | — | High |
| C-07 | Proximity not dominant | 2 | Partially Supported | Minor | Medium |
| C-08 | Calculated Te dichroism | 1 | Unsupported | Minor | High |
| D-01 | Self-crossing loops at room temperature | 3 | Unsupported | Critical | Medium |
| D-02 | Saturation magnetization values | 1 | Partially Supported | Minor | Medium |
| D-03 | Seed layer enhances saturation | 2 | Partially Supported | Major | High |
| D-04 | Anomaly preserved with seed layer | 3 | Unsupported | Critical | Medium |
| D-05 | Horizontal loop shifts | 2 | Unsupported | Major | High |
| D-06 | Coupling persists at 110 K | 2 | Unsupported | Major | High |
| D-07 | No crossing at 110 K | 1 | Supported | — | High |
| D-08 | Thin-LSMO sample crosses at 110 K | 2 | Supported | — | High |
| D-09 | Persistence down to 2 K | 2 | Unsupported | Minor | High |
| D-10 | Bare LSMO is conventional | 1 | Supported | — | Medium |
| D-11 | Anomaly only in heterostructures | 2 | Partially Supported | Major | High |
| D-12 | Reproduced across platforms | 2 | Unsupported | Major | High |
| D-13 | Field range limits remanence | 2 | Unsupported | Major | Medium |
| E-01 | Exchange coupling gives the loops | 3 | Unsupported | Critical | High |
| E-02 | Thickness dependence explains temperature trend | 2 | Unsupported | Major | Medium |
| E-03 | Reconstruction governs coupling | 2 | Unsupported | Major | Medium |
| E-04 | Candidate Mn phases | 2 | Partially Supported | Minor | Medium |
| E-05 | Engineering handle demonstrated | 2 | Partially Supported | Major | Medium |
| E-06 | Intrinsic origin | 3 | Unsupported | Major | Medium |
| E-07 | Reported in dual-FM systems | 1 | Supported | — | Medium |
| F-01 | Highest QAHE temperature | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Sawicki, W. Stefanowicz, A. Ney, Sensitive SQUID magnetometry for studying nano-magnetism, Semicond. Sci. Technol. 26, 064006 (2011) | full_text | confirmed |
| C-002 | A. Ruosi et al., Electron sampling depth and saturation effects in perovskite films investigated by soft x-ray absorption spectroscopy, arXiv (2013) | full_text | confirmed |
| C-003 | M. Buchner et al., Tutorial: Basic principles, limits of detection, and pitfalls of highly sensitive SQUID magnetometry for nanomagnetism and spintronics, J. Appl. Phys. 124, 161101 (2018) | abstract | confirmed |
| C-004 | P. Ghising, B. Samantaray, Z. Hossain, Spin inhomogeneities at the interface and inverted hysteresis loop in La0.7Sr0.3MnO3/SrTiO3, Phys. Rev. B 101, 024408 (2020) | abstract | confirmed |
| C-005 | G. Wei et al., Universal inverted hysteresis induced by interfacial noncollinearity, Phys. Rev. B 113, 104424 (2026) | abstract | confirmed |
| C-006 | M. J. O'Shea, A.-L. Al-Sharif, Inverted hysteresis in magnetic systems with interface exchange, J. Appl. Phys. 75, 6673 (1994) | abstract | confirmed |
| C-007 | M. Valvidares et al., Inverted hysteresis loops in magnetically coupled bilayers with uniaxial competing anisotropies, Phys. Rev. B 64, 134423 (2001) | abstract | confirmed |
| C-008 | R. Watanabe et al., Quantum anomalous Hall effect driven by magnetic proximity coupling in all-telluride based heterostructure, Appl. Phys. Lett. 115, 102403 (2019) | full_text | confirmed |
| C-009 | J. J. Kavich et al., Nanoscale suppression of magnetization at atomically assembled manganite interfaces: XMCD and XRMS measurements, Phys. Rev. B 76, 014410 (2007) | full_text | confirmed |
| C-010 | I. Hallsteinsen et al., Concurrent magnetic and structural reconstructions at the interface of (111)-oriented La0.7Sr0.3MnO3/LaFeO3, Phys. Rev. B 94, 201115 (2016) | abstract | confirmed |
| C-011 | L.-T. Tseng et al., Magnetic properties in α-MnO2 doped with alkaline elements, Sci. Rep. 5, 9094 (2015) | abstract | confirmed |
| C-012 | M. C. Kemei et al., Structural change and phase coexistence upon magnetic ordering in the magnetodielectric spinel Mn3O4, arXiv (2014) | abstract | confirmed |
| C-013 | R. D. Gonzalez Betancourt et al., Anisotropic magnetoresistance in altermagnetic MnTe, npj Spintronics 2, 45 (2024) | abstract | confirmed |
| C-015 | Y.-P. Zhu et al., Observation of plaid-like spin splitting in a noncoplanar antiferromagnet, arXiv (2023) | abstract | confirmed |
| C-014 | A. R. McCluskey et al., Advice on describing Bayesian analysis of neutron and X-ray reflectometry, arXiv (2022) | full_text | confirmed |
| C-016 | A. Vazquez-Olmos et al., One-step synthesis of Mn3O4 nanoparticles: Structural and magnetic study, J. Colloid Interface Sci. 291, 175 (2005) | metadata | unverified |
| C-017 | R. G. Bhardwaj et al., Canted magnetism and topological spin texture induced in silicon from flexoelectronic proximity effect, J. Magn. Magn. Mater. 618, 172886 (2025) | metadata | unverified |
| C-018 | W. Chen et al., Electronic structure and magnetism of MTe2 (M = Ti, V, Cr, Mn, Fe, Co and Ni) monolayers, J. Magn. Magn. Mater. 508, 166878 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data, model files or instrument logs; the remanence explanation is untested and rests on the literature and the loop shapes.
- Values read from figures carry the stated reading uncertainties.
- Refs. 41, 42, 43, 44, 46, 47, 49 read as abstracts only; 45, 48, 50 as metadata only. Refs. 40 and 24 read as arXiv versions. Buchner et al. abstract only.
- Background references were not checked.
- The TEY attenuation estimate uses sampling depths measured in other oxides, not in Bi2Te3; a factor of two in depth would not change the conclusion that the buried signal is strongly suppressed.
