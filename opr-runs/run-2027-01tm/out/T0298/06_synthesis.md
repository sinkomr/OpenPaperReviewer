# Review of "Chirality Driven Ratchet Currents in Two-Dimensional Tellurene with an Asymmetric Grating"

| | |
|---|---|
| Paper | arXiv:2602.06710v1 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports terahertz photocurrents in a 2D tellurene device with an asymmetric top grating. A component that reverses with the helicity of the light, measured along the c axis at room temperature, changes with back-gate voltage and changes sign, at 1.07 and 2.02 THz. These observations are clearly shown. What is not established is that this current is a ratchet current of the kind modelled. The main reason: the grating stripes run across the measured direction, and in that geometry the designed asymmetry drives a circular ratchet current along the stripes, not along c. The current along c needs an asymmetry component that the paper asserts but does not show. The grating-free control is a single flake at one gate and one frequency, and the model is compared with the data only in words.

**In plain language.** Light that rotates one way or the other pushes an electric current in opposite directions through this device, and that is well shown. The paper says a patterned set of metal stripes causes this and that its theory explains it. As designed, the stripes should push the rotation-dependent current sideways, not along the measured direction, so the explanation is not yet proven. Simpler causes, including the material's own response to light, have not been ruled out.

## 2. What the paper establishes

- A helicity-odd photocurrent along c in the grating device at room temperature, large against the scatter, at two frequencies (B-01, B-02), with a sign reversal as the back gate is swept (B-07, B-08).
- The angle dependence is described by circular, linear and offset terms (B-03), and the signal is linear in intensity at the gate tested (B-06).
- The allowed polarization terms follow from the low symmetry (C-01), and the parabolic-band and Coulomb linear-band formulas follow from the stated definitions (C-04).
- The gate sweep takes the Fermi level from the valence band through the gap to the conduction band near its Weyl node, within thermal smearing (D-09).
- Neutrality point and carrier density are consistent with the device data (A-02, A-03); the flake description is routine (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The grating geometry does not make the measured circular current the expected one (C-02, C-03)

The stripes are uniform along y and periodic along x = c (Fig. 1). Eq. (5) gives the circular current along x in proportion to Ξy, the average of E²∂V/∂y, which vanishes for stripes uniform in y. The text states that Ξx and Ξy are both nonzero because the structure has no mirror planes. Symmetry permits Ξy; it does not give its size, and no simulation, image or measurement does either. The theory paper the model is built on puts the circular current perpendicular to the modulation direction [C-002, Eq. (1)]. A current along c is not forbidden: flake edges, finger ends or tellurene's own anisotropy could produce it. That would be a different or additional explanation from the one offered. Measuring along y and computing Ξy/Ξx for the real outline would resolve this.

#### I-2: A ratchet origin is not separated from other helicity currents (B-05, D-01)

The control (Fig. S1) is one unpatterned flake at 2.02 THz and U_G = +37 V, in arbitrary units, fitted with the circular term fixed to zero. It does look nearly symmetric between the two helicities, which favours a grating contribution. But the earlier tellurene work the paper cites reports helicity-dependent currents in unpatterned flakes along c at room temperature and normal incidence, with a strong gate dependence [C-001]. A rough conversion of its values to this device gives at most about 47 nA/W at 2.54 THz (estimate, factor 2-3; details in B-05), against 95 nA/W here at 2.02 THz and 240 nA/W at 1.07 THz. That is too uncertain, and at another frequency, to say how much of the signal is intrinsic. The grating asymmetry, which could be varied through the two separate combs, is not varied, and their potentials are not stated. The statement that the circular current is exclusively a ratchet effect therefore needs evidence it lacks.

#### I-3: The model does not yet account for the gate dependence (D-02, D-03, D-07)

No calculated curve is put on the data. The rise and saturation at positive gate voltage resemble a Coulomb-scattering parabolic model, qualitatively. The sign change is attributed to the cube of the carrier charge. But Eq. (1) makes V a potential energy, which itself changes sign with the charge for a fixed electrostatic potential, so the product goes as q⁴ and does not change sign (derivation). A gate-induced potential that reverses with U_G could restore the sign change [C-004]; the paper does not state what sets V. With the paper's own mobilities and masses, and the same |Ξ| on both sides, Eq. (8) also makes the hole-side coefficient about 4-11 times the electron-side one at 1.07 THz, whereas the measured amplitudes are in the ratio 0.8.

#### I-4: The current is not shown to be a Weyl-fermion current (D-08)

The summary says the positive-gate current is carried by chiral Weyl fermions. The cited source places the Weyl nodes several meV above the conduction-band edge and reports Berry-phase properties over at least 50 meV, with the ordinary band mass preserved [C-003], so conduction electrons here can carry Weyl character. Nothing shows that this THz current at 300 K depends on it: the paper uses an ordinary mass of 0.1 m0 for these carriers and says dispersion is almost parabolic at high gate voltage. The placement of the Fermi level itself, in the conduction band near the node, in the gap and in the valence band, holds within thermal smearing (D-09).

#### I-5: "Chirality driven" is shown for the light's helicity, not for either structural chirality (D-10)

The Introduction defines the chirality studied as extrinsic, produced by the grating. Helicity control in a device without mirror planes is shown. That the grating's chirality drives the current is not tested (I-1, I-2). The Abstract also stresses tellurium's helical chains, but the flake's handedness is not determined and no opposite flake is measured; earlier tellurene studies test such a role by comparing left- and right-handed flakes [C-005], [C-006].

## 4. Minor and cosmetic points

- A-04: mobilities given without method or uncertainty.
- A-05: Ps arithmetic agrees, but beam convention and calibration are missing; the area unit should be cm².
- A-06: detection chain for microvolt signals not described.
- B-04: at U_G = -22 V the circular and linear amplitudes are comparable.
- C-05: Eq. (11) and (S13) lack one factor of ωτ; Fig. 6b agrees with the corrected form.
- C-06: an estimate puts the ungated plasmon near 1 THz; it matters little because ωτ < 1.
- C-07: Eq. (12) cannot hold for linear dispersion (no mass; γ energy dependent).
- D-04: the quoted mobilities predict the zero to shift the other way.
- D-05: Eq. (13) is inverted; τ_n = 1.14×10⁻¹⁴ s from the stated inputs, not 1.3×10⁻¹⁴ s; the comparison assumes the same near field at both wavelengths.
- D-06: the nonparabolicity suggestion has no estimate; r = 3.2 matches Eq. (9), not Eq. (8).
- E-01: reference [12] should probably be [24].
- E-02, E-03: efficiency and device outlook not quantified.
- Cosmetic, not registered: P̃_L should be sin 4φ/2; the SI refers to a nonexistent Fig. 7 and to insets of Fig. S2; Fig. S3 gate labels differ from Fig. S5.

## 6. References

[13] supports the introduction and is also evidence that unpatterned tellurene has helicity currents. [28] supplies the expressions and places the circular current perpendicular to the modulation. [23] supports the node, the band mass and a Berry-phase window of at least 50 meV at low temperature; it says nothing about a THz current at 300 K. [27] supports the phenomenological form. [12], read as a preprint, does not report a photocurrent. [24] was read as a preprint. [26] could not be read beyond its abstract.

## 7. Methods

The angle-resolved measurement is shown with raw points at two frequencies, which is the strong part of the work. Gaps: detection chain and power calibration not described; no uncertainties; a single grating device; a control on a different footing; no variation of the asymmetry; no data statement.

## 8. What would settle the open questions

1. J_circ along x and along y while the TG1-TG2 bias reverses or nulls the asymmetry. (With item 2, the smallest set that settles I-1 and I-2.)
2. Grating-free flakes in nA/W at both frequencies over the same gates.
3. Electrostatic and near-field simulation of the actual device, giving Ξx, Ξy and V(x) versus U_G.
4. A computed J_circ(U_G) overlaid on Fig. 4, with E_F(U_G).
5. Identical gratings on left- and right-handed flakes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: circular current along c reverses with helicity | established |
| B-02: effect at room temperature | established |
| D-01: circular current is exclusively a ratchet effect | established in part |
| D-07: theory describes the data at both gate signs | established in part |
| D-09: regimes including Weyl-point vicinity | established |
| D-10: "chirality driven" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Material and thickness | 1 | Supported | none | Medium |
| A-02 | Charge neutrality point | 1 | Supported | none | High |
| A-03 | Carrier density at ±20 V | 1 | Supported | none | High |
| A-04 | Mobilities | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Power on the device | 1 | Partially Supported | Minor | High |
| A-06 | Detection chain | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Helicity-odd current along c | 2 | Supported | none | High |
| B-02 | Room temperature | 1 | Supported | none | High |
| B-03 | Angle-dependence fit | 1 | Supported | none | Medium |
| B-04 | Circular term dominates | 1 | Partially Supported | Minor | High |
| B-05 | Grating-free control | 2 | Partially Supported | Major | Medium |
| B-06 | Linear in intensity | 1 | Supported | none | High |
| B-07 | Sign reversal with gate | 2 | Supported | none | High |
| B-08 | Behaviour at 2.02 THz | 1 | Supported | none | High |
| C-01 | Phenomenological current | 1 | Supported | none | Medium |
| C-02 | Both asymmetry components nonzero | 2 | Partially Supported | Major | High |
| C-03 | Expected direction of the circular current | 2 | Partially Supported | Major | High |
| C-04 | Sensitivity to dispersion and disorder | 1 | Supported | none | High |
| C-05 | Short-range formula for linear dispersion | 2 | Contradicted | Minor | High |
| C-06 | Plasmon far from the drive frequencies | 1 | Unsupported | Minor | Medium |
| C-07 | Boltzmann relation for linear dispersion | 1 | Contradicted | Minor | High |
| D-01 | Circular current is exclusively a ratchet effect | 2 | Partially Supported | Major | Medium |
| D-02 | Gate dependence follows from the theory | 2 | Partially Supported | Major | Medium |
| D-03 | Sign change explained by the cube of the charge | 2 | Unsupported | Major | Medium |
| D-04 | Shift of the zero attributed to electrons | 2 | Unsupported | Minor | Medium |
| D-05 | Frequency ratio for electrons | 2 | Partially Supported | Minor | High |
| D-06 | Hole ratio and valence-band nonparabolicity | 1 | Unsupported | Minor | Medium |
| D-07 | Theory describes the data at both signs of gate voltage | 2 | Partially Supported | Major | Medium |
| D-08 | Positive-gate current carried by Weyl fermions | 3 | Unsupported | Major | Medium |
| D-09 | Fermi level regimes covered | 2 | Supported | none | Medium |
| D-10 | Chirality drives the current | 3 | Partially Supported | Major | Medium |
| E-01 | Cited prior circular photocurrents | 1 | Partially Supported | Cosmetic | High |
| E-02 | Efficient generation | 1 | Unsupported | Minor | Medium |
| E-03 | Outlook for devices | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mönch et al., Nano Lett. 25, 476 (2025) | full_text | confirmed |
| C-002 | Nalitov et al., Phys. Rev. B 86, 115301 (2012) | full_text | confirmed |
| C-003 | Qiu et al., Nat. Nanotechnol. 15, 585 (2020) | full_text | confirmed |
| C-004 | Yahniuk et al., Phys. Rev. B 109, 235428 (2024) | full_text | confirmed |
| C-005 | Niu et al., Nano Lett. 23, 8445 (2023) | full_text | confirmed |
| C-006 | Niu et al., Nano Lett. 23, 3599 (2023) | full_text | confirmed |
| C-007 | Couder, Phys. Rev. Lett. 22, 890 (1969) | abstract | unverified |

## Appendix C: Limits of this review

- [28], [23], [27], [12], [24] were read as arXiv preprints; [13] as the published text with figure values from its preprint; [26] only as an abstract, so the 0.19 m0 mass is unverified.
- Values read from plots carry roughly ±5 to ±20 nA/W.
- The intrinsic-current conversion, plasmon frequencies and Fermi energies are this review's estimates with stated assumptions.
- No raw data, device simulation or second device was available.
- Records of background references without printed identifiers were not checked.
