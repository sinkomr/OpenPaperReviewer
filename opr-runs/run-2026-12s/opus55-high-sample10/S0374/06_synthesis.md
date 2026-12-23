# Review of "Anharmonic Lattice Dynamics and Anisotropic Electron-Phonon Coupling in Quasi-1-Dimensional Charge Density Wave Ta2NiSe7"

| | |
|---|---|
| Paper | arXiv:2609.05129, version v1 (4 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-22) |
| Review | standard; 2026-12-22 to 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Three sources (C-001 to C-003) were read in full and confirmed, and Phase 7, run in a separate fresh-context agent, re-checked their quotations. The publisher pages of refs. [27], [23], [19] and [13] could not be reached, and refs. [2], [39], [49]–[52] and Lüdecke et al. were checked by record only, so statements resting on them are marked unverified. No Critical finding rests on an unverified source.

## 1. Summary

The paper combines Cp, transport, DFT and temperature- and polarization-dependent Raman measurements on Ta2NiSe7. It claims that e-ph coupling along the b-axis is more than five times that along c, and that anharmonicity is three times larger along c. From these it concludes that directional e-ph coupling drives the CDW and that anisotropic anharmonicity stabilizes its incommensurability.

The measurements hold up. There is a CDW transition at about 61 K (A-03, A-05), and many new Raman modes and phonon anomalies appear at TICDW (D-01, D-07, D-11). A large softening, broadening and intensity growth of the ~50 cm⁻¹ response in the bb channel is the strongest new observation (Fig. 7a,c).

The directional conclusions do not hold. They are drawn from comparing the same q ≈ 0 phonon measured with light polarized along b and along c (E-06, E-10). Polarization selects Raman-tensor elements; it does not select a crystal direction along which a phonon couples. The paper's own data show the "same" N3 mode at 48.0 cm⁻¹ (HO) and 57.9 cm⁻¹ (VO) at 3.5 K, so the two fits follow different spectral features. In addition:
- The e-ph model is borrowed from a gapless Weyl semimetal. It contains no TICDW or gap, and its source drops it where a gap exceeds ħω, which applies to the partially gapped CDW state in part (E-02). Its λ is a frequency in cm⁻¹ (E-04).
- The quoted ratios are not what the tables give: 4.2 ± 0.6, not more than five (E-05); and "threefold" holds only for N3, with N6 reversed (E-09).
- The mechanistic and anharmonicity conclusions have no calculation or measurement of their own (F-01, F-02, F-03).

**In plain language.** The authors cooled crystals of a chain-like metal through a charge-density-wave transition at 61 K and watched how its lattice vibrations changed, using light polarized along or across the chains. They see clear changes at the transition, and those observations are sound. They then treat the light's polarization as if it singled out a direction in the crystal along which electrons and vibrations interact, and conclude that this interaction is five times stronger along the chains. Their own data show that the two polarizations are tracking different features, and the numbers in their tables give about four, not five. The bigger claims about what drives and stabilizes the charge-density wave are not tested by any calculation or measurement in the paper.

## 2. What the paper establishes

- **A CDW transition at about 61 K** (A-03, A-04, A-05). There is a clear Cp peak at 60.5 ± 0.5 K and a dR/dT anomaly at 58–62 K. The transition's incommensurability comes from the literature [C-001].
- **Structure and phase purity** (A-01, A-02). C2/m with the quoted lattice parameters, phase-pure at XRD level. The quoted cell volume does not follow from the parameters (cosmetic).
- **Electronic structure** (B-01 to B-03, B-07). The DFT band structure is metallic, with Ta-d/Se-p states at EF and small anisotropic Fermi pockets. The unstable phonon region is dominated by Ta2. This agrees with ARPES [C-001].
- **Axis identification by polarized Raman** (C-04). Ag polar plots and orientation-selective modes give the b and c axes, consistent with the needle axis.
- **CDW Raman signatures** (D-01, D-06, D-07, D-09, D-11). New modes appear below TICDW, more in bb (14) than in cc (5). Normal-mode frequencies deviate from anharmonic fits by 0.2–0.8 cm⁻¹ below TICDW, two to eight times the error bars. Mode intensities peak at TICDW. Together these establish lattice reconstruction at the transition. Raw spectra are shown at several temperatures (Figs. 5a, S3, S5a), and temperature steps through 61 K are fine. Both are strengths of the data.
- **The gap-ratio arithmetic** (A-06) and the ARPES-based statement that nesting at q does not explain the CDW (A-08), both reproduced or confirmed [C-001].
- **A large polarization-dependent anomaly near 50 cm⁻¹.** In bb, the N3-labelled feature softens from about 56 to 48 cm⁻¹ below TICDW, with a FWHM peak of 12 cm⁻¹ near 58 K. In cc the change is weak. This is the strongest observation in the paper. It is established as an observation (E-01, E-11 in their narrower forms), though not as a measure of directional coupling.

## 3. Main problems

### 3.1 Critical

#### I-1: Light polarization read as a crystal direction; HO and VO fits follow different features (E-06, E-10, F-03)

The paper treats λ and δ fitted in HO (Eᵢ ∥ b) and VO (Eᵢ ∥ c) as e-ph coupling and anharmonicity "along b" and "along c" (p. 10).
- In backscattering at q ≈ 0, the polarization selects Raman-tensor components of one phonon. It changes the phonon's intensity, not its frequency or self-energy (SI p. 5 tensor form).
- The paper's data show this premise fails in the opposite direction. The N3 mode is at 48.0 ± 0.2 cm⁻¹ in HO (Fig. 7a) and 57.9 ± 0.3 cm⁻¹ in VO (Fig. S4d) at 3.5 K. The two values nearly coincide at 300 K (56.4 and 57.1). The fitted ω0 values differ by more than 3σ (58.48 ± 0.54 against 60.86 ± 0.27; Tables S2, S3).
- A Fano shift (≈ Γ/|q| ≈ 0.4 cm⁻¹ at 4 K) cannot account for 10 cm⁻¹.
- The authors could reply that polarized Raman intensities in anisotropic crystals encode anisotropic e-ph matrix elements, the approach of [28] for Ta2NiSe7 flakes. That reading bears on intensities. λ and δ here come from ω(T), the phonon's self-energy, which a single phonon has only once.
- So below TICDW the two fits follow different spectral features. In HO the dominant line near 48 cm⁻¹ is the strongest peak of the 3.5 K spectrum, next to Z1* at 55 cm⁻¹ (Fig. S3a; Table S1).
- The λ and δ ratios therefore compare different excitations, not one property along two directions. The δ ratios are in any case mixed across modes: 2.96 (N3), 0.64 (N6), 1.2–1.3 (N14–N19).
- F-03, the Conclusion's "governed … by direction-dependent anharmonic lattice interactions", rests on both premises.

What would resolve it: joint fits of the HO and VO spectra at 30–70 cm⁻¹ with shared mode frequencies, and a direction-resolved probe of coupling, such as IXS phonon linewidths along b* and c* or ARPES along k_b and k_c.

#### I-2: Mechanism claims without q-resolved evidence (F-01, F-07, B-08)

The abstract says that strong directional coupling "establishes lattice-driven electronic instability as primary mechanism" (F-01). Sec. 2.5 says that the phonon anomalies "provide evidence of e-ph coupling to drive the CDW" (F-07). The DFT is said to "identify … dominant channels mediating the anisotropic e–ph interaction" (B-08).
- No χ0(q), no e-ph matrix element and no λ(q) is computed (SI I.G).
- q ≈ 0 phonon anomalies show that phonons couple to the CDW, which any CDW with a lattice distortion produces. They do not show what drives it.
- The literature names the q-dependent susceptibility and coupling as the deciding quantities [C-003].
- An ARPES study the paper cites proposes a 2q-nesting alternative on the Ta2 states [C-001], which the paper does not test.
- "Exceptionally strong" rests on E-04 (I-4) and "directional" on E-06 (I-1).

What would resolve it: DFPT λ(q) and χ0(q) along b*, and an IXS measurement of phonon softening at q_CDW.

#### I-3: Anharmonicity said to stabilize the incommensurate phase, with no test (F-02)

No free-energy, lock-in or commensurability analysis is presented, and nothing relates anharmonicity to q_CDW. The only input is the δ ratio, which holds for one mode and does not measure a direction (I-1, I-5). The premise that strong coupling "often" gives commensurate order (p. 3) has no source. Defect pinning, which is in the title of [19], and the q/2q interplay [C-001] are not considered.

What would resolve it: a Landau model with anharmonic terms that predicts the incommensurate q, or q_CDW tracked against pressure or strain alongside the anharmonic constants.

### 3.2 Major

#### I-4: The e-ph model and the meaning of λ (E-02, E-04)

The e-ph term −λ·tanh(ħω0/4kBT) comes from Kuiri et al. [48] for interband transitions in a gapless Weyl state. The source states that "Since the bandgap is larger than the energies of the phonons, the electronic transitions at h̄ω0 do not occur" and neglects the term in that case [C-002].
- In the CDW state the gap (~41 meV, p. 2) far exceeds ħω(N3) ≈ 7 meV. The gap is partial, though (p. 9), and the state stays metallic, so excitations at ħω0 survive on the ungapped pockets and this argument applies only in part. The point that stands is that the tanh form is not a CDW self-energy.
- The term contains no TICDW. With λ = 10.44 it still contributes −2.2 cm⁻¹ at 100 K.
- λ is a frequency in cm⁻¹, the T → 0 softening amplitude, as in the source's tables [C-002]. The paper gives no values from [39] or [49] to compare with. If [39], cited for the same fit form, reports λ in cm⁻¹, the comparison is in like units but still compares mode-specific shift amplitudes, not dimensionless coupling constants ([39] and [49] unverified).
- The anharmonic part used for these fits is the Klemens 1 + 2n form, not the printed E1. Recomputed from Table S2, N6 (HO) at 300 K is 80.5 cm⁻¹ with E1 and 75.9 with the 1 + 2n form, against 76.4 measured.

What would resolve it: a CDW-appropriate self-energy, a dimensionless coupling, and the full fit model stated.

#### I-5: The quoted anisotropy ratios do not match the tables (E-05, E-09)

From Tables S2 and S3:
- λ_HO/λ_VO = 4.21 ± 0.60 (N3) and 2.85 ± 0.69 (N6). The abstract says "exceeding five times" and the text "nearly five-fold".
- δ_VO/δ_HO = 2.96 ± 1.42 (N3), 0.64 ± 0.10 (N6), and 1.2–1.3 (N14, N16, N19). "Threefold" holds only for N3, with 48% uncertainty, and N6 goes the other way.

What would resolve it: ratios with uncertainties, for every mode fitted.

#### I-6: The DFT instability cannot resolve q_CDW, and the Γ instability is left unreconciled (B-06)

Phonons were computed on a 1×2×1 supercell (SI p. 2), which samples qb = 0 and 0.5 exactly. "Close to 0.483" is therefore set by the cell choice.
- The calculation also gives an equally deep Γ-point Bg instability (−70 cm⁻¹). That would imply a q = 0 distortion of the observed C2/m structure, and the paper does not discuss it.
- Smearing, vdW correction and the choice of relaxed or experimental lattice parameters are not given.
- A doubling instability near q_CDW, with Ta2-dominated displacements, does stand.

What would resolve it: dense-q DFPT along b*, with its dependence on smearing and lattice constants.

#### I-7: "Direct spectroscopic evidence for the cooperative roles" (F-04)

The Raman data directly show that the lattice couples to the CDW. That is established (Section 2). The "cooperative roles … in shaping" causal picture rests on I-1 to I-3.

What would resolve it: as for I-1 to I-3.

## 4. Minor and cosmetic points

- C-01: "thirty atoms" in the primitive cell. The paper's own 20Ag + 10Bg (Table S1) implies 20 atoms, and Γ_optical should have 18Bu.
- C-02, C-03: the mode counts (19 and 15) do not match Table S1. Bg modes (N2, N11, N17) are listed in parallel geometries where their tensor forbids them. N7 (80 cm⁻¹, Ag) is paired with a calculated Bg mode without comment.
- D-03: Fig. 5c shows the VO 250 cm⁻¹ intensity *rising* above TICDW to 1.7 at 150 K, contrary to "reduction … and eventual disappearance".
- D-02, D-05: the ZF assignment is weak for modes that persist to 150–180 K. The 200 K diffraction statement is attributed to [19]. The ARPES paper [C-001] attributes 2q fluctuations to 200 K to a different study (unverified).
- D-04: more ZF modes in bb reflects Raman selection, not anisotropic zone folding.
- D-08, D-10: the anomalies at TICDW are not separated from the static-distortion renormalization. The intensity explanation (loss of DOS) is untested, and no intensity normalization or Bose correction is stated.
- E-01: N3 in HO shows no softening above TICDW (Fig. 7a). The "TICDW ~ 61 K" lines in Fig. 7a,b are drawn at about 82 K and about 120 K.
- E-03: δ(HO) for N3 is 0.098 ± 0.046. δ′ in Table S2 is smaller than its uncertainty for all three modes. The FWHM equation has the wrong sign.
- E-07, F-06: inferences from the λ anisotropy. The direction of q_CDW is known independently.
- E-08: cannot be evaluated without [13]. Both resistivities are called "interchain".
- E-11, E-13: the N3 FWHM peak and Fano asymmetry are real, but overlap with Z1* (55 cm⁻¹) and N4 (63 cm⁻¹), and the 60 cm⁻¹ window edge, are not addressed.
- E-12: the 1/|q| maximum is at about 100 K (Fig. S5b), not "nearly to the TICDW".
- A-07: in a quasi-1D system, a large 2Δ/kBTc can come from fluctuation-suppressed Tc. Strong coupling is not the only reading.
- B-04: no e-ph calculation supports "facilitates the enhancement of e-ph coupling along the Ta chains".
- F-05: the engineering outlook is untested.
- A-01: the cell volume is about 849.4 Å³ from the quoted parameters, against 852.29 Å³ quoted.
- Citations: [2] has the wrong year and volume (2020, vol. 2). [36] is dated 2002 (online) rather than 1986. [20] lacks its journal name. [62] duplicates [28]. The SI's PHONOPY reference is missing from the main list.
- Reporting: there is no data or code availability statement. Laser power, heating checks, spectral resolution, sample count, and whether HO and VO were measured on the same spot are not stated.

## 6. References

- [20] Watson et al. (ARPES), full text [C-001]. Supports the paper's use: no nesting at q, possible nesting at 2q. It also proposes a 2q-driven alternative that the paper does not test.
- [48] Kuiri et al., full text [C-002]. Supports in part. It supplies the functional form, but for a gapless Weyl state; its own argument excludes the term when a gap exceeds ħω0 (here only on the gapped parts of a partially gapped metal), and its coefficients are in cm⁻¹.
- [6] Johannes & Mazin, full text [C-003]. Supports its background use. It names q-dependent e-ph coupling and susceptibility as the deciding quantities for a CDW mechanism.
- [27] Yao et al., [23] Dai et al. and [19] Fleming et al.: could not access (APS pages refused automated access). Their records match. Statements resting on them (A-07, A-08 attribution, the Δ-or-2Δ question in A-06, D-05 attribution) are marked unverified.
- [13] Liu et al.: not reached. E-08 is Cannot Evaluate.

## 7. Methods

- **Raman instrumentation** (Topic 1): suitable, with fine temperature steps. Laser power, heating, resolution and calibration are not stated.
- **Polarization geometry** (Topic 2): the central gap. The polarization channel is treated as a crystal direction (I-1).
- **Fitting** (Topic 3): good fits, but two different anharmonic forms with one printed, an e-ph term outside its regime, and no robustness tests.
- **Intensity normalization** (Topic 4): not stated.
- **DFT** (Topic 5): standard bands and Fermi surface. A supercell too small to resolve q_CDW, and no e-ph or χ(q) calculation.
- **Samples, Cp and R** (Topic 6): adequate for TICDW. No sample count.
- **Uncertainty** (Topic 7): ratios are given without uncertainties, and replication is not stated.
- **Availability** (Topic 8): there is no data or code statement.

## 8. What would settle the open questions

1. **(Resolves I-1; smallest set, with item 2.)** Fit the HO and VO spectra from 3.5 to 100 K over 30–70 cm⁻¹ jointly, with shared mode frequencies. This would show whether one N3 phonon or two distinct excitations are present, and so whether any HO/VO λ or δ comparison is meaningful.
2. **(Resolves I-2 and I-6; smallest set.)** Compute DFPT on a dense q-grid along b*, with its smearing dependence, plus χ0(q) and mode-resolved λ(q). This would show where the instability lies and what drives it.
3. Measure phonon dispersion and linewidths by inelastic X-ray scattering along b* and c* through TICDW. That gives a direction-resolved test of the coupling and anharmonicity anisotropy.
4. **(Resolves I-3.)** Build a free-energy model with anharmonic terms, or track q_CDW under pressure or strain alongside the anharmonic constants.
5. Refit with a CDW-appropriate self-energy, and state the full model, its parameter covariances, and ratios with uncertainties (I-4, I-5).
6. State laser power and heating checks, the intensity normalization with Bose correction, and the number of crystals and spots. Repeat the key T-dependence on a second crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Cp anomaly at 61 ± 1 K | established |
| A-05: incommensurate CDW transition at ~61 K | established (incommensurability from the literature) |
| B-06: DFT instability connected to q_CDW | established in part (instability at the commensurate qb = 0.5 only) |
| B-08: DFT identifies the channels mediating the anisotropic e-ph interaction | established in part (Ta2-dominated unstable modes and Ta–Se states; no e-ph computed) |
| D-01: new modes below TICDW, 14 in HO and 5 in VO | established |
| E-05: e-ph coupling along b more than five times that along c | established in part (fitted λ ratio 4.2 ± 0.6 for N3; not a directional measure) |
| E-06: HO/VO λ ratio shows highly anisotropic e-ph coupling | not established |
| E-09: anharmonicity enhanced threefold along c | established in part (N3 only; N6 reversed) |
| E-10: anharmonicity enhanced along c | not established |
| F-01: directional e-ph coupling establishes the lattice-driven mechanism | not established |
| F-02: anharmonicity stabilizes the incommensurate phase | not established |
| F-03: CDW governed by anisotropic e-ph coupling and direction-dependent anharmonicity | not established |
| F-04: direct spectroscopic evidence for cooperative roles | established in part (lattice–CDW coupling shown directly) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice parameters and cell volume | 1 | Partially Supported | Cosmetic | High |
| A-02 | Phase purity | 1 | Supported | none | Medium |
| A-03 | Cp anomaly at 61 ± 1 K | 1 | Supported | none | High |
| A-04 | Resistance anomaly | 1 | Supported | none | High |
| A-05 | An incommensurate CDW transition at ~61 K | 1 | Supported | none | Medium |
| A-06 | Gap ratios | 1 | Supported | none | Medium |
| A-07 | "Strong coupling limit" from the gap ratio | 2 | Partially Supported | Minor | Medium |
| A-08 | FSN insufficient | 1 | Supported | none | Medium |
| B-01 | Metallic band structure | 1 | Supported | none | High |
| B-02 | Orbital character | 1 | Supported | none | High |
| B-03 | Small, anisotropic Fermi surface | 1 | Supported | none | Medium |
| B-04 | Ta–Se chain network enhances e-ph coupling along b | 2 | Unsupported | Minor | High |
| B-05 | Imaginary phonon branches | 1 | Supported | none | High |
| B-06 | DFT instability connected to q_CDW | 2 | Partially Supported | Major | Medium |
| B-07 | Ta2-dominated unstable modes | 1 | Supported | none | High |
| B-08 | DFT identifies the channels mediating the anisotropic e-ph interaction | 2 | Partially Supported | Major | High |
| C-01 | Atom count and the irreducible representation | 1 | Contradicted | Minor | High |
| C-02 | Nineteen modes in HO, fifteen in VO | 1 | Partially Supported | Minor | Medium |
| C-03 | Symmetry agreement with the calculation | 1 | Partially Supported | Minor | High |
| C-04 | Axis identification | 1 | Supported | none | High |
| D-01 | New modes below TICDW, 14 in HO and 5 in VO | 2 | Supported | none | Medium |
| D-02 | The new modes are zone-folded modes | 2 | Partially Supported | Minor | Medium |
| D-03 | Behaviour of the ~250 cm⁻¹ mode | 1 | Contradicted | Minor | High |
| D-04 | ZF modes prominent in HO, so zone folding is affected by anisotropy | 2 | Partially Supported | Minor | Medium |
| D-05 | Persistence above TICDW as CDW fluctuations | 2 | Partially Supported | Minor | Medium |
| D-06 | Red shifts of N14, N16 and N19 | 1 | Supported | none | High |
| D-07 | Deviation from the anharmonic fits below TICDW | 1 | Supported | none | High |
| D-08 | The deviations indicate an e-ph interaction | 2 | Partially Supported | Minor | Medium |
| D-09 | Intensity maximum at TICDW | 1 | Supported | none | Medium |
| D-10 | Intensity changes reflect coupling to the order parameter and partial gapping | 2 | Unsupported | Minor | Medium |
| D-11 | The anomalies together indicate CDW superlattice formation | 1 | Supported | none | High |
| E-01 | N3 and N6 harden up to TICDW, then soften | 1 | Partially Supported | Minor | High |
| E-02 | The e-ph term used to quantify coupling | 2 | Unsupported | Major | Medium |
| E-03 | Values of λ and δ for N3 | 2 | Partially Supported | Minor | High |
| E-04 | λ "comparable to the strongly coupled systems" | 2 | Unsupported | Major | Medium |
| E-05 | e-ph coupling along b more than five times that along c | 2 | Partially Supported | Major | High |
| E-06 | HO/VO λ ratio as evidence of anisotropic e-ph coupling | 3 | Unsupported | Critical | High |
| E-07 | Coupling anisotropy shows q_CDW along b and explains the HO ZF modes | 2 | Unsupported | Minor | High |
| E-08 | Consistency with anisotropic transport | 1 | Cannot Evaluate | Minor | Low |
| E-09 | Anharmonicity enhanced threefold along c | 2 | Partially Supported | Major | High |
| E-10 | Anharmonicity enhanced along the c direction | 3 | Unsupported | Critical | High |
| E-11 | N3 FWHM maximum at TICDW | 2 | Partially Supported | Minor | Medium |
| E-12 | 1/|q| maximum near TICDW | 1 | Contradicted | Minor | High |
| E-13 | Fano asymmetry as evidence of strong e-ph coupling | 2 | Partially Supported | Minor | Medium |
| F-01 | Strong directional e-ph coupling establishes the CDW mechanism | 3 | Unsupported | Critical | Medium |
| F-02 | Anharmonicity stabilizes the incommensurate phase | 3 | Unsupported | Critical | High |
| F-03 | The CDW is governed also by direction-dependent anharmonic interactions | 3 | Unsupported | Critical | High |
| F-04 | Direct spectroscopic evidence for cooperative electronic and lattice roles | 2 | Partially Supported | Major | High |
| F-05 | Directionality as a strategy for engineering coupling | 2 | Unsupported | Minor | High |
| F-06 | Weaker c-axis coupling preserves the quasi-1D character | 2 | Unsupported | Minor | High |
| F-07 | The phonon anomalies show that e-ph coupling drives the CDW | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Watson et al., Nat. Commun. 14, 3388 (2023); arXiv:2210.00447 | full_text | confirmed |
| C-002 | Kuiri et al., Nanoscale 12, 8371 (2020); arXiv:2109.00504 | full_text | confirmed |
| C-003 | Johannes & Mazin, PRB 77, 165135 (2008); arXiv:0708.1744 | full_text | confirmed |
| C-004 | Yao et al., PRB 110, 165136 (2024) | metadata | unverified |
| C-005 | Dai et al., PRL 69, 1769 (1992) | metadata | unverified |
| C-006 | Fleming et al., PRB 42, 4954 (1990) | metadata | unverified |
| C-007 | Liu et al., JPCL 14, 10736 (2023) | metadata | unverified |
| C-008 | Loudon, The Raman effect in crystals, Adv. Phys. 13, 423 (1964) | metadata | unverified |
| C-009 | Lüdecke, Schneider & van Smaalen, J. Solid State Chem. 153, 152 (2000) | metadata | unverified |
| C-010 | Rawat et al., PRB 110, 075155 (2024) [39] | metadata | unverified |
| C-011 | Tediosi et al., PRB 80, 035107 (2009) [49] | metadata | unverified |
| C-012 | Song et al., PRB 113, 035430 (2026) [50] | metadata | unverified |
| C-013 | Zhang et al., Biophys. Rep. 2, 100043 (2022) [51] | metadata | unverified |
| C-014 | Inglesfield, Physica B+C 99, 238 (1980) [52] | none | unverified |
| C-015 | Pandey & Soni, Phys. Rev. Research 2, 033118 (2020) [2] | metadata | unverified |

## Appendix C: Limits of this review

- The publisher pages of [27], [23] and [19] (APS) refused automated access, and [13] (ACS) was not reached. No open copies were found. Statements resting on them are marked unverified, and E-08 is Cannot Evaluate.
- [39], [49], [50], [51] and [52] (C-010 to C-014), cited for analogies and comparisons, were not opened; no open copy of [39] was found. The verdicts that mention them (E-04, E-10, E-13, F-02) rest on the paper's own data or on C-002. Because [39] may report λ in the same cm⁻¹ units, E-04 is held at Medium confidence.
- No raw data or fitting code were available. All values were read from figures (300–400 dpi crops, with stated reading uncertainties) or from the SI tables. The model curves were recomputed from the tabulated parameters.
- The q coordinates of Y2 and M2 in Fig. 3a are not given, so the folding interpretation in B-06 is a reading of the figure (Medium confidence).
- The Supporting Information was included in the arXiv PDF and read in full. No ancillary files exist.
