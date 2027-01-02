# Review of "Giant anomalous Josephson effect as a probe of spin texture in topological insulators"

| | |
|---|---|
| Paper | arXiv:2601.20410v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a large phase shift of the current-phase relation, linear in an in-plane field, in HgTe-nanowire Josephson junctions, attributes it to the single Fermi contour of topological surface states, and reads a spin-momentum angle 19° away from perpendicular from its dependence on field angle. The phase shift itself and its size are supported by the data. The explanation and the spin-texture result are not. The main reason: on a wire, the top and bottom faces carry opposite spin textures, so a transverse field shifts them oppositely and, for equivalent faces, they compensate. The paper's model avoids this by applying the field with the same local sign all around the unfolded wire. In addition, orbital flux, which also gives a field-linear phase with a sinusoidal angle dependence, is not tested.

**In plain language.** The experiment sees a strong effect of a small magnetic field on the supercurrent. The paper says this reveals how electron spins are oriented relative to their motion. Other ordinary causes, mainly the magnetic field threading small gaps in the device, have not been ruled out, and the theoretical picture offered does not fit the wire shape. So the spin conclusion is not yet shown.

## 2. What the paper establishes

- The junctions have strongly skewed current-phase relations with high effective transmission, and the skew is not an inductance artefact (B-02, B-03, B-04, B-05).
- In sample A the phase of the SQUID oscillation changes with in-plane field by about 110-160 periods per tesla depending on angle; sample B gives about 105 (C-05). This is about two orders above the Rashba 2DEG scale the paper quotes (C-06).
- The shift shows near-π jumps without a visible change of CPR shape, reported openly as unexplained (C-08). Runs within one cool-down overlap (C-07).
- The out-of-plane field compensation is careful, with several independent methods; its spread is several times smaller than the signal (C-01, C-02).
- The dependence on field angle is well described by a sine; a refit of the plotted points gives a maximum at 71.1° ± 1.2° from the current (D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The single-contour explanation does not apply to a wire as modelled (E-01)

The weak link is a wire with surface states on all faces (p. 4, Fig. 2a). On a Dirac surface, spin lies in the local tangent plane and is set by the outward normal (C-002, C-009). For momentum along the current, the top face has spin +y and the bottom face −y (or the reverse). A field along y therefore moves the two contours in opposite directions: for equivalent faces their anomalous phases cancel, and the side faces get no linear shift. The paper's model applies −gµB By σy/2 uniformly over the unfolded circumference (S.8), which describes a flat sheet, not a wire. A net shift needs the faces to differ. That is plausible here, since the Nb contacts sit on the top surface (S III), but the paper neither argues nor shows it. Resolution: a wire calculation with the field projected on each face and a stated asymmetry, and gate control of that asymmetry.

#### I-2: The 19° spin-momentum deviation is not established (D-02)

It rests on the phase of one sine fit in one device. It assumes the shift is purely Zeeman and spin-orbit, that one spin texture dominates, and that θ is the same on all faces and momenta. An orbital phase from flux through the junction plus one from lead or loop geometry also gives a sine with an arbitrary offset. Sample B cannot corroborate it: its slope differs from sample A's at the nominally equivalent angle by a factor 2-3 (field along x, as inset and text say) or 0.7 (along y, as the caption says). Resolution: angle sweeps on wires along different crystal axes and with different lead geometries.

#### I-3: The method is not yet established as a spin-texture probe (F-01)

No system with a known texture is measured with the same protocol, and the single application rests on the untested assumptions of I-2. The idea that the field angle carries the spin-orbit angle is reasonable and has a theoretical precedent (C-011). Resolution: recover θ = 90° on a Rashba reference junction of the same geometry.

### 3.2 Major

#### I-4: "Anomalous" (spin-orbit) origin of the large shift not separated from orbital flux (C-03)

The shift is observed. But the slope corresponds to an effective area (slope × Φ0) of 0.24-0.33 µm², which micrometre-long leads with height differences of order 100 nm could provide (an estimate of this review; the device heights and effective lengths are not given). The constant CPR amplitude argues against such a flux inside the junction, not in leads or a non-planar loop. Flux-driven phase shifts are documented in InAs junctions, at much larger fields (C-001). The model switches orbital flux off instead of testing it. Resolution: lead-length series and a control without spin-orbit coupling.

#### I-5: The uncertainty on the fit angle is understated (D-01)

±3° is the field-angle calibration only. Fit scatter (1.2°) and the field-dependent compensation error (up to 3-5°, since such a residual is itself sinusoidal in angle) are missing. The offset remains clearly non-zero. Resolution: a combined budget and a repeated sweep.

#### I-6: Theory does not reproduce the size, and the proposed reasons do not close the gap (E-02, E-04, E-05, D-03)

The paper's own computed slope is 45 times below the measured one, so "reproduces the large shifts" holds only as a ratio between two flat-sheet models (E-05, partially supported). The g-factor range above 600 is a calculation (peaks near 600) for gate-defined HgTe quantum-well wires with a field normal to the well (C-004), not a report on these nanowires; even g = 600 leaves a factor 4-5. Linear scaling of the paper's own model needs g of about 2 300-3 200, for a junction length and gap that are not tied to the devices. The low-symmetry explanation of θ is permitted by symmetry but nothing is computed. Resolution: a model with measured g, length and orbital terms.

## 4. Minor and cosmetic points

- Eq. 1 prefactor is twice what the paper's own E(φ) gives (B-01).
- The fit formula in S VIII lacks a factor 1/2 inside tanh and states Δ* ≪ kBT for ≫; Δ* has no uncertainty (B-06).
- The 1 µT compensation bound is shown to about 4 mT, not 6 mT, and Fig. S10b exceeds it (C-01, C-02).
- Fig. 3a has unexplained steps of about 0.2 periods (C-04); its slope differs by 15 % from Fig. 3b at the same angle.
- Surface states carry part of the supercurrent; bulk holes coexist (A-02).
- The Dirac-to-parabolic ratio is shown for flat sheets only (E-03).
- The Bi2Se3 benchmark is right, but its authors assign that shift to bulk Rashba states (A-04).
- Caption of Fig. 3c gives the field along y; inset and text give x.
- Barrier composition is written three ways and the lower barrier thickness two ways (p. 2, 3, 11, 12).
- S.16: ħvF/πΔ with the stated values is about 840 nm, not 1031 nm; S.18 (92 nm) uses the former. The two lattice constants on p. 12 are printed as identical although 0.3 % strain is stated.
- The weak-link length of the measured devices is not given.
- Reference [48] has a placeholder URL. No data or code statement.

## 6. References

Full text (preprint versions) was read for nine references and for two further works on surface states of curved topological insulators, and the abstracts of [17]-[19] and [21]. Most support their use. [53] supports the g-factor statement only in part (a calculation, another system). [28] supports surface-state supercurrent for part of the current. [24] supports the quoted value while attributing it to bulk states. [22] is cited as a Rashba φ0 work; its orbital result bears directly on the paper and is not discussed.

## 7. Methods

Compensation of the out-of-plane field is sound in design and well documented, with a spread somewhat above the stated bound. CPR extraction and inductance analysis are adequate for the transmissions. The angle calibration is conservative, but the combined uncertainty is missing. Orbital and spin-orbit contributions are not separated. The model does not treat the wire's faces or orbital flux. Replication is limited to two devices and one angle sweep.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Lead-length and wire-direction series with angle sweeps (I-2, I-3, I-4).
2. A wire model with face-resolved spin texture, orbital flux and stated top-bottom asymmetry, with top and back gates to vary it (I-1, I-6).
3. A Rashba reference junction in the same geometry (I-3, I-4).
4. A combined uncertainty on θ and a repeated sweep (I-5).
5. Deposit of raw CPRs and compensation data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: giant anomalous φ0 shift observed | established in part |
| C-05: response up to 150 · 2π rad/T | established |
| C-06: two orders above Rashba 2DEGs | established |
| D-01: sine with −19° ± 3° shift | established in part |
| D-02: spin deviates 19° from perpendicular | not established |
| E-01: single Fermi contour explains the shift | not established |
| E-05: theory reproduces the large shifts | established in part |
| F-01: established as a probe of spin texture | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Spin-momentum locking | 1 | Supported |  | High |
| A-02 | Surface states carry supercurrent | 1 | Partially Supported | Minor | Medium |
| A-03 | Earlier φ0 junctions | 1 | Supported |  | Medium |
| A-04 | Bi2Se3 10π rad/T | 2 | Supported |  | High |
| B-01 | Eq. 1 prefactor | 1 | Contradicted | Minor | High |
| B-02 | Transmissions | 2 | Supported |  | Medium |
| B-03 | Harmonic decay | 1 | Supported |  | High |
| B-04 | Skew not inductive | 2 | Supported |  | High |
| B-05 | β factors | 1 | Supported |  | High |
| B-06 | Induced gap | 2 | Partially Supported | Minor | Medium |
| C-01 | 1 µT bound at 6 mT | 2 | Partially Supported | Minor | High |
| C-02 | Methods within 1 µT | 2 | Contradicted | Minor | High |
| C-03 | Giant anomalous shift | 3 | Partially Supported | Major | Medium |
| C-04 | Linear in field | 1 | Partially Supported | Minor | High |
| C-05 | Up to 150·2π rad/T | 2 | Supported |  | High |
| C-06 | Two orders above 2DEGs | 2 | Supported |  | Medium |
| C-07 | Reproducible | 1 | Supported |  | High |
| C-08 | π jumps | 2 | Supported |  | Medium |
| D-01 | Sine fit −19° ± 3° | 2 | Partially Supported | Major | High |
| D-02 | Spin 19° off perpendicular | 3 | Unsupported | Critical | Medium |
| D-03 | Low symmetry causes it | 2 | Unsupported | Major | High |
| D-04 | Weyl term algebra | 1 | Supported |  | High |
| D-05 | Rotate field for other θ | 1 | Supported |  | High |
| E-01 | Single Fermi contour | 3 | Unsupported | Critical | Medium |
| E-02 | Larger g and topology | 2 | Unsupported | Major | Medium |
| E-03 | Dispersion dependence | 2 | Partially Supported | Minor | Medium |
| E-04 | g = 50 explains gap | 2 | Contradicted | Major | Medium |
| E-05 | Theory reproduces shifts | 2 | Partially Supported | Major | High |
| F-01 | Probe established | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Haxell et al. 2023 | full_text | corrected |
| C-002 | Zhang and Vishwanath 2010 | full_text | corrected |
| C-003 | Reinhardt et al. 2024 | full_text | confirmed |
| C-004 | Reuther et al. 2013 | full_text | confirmed |
| C-005 | Assouline et al. 2019 | full_text | confirmed |
| C-006 | Mayer et al. 2020 | full_text | confirmed |
| C-007 | Himmler et al. 2023 | full_text | confirmed |
| C-008 | Fischer et al. 2022 | full_text | confirmed |
| C-009 | Bardarson et al. 2010 | full_text | confirmed |
| C-010 | Sochnikov et al. 2015 | full_text | confirmed |
| C-011 | Kang et al. 2024 | full_text | confirmed |
| C-012 | Szombati et al. 2016 | abstract | confirmed |
| C-013 | Strambini et al. 2020 | abstract | confirmed |
| C-014 | Zhang et al. 2022 | abstract | confirmed |
| C-015 | Dartiailh et al. 2021 | abstract | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv preprints, by searching for the relevant passages rather than end to end; published versions were not opened.
- Plotted values were read from the PDF's vector graphics or enlarged renders; raw data are not available.
- The cancellation argument (I-1) is a symmetry argument for equivalent faces; this review did not run a wire simulation, and the real top-bottom asymmetry is unknown.
- The orbital-flux and g estimates use a junction length and heights that the paper does not give.
- References [17]-[19] and [21] were read as abstracts only; most background references were not opened, and no finding rests on them.
