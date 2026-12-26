# Review of "Electronic liquid crystals and superconductivity from doping a moiré Mott insulator"

| | |
|---|---|
| Paper | arXiv:2610.39978v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in three twisted bilayer WSe2 devices and reads it as stripe phases in a doped moiré Mott insulator: an isotropic-to-stripe transition with Fermi-surface reconstruction, a second transition to pinned insulating stripes, and a field-tuned transition from those stripes to superconductivity. The observations are substantial: a transverse voltage confined to the doped Mott region, Hall data showing small Fermi surfaces, an insulating-like non-ohmic regime, and scaling across a superconductor–insulator transition. The identification of what orders is weaker than stated. No charge period is detected, the reconstruction and resistance bump match a signature the same group has attributed to antiferromagnetic order at another twist angle, the thermodynamic character of the transitions rests on broad transport features, and the 90° lead-exchange test offered against inhomogeneity compares nearly reciprocal measurements. The single most important point: the data show anisotropic transport and a reconstructed Fermi surface, but not that translational symmetry is broken by stripes.

**In plain language.** The authors passed current through atom-thin crystals and found that at some settings electricity flows differently in different directions. They interpret this as electrons lining up in stripes, next to a superconducting state. The directional effect and the nearby superconductivity are there in the data; the stripes themselves are not directly seen, and other explanations have not been ruled out.

## 2. What the paper establishes

- A superconducting region and small-Fermi-surface behaviour around ν = 1, with Hall density counted from the Mott filling (A-01 to A-04), in line with earlier tWSe2 work.
- A transverse resistance that appears in the doped Mott region and hardly outside it, in three devices (B-01, B-02), with a two-terminal anisotropy on one line cut and none on two control cuts (B-05).
- A temperature scale below which ρ∥, the Hall signal and the anisotropy ratio change, weakly in the ratio at 33 mV/nm (C-01).
- A change of Fermi surface at the temperature scale read from the Hall coefficient (C-05), a dome in that scale against field (C-04), and anisotropy that grows toward the Mott insulator (C-08).
- An upturn of ρ∥ below about 0.3 K (D-01) with current-suppressible resistance and negative dV/dI (D-03).
- A two-branch scaling collapse with an exponent of order one (E-02, E-03), a Fermi-liquid regime (E-04) and near-linear resistivity at the critical field (E-06).

Methods done well: dual, contact and split gates; filtered dilution-refrigerator wiring; field symmetrization of the transverse signal; the maps of two electrode pairs, shown even though they disagree; control line cuts with two-terminal resistances; three devices.

## 3. Main problems

No finding is Critical.

### 3.2 Major

#### I-1: The anisotropy tests do not separate stripes from non-uniform current flow (B-04, B-06)

Exchanging current and voltage pairs leaves a four-terminal resistance unchanged (at reversed field) for any linear conductor [C-001]. As drawn in ED 3, configuration b is the reciprocal of a measurement that differs from configuration a only in where the current enters. Correlated values are therefore expected for uniform stripes, for misaligned probes and for many inhomogeneous conductors, so ED 3 does little to test against inhomogeneity (B-04). The pairs are not exact partners, and the peaks differ, about 6.0 and 10.6 kΩ (B-03); that may reflect the injection point, which would itself indicate non-uniform current, or nonlinearity, since the peaks lie in the non-ohmic regime. The two-terminal control (B-06) excludes a geometric asymmetry but samples fillings far from the doped Mott region. To resolve: angle-resolved transport in a square or circular geometry, in the linear regime.

![Transverse resistivity against E for the two configurations](figures/ed3c.png)

*Compare the two peak heights (about 6 and 11 kΩ). From Extended Data Fig. 3c of Zhang et al., arXiv:2610.39978v2; cropped.*

#### I-2: Translational symmetry breaking, and so a stripe, is inferred and not shown (C-06, C-07, F-03)

The step from anisotropy to stripe rests on the Hall change. A nematic state is excluded by assertion (C-06). The published study of 4.6° tWSe2 by the same group reports a ρ∥ peak and a Hall-density jump and attributes them to antiferromagnetic order in the doped insulator [C-004]; the paper does not discuss magnetic order as the source here. Antiferromagnetic order with a strain-pinned or domain-imbalanced anisotropy would give similar transport (C-07). The stripe identity of the insulating side of the superconducting transition inherits this (F-03). This is a candidate explanation, not a demonstrated one: the twist angles differ. To resolve: detect the charge period, or measure magnetic susceptibility across T_S on this device.

#### I-3: The T_S transition is not shown to be thermodynamic (C-02)

The evidence is broad transport features; no thermodynamic quantity, sharp singularity or critical analysis is given, and a crossover would produce the same curves. To resolve: a thermodynamic or local probe, or elastoresistance, across T_S.

#### I-4: The insulating state is not shown to be a pinned stripe (D-02, D-05)

The upturn and non-ohmic transport are real. Electron overheating gives S-shaped current–voltage curves in insulators with steep R(T) [C-003], and the paper neither estimates nor tests it. An order-of-magnitude calculation here (ideal Wiedemann–Franz cooling; see D-05 for assumptions) gives electron temperatures of order 30–100 mK at the threshold voltages, which neither establishes nor excludes heating. No narrow-band noise, ac interference or length dependence is shown, and device 3 shows no visible turn-back. To resolve: noise spectra or Shapiro-type steps.

#### I-5: Self-similarity does not by itself show an intimate relation between the orders (E-07)

Mirrored two-branch scaling is what a single continuous superconductor–insulator transition gives; it was seen at ν = 1 at 3.65° without a stripe identification [C-005]. Comparable temperature scales can follow from common energy scales. To resolve: find a trace of one order inside the other phase.

#### I-6: Generality and reproducibility are stated more widely than shown (F-01, F-02)

Devices 2 and 3 reproduce the transverse signal and low-temperature non-ohmic transport, but no Hall data or T_S analysis is shown for them, and device 3 has no superconductivity at the filling shown. Three devices of one material between 3.4° and 4.0° do not establish a "generic" or "universal" phase of doped moiré Mott insulators.

## 4. Minor and cosmetic points

- B-07: thermal-cycling insensitivity is stated without data. B-08 (strain pinning) rests on it.
- C-03: T_S points stop near 6 K and 14.5% doping, short of the stated 8 K and 18%.
- B-03: |ρ⊥| is comparable, within a factor of about two, not "nearly unchanged" under rotation.
- C-09: the T_S criteria agree only to about 0.5 K, and the anisotropy onset is poorly defined at 33 mV/nm.
- D-04: hysteresis is inferred from integrated curves, not measured.
- D-06: the stripe-insulator filling range is 0.92–0.98 in the text and about 0.90–0.965 in ED 6b.
- E-01: T_C and T_S′ are not followed to zero.
- E-03: zν has no uncertainty.
- E-05: T* is followed only to about 0.3 K.
- E-08: the fluctuation mechanism is offered without evidence.
- Fig. 2d is cited for the insulating upturn where Fig. 2g is meant; unit slips in Fig. 4, ED 4 and ED 5 labels; no data availability statement; the author list of Ref. 21 is garbled.
- The single-band mapping is stated to hold for θ ≳ 4.0°, while the main device is 3.9°; a sentence on this would help.

## 6. References

Refs. 19, 17, 15, 55, 12, 51 and 33 support the uses made of them. Ref. 50 supports the strain statement in part (nematic theory in another system). Ref. 56 supports inhomogeneity as a source of transverse resistance; the statement about no correlation under rotation is the paper's own. Ref. 53 (density-wave review) could not be opened. Ref. 19 also bears on C-06 and C-07; Ref. 21, a theory preprint, finds a stripe spin-density wave among candidate states at other angles and zero field. Preprint versions were read for Refs. 17, 15, 55, 56, 12, 50, 51 and 33. Bibliographic records checked by identifier matched apart from a reissue date (Ref. 52) and the preprint form used for Ref. 56; Ref. 30 was not checked.

## 7. Methods

Transverse-resistance anisotropy: symmetrization is sound; geometry offset not removed, no angular analysis. Controls: useful against geometric asymmetry, not against local disorder in the relevant regime. Hall: sound, but silent on the ordering. Nonlinear transport: no heating or density-wave-specific test. Temperature scales and scaling: criteria mostly stated, no uncertainties. Replication: three devices, but the key transition analysis on one. No data or code statement.

## 8. What would settle the open questions

The first two would resolve the central issues (there is no Critical finding).

1. A direct probe of the charge period, or of magnetic order, across T_S (I-2).
2. Angle-resolved transport in a square or circular geometry, shown linear in current (I-1).
3. Narrow-band noise or ac interference, and pulsed against dc I–V (I-4).
4. A thermodynamic probe or elastoresistance across T_S and T_S′ (I-3).
5. Hall and anisotropy temperature dependence for devices 2 and 3 (I-6).
6. Anisotropy or pair-density signatures inside the superconducting phase (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: transverse response confined to the doped Mott region | established |
| C-01: ρ∥ bump and joint onset at T_S | established |
| C-02: thermodynamic isotropic-to-stripe transition | established in part |
| C-05: Fermi-surface reconstruction | established |
| C-07: stripe phase with translational symmetry breaking | established in part |
| D-01: insulating upturn below T_S′ | established |
| D-02: thermodynamic transition to pinned insulating stripes | established in part |
| D-05: sliding density-wave transport | established in part |
| E-07: self-similarity shows intimate relation | established in part |
| F-01: results reproducible in other devices | established in part |
| F-02: generic stripe phases | established in part |
| F-03: stripe-to-superconductor transition | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | superconducting region | 1 | Supported | none | High |
| A-02 | enhanced Hall response in the doped region | 1 | Supported | none | High |
| A-03 | Hall density counted from ν = 1 | 1 | Supported | none | Medium |
| A-04 | Mott gap survives doping | 2 | Supported | none | Medium |
| B-01 | anisotropic response confined to the doped region | 2 | Supported | none | High |
| B-02 | sign of ρ⊥ reverses between the two configurations | 1 | Supported | none | High |
| B-03 | magnitude under rotation | 1 | Contradicted | Minor | High |
| B-04 | the 90° test as evidence against inhomogeneity | 2 | Contradicted | Major | Medium |
| B-05 | two-terminal anisotropy only on line cut 1 | 2 | Supported | none | Medium |
| B-06 | two-terminal control against inhomogeneity | 2 | Partially Supported | Major | Medium |
| B-07 | thermal cycling | 1 | Unsupported | Minor | High |
| B-08 | strain sets the stripe direction | 1 | Unsupported | Minor | Medium |
| C-01 | ρ∥ bump and onset of anisotropy and Hall signal at T_S | 2 | Supported | none | Medium |
| C-02 | thermodynamic isotropic-to-stripe transition | 3 | Partially Supported | Major | Medium |
| C-03 | T_S from the Mott scale down to 18% doping | 2 | Partially Supported | Minor | High |
| C-04 | dome in E | 1 | Supported | none | High |
| C-05 | Fermi-surface reconstruction at T_S | 2 | Supported | none | Medium |
| C-06 | Hall change excludes a purely nematic state | 2 | Unsupported | Major | Medium |
| C-07 | stripe phase with broken translational symmetry | 3 | Partially Supported | Major | Medium |
| C-08 | link to the Mott insulator | 2 | Supported | none | Medium |
| C-09 | three definitions of T_S agree | 1 | Partially Supported | Minor | Medium |
| D-01 | insulating upturn below T_S′ | 2 | Supported | none | High |
| D-02 | thermodynamic transition to pinned insulating stripes | 3 | Partially Supported | Major | Medium |
| D-03 | current suppresses the resistance and gives negative dV/dI | 2 | Supported | none | High |
| D-04 | threshold, S shape and hysteresis | 2 | Partially Supported | Minor | High |
| D-05 | sliding density wave | 3 | Partially Supported | Major | Medium |
| D-06 | filling range of the insulating stripe | 1 | Partially Supported | Minor | Medium |
| E-01 | continuity of the transition | 3 | Partially Supported | Minor | Medium |
| E-02 | two-branch scaling collapse | 2 | Supported | none | Medium |
| E-03 | exponent zν ≈ 1 | 2 | Supported | none | Medium |
| E-04 | Fermi-liquid regime | 1 | Supported | none | Medium |
| E-05 | T* vanishes and T_C/T* rises | 2 | Partially Supported | Minor | High |
| E-06 | T-linear resistivity near E_C | 2 | Supported | none | Medium |
| E-07 | self-similarity and the relation between the orders | 3 | Partially Supported | Major | Medium |
| E-08 | transverse-fluctuation mechanism | 2 | Unsupported | Minor | Medium |
| F-01 | reproducibility in other devices | 2 | Partially Supported | Major | High |
| F-02 | generic stripe phases in a doped moiré Mott insulator | 3 | Partially Supported | Major | Medium |
| F-03 | stripe-to-superconductor quantum phase transition | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Texier & Montambaux, arXiv:1506.08224 | full_text | confirmed |
| C-002 | Sengupta et al., arXiv:2407.16662 | full_text | confirmed |
| C-003 | Altshuler et al., arXiv:0810.4312 | full_text | confirmed |
| C-004 | Xia et al., Nature 650, 585 (2026) | full_text | confirmed |
| C-005 | Xia et al., Nature 637, 833 (2025), read as arXiv:2405.14784v1 | full_text | confirmed |
| C-006 | Wietek et al. (2022), read as arXiv:2204.04229v2 | full_text | confirmed |
| C-007 | Walmsley & Fisher (2017), read as arXiv:1610.03122v1 | full_text | confirmed |
| C-008 | Jin et al. (2021), read as arXiv:2007.12068v2 | full_text | confirmed |
| C-009 | Fernandes & Venderbos (2020), read as arXiv:1911.11367v1 | full_text | corrected |
| C-010 | Taillefer (2009), read as arXiv:0901.2313v1 | full_text | confirmed |
| C-011 | Cao et al. (2021), read as arXiv:2004.04148v1 | full_text | confirmed |
| C-012 | Grüner, Rev. Mod. Phys. 60, 1129 (1988) | metadata | unverified |
| C-013 | Jmukhadze et al., arXiv:2601.20836 | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. 53 and Ref. 54 were not read; Refs. 5 and 7 were not opened.
- Several sources were read only as preprints (listed in section 6).
- No raw data are available; values were read from figures, with the uncertainties stated.
- The reciprocity argument relies on the lead configurations as drawn in the ED 3 insets; the two are nearly, not exactly, reciprocal.
- The sources were read in the passages relevant to each use, located by search, not cover to cover.
- The heating numbers are an order-of-magnitude calculation, not a model of the device.
- The dimensions of the channel and the contact map are not given.
