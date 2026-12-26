# Review of "A Multidimensionally tunable Moiré Cavity Microscope"

| | |
|---|---|
| Paper | arXiv:2612.17596v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents an open Fabry-Pérot cavity with a one-dimensional grating on each mirror that can be displaced, rotated and separated, and with a perovskite flake added for polariton experiments. The measured spectra show that displacing the gratings changes the first gap strongly and that rotating them changes stripe modes into two-dimensionally modulated ones. Several stronger readings do not follow. The gratings are 85 and 170 nm deep, so at half-period displacement their first Fourier components cannot cancel: the paper's own simulation keeps a gap there, and no gap inversion can occur. Two rotated gratings form an exactly periodic lattice, so a delocalized-to-localized transition is not shown. The strong-coupling evidence is in supplementary material that was not available. The stated tuning precision is not backed by repeatability or drift figures.

**In plain language.** The instrument moves two finely grooved mirrors against each other and records how light trapped between them behaves. It clearly can change that behaviour. But because one set of grooves is twice as deep as the other, sliding them cannot fully switch off the effect the way the paper describes. And the claims that rotating them traps light or controls its flow need more measurements.

## 2. What the paper establishes

- A tunable two-grating open cavity in which displacement, twist and length can be set to several values (A-01, in that narrower form).
- A gapped one-dimensional lattice dispersion for one grating against a plane mirror, and mode back-folding at about 4.4 µm length with a 0.14 eV free spectral range that agrees with hc/2L (A-03, A-04).
- A large reduction of the first gap, from about 20 meV to below about 10 meV, as the displacement goes to half a period (B-01, narrowed), with a linear crossing of folded branches (B-05) and RCWA calculations that reproduce the sequence (B-08). The series of measured spectra against calculated ones is a well-designed comparison.
- One-dimensional behaviour for parallel gratings (C-02) and a change to two-dimensional real-space patterns on rotation (C-01, narrowed).
- A visibly narrower emission spot at 45° than at 0° in one pair of images (D-06): full width at half maximum about 7 µm against 13 µm.
- The cited room-temperature condensation in the same perovskite exists (E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Unequal grating depths rule out cancellation, closure and inversion (B-01, B-02, B-03, B-06)

The cavity length is the separation plus both surface profiles. To first order its first harmonic is proportional to |d_b + d_t exp(-2πiΔ/Λ)|. With the stated depths, d_b = 170 nm and d_t = 85 nm, this is 255, 147 and 85 (nm) at Δ = 0, Λ/3 and Λ/2. The minimum is one third of the maximum, not zero. The paper's simulation at Δ = Λ/2 (Fig. 2J) agrees: a break of about 9 meV remains at |ky/k0| ≈ 0.17, against about 23 meV at Δ = 0 (Fig. 2G; read ±3 meV). The measured Fig. 2F keeps a weak dip and kink there. So "odd Fourier components of the cavity cancel" and "eventually closes" are contradicted, and the abstract's "emergence and closure" holds only as emergence and strong narrowing. The SSH picture needs the coupling path to pass through zero [C-005]; here it circles a point away from zero, so the band edges do not exchange. The conclusion assumes that the two profiles have the same shape and that the fabricated depths are near nominal. AFM harmonic amplitudes (Fig. S4, Table S1) would settle it.

![Fig. 2 panels: simulated and measured spectra with the residual break](figures/fig2_halfperiod.png)

*What to look at: near ky/k0 = ±0.17, the break that remains in the simulation at Δ = Λ/2 (J) and the weak dip in the measurement (F). From Fig. 2 (G, J, F) of Pashaei Adl et al., arXiv:2612.17596v1; cropped, rearranged and relabelled.*

#### I-2: The second gap at ky/k0 = 0.4 is not identified (B-04)

A lattice of period Λ/2 has its first zone boundary at λ/Λ = 0.32 at 1.935 eV. Scaled by the offset seen at the first gap (0.18 measured against 0.16), one expects about 0.36. The paper places the gap at 0.40. An anticrossing between different longitudinal-mode families is an untested alternative, and Fig. 2J shows no corresponding clear gap. A folded-band overlay and the gap width against Δ would resolve it.

#### I-3: A localisation transition is not shown (C-01)

Two gratings with non-parallel wavevectors give a cavity length that is exactly periodic in two dimensions at every non-zero angle. Ideal eigenmodes are then Bloch waves. Localisation in the work cited for moiré lattices uses incommensurate two-dimensional sublattices [C-001]. Fig. 3H,L show periodic spot arrays spread over tens of micrometres, and no localisation length is given. What is shown is a change from stripe to two-dimensionally modulated modes.

#### I-4: The tuning is not quantified (A-01)

The abstract says "continuous, high-precision control". The main text states 'nanometer-scale precision' (p.4) but gives spectra at discrete settings and no measured resolution, repeatability, twist accuracy or drift rate. Experiment and simulation differ by about 50 to 60 meV in Fig. 3, attributed to drift. A MEMS photonic-crystal device with in-situ twist has been reported [C-002], so the capability is plausible, but its performance here is not documented.

#### I-5: Strong coupling and moiré polaritons rest on unavailable material (D-02, D-03, D-04, D-05)

The anticrossing is said to be in Fig. S8C, taken with a planar mirror. The main text gives no exciton energy, coupling strength or detuning. Fig. 4A,B compare reflectivity of an empty cavity with PL of a loaded one at opposite momenta; mirrored, their upper branches differ by about 17 to 38 meV between |ky/k0| = 0.2 and 0.3. Fig. 4C shows irregular streaks with no comparison to the 3.9 µm moiré period expected at 30°. A length series of PL and reflectivity on the loaded moiré cavity with a coupled-mode fit would settle this.

#### I-6: Twist control of transport is not isolated (D-07, D-08)

One steady-state image each at 0° and 45°, without pump power, position, detuning, repeats or a return to 0°. The link to band flattening (D-07) uses passive-cavity data from the supplement. The mass ratio (1.8) is close to the width ratio (1.8), but no loaded-device bands or lifetime are shown, and a heavier mass slows spreading without localising states in a periodic lattice. An angle series at fixed detuning and position, returning to 0°, with loaded-cavity dispersion and lifetime, would test it.

#### I-7: Effective masses cannot be checked, and their order is unexpected (C-08, C-09)

The values 6.32, 11.30 and 9.71 × 10⁻⁶ m0 at 0°, 45° and 90° rest on Fig. S7. In a weak-lattice model with a 2:1 depth ratio, the mass along x is at least as large at 90° as at 45°, because at 90° the deeper grating lies fully along x (m45/m0 = 1.10 and m90/m0 = 1.18 at V/E_r = 0.15, E_r ≈ 60 meV). The measured order is the reverse. The direction used at 45° and 90° is not stated, and cavity length may differ between settings, so this is a question for the authors and not a contradiction.

## 4. Minor and cosmetic points

- A-02: the mirrors and active medium differ between experiments (planar top, five-pair lattices, an 8.5-pair lattice mirror).
- A-05: agreement with simulation is not a test of reproducibility.
- A-06: no subwavelength separation is documented.
- B-07, C-07: the full-period sweep and planar-mirror control are in the unavailable supplement.
- C-03: the 45° gaps are not marked or measured.
- C-04: "isotropic" gaps are not expected for unequal depths, and no widths are given.
- Fig. 3D,H,L are plotted at about 2.01 to 2.12 eV, above the lowest bands of Fig. 3B,F,J (1.92 to 1.95 eV); the text should say which states they show.
- C-05, C-06: offsets of tens of meV are not quantified or explained by a drift measurement.
- D-01: the cited source gives a binding energy of 100 ± 10 meV, not "in excess of" 100 meV [C-004].
- D-06: the 18 µm extent has no stated definition.
- E-01: in-situ twist by MEMS and mechanical means is not mentioned where prior approaches are described [C-002, C-010].
- E-03: the polariton part of the outlook depends on I-5.
- The green stripe overlay in Fig. 4E is drawn at about 40°, not 45°.
- The Fig. 2 caption uses a/2 where the text uses Λ/2. Page 3 gives 45° between the lattices while later experiments use 0°, 30°, 45° and 90°.

## 6. References

Lackner [30], Xing [29], Jin [28], Struve [33], Mędrzycka [32] and Quard [25] support their use. Asbóth [31] supports the textbook SSH statement; its conditions are not met by this device. Adl [34] supports the binding energy only as about 100 meV (abstract read). Wang [12] is cited appropriately as background; its criterion for localisation is not met here. The published Tang article [24] was not opened; a related earlier preprint, arXiv:2312.09089, was read; it has a different title and was not confirmed to be the same work.

## 7. Methods

Independent positioning of two gratings, momentum-resolved reflectivity and RCWA with measured surface shapes are sound choices and give clear spectra. Missing: calibration and drift figures, gap widths and residuals, thresholds for the tomography, a quantitative localisation or periodicity measure, strong-coupling analysis in the main text, repeat and matched-condition transport measurements, and a data or code statement.

## 8. What would settle the open questions

The first three form the smallest set that resolves the Major findings on the headline claims.

1. AFM first-harmonic amplitudes of both gratings and fitted gap widths against Δ over a full period (I-1, I-2).
2. Length-dependent PL and reflectivity of the loaded moiré cavity with a coupled-mode fit (I-5).
3. Transport against twist angle at fixed detuning and position, with repeats and return to 0° (I-6).
4. Participation ratio or decay length against illuminated area (I-3).
5. Swept maps with repeatability and drift data (I-4).
6. The mass fits with direction, range and cavity length (I-7).
7. The supplementary material, which may already answer several of these.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: continuous, high-precision control | established in part |
| B-01: emergence and closure of SSH-like gaps | established in part |
| C-01: delocalized-to-localized transition | established in part |
| D-03: moiré polariton modes at ambient conditions | not established (cannot evaluate: supplement missing) |
| D-08: in-situ control of polariton transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Continuous high-precision control | 2 | Partially Supported | Major | Medium |
| A-02 | One device for all parameters | 1 | Partially Supported | Minor | Medium |
| A-03 | Single-lattice band structure | 1 | Supported | none | High |
| A-04 | Back-folding at long cavity | 1 | Supported | none | High |
| A-05 | Simulation shows reproducibility | 1 | Unsupported | Minor | High |
| A-06 | Stable subwavelength operation | 2 | Unsupported | Minor | Medium |
| B-01 | Gap emergence and closure | 2 | Partially Supported | Major | Medium |
| B-02 | Primary gap closes, gapless state | 2 | Contradicted | Major | Medium |
| B-03 | Odd components cancel | 2 | Contradicted | Major | High |
| B-04 | Second gap at 0.4 | 2 | Unsupported | Major | Medium |
| B-05 | Dirac-cone-like feature | 1 | Supported | none | Medium |
| B-06 | Gap inversion | 2 | Contradicted | Major | Medium |
| B-07 | Periodic evolution over one period | 2 | Cannot Evaluate | Minor | High |
| B-08 | RCWA reproduces displacement series | 1 | Supported | none | Medium |
| C-01 | Delocalized-to-localized transition | 2 | Partially Supported | Major | High |
| C-02 | Aligned lattices: 1D behaviour | 1 | Supported | none | Medium |
| C-03 | 45 degrees: gaps in both directions | 2 | Partially Supported | Minor | Medium |
| C-04 | Isotropic gaps at 90 degrees | 1 | Unsupported | Minor | Medium |
| C-05 | Simulation fidelity shows control | 1 | Partially Supported | Minor | High |
| C-06 | Offsets come from drift | 1 | Unsupported | Minor | Medium |
| C-07 | Planar-mirror control | 1 | Cannot Evaluate | Minor | High |
| C-08 | Effective mass values | 2 | Cannot Evaluate | Major | Medium |
| C-09 | Mass tunable in situ | 2 | Cannot Evaluate | Major | Medium |
| D-01 | Exciton binding energy | 1 | Partially Supported | Minor | Medium |
| D-02 | Polariton formation in planar cavity | 2 | Cannot Evaluate | Major | High |
| D-03 | Moiré polaritons at ambient | 2 | Cannot Evaluate | Major | Medium |
| D-04 | PL agrees with reflectivity | 2 | Partially Supported | Major | Medium |
| D-05 | Emission follows superlattice | 2 | Unsupported | Major | Medium |
| D-06 | Spot images at 0 and 45 degrees | 2 | Partially Supported | Minor | Medium |
| D-07 | Band flattening explains localization | 2 | Cannot Evaluate | Major | Medium |
| D-08 | Twist control of transport | 2 | Partially Supported | Major | Medium |
| E-01 | Gap in prior art | 1 | Partially Supported | Minor | Medium |
| E-02 | Condensation within reach | 1 | Supported | none | Medium |
| E-03 | Route to room-temperature platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Wang et al., Localization and delocalization of light in photonic moiré lattices, Nature 577, 42 (2020) | full_text | confirmed |
| C-002 | H. Tang et al., On-Chip Multidimensional Dynamic Control of Twisted Moiré Photonic Crystal for Smart Sensing and Imaging, arXiv (2023) | full_text | confirmed |
| C-003 | M. Struve et al., Room-temperature polariton condensate in a quasi-2D hybrid perovskite, Nat. Commun. 17, 1261 (2026) | full_text | confirmed |
| C-004 | H. P. Adl et al., Tunable Room-Temperature Polaritons in the Very Strong Coupling Regime in Quasi-2D Ruddlesden-Popper Perovskites, Adv. Opt. Mater. 13, e01392 (2025) | abstract | confirmed |
| C-005 | J. K. Asbóth, L. Oroszlány, A. Pályi, A Short Course on Topological Insulators, arXiv (2015); book 2016 | full_text | confirmed |
| C-006 | F. Jin et al., Exciton polariton condensation in a perovskite moiré flat band at room temperature, Sci. Adv. 11, eadx2361 (2025) | abstract | confirmed |
| C-007 | C. Xing et al., Observation of condensed moiré exciton polaritons in twisted photonic lattices at room temperature, arXiv (2024) | full_text | confirmed |
| C-008 | L. Lackner et al., Tunable exciton-polaritons emerging from WS2 monolayer excitons in a photonic lattice at room temperature, Nat. Commun. 12, 4933 (2021) | full_text | confirmed |
| C-009 | J. Mędrzycka et al., Engineering Tunable Synthetic Su-Schrieffer-Heeger Chains in Liquid Crystal Microcavities, arXiv (2026) | full_text | confirmed |
| C-010 | H. Quard et al., Twist-Reconfigurable van der Waals Moiré Photonic Crystals, arXiv (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material (Sections 1.2, 2.1-2.3, Figs. S2-S8, Table S1) and no ancillary files. Seven claims are Cannot Evaluate for this reason.
- Values from figures were read from embedded raster images; reading uncertainties are about ±0.02 in ky/k0 and ±3 to ±10 meV.
- The depth argument uses nominal depths and first-order coupling; the mass comparison is a simplified scalar model.
- Adl [34] and Jin [28] were read as abstracts. The published Tang article [24], most background references and [36], [37] were not opened.
- C-005 was read as the arXiv lecture notes and C-001 and C-008 as arXiv versions, not the published ones.
- Phases 0 to 6 ran in one context; Phase 7 was done in a separate context.
