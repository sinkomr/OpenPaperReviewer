# Review of "Gate-Tunable Giant Negative Magnetoresistance in Tellurene Driven by Quantum Geometry"

| | |
|---|---|
| Paper | arXiv:2512.13413v1 |
| Notices on the paper | none found on the arXiv page or in the Crossref record of the journal version (doi:10.1038/s41467-026-74066-0, not itself reviewed) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports large negative magnetoresistance (MR) in gated n-type tellurene up to 32 T and attributes it to a quantum-metric enhancement of diffusion driven by a new Drift-Zeeman spin coupling. The measurements show a real, gate-dependent fall of resistance, roughly 50% at low density near 21 T, that vanishes near 54 K and is absent for holes. The largest falls (90% and more) occur where the Hall resistance reaches a quantum Hall value. The proposed explanation is not established, for one main reason: with the paper's own Hamiltonian and metric, both taken at the same field, the geometric term does not depend on a field normal to the film. The fitted parabolas hold only below about 20 T, no size is predicted, and quantum Hall and electron-interaction explanations are not excluded.

**In plain language.** In very thin tellurium crystals, a strong magnetic field can make electricity flow much more easily. The measurements showing this look informative. The paper's new explanation does not follow from its own equations, and known effects could produce much of what is seen.

## 2. What the paper establishes

- n-type gated tellurene shows negative high-field MR while p-type shows positive MR in the same system (A-05).
- Quantum Hall features at ν = 3, 4, 6 in the Hall resistance (A-07), and a conduction-band Weyl node consistent with DFT and earlier work (A-11).
- The effect nearly vanishes, or turns slightly positive, for B along the in-plane x axis within ±10 T (B-02), and disappears near 54 K, also in a second device (B-05).
- In narrower form: Rzz falls by 90% or more at some gate voltages (A-01); a smooth negative MR is stronger at low density (A-04); a small effect persists in the y-z plane (B-01).

The two-axis rotation data, the electron/hole contrast and the temperature series are useful measurements whatever their explanation.

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed mechanism does not give the claimed field dependence (C-03)

The B² resistance drop comes from multiplying a field-dependent (Δε)² by a quantum metric held at zero field. For B normal to the film the exact product is λz²dx²/|d|² ≤ λz², and B only shifts the momentum (algebra from SI Eqs. 62-63; the reviewer's Fermi-surface integral over both bands is independent of the shift while the Fermi level is above the node). Resolution: recompute Eq. (6) with gij(k, B).

#### I-2: The Drift-Zeeman interaction is not established (C-02, C-01)

The derivation discards a term of the same perturbative order, replaces the denominator by a bandwidth, and never gives a magnitude. Its premise, a uniform in-plane polarization, is not a property of bulk Te, which is nonpolar [C-005]; a thin film may permit a surface-related polarization along x [C-005, C-010], but no screened field is estimated for these films.

#### I-3: The angle data do not test an (E×B)² law (B-03)

E is never varied. |E×B|² is constant in the y-z plane, where the data vary about fivefold; the fit relies on the anisotropy of γ, fitted to those same data. A dependence on the normal field plus a longitudinal remainder describes the same data, and negative longitudinal MR in Te has been ascribed to the chiral anomaly [C-004].

#### I-4: The agreement with the model does not test it (D-02)

No value of C is predicted from the theory, and the curves have free amplitudes. In Fig. 5b the "theory" parabolas follow the low-density data only up to about 18 T: they run on to zero resistance near 28 T while the measured resistance rises to as much as 8.4 kΩ (with C ≈ 9 Ω/T² and R0 ≈ 6.9 kΩ the formula gives about −2.3 kΩ at 32 T). The paper says the resistance turns positive toward the quantum limit but states no fit window.

![Fig. 5b: data and fitted parabolas](figures/fig5b_theory_vs_data.png)

*What to look at: the solid lines end at zero near 28 T; the symbols turn upward near 21 T. From Fig. 5b of Silva Neto et al., arXiv:2512.13413v1; cropped.*

#### I-5: Known mechanisms are not excluded (E-01, E-02)

Rzz → 0 with quantized Rzx is a quantum Hall state, as reported by overlapping authors for such films [C-001]. The electron-interaction correction gives parabolic negative MR, ρxx = 1/σ0 + (μB)²δσee/σ0² [C-002, C-003]. The reviewer's estimate for the lowest-density curve (assumed m* = 0.11 m0, L/W = 1) gives about 4 kΩ at 20 T against about 3.7 kΩ observed; it changes roughly in proportion to L/W, which is not given, so it shows only that the order of magnitude is not negligible. A tensor analysis with the ln T test would decide.

![Fig. 2a,b: Rzz and Rzx](figures/fig2ab_rzz_rzx.png)

*What to look at: at 32 T the curves whose Rzz is near zero have Rzx near the ν = 4 line. From Fig. 2a,b of Silva Neto et al., arXiv:2512.13413v1; cropped.*

### 3.2 Major

#### I-6: The headline size and density dependence need narrowing (A-01, A-04)

The 90% figure includes quantum Hall minima; smooth negative MR is about 50% at low density. The density trend is not monotonic at 32 T and does not by itself point to quantum geometry.

#### I-7: The record statement (A-02)

No comparison class with previous best values is established, and three entries of the comparison list do not match their sources.

#### I-8: Fit terms (D-03)

The discarded F0|B| term is even in B, so it is not an antisymmetric artefact, and by a rough reading of Fig. S1 it is comparable in size to the quadratic term.

#### I-9: Derived scalings and constants (D-04, D-05, D-06)

The λ anisotropy depends on the unestablished C ∝ λ⁶ relation. The V^-5/2 law uses ⟨g⟩ ∝ 1/√n where SI Eq. (63) gives 1/n, and a top-gate voltage that is negative. The 2D→3D crossover needs Lφ < d, while the paper's Lφ, quoted at another back-gate voltage, extrapolates to 40 nm or more against d ≤ 20 nm.

#### I-10: Temperature as confirmation (B-06)

Suppression with temperature is shared by all the alternatives.

## 4. Minor and cosmetic points

- A-09, D-01: the −B² form holds for the low-density background below the turnover; state the window.
- C-04: the quantum-limit saturation is a heuristic and would not by itself give the upturn.
- A-03: field range ends at 32 T in the data; low-density curves turn upward at 21-27 T.
- A-06: no parameters for the two-channel fits; ref. [27] concerns n-type devices [C-009].
- A-08: Hall slopes give about 1.7e12 to 5e12 cm^-2, not 2e12 to 1e13.
- A-10, B-04, D-07, D-08, E-06: assertions needing caveats.
- E-03, E-04, E-05: comparison citations that report another sign, material or system [C-006, C-007, C-008].
- Ref. [10] attributes its negative MR to the chiral anomaly under pressure, not to anisotropic scattering [C-012]; ref. [36] concerns silicon borides [C-016]; the MoS2 value from ref. [8] was not found in its preprint (unverified) [C-011].
- Fig. 5b legend covers −4 to +1 V, caption −4 to +4 V; Vbg is 18 V in Fig. 5f and 16 V in Fig. 3d; Fig. S1 and Fig. 3 define θ differently; SI cites Eq. (89), which does not exist; twisted bilayer graphene value has no reference; C(θ=0) = 2.7 and C(φ=0) = 6.0 Ω/T² without stating that R differs.

## 6. References

Ref. [28] supports its use and also supplies the main alternative. Ref. [24] supports a calculated polarization in a two-layer film only. Refs. [13] and [11] do not support their comparison values; [9] (preprint) concerns another system. Ref. [40] could not be read, and ref. [8]'s value could not be confirmed. Records of all references with a DOI match.

## 7. Methods

Sound: both resistance components measured to high field, electron/hole contrast, two rotation planes, temperature series, a second device, and a written description of the angle-fit procedure. Gaps: no tensor analysis, plateau regions inside the headline number, discarded fit term and unreported exclusions, no device table or data statement, and a theory that neglects the field dependence of the metric and the Hall response.

## 8. What would settle the open questions

1. (Critical) Recompute the geometric conductivity with gij(k, B), and the full tensor.
2. (Critical) Invert measured Rzz, Rzx to σxx, σxy; test the background for (μB)² ln T and mark quantized regions.
3. (Critical) Vary the transverse field (asymmetric gating or strain) and test C ∝ E².
4. Contact-configuration tests for B parallel to current.
5. Release data, device table, all fit parameters and exclusions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Giant negative MR reaching −90% | established in part |
| A-04: Suppressed away from the Weyl node | established in part |
| B-03: Dependence on (E×B)² | not established |
| C-02: Drift-Zeeman interaction | not established |
| C-03: Quantum-geometric diffusion lowers R with field | contradicted |
| D-02: Excellent agreement with the model | not established |
| E-01: Not reducible to WL or semiclassics | not established |
| E-02: New quantum-geometric memory effect | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Giant negative MR reaching −90% | 3 | Partially Supported | Major | High |
| A-02 | Record-breaking | 3 | Unsupported | Major | Medium |
| A-03 | Persists over a wide field range | 2 | Partially Supported | Minor | High |
| A-04 | Suppressed away from the Weyl node | 2 | Partially Supported | Major | High |
| A-05 | NMR for electrons, PMR for holes | 1 | Supported |  | High |
| A-06 | Two-channel fit of the p-type data | 1 | Partially Supported | Minor | Medium |
| A-07 | Quantum Hall plateaus | 1 | Supported |  | Medium |
| A-08 | Density range of the top-gate sweep | 1 | Contradicted | Minor | Medium |
| A-09 | All curves parabolic | 2 | Partially Supported | Minor | High |
| A-10 | NMR suppressed in the quantum limit | 2 | Unsupported | Minor | Medium |
| A-11 | Weyl node in the conduction band | 1 | Supported |  | Medium |
| B-01 | NMR for all y-z orientations | 2 | Partially Supported | Minor | High |
| B-02 | No NMR for B along x | 2 | Supported |  | Medium |
| B-03 | Dependence on (E×B)² | 3 | Unsupported | Critical | High |
| B-04 | No Zeeman splitting under tilt | 2 | Partially Supported | Minor | Medium |
| B-05 | NMR vanishes near 54 K | 1 | Supported |  | High |
| B-06 | Temperature dependence confirms quantum geometry | 3 | Unsupported | Major | High |
| C-01 | Lone-pair polarization field | 3 | Unsupported | Major | Medium |
| C-02 | Drift-Zeeman interaction | 3 | Unsupported | Critical | Medium |
| C-03 | Quantum-geometric diffusion lowers R with field | 3 | Contradicted | Critical | High |
| C-04 | Saturation in the quantum limit | 2 | Unsupported | Minor | Medium |
| D-01 | Data fitted by R0 + F·B − C·B² | 2 | Partially Supported | Minor | High |
| D-02 | Excellent agreement with the model | 3 | Unsupported | Critical | High |
| D-03 | Antisymmetric term is an artefact | 2 | Contradicted | Major | High |
| D-04 | Spin-orbit anisotropy from C(θ) | 3 | Unsupported | Major | Medium |
| D-05 | V^-5/2 scaling | 3 | Unsupported | Major | High |
| D-06 | Dimensional crossover in C(T) | 3 | Unsupported | Major | Medium |
| D-07 | Hole accumulation at low Vtg | 2 | Unsupported | Minor | Medium |
| D-08 | DFT anisotropy | 1 | Partially Supported | Minor | Low |
| E-01 | Not reducible to WL or semiclassics | 3 | Unsupported | Critical | High |
| E-02 | New quantum-geometric memory effect | 3 | Unsupported | Critical | High |
| E-03 | WTe2 negative MR | 1 | Contradicted | Minor | High |
| E-04 | Bi2Se3 negative MR | 1 | Unsupported | Minor | High |
| E-05 | WS2/WSe2 negative MR | 1 | Unsupported | Minor | Medium |
| E-06 | Device applications | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Qiu et al., Quantum Hall effect of Weyl fermions in n-type semiconducting tellurene, Nature Nanotechnology 15, 585 (2020) | full_text | confirmed |
| C-002 | Li et al., Magnetoresistance of a 2D electron gas caused by electron interactions in the transition from the diffusive to the ballistic regime, Phys. Rev. Lett. 90, 076802 (2003) | full_text | confirmed |
| C-003 | Paalanen, Tsui, Hwang, Parabolic magnetoresistance from the interaction effect in a two-dimensional electron gas, Phys. Rev. Lett. 51, 2226 (1983) | abstract | confirmed |
| C-004 | Zhang et al., Magnetotransport signatures of Weyl physics and discrete scale invariance in the elemental semiconductor tellurium, PNAS (2020) | full_text | confirmed |
| C-005 | Luo et al., Hidden integer quantum ferroelectricity in chiral Tellurium (preprint, 2025) | full_text | confirmed |
| C-006 | Ali et al., Large, non-saturating magnetoresistance in WTe2, Nature 514, 205 (2014) | full_text | confirmed |
| C-007 | He et al., Impurity effect on weak antilocalization in the topological insulator Bi2Te3, Phys. Rev. Lett. 106, 166805 (2011) | full_text | confirmed |
| C-008 | Xu et al., Interplay between topology and correlations in the second moiré band of twisted bilayer MoTe2, Nature Physics 21, 542 (2025) | full_text | confirmed |
| C-009 | Niu et al., Bilayer quantum Hall states in an n-type wide tellurium quantum well, Nano Letters 21, 7527 (2021) | full_text | confirmed |
| C-010 | Fontana et al., Quantum geometry and the electric magnetochiral anisotropy in noncentrosymmetric polar media, Phys. Rev. Lett. 135, 106602 (2025) | full_text | confirmed |
| C-011 | Cui et al., Multi-terminal transport measurements of MoS2 using a van der Waals heterostructure device platform, Nature Nanotechnology 10, 534 (2015) | full_text | unverified |
| C-012 | Li et al., Pressure-induced topological phase transitions and strongly anisotropic magnetoresistance in bulk black phosphorus, Phys. Rev. B 95, 125417 (2017) | full_text | confirmed |
| C-013 | Porlles and Chen, Quantum geometric origin of the Meissner effect and superfluid weight marker, Phys. Rev. B 112, 054511 (2025) | full_text | confirmed |
| C-014 | Ramirez, Colossal magnetoresistance, J. Phys. Condens. Matter 9, 8171 (1997) | abstract | confirmed |
| C-015 | Blinowski et al., Magnetooptical investigation of the conduction band in tellurium, J. Phys. France 38, 1139 (1977) | metadata | unverified |
| C-016 | Liang et al., Prediction of superconductivity in pressure-induced new silicon boride phases, Phys. Rev. B 101, 014112 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed; the journal version was not opened and may differ.
- No raw data; plot readings carry the stated uncertainties.
- Published versions of most sources were not opened; preprints were read. C-003, C-014, C-016 were read as abstracts only; C-015 was not read; C-011 is unverified.
- C-005 is a preprint.
- Readings of Fig. 2b and the fit behaviour were re-checked from page renders, not data.
- The Hamiltonian algebra and estimates are the reviewer's own and should be checked by an expert; the interaction estimate depends on unstated device geometry.
- Record checks cover references with a DOI.
