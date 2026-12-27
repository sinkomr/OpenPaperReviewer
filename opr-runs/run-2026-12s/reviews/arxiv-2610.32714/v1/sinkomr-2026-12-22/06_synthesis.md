# Review of "Nano-ARPES observation of a flat band at the M̄ point in 2.4° twisted bilayer graphene"

| | |
|---|---|
| Paper | arXiv:2610.32714v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports nano-ARPES spectra of a tear-and-stack graphene bilayer on h-BN, with a weakly dispersing feature about 2.6 eV below the valence-band maximum beyond the M̄ point, and presents it as the first flat band away from K̄ in twisted bilayer graphene at 2.4°. The feature is visible in the raw spectrum, and a rigid tight-binding model does not produce it. The main problem is that the spectra are not shown to come from a 2.4° region: the spot is not located, and the second cut through K̄ shows cones centred on one momentum where two Dirac points 0.07 Å⁻¹ apart are expected (A-04). The feature's identity as a band of the bilayer, rather than for example substrate emission, is also open (B-05), and the novelty statements are stronger than the earlier literature allows (E-01, E-02).

**In plain language.** The authors stacked two sheets of graphene with a slight twist and measured how electrons' energy depends on their motion. They see a nearly level line in the data that their calculations do not predict. It is not yet shown that the measured spot was actually twisted, or that the line comes from the graphene. Similar features in twisted graphene have been reported before.

## 2. What the paper establishes

- The stack shows a periodic pattern in conductive AFM; its spacing implies a twist of roughly 2.2–2.5° where imaged (A-02).
- Sharp, clearly split bilayer bands are resolved at K̄ (B-01), with no flat feature there (B-09). Their velocity agrees with monolayer graphene (B-08).
- A horizontal intensity ridge near 2.6 eV runs beyond M̄, visible without processing (B-03), with a width of about 0.2 eV (B-06).
- A rigid π-orbital model reproduces the main dispersions (C-01) and contains no such ridge (C-02); the reviewer rebuilt this model at 2.45° and agrees. The ridge is outside the magic-angle flat-band framework (D-01).
- Showing the raw spectrum beside the curvature image, and stating the TB parameters in full, make these points checkable.

## 3. Main problems

### 3.1 Critical

#### I-1: The spectra are not shown to come from 2.4° twisted bilayer graphene (A-04)

The twist angle rests on one c-AFM image whose position is not related to the 600 nm ARPES spot, and no spatial or constant-energy map is shown (p. 3–4). The split bands along Γ̄–K̄ (Fig. 2a) do not settle it. The reviewer's calculation with the paper's parameters gives 0.38–0.65 eV for a 2.4° bilayer, against 0.38–0.63 eV read from the figure; a reviewer calculation for an untwisted (Bernal) bilayer with published hoppings [C-004] gives 0.42–0.67 eV. Fig. S1 does separate them. At 2.4° a cut through K̄ perpendicular to Γ̄–K̄ should show two cones centred 0.07 Å⁻¹ apart, with a second apex near the top energy, as separate cones are seen in other large-angle bilayers [C-001], [C-003]. Instead both band pairs in Fig. S1 are centred on one momentum, and at the expected second-apex position the intensity is at most about 13% of the main apex. The authors could answer that both flakes were monolayers (p. 2), so the bilayer signal comes from the overlap; that does not fix the twist angle at the measured spot. The finding assumes that the "Ā–K̄–Ā" cut, which the paper does not define, is roughly perpendicular to Γ̄–K̄; the comparable intensity on both sides suggests it. Confidence is Medium. A constant-energy map showing two Dirac points at the measured spot would resolve it.

### 3.2 Major

#### I-2: The ridge is not shown to be a distinct band of the bilayer (B-05)

The curvature image is a transform of the same spectrum and has unstated parameters [C-007]. The raw data do argue against overlap of the two dispersive branches, but not against h-BN π emission, which lies in this energy range and is seen through graphene [C-005], [C-014] (though strongly attenuated through two layers [C-002]), momentum-independent intensity near the van Hove energy (speculation), or folded π branches [C-002]. Photon-energy dependence and a bare-h-BN reference would separate these.

#### I-3: Novelty statements (E-01, E-02, E-03)

An earlier ARPES study of large-angle twisted bilayer graphene examined the region around M [C-002], so "has not been experimentally probed by ARPES to date" is contradicted. The paper's reference [17] reports a flat segment at 2.48 eV in a 12.2° bilayer attributed to the M̄ region [C-001]. That was on a different cut and angle, so a narrower priority statement, for a ridge at the main-zone M̄ near 2.4°, may survive.

#### I-4: The conclusion that moiré-induced changes are demonstrated (E-04)

The general statement is known from earlier work [C-002], but these data do not show that the ridge is caused by the moiré.

## 4. Minor and cosmetic points

- A-02: the FFT spot radii imply about 6.4 nm (2.2°) under λ = 2/(√3 f), not 5.8 nm.
- A-03: not seeing an h-BN periodicity does not measure the h-BN angle.
- B-02: away from the apex the two bands are interlayer mixtures, not one per layer.
- B-04: the sharpness argument against vacancies is qualitative.
- B-07: 1.14 × 10⁶ / 6.82 × 10⁴ is 17, not "almost two orders of magnitude"; "Fermi velocity" does not apply 2.6 eV below the maximum.
- B-10: a slope far from the Dirac point does not indicate weak interaction; the measured splitting is 0.4–0.6 eV.
- C-03: the 390-atom DFT cell is about one sixth of the moiré cell and strained by 3.8%.
- D-02: "not intrinsic" is shown for the rigid model only.
- D-03: "consistent with structural perturbations" has no positive evidence, only the absence of the feature from two calculations; no perturbation is modelled or imaged. Minor because the paper says the origin is open (p. 6–8).
- The DFT-D3 correction is cited to the PBE functional paper [38].
- Binding energies are quoted from the valence-band maximum; the Fermi level is not given.

## 6. References

[42] supports the angle relation; [51] supports the velocity comparison; [8] supports the magic-angle background. [49] supports enhancement of features, not proof of a distinct state. [17] supports the statement it is cited for and also bears against the priority claim. [46] was read only as an abstract, which does not mention the M̄ dispersion; [43] could not be read. A record check found no missing references among those looked up; [8] carries a correction notice whose content was not read.

## 7. Methods

Fabrication and the TB model are described well and the raw spectra are shown. Gaps: no spot location or twist determination from ARPES; no substrate control; no curvature parameters, fits or uncertainties; DFT cell too small; one device with repeats unstated; no data availability statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding)** A spatial photoemission map and a constant-energy map near −0.3 eV at the measured spot, showing whether two Dirac points are present.
2. Define the "Ā" direction and show a K̄ cut along the line joining the two layers' Dirac points.
3. Photon-energy and polarization series on the ridge, and the same cut on bare h-BN.
4. The graphene/h-BN angle.
5. The FFT peak positions and the wavelength formula.
6. A relaxed full-moiré calculation plotted past M̄.
7. Data deposit and results from a second spot or device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: the measured structure belongs to the 2.4° TBG | not established |
| B-03: weakly dispersive feature near M̄ at about 2.6 eV | established |
| B-05: it is a distinct flat electronic state | established in part |
| E-02: first flat bands away from K̄ in TBG | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | tear-and-stack fabrication | 1 | Supported |  | Medium |
| A-02 | 5.8 nm, 2.4° | 1 | Partially Supported | Minor | Medium |
| A-03 | no h-BN moiré | 1 | Partially Supported | Minor | Medium |
| A-04 | spectra belong to the TBG | 2 | Unsupported | Critical | Medium |
| B-01 | sharp bands | 1 | Supported |  | High |
| B-02 | bands from top and bottom layers | 1 | Partially Supported | Minor | Medium |
| B-03 | flat feature near M̄ | 2 | Supported |  | High |
| B-04 | not vacancies | 2 | Partially Supported | Minor | Medium |
| B-05 | distinct flat state | 2 | Partially Supported | Major | Medium |
| B-06 | bandwidth 0.2 eV | 2 | Supported |  | Medium |
| B-07 | velocities and ratio | 2 | Contradicted | Minor | High |
| B-08 | K velocity like monolayer | 1 | Supported |  | High |
| B-10 | indicates weak interaction | 1 | Unsupported | Minor | Medium |
| B-09 | no flat band at K̄ | 1 | Supported |  | High |
| C-01 | TB reproduces main features | 1 | Supported |  | Medium |
| C-02 | TB has no flat band | 1 | Supported |  | High |
| C-03 | DFT 2.31° has no flat band | 2 | Partially Supported | Minor | High |
| D-01 | not magic-angle physics | 2 | Supported |  | Medium |
| D-02 | not intrinsic to ideal TBG | 2 | Partially Supported | Minor | Medium |
| D-03 | structural perturbations | 2 | Unsupported | Minor | Medium |
| E-01 | M̄ never probed by ARPES | 3 | Contradicted | Major | High |
| E-02 | first flat bands away from K̄ | 3 | Partially Supported | Major | Medium |
| E-03 | first above magic angle and away from K̄ | 3 | Partially Supported | Major | Medium |
| E-04 | moiré changes not confined to low energy | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jones et al. 2020, ref. [17] | full_text | confirmed |
| C-002 | Hamer et al. 2022 | full_text | confirmed |
| C-003 | Lisi et al. 2021, ref. [30] | full_text | confirmed |
| C-004 | Joucken et al., bilayer graphene on h-BN | full_text | confirmed |
| C-005 | Chen et al., graphene/h-BN polarons | full_text | confirmed |
| C-006 | Zhang L. et al. 2022, ref. [42] | full_text | confirmed |
| C-007 | Zhang P. et al. 2011, ref. [49] | full_text | confirmed |
| C-008 | Knox et al. 2008, ref. [51] | full_text | confirmed |
| C-009 | Andrei and MacDonald 2020, ref. [8] | full_text | confirmed |
| C-010 | Bistritzer and MacDonald 2011, ref. [10] | full_text | confirmed |
| C-011 | Kishimoto and Okada 2016, ref. [46] | abstract | confirmed |
| C-012 | Ohta et al. 2006, ref. [43] | metadata | unverified |
| C-013 | Kot et al. 2020, ref. [47] | full_text | confirmed |
| C-014 | Pierucci et al., h-BN on graphite | full_text | confirmed |
| C-015 | Ohta et al. 2007, multilayer graphene | full_text | confirmed |

## Appendix C: Limits of this review

- [43] was not read; [46] only as an abstract. [44], [48], [52]–[57], [59]–[62] were checked at most as records.
- Preprint versions (arXiv) were read for several published sources.
- The Bernal comparison and the Fig. S1 simulation are simplified reviewer models without matrix elements beyond sublattice interference.
- No raw data: momenta and energies were read from embedded figure images (about ±0.05 eV, ±0.01 Å⁻¹).
- The reviewer calculation is rigid, π-only, without matrix elements or substrate, at 2.45°.
- Literature searches were limited; other earlier reports may exist.
- The definition of the Fig. S1 cut direction, on which I-1 depends, is not in the paper.
