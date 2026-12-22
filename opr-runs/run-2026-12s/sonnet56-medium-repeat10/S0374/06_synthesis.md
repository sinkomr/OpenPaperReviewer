# Review of "Anharmonic Lattice Dynamics and Anisotropic Electron-Phonon Coupling in Quasi-1-Dimensional Charge Density Wave Ta2NiSe7"

| | |
|---|---|
| Paper | arXiv:2609.05129, v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports temperature- and polarisation-dependent Raman spectra of Ta2NiSe7 with DFT calculations and argues that strongly anisotropic electron-phonon coupling along the chain (b) axis drives the charge density wave (CDW), while anharmonicity along c stabilises its incommensurability. The transition near 61 K, the appearance of new Raman peaks on cooling and the anomalies of several phonons at the transition are shown. The anisotropy and mechanism claims are not. The main reason is that the two "directions" are two light polarisations probing the same zone-centre phonons: polarisation changes how strongly a mode scatters, not its frequency or coupling. The paper's own tables also give coupling ratios of 4.2 and 2.9 rather than "exceeding five", and a threefold anharmonicity ratio for one mode only. No electron-phonon coupling is calculated.

**In plain language.** The crystal does undergo an electronic ordering at about 61 K, and its vibrations change when it does. The paper's explanation of why, and its statement that the effect is much stronger in one direction, do not follow from the measurements shown.

## 2. What the paper establishes

- A transition at about 61 K seen in heat capacity and resistance (A-01, A-02), in a monoclinic crystal of the expected structure (A-03, A-04).
- A metallic, small-pocket electronic structure in DFT with Ta-d and Se-p weight near the Fermi level (B-01 to B-03).
- Polarised Raman spectra whose intensities depend clearly on orientation, with symmetry analysis that agrees with calculation for most modes (C-03, D-04; C-04 in part).
- Softening of three higher-frequency modes with temperature (D-05), a deviation from that trend below the transition (D-07 in part), and integrated intensities that peak near or somewhat below the transition (D-08).
- New peaks on cooling, more numerous for light polarised along b (D-01 in part).
- Previous ARPES work finds no nesting at the primary wave vector, as the paper says (A-08).

## 3. Main problems

### 3.1 Critical

#### I-1: Polarisation is read as crystal direction (E-02, E-04, E-05, E-06, F-03)

The HO and VO geometries are both backscattering from the same face; only the light polarisation changes. They probe the same Ag phonons. Polarisation enters through the Raman tensor [C-016] and changes intensity (and possibly line shape through the electronic background), not the frequency of a mode. Yet the fitted "N3" frequency is 48.0 cm-1 in HO and about 58 cm-1 in VO at 3.5 K, against 56.4 and 57.1 cm-1 at 300 K (Figs. 7a, S4d). The paper itself labels the very strong HO peak at 48 cm-1 as N3 (Fig. S3a), and its intensity map shows a broad ridge from there to 56 cm-1 (Fig. S4a). Since VO shows no matching strong peak, it may be a different, CDW-related excitation (hypothesis; a joint fit of both polarisations would test it). The large HO λ comes from this 8 cm-1 rise.

Independently of that, the numbers do not match the text. λ(HO)/λ(VO) is 4.2±0.6 (N3) and 2.9±0.7 (N6), not "exceeding five". δ(VO)/δ(HO) is 3.0±1.4 (N3), 0.64 (N6) and 1.2-1.3 (N14, N16, N19, where the two δ values agree within errors), not a general threefold. λ is a frequency amplitude in cm-1, not a dimensionless coupling constant. The larger number of folded modes for E parallel to b can follow from scattering selection rules without any coupling anisotropy.

**Would resolve it.** Joint fits of both polarisations with shared peak positions; momentum-resolved measurement or calculation of coupling along b* and c*.

#### I-2: No electron-phonon calculation behind the "first-principles" assignment (F-01)

The methods give band structure, Fermi surface and phonons. No coupling matrix element, λ, linewidth or coupling anisotropy appears (SI Sec. I.G, Figs. 2-3). Orbital weight and atom-projected phonon density of states do not identify which pairs of states and vibrations couple [C-013].

#### I-3: The driving mechanism is not identified (F-02, D-09)

The Raman anomalies show that phonons respond to the CDW; they would appear whatever drives it. The paper's three routes to "lattice-driven" are the anisotropy of I-1, the calculated instability of I-5 and these anomalies. Nothing probes the phonons or coupling at the CDW wave vector. The literature is divided: ARPES speculates that energetics at 2q matter [C-002], and a gate-field study concludes nesting dominates [C-001].

#### I-4: Stabilisation of incommensurability and "cooperative" roles are unsupported (F-04, F-06)

The only quantitative support is the anharmonicity anisotropy of I-1. No free energy, anharmonic calculation or q dependence is shown, and the fitted modes are zone-centre optical modes. Defects [C-004] and momentum-dependent coupling [C-013] are alternatives.

### 3.2 Major

#### I-5: The computed instability is not at the CDW wave vector (B-05)

In the conventional notation used for q = (0, 0.483, 0), the Y point is at (0, 2π/b, 0) [C-002], and the usual C-centred path label Y2 is that same point [C-017], so the CDW vector lies about halfway from Γ to Y2. Fig. 3a shows positive frequencies there; imaginary branches sit near Γ and near the zone-boundary ends, equally deep (about -70 cm-1). Confidence is medium because the path and supercell settings are not stated. Plotting along Γ to (0,1,0) with q=0.483 marked, on a supercell commensurate near that point, would decide it.

#### I-6: Fano asymmetry (E-10)

A single asymmetric line is fitted to a window holding neighbouring peaks. The paper's own Fig. S3a fits the same window as two peaks (N2 and N3). The broad skewed shape at 60-100 K is what overlap would give. A multi-peak comparison would settle it.

## 4. Minor and cosmetic points

- A-05: ref. 27 is cited for nesting being insufficient, but its abstract concludes that the calculations indicate "the dominant role of FSN" [C-001]; the citation and sentence need correcting. ARPES finding no nesting at q (A-08), with possible nesting at 2q, still stands [C-002].
- D-03: features near 250 and 273 cm-1 above 61 K are not shown to be CDW fluctuations rather than weak phonons or background; the VO 250 cm-1 area rises on warming (Fig. 5c). Diffraction work makes fluctuations plausible [C-002].
- A-06: the gap may be Δ or 2Δ; Tc from the same source is 52.5 K; "ħθD" should be k_BθD.
- B-04, B-06, B-07: orbital weight does not show b-axis coupling; the q=0 instability is unexplained; the Ta(2) excess in the unstable PDOS is small.
- B-08, C-04: N7 is a third symmetry mismatch.
- C-01: 20 atoms per primitive cell, not 30; Bu optical count 18, not 20.
- C-02: the stated 19 and 15 mode counts do not follow from the paper's lists.
- D-01, D-02: folded-mode classification not tracked mode by mode; the VO 250 cm-1 data do not fit the description.
- D-06: the printed anharmonic formulae do not match the fitted curves for N3 and N6, and the width law has the wrong sign.
- D-07, D-10, D-11: anomalies do not single out coupling; gap and thermal explanations are asserted.
- E-01, E-11: HO N3 does not soften above 61 K; 1/|q| peaks at 100 K, not at the transition. The "61 K" markers in Fig. 7a,b are drawn near 82 and 121 K.
- E-03: a cm-1 amplitude is compared with a dimensionless λ [C-008].
- E-08: the PdX2 analogy could not be checked. F-05: q's direction is known from diffraction, not from Raman.
- E-07: "interchain ρb" should read intrachain.
- Mode frequencies for the same labels differ between Table S1 and Table S2 (for example N19: 275 and about 283 cm-1).
- References: ref. 36 is dated 2002, but its volume is from 1986 (the record also carries a 2002 online date) [C-014]; ref. 2 is listed as 2019, vol. 3, but the record is 2020, vol. 2 [C-019]; ref. 20 lacks the journal.

## 6. References

Ref. 20 and ref. 13 support their use. Ref. 27 contradicts its use. Ref. 49 does not support the comparison. Refs. 23, 28 and 48 support part of their use. Refs. 19, 24 and 50 could not be judged from abstracts. Only ref. 20 was read in full.

## 7. Methods

Sample identification, the transition temperature and the polar symmetry analysis are sound. Fit choices, laser power, heating tests, resolution, sample count and error-bar origin are not stated. Two different anharmonic conventions were used. The DFT lacks convergence tests and any coupling calculation. No data or code are offered.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Joint HO/VO fits with shared peak positions, including a separate 45-48 cm-1 peak, with raw spectra.
2. Mode- and q-resolved electron-phonon calculation, with dispersion along Γ to (0,1,0).
3. Momentum-resolved phonon softening or linewidth near 0.483 b* (inelastic x-ray scattering).
4. Laser-power dependence and more than one crystal.
5. A multi-peak comparison for the Fano window, and temperature tracking of each candidate folded mode.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: incommensurate CDW transition at about 61 K | established |
| E-04: coupling along b more than five times that along c | contradicted |
| E-05: highly anisotropic coupling in the bc plane | not established |
| E-06: anharmonicity threefold larger along c | contradicted |
| F-01: DFT identifies the dominant coupling channels | not established |
| F-02: lattice-driven instability is the primary mechanism | not established |
| F-04: c-axis anharmonicity stabilises incommensurability | not established |
| F-06: direct evidence for cooperative instabilities | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transition at 61 K | 1 | Supported | none | High |
| A-02 | Cp and R(T) anomalies | 1 | Supported | none | High |
| A-03 | Structure | 1 | Supported | none | Medium |
| A-04 | Element distribution | 1 | Supported | none | Medium |
| A-05 | Nesting said to be insufficient | 2 | Contradicted | Minor | Medium |
| A-06 | Coupling-strength ratios | 2 | Partially Supported | Minor | Medium |
| A-07 | q and 2q modulations | 1 | Supported | none | Low |
| A-08 | ARPES nesting | 2 | Supported | none | High |
| B-01 | Metallic bands | 1 | Supported | none | High |
| B-02 | Orbital character | 1 | Supported | none | Medium |
| B-03 | Fermi surface | 1 | Supported | none | Medium |
| B-04 | Band structure and e-ph anisotropy | 2 | Unsupported | Minor | Medium |
| B-05 | Instability at the CDW vector | 2 | Contradicted | Major | Medium |
| B-06 | Γ instability | 2 | Partially Supported | Minor | Medium |
| B-07 | Ta(2)-Se character of the instability | 2 | Partially Supported | Minor | Low |
| B-08 | Calculated versus measured modes | 1 | Partially Supported | Minor | High |
| C-01 | Unit cell and group theory | 1 | Contradicted | Minor | High |
| C-02 | Mode counts | 1 | Contradicted | Minor | Medium |
| C-03 | Orientation indicators | 1 | Supported | none | Medium |
| C-04 | Symmetry by rotation | 1 | Partially Supported | Minor | Medium |
| D-01 | New modes below the transition | 2 | Partially Supported | Minor | Medium |
| D-02 | The 250 cm-1 mode | 2 | Partially Supported | Minor | High |
| D-03 | Fluctuations above the transition | 2 | Unsupported | Minor | Medium |
| D-04 | Orientation dependence of folded modes | 1 | Supported | none | Medium |
| D-05 | Softening of normal modes | 1 | Supported | none | High |
| D-06 | Stated anharmonic model | 1 | Contradicted | Minor | High |
| D-07 | Deviation below the transition | 2 | Partially Supported | Minor | Medium |
| D-08 | Intensity maximum | 1 | Supported | none | Medium |
| D-09 | Evidence that coupling drives the CDW | 3 | Unsupported | Major | High |
| D-10 | Gap and intensity | 2 | Unsupported | Minor | Medium |
| D-11 | Behaviour above the transition | 2 | Unsupported | Minor | High |
| E-01 | Hardening then softening | 1 | Contradicted | Minor | High |
| E-02 | Fitted coupling constants | 2 | Unsupported | Major | High |
| E-03 | Comparison with strongly coupled systems | 2 | Unsupported | Minor | High |
| E-04 | Fivefold anisotropy | 3 | Contradicted | Critical | High |
| E-05 | Anisotropic coupling in the bc plane | 3 | Unsupported | Critical | High |
| E-06 | Threefold anharmonicity along c | 2 | Contradicted | Critical | High |
| E-07 | Agreement with transport | 1 | Supported | none | Medium |
| E-08 | Comparison with PdS2 and PdTe2 | 1 | Cannot Evaluate | Minor | Low |
| E-09 | Linewidth maxima | 1 | Supported | none | Medium |
| E-10 | Fano asymmetry | 2 | Unsupported | Major | Medium |
| E-11 | Maximum of 1/|q| | 1 | Contradicted | Minor | High |
| F-01 | Channels of coupling from first principles | 2 | Unsupported | Critical | High |
| F-02 | Primary mechanism | 3 | Unsupported | Critical | High |
| F-03 | Explanation of mode counts | 2 | Unsupported | Major | Medium |
| F-04 | Anharmonicity stabilises incommensurability | 3 | Unsupported | Critical | High |
| F-05 | Direction of the wave vector | 1 | Unsupported | Minor | High |
| F-06 | Cooperative interplay | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yao (2024) | abstract | confirmed |
| C-002 | Watson (2023) | full_text | confirmed |
| C-003 | Dai (1992) | abstract | confirmed |
| C-004 | Fleming (1990) | abstract | confirmed |
| C-005 | Spijkerman (1995) | abstract | confirmed |
| C-006 | Zhao (2022) | abstract | confirmed |
| C-007 | Liu (2023) | abstract | confirmed |
| C-008 | Tediosi (2009) | abstract | confirmed |
| C-009 | Song (2026) | abstract | confirmed |
| C-011 | Parlinski (1997) | abstract | confirmed |
| C-012 | Balkanski (1983) | abstract | confirmed |
| C-013 | Johannes (2008) | abstract | confirmed |
| C-014 | Sunshine (1986) | metadata | unverified |
| C-010 | Kuiri (2020) | abstract | corrected |
| C-016 | Loudon (1964) | abstract | confirmed |
| C-017 | SeeK-path point table (Hinuma et al. convention) | full_text | confirmed |
| C-018 | Rawat (2024), ref. 39 | abstract | confirmed |
| C-019 | Pandey and Soni (2020), ref. 2 | abstract | confirmed |
| C-020 | Lüdecke et al. (2000) | none | unverified |

## Appendix C: Limits of this review

- Apart from C-002 and the small C-017 data table, no source was read in full; other sources were read as abstracts or records, so statements resting on them are limited to what the abstracts say.
- The Lüdecke et al. diffraction study behind the 200 K statement [C-020], and refs. 11, 22, 31, 33, 44 and 45, were not opened; ref. 39 was read as an abstract.
- No raw data were available; values read from figures carry the stated reading uncertainty.
- The DFT k-path and supercell convention are not stated, which limits confidence in I-5.
