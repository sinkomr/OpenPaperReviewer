# Review of "Self-Trapping Enabled Highly Bright Momentum-Indirect Interlayer Excitons"

| | |
|---|---|
| Paper | arXiv:2609.06927v1 (7 September 2026) |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-18); no published version |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high. Phase 7 sub-agent: Claude Sonnet 5.5 (sonnet); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The paper's supplementary material (Figs. S1 to S12, Notes 1 to 4) was not available: the preprint contains none and has no ancillary files. Claims whose evidence is only there are marked Cannot Evaluate. Seven of the 19 outside sources listed in Appendix B could be reached at the bibliographic-record level only, or not at all, and are marked unverified.

## 1. Summary

The paper reports a broad photoluminescence band at about 1.45 eV in MoSe2/(PEA)2PbI4 heterostructures at 77 K, assigns it to a momentum-indirect interlayer exciton (IX), and claims a mean quantum yield of 35.2% (over 50 times that of the monolayer, maximum above 60%), a radiative efficiency two orders of magnitude above that of IX in WSe2/MoSe2, and an origin in IX self-trapping through strong exciton–phonon coupling (Huang–Rhys factor above 18). What holds: the assignment of the band to an interlayer, charge-transfer-type exciton (it repeats earlier work on this class of heterostructure and is supported by several concordant signatures); the band is far brighter than the intralayer emission of the same device (about 10 times in integrated counts, from the paper's own spectra) and than the IX of an adjacent WSe2/MoSe2 region (about 25 times in peak counts and about 40 times in area); and the IX linewidth broadens much more with temperature (by ≈ 57 meV from 80 to 180 K) than that of the WSe2/MoSe2 IX (≈ 3 meV). What does not yet hold: the absolute quantum yields and the "over 50 times" and "two orders of magnitude" ratios depend on a calibration and a model that the main text does not show, and the plotted PLQY ratios exceed the raw intensity ratios by a factor of about 3 (3 to 6 in three heterostructures); and the self-trapping interpretation is a hypothesis that the paper's own calculation does not match on emission energy (≈ 1.0 eV against 1.45 eV), mode energy (18 to 22 against 11.3 meV) or linewidth (≈ 230 against ≈ 138 meV). The weak-coupling benchmark for the WSe2/MoSe2 IX is contradicted by the source cited for it (a Minor point: the same-model contrast within the paper stands). The single most important reason is that the headline numbers and the mechanism are not demonstrated in the material available, and the briefly hedged wording of the abstract ("We suggest") is not carried through the title and conclusions.

**In plain language.** The authors stack a thin semiconductor on a soft, layered perovskite crystal and see a broad, bright glow whose light comes from electrons and holes sitting in different layers. They report that a third or more of the absorbed light comes back out, which would be unusually high for this kind of glow. The glow is clearly there and clearly brighter than the semiconductor's own; how much brighter, and why, rest on calculations and a correction that are in supporting material this review could not see. Their explanation, that the electron–hole pairs sink into distortions of the soft lattice, is possible but is not yet shown, because the paper's own calculation predicts a different colour of light than they measure.

## 2. What the paper establishes

- The 1.45 eV band is interlayer recombination in the heterostructure (A-02), consistent with earlier reports in this class [C-004], with a type-II alignment in the calculation (A-01), a PL decay of 4.2 and 43 ns (A-06), a linewidth of ≈ 150 meV against ≈ 20 to 30 meV for intralayer excitons (A-10), a faster A-exciton decay in TA (A-09), and a power blueshift of ≈ 60 meV (A-05, attribution not isolated).
- In the same device at the same power the IX band carries about 10 times (7 to 15) the integrated counts of the intralayer emission (B-05, narrower form), and between two adjacent bilayer regions the MoSe2/PEA IX is ≈ 25 times (peak) to ≈ 40 times (area) more intense than the WSe2/MoSe2 IX (C-02, C-04 narrower form).
- Across 34 devices made without twist control all showed IX emission with a PLQY spread that is narrower on a log scale than the monolayer's (A-11, B-07); the exclusion of 18 of 27 WSe2/MoSe2 devices with no detectable IX is disclosed (B-08).
- The IX linewidth of MoSe2/PEA grows by ≈ 57 meV between 80 and 180 K, against ≈ 3 meV for WSe2/MoSe2, which fixes S·ħω ≈ 0.2 eV in a single-mode model (D-07 narrower form).
- Methods done well: same-device monolayer reference and a trilayer region in the same flake; a statistics set with all points shown; a disclosed selection; PL, PLE, TRPL and TA from independent techniques.

## 3. Main problems

### 3.1 Critical

None. No claim was judged to fail in every form its evidence supports.

### 3.2 Major

#### I-1: Absolute PLQY and the ">50 times" ratio rest on a calibration that is not shown (B-02, B-04, B-05)

The mean of 35.2%, the 38% at low power and the factor above 50 need the PLQY procedure of Supplementary Note 2 (absorption of the particular stack, collection efficiency, emission pattern), which was not available, and the main text states no uncertainty. A cross-check from the plotted spectra (Fig. 2a against Fig. 2c) gives a raw integrated-count ratio IX : intralayer of ≈ 10 to 11 (7 to 15) but a PLQY ratio of ≈ 36 at 4.47 µW (a factor of about 3); an excess of 3 to 6 in the same direction appears for WSe2/PEA and WS2/PEA in Fig. 4. The reference monolayer lies on SiO2 while the sample lies on a 65 nm perovskite flake. The intensity result stands as a tenfold brightening; the absolute value and the ratio do not follow from the material shown. What would resolve it: Note 2 with an uncertainty budget and a reference-emitter check.

#### I-2: The "two orders of magnitude" over momentum-direct IX is a modelled ratio against an unoptimized reference and does not separate rates (C-03, C-04)

The effective ratio of ≈ 300 (115 at high power) comes from a correction (Note 3, not available) of spectra whose raw ratios are ≈ 40 (between bilayer regions) or ≈ 0.4 (inside the trilayer); the headline does not rest on it, since the paper also states approximately two orders from the PLQY statistics (p. 5), which is why C-03 is Minor. Adding PEA beneath MoSe2 changes the T/T emission itself (≈ 4× brighter, +30 meV, Fig. 2d). The reference WSe2/MoSe2 stacks are not described as encapsulated or annealed, no twist angle is reported, and 18 of 27 showed no IX. With k_r = η/τ ≈ 8 × 10⁶ s⁻¹ for MoSe2/PEA and no lifetime reported for the T/T IX, the ratio of radiative rates lies between ≈ 3 (τ_T = 1.8 ns) and ≈ 65 (τ_T = 40 ns), an order-of-magnitude figure (43 ns is the longer of two decay components). About two orders hold for PL efficiency of these devices (1.6 orders in same-device counts, 1.85 in mean PLQY, 2 to 2.5 in the model); they are not shown for radiative rate or for TMD/TMD heterostructures in general. What would resolve it: Note 3; TRPL and PLQY of an SHG-aligned, encapsulated, annealed reference.

#### I-3: Self-trapping is not established as the origin of the brightness, and the calculation disagrees with the data (D-04, D-06, D-10, D-11)

The calculation (a ≈ 2 nm × 0.9 nm periodic cell, Γ-only relaxation, ROKS details absent) shows a compact hole density, which a small cell cannot distinguish from cell-limited localization. Read from Fig. 3d: the relaxed configuration emits at ≈ 1.00 eV against 1.44 to 1.47 eV observed; the effective mode energy is ≈ 18 to 22 meV against 11.3 meV fitted; those parameters would give a 80 K linewidth of ≈ 230 meV against ≈ 138 meV measured; and E_d = 0.40 eV is twice S·ħω ≈ 0.2 eV from the fit. Only the numerical coincidence S = 18.3 against 18.1 agrees, with different mode energies. No standard self-trapping diagnostic is shown (Stokes shift, thermally activated detrapping, temperature-dependent intensity or lifetime), the ≈ 60 meV power blueshift and a reported IX diffusion coefficient of ≈ 10 cm² s⁻¹ in this class [C-005] are in tension with strong self-trapping, and k_r is slow, so the brightness may reflect suppressed non-radiative loss. What stands: strong, temperature-dependent exciton–phonon broadening. What would resolve it: IX absorption (Stokes shift), temperature-dependent PL intensity and lifetime, and a table of calculated against measured emission energy, linewidth and ħω with cell-size convergence.

#### I-4: Momentum relaxation by real-space localization is asserted from a schematic (D-03, F-03)

The statement that localization "inevitably" delocalizes the wavefunction in momentum space and makes the transition quasi-direct rests on Fig. 3a, b (schematics) and a 1973 reference [C-014], whose abstract (the full text was not read) shows an indirect GaAsP crystal made quasi-direct by a nitrogen trap: a precedent for the principle, in an atomic-scale, defect-bound system. Whether the broadening bridges the Γ–K mismatch (Δk = 4π/3a = 1.26 Å⁻¹) here depends steeply on the envelope: the weight at Δk is ≈ 10⁻³⁵ for a Gaussian of σ_x = 5 Å, ≈ 10⁻⁵ for an exponential envelope of 5 Å, and 10⁻⁵ to 10⁻² for a Gaussian of 5 Å if the momentum is taken modulo the perovskite lattice. An order-of-magnitude estimate cannot settle it; neither the paper nor the review computes it. A "new radiative mechanism" (F-03) is therefore not demonstrated; the "new platform" is earlier work with a new PLQY claim. What would resolve it: a calculated oscillator strength of the relaxed and unrelaxed states and measured radiative and non-radiative rates against temperature.

#### I-5: The Huang–Rhys factor is a single-mode fit, and its weak-coupling benchmark is contradicted by the source cited (D-07, D-08)

The fit to FWHM(T) (80 to 180 K, no inhomogeneous term, no uncertainty on ħω) fixes S·ħω ≈ 190 to 200 meV from the slope; S then depends on ħω, which a refit of the plotted points limits to ≈ 8.5 to 14 meV (2σ), so S ≈ 14 to 25 in this single-mode model, and "exceeding 18" is the central value of 18.1 ± 2.6, not a lower bound. For WSe2/MoSe2, the paper calls S = 0.4 "consistent with previously reported values" and "weak coupling"; the full text of ref. 36 [C-001] reports S = 3.1 ± 0.4 and 1.6 ± 0.2 for IX in MoSe2/WSe2 heterobilayers and calls this strong coupling (by a different method), and ref. 35 [C-002] concerns a different exciton in bilayer WSe2. The external benchmark therefore fails (D-08, Minor: the two S-values come from different methods and samples, and the same-model contrast of 18 with 0.4 within the paper stands). What would resolve it: a low-temperature fit with an inhomogeneous term and a replica-based S for both stacks.

#### I-6: Broad bands do not show self-trapping in every combination, and six combinations do not make "universal" (E-03, E-04)

Fig. 4 gives one PLQY per combination (10.3 to 43.4%), all lead-iodide n = 1 perovskites at 77 K, with no S, temperature dependence or calculation; two of the six spectra (WSe2/BA, WSe2/HA) are not visible in Fig. 4a (the PDF's vector layer holds them under the shading of other curves). Broad emission also follows from disorder or charge-transfer reorganization. What would resolve it: device counts, temperature-dependent linewidths and a correlation of S with PLQY across the perovskites.

## 4. Minor and cosmetic points

- A-04: map uniformity excludes sparse localized emitters only. A-05: the blueshift is not distinguished from state filling. A-07 and A-08: the PEA bleach in Fig. 1f is a faint patch of the brightness of the background stripes, and a PEA-only control at the same fluence is not shown in the main text; two-photon absorption (633 nm × 2 = 3.9 eV) in the 65 nm flake is not excluded. A-11: no twist angle is reported. A-12: protection of the perovskite by the monolayer is asserted.
- B-01: the cited support for the monolayer PLQY is for MoS2 at room temperature [C-006] and a theory-titled source that was not read [C-013]. B-03: annihilation is untested. B-06: the maximum of 65.3% rests on Fig. S11 (absent).
- C-01: the WSe2/MoSe2 alignment rests on edge alignment, no SHG. C-05: Fig. S8 absent.
- D-02: the sources opened show efficient STE emission and parity brightening, not momentum relaxation. D-05: calculation energies rest on Note 4 (absent). D-09: the fitted 11.3 meV (8.5 to 14 meV allowed) is matched to a named mode without a test. D-12: the "favourable" range of S is asserted.
- E-01: four of six combinations visible in Fig. 4a (the other two are hidden under shading, not absent from the file). E-04: "universal" is hedged by the paper ("suggest", "impractical to explore all") and Minor. C-03: the modelled ratio of ≈ 300 is not checkable (Note 3) but the headline does not rest on it. E-02: single values and no device counts. F-02 and F-04: the claims of overcoming TMD/TMD limits and of device prospects are not shown (77 K only; no device).
- Cosmetic: "nearly three orders of magnitude" of power (Fig. 2b spans 2.4); "two orders" (abstract) against "two to three orders" (introduction) for the IX oscillator-strength reduction; ≈ 150 meV (text, 77 K) against ≈ 138 meV (Fig. 3e at 80 K); X− width ≈ 30 meV, text "~20 meV"; Methods list few-layer graphene and omit the sources of WSe2, WS2 and the perovskite precursors; ref. 11 carries a publisher correction (background only).

## 5. Concerns raised at intake

Not applicable: a standard review, with no concerns given.

## 6. References

Opened in this run (abstract or full text): [36] (full text) reports S of 1.6 to 3.1 and strong coupling in MoSe2/WSe2 IX, which contradicts the paper's use (D-08); [28] (full text) shows near-unity STE efficiency in hBN, without a statement on momentum; [35] (abstract and legends) concerns a different exciton; [14] supports the IX assignment and twist independence; [15] reports a large IX diffusion coefficient in this class; [29] supports STE brightening by parity; [21] is MoS2 at room temperature; [32] benchmarks ROKS on molecules; [20], [6] support hole transfer and IX features. [31] was read at abstract level in Phase 7 (Crossref record: an indirect GaAsP crystal made quasi-direct by a nitrogen trap, a precedent for the momentum-broadening principle; full text not read). Not read (record only, marked unverified): [22] (cited for monolayer PLQY), [37] (cited for the phonon assignment). All 42 records match their citations (one carries a publisher correction, ref. 11, background only); no placeholders.

## 7. Methods

Eight topics (05_methods.md). Sound: same-device references, full-device statistics with disclosure, converging signatures of the IX origin. Gaps: the PLQY calibration, the choice and preparation of the T/T reference, the single-mode linewidth analysis, the small-cell calculation, the missing combination of PLQY and lifetime into rates, and availability of data and supplement.

## 8. What would settle the open questions

1. The PLQY procedure with uncertainty budget and a reference-emitter check (I-1). With the supplement, this and item 2 would resolve the largest uncertainty.
2. TRPL and PLQY of IX in an SHG-aligned, hBN-encapsulated, annealed WSe2/MoSe2 reference and in the trilayer, with the model of Note 3 (I-2).
3. IX absorption (Stokes shift), temperature-dependent PL intensity and lifetime, and linewidths to 5 to 10 K with an inhomogeneous term (I-3, I-5).
4. A table of calculated against measured emission energy, linewidth, ħω and relaxation energy, with cell-size convergence and ROKS details; a calculated oscillator strength (I-3, I-4).
5. A PEA-only TA control at the same fluence (A-08).
6. Device counts, linewidths and PLQY for further combinations (I-6).

No Critical finding was made; the smallest set for the Major findings on the headline claims is items 1, 2 and 3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: the 1.45 eV band is an interlayer exciton | established |
| B-04: IX quantum yield of 35.2% on average | not established; the calibration is not in the material available |
| B-05: over 50 times the monolayer | established in part; about 10 times in counts, the rest depends on an unexplained correction |
| C-04: two orders of magnitude over momentum-direct IX | established in part; about two orders in PL efficiency of these devices, not in radiative rate or against optimized TMD/TMD |
| D-07: Huang–Rhys factor exceeding 18 | established in part; strong temperature broadening is shown, S depends on an assumed mode |
| D-10: brightness originates from self-trapping | established in part; strong exciton–phonon broadening is shown, self-trapping is a hypothesis |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the MoSe2/PEA heterostructure exhibits a type-II band alignment, with… | 2 | Supported |  | Medium |
| A-02 | a broad emission peak centered around 1.45 eV on… | 2 | Supported |  | Medium |
| A-03 | PLE spectrum (Fig. S2) shows that three resonance-enhanced peaks… | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | The PL mapping of IX (~1.45 eV) in Fig.… | 2 | Partially Supported | Minor | Medium |
| A-05 | The excitation power-dependent PL spectra show that the IX… | 1 | Partially Supported | Minor | Medium |
| A-06 | the TRPL measurements reveal a significantly long PL decay… | 1 | Supported |  | Medium |
| A-07 | Under 633 nm pumping, a PEA ground-state bleaching at… | 2 | Cannot Evaluate | Minor | Medium |
| A-08 | the PEA bleaching observed in the heterostructure can only… | 2 | Partially Supported | Minor | Medium |
| A-09 | the heterostructure exhibits a faster initial decay, consistent with… | 1 | Supported |  | Medium |
| A-10 | The IX peak (blue) exhibits a FWHM of approximately… | 1 | Supported |  | High |
| A-11 | Regardless of the twist-angle, stable IX emission can be… | 2 | Partially Supported | Minor | Medium |
| A-12 | which can protect the 2D perovskite from exposure to… | 1 | Unsupported | Minor | High |
| B-01 | The PLQY of monolayer MoSe2 is below 1%, consistent… | 1 | Partially Supported | Minor | Medium |
| B-02 | the PLQY of IX emission is much higher, reaching… | 3 | Cannot Evaluate | Major | Medium |
| B-03 | the PLQY of IX emission decreases faster than that… | 1 | Partially Supported | Minor | Medium |
| B-04 | The quantum yield of IX emission reaches 35.2% on… | 3 | Cannot Evaluate | Major | Medium |
| B-05 | over 50 times higher than that of the corresponding… | 3 | Partially Supported | Major | Medium |
| B-06 | 13 devices exhibit PLQYs exceeding 40%, with the highest… | 3 | Cannot Evaluate | Minor | Medium |
| B-07 | the IX PLQYs in MoSe2/PEA heterostructures remain consistently high… | 1 | Supported |  | Medium |
| B-08 | the majority of WSe2/MoSe2 heterostructures exhibit extremely weak IX… | 1 | Supported |  | Medium |
| C-01 | allows us to simultaneously observe the momentum-indirect IX emission… | 2 | Partially Supported | Minor | Medium |
| C-02 | the PL intensity of the momentum-indirect IXT/P is significantly… | 1 | Supported |  | Medium |
| C-03 | the effective radiative efficiency ratio of IXT/P to IXT/T… | 3 | Cannot Evaluate | Minor | Medium |
| C-04 | the radiative recombination efficiency of this momentum-indirect IX exceeds… | 3 | Partially Supported | Major | Medium |
| C-05 | IX emission peaks in all three regions show a… | 1 | Cannot Evaluate | Minor | Medium |
| C-06 | strong IX emission dominates the PL spectra of the… | 1 | Supported |  | Medium |
| D-01 | The self-trapped states can strongly suppress nonradiative recombination pathways,… | 1 | Supported |  | Medium |
| D-02 | self-trapped excitons can exhibit broadband and highly efficient radiative… | 2 | Partially Supported | Minor | Medium |
| D-03 | Such real-space localization of the self-trapped IX inevitably introduces… | 3 | Partially Supported | Major | Medium |
| D-04 | the IXs in the MoSe2/PEA heterostructure are much more… | 2 | Partially Supported | Major | Low |
| D-05 | The self-trapping energy Est and deformation energy Ed were… | 2 | Cannot Evaluate | Minor | Medium |
| D-06 | a Huang–Rhys factor of S = 18.3 confirms the… | 2 | Partially Supported | Major | Medium |
| D-07 | Both experiment and calculation reveal a Huang–Rhys factor exceeding… | 2 | Partially Supported | Major | Medium |
| D-08 | the same fitting of IXs in the WSe2/MoSe2 heterostructure… | 2 | Contradicted | Minor | Medium |
| D-09 | the average phonon energy obtained from the fitting for… | 2 | Partially Supported | Minor | Low |
| D-10 | the remarkably bright IX emission in our heterostructure originates… | 3 | Partially Supported | Major | Medium |
| D-11 | both the theoretical calculations and experimental observations consistently support… | 3 | Partially Supported | Major | Medium |
| D-12 | this Huang–Rhys factor is favorable for efficient broadband self-trapped… | 1 | Unsupported | Minor | Medium |
| E-01 | indirect IXs is broadly observed across various TMD and… | 1 | Partially Supported | Minor | High |
| E-02 | high PLQY IX emission is consistently observed across all… | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | they all exhibit similar broadband emission characteristics, indicating the… | 2 | Unsupported | Major | Medium |
| E-04 | our results nevertheless suggest that high PLQY IX emission… | 2 | Partially Supported | Minor | Medium |
| F-01 | the emission efficiency of IXs in these heterostructures and… | 1 | Supported |  | Medium |
| F-02 | Our findings, to some extent, overcome the limitations of… | 2 | Partially Supported | Minor | Medium |
| F-03 | By significantly enhancing the PLQY of momentum-indirect IXs, we… | 3 | Partially Supported | Major | Medium |
| F-04 | Our study provides new insights into IX emission, paving… | 1 | Unsupported | Minor | Medium |
| F-05 | the spatially separated electron–hole nature of IXs reduces their… | 1 | Supported |  | Low |
| F-06 | Interlayer excitons (IXs) in two-dimensional (2D) material heterostructures exhibit… | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Soubelet, Delhomme, Blundo, Stier, Finley, Polarons shape the interlayer exciton emission of MoSe2/WSe2 heterobilayers, Nat. Commun. 16, 8735 (2025) | full_text | confirmed |
| C-002 | Lin et al., Ultraviolet interlayer excitons in bilayer WSe2, Nat. Nanotechnol. 19, 196-201 (2024) | abstract | confirmed |
| C-003 | Roux et al., Exciton self-trapping in twisted hexagonal boron nitride homostructures, Phys. Rev. X 15, 021067 (2025) | full_text | confirmed |
| C-004 | Chen et al., Robust interlayer coupling in two-dimensional perovskite/monolayer transition metal dichalcogenide heterostructures, ACS Nano 14, 10258-10264 (2020) | abstract | confirmed |
| C-005 | Yao et al., Layer-number engineered momentum-indirect interlayer excitons with large spectral tunability, Nano Lett. 22, 7230-7237 (2022) | abstract | confirmed |
| C-006 | Amani et al., Near-unity photoluminescence quantum yield in MoS2, Science 350, 1065-1068 (2015) | abstract | confirmed |
| C-007 | Luo et al., Efficient and stable emission of warm-white light from lead-free halide double perovskites, Nature 563, 541-545 (2018) | abstract | confirmed |
| C-008 | Soni, Ghosal, Kundar, Pati, Pal, Long-lived interlayer excitons in WS2/Ruddlesden-Popper perovskite van der Waals heterostructures, ACS Appl. Mater. Interfaces 16, 35841-35851 (2024) | abstract | confirmed |
| C-009 | Rivera et al., Observation of long-lived interlayer excitons in monolayer MoSe2-WSe2 heterostructures, Nat. Commun. 6, 6242 (2015) | abstract | confirmed |
| C-010 | Lien et al., Electrical suppression of all nonradiative recombination pathways in monolayer semiconductors, Science 364, 468-471 (2019) | abstract | confirmed |
| C-011 | Rudin, Reinecke, Segall, Temperature-dependent exciton linewidths in semiconductors, Phys. Rev. B 42, 11218 (1990) | metadata | unverified |
| C-012 | Kowalczyk, Tsuchimochi, Chen, Top, Van Voorhis, Excitation energies and Stokes shifts from a restricted open-shell Kohn-Sham approach, J. Chem. Phys. 138, 164101 (2013) | abstract | confirmed |
| C-013 | Mohamed et al., Long radiative lifetimes of excitons in monolayer transition-metal dichalcogenides MX2 (M = Mo, W; X = S, Se), Appl. Phys. Express 11, 015201 (2018) | metadata | unverified |
| C-014 | Holonyak et al., Pumping of GaAs1-xPx:N (at 77 K, for x<0.53) by an electron beam from a gas plasma, J. Appl. Phys. 44, 5517-5521 (1973) | abstract | confirmed |
| C-015 | Li, Hu, Ma, Wen, Li, Identifying self-trapped excitons in 2D perovskites by Raman spectroscopy, Chin. Opt. Lett. 19, 103001 (2021) | metadata | unverified |
| C-016 | Jin et al., Observation of moiré excitons in WSe2/WS2 heterostructure superlattices, Nature 567, 76-80 (2019), with Author Correction (doi:10.1038/s41586-019-1206-3) | metadata | unverified |
| C-017 | Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Sci. Data 3, 160018 (2016) | none | unverified |
| C-018 | Munafò et al., A manifesto for reproducible science, Nat. Hum. Behav. 1, 0021 (2017) | none | unverified |
| C-019 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) | none | unverified |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1 to S12, Notes 1 to 4) was not available; claims resting only on it are Cannot Evaluate (A-03, A-07, B-02, B-04, B-06, C-03, C-05, D-05, E-02) and partly affect others.
- Refs. [22] and [37] (and [11], [8], [9] and others cited by the paper) were not opened; [31] and [35] were read at abstract (and figure-legend) level only; [29]'s equation was not seen. Three reference works named in the method's checklists (FAIR principles, a reproducibility manifesto, the JCGM guide) were not opened.
- Fig. 3 is a raster image (150 ppi); its values have reading uncertainties of ±4 meV on linewidths and ±0.02 eV on energies. Figs. 2 and 4 contain vector curves from which Phase 7 re-extracted the spectra and markers, so the cross-check of raw counts and PLQY (ratio ≈ 10 to 11, range 7 to 15, against PLQY ratio ≈ 36) and the area ratio of Fig. 2d (≈ 40, range 30 to 55) carry baseline and fit-model uncertainties of ±15 to 30%.
- The momentum-envelope, radiative-rate and classical-limit linewidth estimates are order-of-magnitude checks written out in the scrutiny files, made from values read off the figures; they are not computations from the authors' data. The momentum-envelope result depends on the assumed envelope shape and on whether umklapp is allowed, and is not evidence for or against the mechanism.
- No author, device or data outside the paper was examined. The review is an AI-assisted draft for a qualified person to check.
