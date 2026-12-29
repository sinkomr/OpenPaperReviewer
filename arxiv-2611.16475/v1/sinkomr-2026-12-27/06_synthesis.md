# Review of "Ferroelectric control of exciton photoluminescence in rhombohedrally stacked bilayer WSe2"

| | |
|---|---|
| Paper | arXiv:2611.16475v1 |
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

The paper reports gated photoluminescence (PL) and Raman measurements on one R-stacked WSe2 bilayer device at 5 K. Its central observations hold: hysteretic switching, a four-stage Stark sequence of the momentum-indirect exciton, history-dependent hybridization of the lower intralayer exciton, and hysteretic Raman amplitudes. No finding is Critical. The Major findings concern two statements beyond the data. The mechanism given for the Raman modulation (a shift of the excitonic resonance) is not measured. The statement that WSe2 has a much smaller coercive field than MoS2, with its low-threshold implication, is contradicted as a material property by cited sources.

**In plain language.** Two atom-thick layers were stacked so that sliding one over the other flips a built-in electric voltage. The authors watch the flip through the light the material emits, and this part is convincing. They go too far in saying why the scattered-light signal changes, and in saying this material flips more easily than a related one.

## 2. What the paper establishes

- Forward and backward field sweeps on one spot show abrupt, history-dependent jumps, and training maps show domains in one region growing and receding (A-07, B-01, B-04).
- The indirect-exciton energy shows three Stark-slope sign changes per sweep: two smooth turns near ±0.09 V/nm and a switching jump. The jump size agrees with the fitted dipole (B-02, B-03, C-01, C-02, F-05).
- The built-in potential, about 59 mV in the paper's field convention, agrees with transport, Kelvin-probe and calculated values within about 10% (C-03, C-04).
- The lower intralayer exciton shows dispersive shifts that mirror with polarization and follow a two-level model with a slope of one interlayer spacing. The reviewer's evaluation of Eq. (1) with the quoted BA values reproduces Fig. 4c (D-01, D-03, D-04, D-06, D-07, D-09).
- Raman amplitudes of three modes are hysteretic, jump at the PL switching fields and fall on one curve against the polarization-signed field (E-01, E-04, E-05, E-07).

Done well: sweeping along the neutrality line in both directions, tracking several replicas, stating the excluded data window, and reading the same switching by PL and Raman.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Raman mechanism is stated but not measured (E-06)

The paper says switching shifts the excitonic resonance and so produces the hysteresis. The data are amplitudes at one excitation wavelength, 532 nm. No C-exciton reflectance or excitation profile is shown against field. Ref. 52 supports resonance with the C exciton but has no field dependence [C-011]. A change of oscillator strength, linewidth, layer character or electron-phonon matrix element would look the same. The collapse in Fig. 5f does not help: with Eeff = Ein + sEex, mirror-related points coincide for any Ein (E-04). The correlation with polarization stands; the mechanism is a hypothesis. Resolve with reflectance or a Raman excitation profile against field in both states.

#### I-2: The coercive-field advantage of WSe2 is not a material property on this evidence (F-03, F-04)

The WSe2 value (about 0.03 V/nm) comes from one spot of one device. The cited MoS2 study reports -0.068 V/nm in one device but -0.21 V/nm in another, and says the switching field is not intrinsic [C-005]. The cited study of R-stacked bilayers reports about 0.30 V/nm for one WSe2 device (gate voltage over BN thickness, not necessarily the paper's convention) and small, multistep coercive fields in its other devices, which it attributes to pre-existing domain walls [C-001]. The paper asks what controls the coercive field and its variability (p. 10) but keeps the material comparison. The low-threshold implication therefore is not established. What holds: this device switched at a lower field than one MoS2 device. Resolve with coercive-field distributions over several devices in one field convention.

## 4. Minor and cosmetic points

- A-05: the text gives a ~11 meV AB-BA splitting. Fig. 2d shows about 8.6 meV (9.0, 8.2, 8.6 meV for three peak pairs), which matches 2μ|Eex|.

![Fig. 2d spectra of the two stackings](figures/fig2d_splitting.png)

*Peak offsets between blue and orange are about 9 meV. From Fig. 2d of Zhong et al., arXiv:2611.16475v1; cropped to the Region 3 panel and resized.*

- D-10: the KK interlayer exciton is said to lie between XL and XH at band alignment. Extrapolating the paper's own fit to where the two interlayer excitons would be equal (about 0.08-0.10 V/nm) puts it 33-48 meV above XL, hence above XH.
- D-11: by the same fit IXμ− reaches XH near 0.05 V/nm (0.046-0.064), not at 0.09 V/nm. This is a calculation; that this crossing causes the XH anomalies is a hypothesis to test.
- D-02: only XL is tracked; no doublet or interlayer emission is resolved, so "avoided crossing" rests on the model.
- D-05, D-08, D-12: AB fit not shown; origin of the weak coupling and of its weakness at high field not tested.
- C-05: the agreement of eps_os with the potential is a geometric identity of the linear mirror-symmetric model, not an independent check.
- A-06, A-08: screening in Regions 1 and 4, and stability of domains during mapping, are asserted without a test.
- A-03, B-06, E-03, E-09: rest on the unsupplied supplement.
- E-02, E-08: the shear mode is not shown against field, and the out-of-plane A1g mode modulates much less than BM and B2g.
- F-02: ref. 31 does not show that MoSe2 fails to switch because its coercive field is large [C-003].
- Without verdict effect: Ein, μ, delta-eps and eps_os lack uncertainties. Ref. 39 reports 0.102 V/nm and 66.3 mV for R-stacked WSe2, and hybridization in that material [C-007]; a direct comparison would help the reader.

## 6. References

Eleven references were read, all as arXiv versions. Refs. 6, 33, 37, 39, 44, 46, 47 and 52 support their use [C-001, C-004, C-006 to C-011]. Refs. 31 and 34 support their use in part [C-003, C-005]: neither carries the generalization attached to it. Ref. 7 gives the domain-period relation used here [C-002]. Other references were not read.

## 7. Methods

- **Field-dependent PL.** Sound design; the gate-to-field conversion is in the unsupplied Methods, so absolute fields and dipoles could not be checked.
- **Sample.** 0.5° is measured on the monolayer regions; a uniform 0.5° would give domains of order 38 nm [C-002], so the measured area is presumably closer to zero (inference).
- **Hybridization.** Good model agreement; a single-peak analysis without the second branch.
- **Raman.** Clear hysteresis; no excitation dependence.
- **Replication and data.** Main-text results are from one device; no repository or code.

## 8. What would settle the open questions

1. Reflectance or Raman excitation profile of the C exciton against field in both states (I-1).
2. Coercive-field statistics over spots, devices and cycles (I-2; includes Section S8).
3. The Eex conversion formula and an error budget for Ein and μ.
4. Reflectance or two-peak fits through the XL and XH crossings, with a fitted level diagram.
5. Direct domain imaging of the device.

There are no Critical findings; items 1 and 2 would resolve the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Hysteretic switching in PL | established |
| B-02: Four-stage Stark sequence | established |
| C-06: Quantification of electronic structure | established |
| D-01: KK branch selection and hybridization | established |
| E-05: Raman readout correlated with polarization | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Near-zero twist, micron domains | 1 | Supported |  | Medium |
| A-02 | 0.5 degree offset | 1 | Supported |  | Medium |
| A-03 | Peak energies against prior reports | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Two intralayer A excitons | 1 | Supported |  | High |
| A-05 | Size of the AB-BA splitting | 1 | Contradicted | Minor | High |
| A-06 | Why Regions 1 and 4 do not switch | 2 | Unsupported | Minor | Medium |
| A-07 | Progressive domain growth | 2 | Supported |  | High |
| A-08 | Domains stable during mapping | 1 | Unsupported | Minor | Medium |
| B-01 | Hysteretic switching in PL | 2 | Supported |  | High |
| B-02 | Four-stage Stark sequence | 2 | Supported |  | High |
| B-03 | Three slope sign changes | 1 | Supported |  | High |
| B-04 | Coercive fields | 1 | Supported |  | High |
| B-05 | Two domains in the spot | 1 | Supported |  | Medium |
| B-06 | Reproduced elsewhere | 2 | Cannot Evaluate | Minor | High |
| C-01 | Mean QK dipole | 1 | Supported |  | Medium |
| C-02 | Field-dependent effective dipole | 2 | Supported |  | Medium |
| C-03 | Built-in field and potential | 2 | Supported |  | Medium |
| C-04 | Agreement with transport, KPFM, theory | 1 | Supported |  | High |
| C-05 | Valence-band offset against potential | 1 | Partially Supported | Minor | High |
| C-06 | Quantification of electronic structure | 2 | Supported |  | Medium |
| D-01 | KK branch selection and hybridization | 2 | Supported |  | High |
| D-02 | Avoided crossing observed | 2 | Partially Supported | Minor | Medium |
| D-03 | Model describes the XL energy | 1 | Supported |  | Medium |
| D-04 | BA fit parameters | 1 | Supported |  | Medium |
| D-05 | AB fit parameters | 1 | Cannot Evaluate | Minor | Medium |
| D-06 | Dipole equals layer separation | 1 | Supported |  | High |
| D-07 | Characteristic field | 1 | Supported |  | High |
| D-08 | Origin of weak coupling | 2 | Unsupported | Minor | Medium |
| D-09 | Switchable hybridization | 2 | Supported |  | High |
| D-10 | Level order at band alignment | 1 | Contradicted | Minor | Medium |
| D-11 | High-field hybridization of XH | 2 | Partially Supported | Minor | Medium |
| D-12 | Why high-field hybridization is weak | 2 | Unsupported | Minor | Medium |
| E-01 | Raman jumps match PL | 1 | Supported |  | High |
| E-02 | All modes hysteretic | 1 | Cannot Evaluate | Minor | High |
| E-03 | Frequencies and widths unchanged | 1 | Cannot Evaluate | Minor | High |
| E-04 | Collapse on effective field | 1 | Supported |  | High |
| E-05 | Raman readout correlated with polarization | 2 | Supported |  | High |
| E-06 | Resonance shift causes modulation | 2 | Unsupported | Major | High |
| E-07 | 532 nm resonant with C exciton | 1 | Supported |  | High |
| E-08 | Strongest modulation in out-of-plane modes | 1 | Partially Supported | Minor | Medium |
| E-09 | Weaker at higher temperature | 1 | Cannot Evaluate | Minor | High |
| F-01 | MoS2 slope unchanged across switching | 1 | Supported |  | High |
| F-02 | Why MoSe2 did not switch | 2 | Unsupported | Minor | Medium |
| F-03 | Coercive field WSe2 against MoS2 | 2 | Contradicted | Major | Medium |
| F-04 | Low-threshold operation | 2 | Unsupported | Major | Medium |
| F-05 | Field scales allow full hierarchy | 1 | Supported |  | Medium |
| F-06 | Route to non-volatile optoelectronics | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang, X. et al., Interfacial ferroelectricity in rhombohedral-stacked bilayer transition metal dichalcogenides, Nat. Nanotechnol. 17, 367 (2022) | full_text | confirmed |
| C-002 | Weston, A. et al., Interfacial ferroelectricity in marginally twisted 2D semiconductors, Nat. Nanotechnol. 17, 390 (2022) | full_text | confirmed |
| C-003 | Sung, J. et al., Broken mirror symmetry in excitonic response of reconstructed domains in twisted MoSe2/MoSe2 bilayers, Nat. Nanotechnol. 15, 750 (2020) | full_text | confirmed |
| C-004 | Liang, J. et al., Optically probing the asymmetric interlayer coupling in rhombohedral-stacked MoS2 bilayer, Phys. Rev. X 12, 041005 (2022) | full_text | confirmed |
| C-005 | Yang, D. et al., Non-volatile electrical polarization switching via domain wall release in 3R-MoS2 bilayer, Nat. Commun. 15, 1389 (2024) | full_text | confirmed |
| C-006 | Liang, J. et al., Resolving polarization switching pathways of sliding ferroelectricity in trilayer 3R-MoS2, Nat. Nanotechnol. 20, 500 (2025) | full_text | confirmed |
| C-007 | Li, Z. et al., Highly tunable band structure in ferroelectric R-stacked bilayer WSe2, Nat. Commun. 17, 2457 (2026) | full_text | confirmed |
| C-008 | Li, Z. et al., Stacking-dependent exciton multiplicity in WSe2 bilayers, Phys. Rev. B 106, 045411 (2022) | full_text | confirmed |
| C-009 | Ferreira, F. et al., Weak ferroelectric charge transfer in layer-asymmetric bilayers of 2D semiconductors, Sci. Rep. 11, 13422 (2021) | full_text | confirmed |
| C-010 | Deb, S. et al., Cumulative polarization in conductive interfacial ferroelectrics, Nature 612, 465 (2022) | full_text | confirmed |
| C-011 | McCreary, K. M. et al., Stacking-dependent optical properties in bilayer WSe2, Nanoscale 14, 147 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supporting Information (Methods, Sections S1-S6 and S8, Figures S10-S12) was not available: no arXiv ancillary files, no published version found, and the run could not ask. Claims resting only on it are Cannot Evaluate.
- All outside sources were read as arXiv preprints; published versions were not opened. F-03 rests on the preprints of refs. 6 and 34.
- Raw data are not available. Values read from plots carry the reading precision stated.
- Other references were not checked against records where the list gives no identifier.
- No person has checked this review.
