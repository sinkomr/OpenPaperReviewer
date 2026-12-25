# Review of "Anharmonic Lattice Dynamics and Anisotropic Electron-Phonon Coupling in Quasi-1-Dimensional Charge Density Wave Ta2NiSe7"

| | |
|---|---|
| Paper | arXiv:2609.05129v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports heat capacity, resistance, temperature-dependent polarized Raman spectra and DFT phonons of Ta2NiSe7, and concludes that strongly anisotropic electron–phonon coupling drives its CDW, with anharmonicity along c helping to keep it incommensurate. The transition near 61 K, the appearance of new Raman peaks and the softening of several modes are shown. The quantitative anisotropy is not: the paper's own numbers give a coupling ratio of 4.2 (N3) or 2.9 (N6) where the abstract says more than five; the threefold anharmonicity holds for one mode only; and the two polarization series compared for that mode differ in frequency by 10 cm^-1 at 4 K, which one zone-centre phonon cannot do. No electron–phonon calculation was made, so the mechanism claims are not established.

**In plain language.** The material does develop a charge-density wave near 61 K, and light scattering sees its atomic vibrations change. The paper goes further and says which direction and which interaction cause it. The numbers and checks given do not show that. Some of the labelling of crystal directions also conflicts within the paper.

## 2. What the paper establishes

- A phase transition at about 61 K seen in heat capacity and resistance (A-01), on crystals with the expected C2/m structure (A-02).
- A metallic PBE band structure of mainly Se and Ta character, consistent with published ARPES work (A-03).
- Harmonic calculations with imaginary branches at Γ and the zone boundary (B-01).
- Nineteen fitted room-temperature peaks in one polarization (C-01), new low-temperature peaks, most vanishing near the transition (D-01), shifts of N14, N16 and N19 with an intensity maximum at or somewhat below the transition (E-01, E-03), and a strong maximum in the fitted N3 width at 60 K (F-06).
- The fit parameters and uncertainties are tabulated, which allowed the arithmetic below to be checked.

## 3. Main problems

### 3.1 Critical

#### I-1: The headline ratios do not follow from the paper's tables (F-01, F-04)

λ(HO)/λ(VO) is 10.44/2.48 = 4.2 ± 0.6 for N3 and 5.25/1.84 = 2.9 ± 0.7 for N6 (Tables S2, S3); the abstract says "exceeding five times" and the body "nearly five-fold". δ(VO)/δ(HO) is 3.0 ± 1.4 for N3, but 0.64 for N6, 1.32 for N14, 1.21 for N16 and 1.31 for N19; the abstract states a general threefold enhancement. State the ratios for all modes with uncertainties.

#### I-2: The directional coupling compares what cannot be one phonon (F-03, D-04)

"N3" is at 48.0 cm^-1 in HO and 57.9 cm^-1 in VO at 4 K, and at 56.4 and 57.1 cm^-1 at 300 K (Figs. 7a, S4d); they still differ by 3.6 cm^-1 at 100 K. Polarization changes the intensity of a zone-centre Ag mode, not its frequency or self-energy (the paper's own intensity expression, SI Sec. IV). The likeliest reading is that the fits follow different peaks (the spectra also contain features labelled Z1′ near 45 cm^-1 and Z1* at 55 cm^-1). Laser heating or different spots are other possibilities; laser power and spot reproducibility are not given. Differing lineshape models are another. In any case no b-against-c coupling constant follows, and the N6 traces also disagree (81.2 against 79.0 cm^-1 at 100 K). The larger number of folded modes in HO can equally come from Raman tensor elements and resonance. A joint fit of both polarizations from one spot, with shared mode parameters, would settle it.

#### I-3: No electron–phonon calculation supports the computed channels (B-05, A-05)

The abstract says first-principles calculations identify the vibrations and states mediating the anisotropic coupling. SI Sec. I.G lists bands, a Fermi surface and harmonic phonons only. Orbital weights and a phonon DOS do not give a coupling strength or its direction. Mode-resolved electron–phonon matrix elements would.

#### I-4: The driving mechanism is not shown (G-01, E-04)

Folded modes, frequency shifts and intensity changes follow from a CDW whatever drives it. No test distinguishes lattice-driven coupling from nesting at 2q, which published ARPES raises as possible [C-005], or from the nesting argued in ref. [27] [C-007]. Phonon softening at q_CDW through the transition, with computed coupling at that q, would.

#### I-5: Anharmonicity as the cause of incommensurability is a conjecture (G-02)

No free-energy or anharmonic calculation, and no measurement of the wave vector, connects δ to incommensurability; the δ anisotropy it starts from is not general (I-1). The conclusion words it more firmly than the body. Defects are a published factor for this transition [C-006].

### 3.2 Major

#### I-6: Which axis the spectra refer to is inconsistent (C-02)

The polar plots (Fig. S2, θ measured from b) show N1, N15 and N18 strongest at 90° and weak at 0°. Fig. 4 and the text give N1 as strong, and N15 and N18 as present, for E ∥ b, and offer these intensities as a marker of the b axis. A 90° offset in one data set, swapped labels or a difference between crystals could explain it; the material does not say. The needle morphology (Sec. 2.1, Fig. 4 insets) can fix the axes of Figs. 4–7 without this marker, so the headline claims do not rest on it; the marker claim itself and the polar-plot symmetry analysis need correction.

#### I-7: The N3 analysis: coupling strength and lineshape (F-02, F-08)

λ is a fit amplitude in cm^-1, so its comparison with strongly coupled systems has no basis (ref. [49] quotes a dimensionless 2.6 [C-011]). The Fano asymmetry and width maximum could come from two overlapping peaks exchanging weight; a two-peak fit is needed.

#### I-8: The computed instability does not locate the CDW (B-02, B-03)

The lowest branch is about −70 cm^-1 both at Γ and at the zone boundary. A 1×2×1 supercell samples only q_b = 0 and 1/2, and the observed structure above 61 K is the C2/m cell that the calculation finds unstable at q = 0. No convergence test is shown.

#### I-9: Departure from anharmonic behaviour is not specific to e–ph coupling (E-02)

The departures of N14, N16 and N19 are visible, but lattice distortion and zone folding at the transition can also produce them.

#### I-10: The case against nesting is misattributed (A-07)

The statement that nesting is insufficient is cited to ref. [27], whose abstract concludes that nesting plays the dominant role [C-007]. ARPES does support the absence of nesting at the primary wave vector [C-005]; the sentence should cite that and discuss the disagreement.

## 4. Minor and cosmetic points

- A-04: Small anisotropic surface is shown; quasi-1D character is mixed and PBE overlap is overstated.
- A-06: Ratio exceeds 3.52 either way, but the value 16 depends on reading 41 meV as Δ.
- A-08: Anisotropic electron-phonon Raman work on this compound already exists and is cited only for orientation.
- B-04: Ta2 exceeds Ta1 below zero, but the Se weights there cannot be read from the figure.
- C-03: Only nine modes have polarization data, and Bg modes appear where selection rules forbid them.
- D-01: Most new modes vanish near the transition; several persist far above it.
- D-02: Holds for HO; in VO the intensity rises above 70 K and the mode persists to 150 K.
- D-03: Diffraction supports fluctuations above the transition; the Raman peaks are not shown to be their signature.
- E-05: The plotted fits use a plus sign for width and a different (1+2n) form for N3 and N6.
- F-05: HO N3 keeps hardening slightly to about 200 K instead of softening above T_CDW, and the "T_CDW ~ 61 K" lines in Fig. 7a,b are drawn near 80 and 120 K.
- F-07: N6 width keeps rising to 100-150 K.
- F-09: The maximum is at 100 K, about 40 K above the transition.
- The text cites Fig. 4b for the HO spectrum; it is Fig. 4a.
- Δ/ħθD is not dimensionless; Δ/k_Bθ_D is meant.
- Table S2 labels N14 as 185 cm^-1 and N19 as 283 cm^-1, Table S1 gives 181 and 275 cm^-1.
- p10 says interchain ρc falls more steeply "than the interchain ρb"; ρb is intrachain.
- Reference list: ref. 14 names Ta2NiSe5 for a TaNiTe5 paper [C-009]; refs. 28 and 62 are duplicates; ref. 20 lacks the journal; refs. 2 and 36 have year discrepancies.

## 6. References

Watson et al. [C-005] supports its use. Dai et al. [C-004] and Fleming et al. [C-006] support in part. Yao et al. [C-007] contradicts the nesting sentence. Tediosi et al. [C-011] does not support the comparison of λ. The specific statements drawn from Zhao et al. [C-008] and Rawat et al. [C-012] could not be checked from their abstracts.

## 7. Methods

Sound: phase characterization, two independent probes of the transition, tabulated fit parameters. Gaps: axis assignment and selection rules; peak decomposition without stated constraints; two anharmonic conventions; no laser power, spot or sample count, error-bar definition or data statement; harmonic calculations without convergence tests or any coupling calculation.

## 8. What would settle the open questions

Items 1, 3 and 5 are the smallest set addressing the Critical findings.

1. Joint HO/VO fits from one spot with shared mode parameters, two-peak against Fano, with laser-power check; report all ratios with uncertainties (I-1, I-2, I-7).
2. Fix the axes by diffraction and repeat parallel and crossed polar series on the measured crystal (I-6).
3. Electron–phonon matrix elements resolved by mode, q and direction, with converged phonons (I-3, I-4, I-8).
4. Inelastic x-ray scattering at q_CDW and 2q_CDW through the transition (I-4).
5. Anharmonic finite-temperature calculations that reproduce q_b = 0.483 (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: CDW transition near 61 K | established |
| B-05: calculations identify the e–ph channels | not established |
| F-01: coupling anisotropy above five | contradicted |
| F-03: λ fits show anisotropic coupling | not established |
| F-04: threefold anharmonicity along c | contradicted |
| G-01: lattice-driven instability is primary | not established |
| G-02: anharmonicity stabilizes incommensurability | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | transition at 61 K | 1 | Supported | none | High |
| A-02 | structure and phase | 1 | Supported | none | Medium |
| A-03 | band structure | 1 | Supported | none | Medium |
| A-04 | Fermi surface topology | 2 | Partially Supported | Minor | Medium |
| A-05 | chains favour e-ph along b | 2 | Unsupported | Major | High |
| A-06 | strong-coupling ratios | 2 | Partially Supported | Minor | Low |
| A-07 | FSN insufficient | 2 | Partially Supported | Major | Medium |
| A-08 | anisotropy route unexplored | 2 | Partially Supported | Minor | Medium |
| B-01 | imaginary branches | 2 | Supported | none | Medium |
| B-02 | link to q_CDW | 3 | Unsupported | Major | Medium |
| B-03 | Γ instability supports e-ph | 2 | Unsupported | Major | High |
| B-04 | Ta(2)-Se dominate instability | 2 | Partially Supported | Minor | Medium |
| B-05 | dominant e-ph channels | 2 | Unsupported | Critical | High |
| C-01 | mode counts | 1 | Supported | none | Medium |
| C-02 | intensity marks b axis | 2 | Contradicted | Major | Medium |
| C-03 | symmetry matches theory | 2 | Partially Supported | Minor | Medium |
| D-01 | new modes below T_CDW | 2 | Partially Supported | Minor | Medium |
| D-02 | 250 cm-1 mode behaviour | 2 | Partially Supported | Minor | High |
| D-03 | fluctuations above T_CDW | 2 | Partially Supported | Minor | Medium |
| D-04 | anisotropy explains more ZF modes | 2 | Unsupported | Major | Medium |
| E-01 | normal-mode shifts | 1 | Supported | none | High |
| E-02 | deviation implies e-ph | 2 | Partially Supported | Major | Medium |
| E-03 | intensity maximum | 1 | Supported | none | Medium |
| E-04 | collective evidence | 3 | Unsupported | Major | High |
| E-05 | anharmonic model form | 1 | Contradicted | Minor | High |
| F-01 | more than fivefold | 3 | Contradicted | Critical | High |
| F-02 | comparable to strong coupling | 3 | Unsupported | Major | Medium |
| F-03 | anisotropy from mode fits | 3 | Unsupported | Critical | High |
| F-04 | threefold anharmonicity | 2 | Contradicted | Critical | High |
| F-05 | hardening up to T_CDW | 2 | Contradicted | Minor | High |
| F-06 | N3 linewidth maximum | 1 | Supported | none | High |
| F-07 | N6 follows similar trend | 1 | Contradicted | Minor | High |
| F-08 | Fano shows strong e-ph | 2 | Unsupported | Major | Medium |
| F-09 | 1/q maximum at T_CDW | 2 | Contradicted | Minor | High |
| G-01 | lattice-driven primary mechanism | 3 | Unsupported | Critical | High |
| G-02 | anharmonicity stabilizes incommensurability | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Loudon, The Raman effect in crystals, Advances in Physics 13, 423 (1964) | abstract | confirmed |
| C-002 | Balkanski, Wallis, Haro, Anharmonic effects in light scattering due to optical phonons in silicon, Phys. Rev. B 28, 1928 (1983) | abstract | unverified |
| C-003 | U. Fano, Effects of Configuration Interaction on Intensities and Phase Shifts, Phys. Rev. 124, 1866 (1961) | abstract | confirmed |
| C-004 | Dai et al., Phys. Rev. Lett. 69, 1769 (1992) | abstract | confirmed |
| C-005 | Watson et al., Spectral signatures of a unique charge density wave in Ta2NiSe7, Nat. Commun. 14, 3388 (2023) | full_text | confirmed |
| C-006 | Fleming et al., Phys. Rev. B 42, 4954 (1990) | abstract | corrected |
| C-007 | Yao et al., Phys. Rev. B 110, 165136 (2024) | abstract | confirmed |
| C-008 | Zhao et al., J. Phys. Chem. C 126, 12635 (2022) | abstract | confirmed |
| C-009 | Chen et al., Phys. Rev. B 103, 035105 (2021) | abstract | confirmed |
| C-010 | Lazarević et al., Phys. Rev. B 83, 024302 (2011) | abstract | confirmed |
| C-011 | Tediosi et al., Phys. Rev. B 80, 035107 (2009) | abstract | confirmed |
| C-012 | Rawat et al., Phys. Rev. B 110, 075155 (2024) | abstract | confirmed |
## Appendix C: Limits of this review

- Most sources were read as abstracts only; only Watson et al. was read in full. Balkanski et al. [C-002] is unverified for the decay-law formula attributed to it, so the statement of the standard form rests on reviewer knowledge. The benchmarks for checklist item P-12 are reviewer judgement.
- Refs. [13], [38], [44], [45], [52] and others behind minor statements were not read in full; refs. 50 and 53 had no identifier checked.
- No raw data or calculation files are available. Values from figures carry the reading uncertainties given.
- Figures were read from the images embedded in the PDF.
