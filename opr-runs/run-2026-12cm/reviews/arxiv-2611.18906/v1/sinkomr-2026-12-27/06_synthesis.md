# Review of "On-demand valley control in a WSe2/CrPS4 heterostructure via optically programmed magnetic order"

| | |
|---|---|
| Paper | arXiv:2611.18906v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports time-resolved photoluminescence of one WSe2/CrPS4 stack under 695 nm and 532 nm excitation. A fitted slow decay constant of the WSe2 A exciton differs between the two circular polarizations at low temperature under 695 nm (about 26 ps at 4.2 K) and not at 4.2 K under 532 nm, and the defect-exciton decay is longer under 532 nm. The paper reads them as light switching the CrPS4 Néel vector between out-of-plane and in-plane, reversibly, with valley polarization under control. None of the magnetic state, the reversibility or a valley polarization is measured. The most important reason is that the two excitation colours also differ in how they excite WSe2 itself, and no reference sample separates that from magnetism.

**In plain language.** The authors shine two colours of laser on a two-layer sandwich and see the light it gives off fade slightly differently. They explain this by saying one colour flips the direction of the magnetism underneath. The magnetism was never measured, and the colour change could have other causes that were not checked.

## 2. What the paper establishes

- Background and assignments are sound (A-01, A-04, A-05), and no magnetic field is applied (E-03).
- Excitation settings are reported in enough detail to recompute, and the values are self-consistent (methods topic 5).
- Equilibrium CrPS4 is out-of-plane (part of C-01); that 695 nm pulses leave it so was not measured.
- At 4.2 K the σ− slow defect-exciton constant rises from about 3800 to 5400 ps between 695 and 532 nm, as stated (D-02; one device, no uncertainty; σ+ gives about 35%).
- DFT+U shows that rigid electron doping above about 0.13 e/Cr would turn the easy axis in-plane while interlayer coupling stays antiferromagnetic (C-05, C-06); the STS gap comparison matches the cited work (C-07).
- XM and defect-exciton decay constants move oppositely with temperature (D-04), and the radiative/non-radiative trends follow from the paper's own definitions (recomputed for D-07).
- In narrower form: a helicity difference in the slow A-exciton constant at low temperature under 695 nm (B-01), no systematic slow-component difference below TN under 532 nm (B-02), a wavelength dependence of exciton relaxation (D-03, E-04), and a companion preprint that proposes, but does not independently confirm, the in-plane rotation (C-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The magnetic state and its switching are not measured (C-02, C-01)

The out-of-plane state under 695 nm and in-plane state under 532 nm are inferred from the helicity difference that they are then used to explain (Figs. 2c,d). The paper collects CrPS4 (XM) emission and says its circular polarization reads the bulk magnetization, but reports none. Out-of-plane order is the established equilibrium state (p. 10; C-017), so the open question for 695 nm is only whether the pulses disturb it; the preprint of the cited companion work [6] reports spin-spiral or skyrmion textures below the gap (C-003; continuous-wave excitation). The in-plane rotation is the larger gap. For the in-plane state, an upper-bound estimate (this review's calculation) is δ = F·α/n(Cr), with F = 4.8×10^14 cm^-2 per 532 nm pulse and n(Cr) = 8.2×10^21 cm^-3:

| α (cm^-1) | δ (e per Cr), upper bound |
|---|---|
| 10^4 | 6×10^-4 |
| 10^5 | 6×10^-3 |
| 5×10^5 | 0.03 |
| 10^6 | 0.06 |

The calculated turn is at 0.13 (Fig. 3a). α is not given; reaching 0.13 would need about 2×10^6 cm^-1, or carriers that accumulate over many pulses (26 ns apart), which the paper does not show. The DFT also adds electrons only, not electron-hole pairs. Resolution: direct magnetic readout under each pulse condition, and a measured absorption.

#### I-2: Spin-polarized charge transfer is not isolated from other causes (B-05)

The abstract calls the switching direct evidence of spin-polarized transfer. 695 nm is about 60 meV above the A exciton and 532 nm about 600 meV. In monolayer WSe2, circular polarization was reported to fall once excitation is more than 130 meV above the exciton (C-014), though another study found little fall up to 2.33 eV (C-015). There is no bare-WSe2 reference, no field reversal, and the spot size and fluence also change. The warming dependence argues against a fixed optical asymmetry and is compatible with magnetism, but does not identify transfer. Resolution: both lines on bare WSe2 and on the stack after opposite field cool-downs.

#### I-3: Reversibility is not shown (E-02)

No alternating sequence, recovery or order of measurement is given. Figs. 2c and 2d are two temperature series. Resolution: several 695/532/695 nm cycles at 4.2 K.

### 3.2 Major

#### I-4: Control of magnetic symmetry and valley polarization is not demonstrated (E-04)

No degree of valley polarization is reported; only co-polarized lifetimes, and the time-integrated σ+ and σ− spectra overlap at plot scale (Fig. 1d). Only the change of relaxation with wavelength is measured, so the sentence holds for that part alone. Resolution: polarization degree with co- and cross-polarized detection at both lines.

#### I-5: The A-exciton difference and its null are not secure against scatter (B-01, B-02)

The same panel used to show that the gap vanishes (Fig. 2d) has helicity differences up to 23 ps (40-55 K and 20-25 K), of both signs and partly above TN, far beyond the 2-4 ps bars. The 26 ps difference at 4.2 K under 695 nm is about twice the rms of the 532 nm differences (11 ps). Below TN those alternate in sign around zero, so no systematic 532 nm gap appears there, but the null has no stated uncertainty; above TN they are all negative, down to −23 ps. The fast component is in an unsupplied supplement, and no fit or instrument-response procedure is described.

![Fig. 2c,d: slow A-exciton decay constants under 695 nm (left) and 532 nm (right)](figures/fig2cd.png)

*What to look at: in the right panel, differences between the two helicities at 40-55 K are comparable to the left panel's low-temperature gap. From Fig. 2 of Shaikh et al., arXiv:2611.18906; cropped to panels c and d.*

#### I-6: The transfer picture goes beyond the data (A-07)

The spin filter is a cartoon plus cited defect-emission work; the preprint of that work reports negligible contrast change on the WSe2 excitonic transition (C-001). Resolution: field reversal of the A-exciton contrast on this device.

#### I-7: Time-reversal breaking (B-06)

The inference is valid only if the difference is reproducible and reverses with magnetization; neither is tested.

#### I-8: Defect-exciton lifetime control (D-03)

A wavelength dependence is measured, but no WSe2 reference shows that the magnet is involved. The quoted 42% is the σ− value at 4.2 K (D-02); σ+ gives about 35%, and the ratio runs from about 6 (25 K) to 1.1 (55 K). One stack, no uncertainty. Resolution: the same two lines on WSe2 without CrPS4.

#### I-9: Exciton-phonon coupling (D-09)

No phonon quantity is measured, yet the conclusion states that exciton-phonon coupling is modulated. Resolution: phonon-sideband or Raman data under both excitations.

#### I-10: Headline switching framing (E-01)

What is shown is a wavelength-dependent helicity difference; its link to light-changed magnetic order is a hypothesis. Resolution: magnetometry and a bare-WSe2 reference.

## 4. Minor and cosmetic points

- E-06: the introduction says direct evidence of dynamically controlled valley symmetry is still lacking; Seyler et al. (2018) had reported optical tuning of valley polarization and splitting in WSe2/CrI3 (C-013). Cite it and narrow the sentence.
- E-05: "first" is asserted without comparison.
- B-04: "σ−/σ− remains unchanged" is not shown; its constant differs by about 18 ps between excitations and falls about 14 ps on warming (Figs. 2c,d).
- D-06: the non-radiative time falls smoothly, mostly below 25 K (Fig. 4f); no sharp change at TN is seen, contrary to the conclusion's wording.
- A-02: absorption edge and the meaning of "above the LMCT gap" (2.33 eV is below the quoted 2.9 eV peak).
- A-03: heating is not tested by a power series.
- A-06: the XM polarization readout is described but no result is shown.
- B-03: the gap closes near 30 K; the sentence about a sharp increase near TN is garbled.
- C-03: refs. 17 and 22, as read, do not show a photo-induced change.
- D-01: the 25 K minimum is coarsely sampled.
- D-05: the linear relation is lifetime versus intensity, not versus temperature.
- D-07: summing fast and slow constants is not a lifetime; unit yield at 4.2 K is assumed.
- D-08: phonon and exchange-field mechanisms are untested.
- E-07: the photonics outlook exceeds ensemble defect-emission data.
- Cosmetic: "band-to-band" for an exciton; "Energy (ev)" in Fig. 1d; the Fig. 4 caption lists "slow and fast" for panels d, e, which are fast and slow.

## 6. References

[29], [32] support their use. [3], [4], [6], [17], [19], [23], [31] support in part; most importantly, [6] proposes the in-plane rotation and also reports spin textures below the gap, which the paper does not mention, and [3]'s preprint reports little effect on the excitonic transition. [22] and [30] could not be judged from abstracts. Records of all listed references with identifiers match.

## 7. Methods

Excitation parameters are well reported and the DFT set-up is clearly described. Gaps: no fit or instrument-response procedure; undefined error bars; one device; no reference sample or field control; no layer number; no direct magnetometry; no data statement; supplement not posted with the preprint.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) both excitation lines on bare WSe2 and on the stack, with co- and cross-polarized detection; (2) magnetic readout (XM polarization versus field, MOKE or NV) under each pulse condition, after opposite field cool-downs; (3) repeated 695/532 nm cycles. Then: absorbed carrier density and power series; raw decays with fit and IRF; layer number; a second device; phonon spectroscopy.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: on-demand switching via magnetic order | established in part |
| C-01: out-of-plane Néel vector below the gap | established in part (equilibrium state only) |
| B-01: robust polarization gap below the gap | established in part |
| B-02: gap extinguished above the gap | established in part |
| C-02: rotation to in-plane above the gap | not established |
| B-05: direct evidence of spin-polarized transfer | not established |
| E-02: reversible switching | not established |
| D-02: ~42% lifetime change (σ−, 4.2 K) | established |
| D-03: optical control of defect-exciton decay | established in part |
| E-04: symmetry, valley polarization and relaxation controlled by light | established in part (relaxation only) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CrPS4 magnetic order | 1 | Supported | none | High |
| A-02 | Absorption features | 1 | Partially Supported | Minor | Medium |
| A-03 | Heating excluded | 1 | Unsupported | Minor | Medium |
| A-04 | WSe2 peak assignment | 1 | Supported | none | Medium |
| A-05 | XM assignment | 1 | Supported | none | Medium |
| A-06 | Dual optical readout | 2 | Unsupported | Minor | Medium |
| A-07 | Spin-filter transfer | 2 | Partially Supported | Major | Medium |
| B-01 | Gap below the LMCT edge | 2 | Partially Supported | Major | Medium |
| B-02 | Gap vanishes above the edge | 2 | Partially Supported | Major | Medium |
| B-03 | Gap closing near TN | 1 | Partially Supported | Minor | High |
| B-04 | Only one helicity is modulated | 2 | Unsupported | Minor | Medium |
| B-05 | Origin of the gap | 2 | Unsupported | Critical | Medium |
| B-06 | Time-reversal breaking | 2 | Partially Supported | Major | Medium |
| C-01 | Out-of-plane Néel vector below the edge | 2 | Partially Supported | Major | Medium |
| C-02 | In-plane rotation above the edge | 3 | Unsupported | Critical | Medium |
| C-03 | LMCT alters magnetic interactions | 2 | Partially Supported | Minor | Medium |
| C-04 | Companion report of rotation | 2 | Supported | none | Medium |
| C-05 | DFT easy-axis change | 2 | Supported | none | Medium |
| C-06 | DFT interlayer coupling | 2 | Supported | none | High |
| C-07 | Gap comparison for U | 1 | Supported | none | Medium |
| D-01 | XLE dip below TN | 1 | Partially Supported | Minor | Medium |
| D-02 | 42% change | 2 | Supported | none | Medium |
| D-03 | Optical control of XLE decay | 2 | Partially Supported | Major | Medium |
| D-04 | Crossing of XM and XLE constants | 1 | Supported | none | High |
| D-05 | Linear behaviour and kink | 1 | Partially Supported | Minor | High |
| D-06 | Nonradiative time near TN | 2 | Partially Supported | Minor | High |
| D-07 | Radiative time | 2 | Partially Supported | Minor | Medium |
| D-08 | Mechanisms via phonons or exchange field | 2 | Unsupported | Minor | Medium |
| D-09 | Exciton-phonon control | 2 | Unsupported | Major | High |
| E-01 | Valley symmetry switching by magnetic order | 3 | Partially Supported | Major | Medium |
| E-02 | Reversibility | 2 | Unsupported | Critical | High |
| E-03 | Field-free operation | 1 | Supported | none | Medium |
| E-04 | Control of magnetic symmetry and valley polarization | 3 | Partially Supported | Major | High |
| E-05 | First multifunctional platform | 3 | Unsupported | Minor | Medium |
| E-06 | No prior direct evidence | 2 | Contradicted | Minor | High |
| E-07 | Emitter lifetime platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. H. Shaikh et al., Magnetic Proximity Coupling to Defects in a Two-Dimensional Semiconductor, ACS Nano 19, 36294 (2025) | full_text | confirmed |
| C-002 | J. Chen et al., Layer-Resolved Ferromagnetic and Antiferromagnetic Proximity Effects in CrPS4/WSe2 Heterostructures, J. Phys. Chem. Lett. 16, 10720 (2025) | abstract | confirmed |
| C-003 | M. H. Shaikh et al., Optically Tunable Chiral Magnetic States and Exchange Engineering via Charge-Transfer Excitation in a van der Waals Antiferromagnet CrPS4, Advanced Materials 38, e75391 (2026) | full_text | confirmed |
| C-004 | G. Buccoliero et al., Ligand-mediated magnetic coupling across metamagnetic transitions in CrPS4, Phys. Rev. Research 8, 023323 (2026) | full_text | confirmed |
| C-005 | J. Lee et al., Structural and Optical Properties of Single- and Few-Layer Magnetic Semiconductor CrPS4, ACS Nano 11, 10935 (2017) | full_text | confirmed |
| C-006 | J. Pandey et al., Spin-Phonon Coupling and Magnetic Ordering in Layered CrPS4, ACS Appl. Mater. Interfaces 18, 19797 (2026) | abstract | confirmed |
| C-007 | A. M. Ruiz et al., Controlling Magnetism in the 2D van der Waals Antiferromagnet CrPS4 via Ion Intercalation, Nano Letters 26, 3018 (2026) | full_text | confirmed |
| C-008 | L. Sun et al., Coupling between magnetism and band structure in a 2D semiconductor, arXiv (2025) | full_text | confirmed |
| C-009 | A. Łopion et al., Temperature dependence of photoluminescence lifetime of atomically-thin WSe2 layer, Nanotechnology 31, 135002 (2020) | full_text | confirmed |
| C-010 | H. Li and X.-H. Zhang, Temperature-dependent photoluminescence and time-resolved photoluminescence study of monolayer molybdenum disulfide, Optical Materials 107, 110150 (2020) | abstract | confirmed |
| C-011 | Y. Xiang et al., Magnetic brightening and its dynamics of defect-localized exciton emission in monolayer two-dimensional semiconductor, Science Advances 11, eadr5562 (2025) | abstract | confirmed |
| C-012 | K. Lin et al., Strong Exciton-Phonon Coupling as a Fingerprint of Magnetic Ordering in van der Waals Layered CrSBr, ACS Nano 18, 2898 (2024) | full_text | confirmed |
| C-013 | K. L. Seyler et al., Valley Manipulation by Optically Tuning the Magnetic Proximity Effect in WSe2/CrI3 Heterostructures, Nano Letters 18, 3823 (2018) | full_text | confirmed |
| C-014 | T. Yan et al., Valley depolarization in monolayer WSe2, Scientific Reports 5, 15625 (2015) | full_text | confirmed |
| C-015 | A. M. Jones et al., Optical generation of excitonic valley coherence in monolayer WSe2, Nature Nanotechnology 8, 634 (2013) | full_text | confirmed |
| C-016 | J. Son et al., Air-Stable and Layer-Dependent Ferromagnetism in Atomically Thin van der Waals CrPS4, ACS Nano 15, 16904 (2021) | full_text | confirmed |
| C-017 | Y. Peng et al., Magnetic Structure and Metamagnetic Transitions in the van der Waals Antiferromagnet CrPS4, Advanced Materials 32, 2001200 (2020) | abstract | confirmed |
| C-018 | S. Kim et al., Photoluminescence Path Bifurcations by Spin Flip in Two-Dimensional CrPS4, ACS Nano 16, 16385 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figures S1-S6 were not available (not in the arXiv PDF, no ancillary files, no published version found). Claims on the fast component and the TRPL delay were not checked.
- C-002, C-006, C-010, C-011, C-017 and C-018 were read as abstracts only.
- No raw data. Plot values were read from 500 dpi renderings (about ±1 ps in Fig. 2, ±100 ps in Fig. 4a).
- Sources marked abstract were not read in full. Several were read as preprints; [3]'s published text may differ from its preprint, and I-6 leans partly on that preprint.
- Background references were checked only for their records.
- The carrier-density estimate assumes an absorption coefficient that the paper does not give.
