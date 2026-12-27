# Review of "Self-Trapping Enabled Highly Bright Momentum-Indirect Interlayer Excitons"

| | |
|---|---|
| Paper | arXiv:2609.06927, v1 (7 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page and a Crossref search, 18 Dec 2026; no journal version) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material (Figs. S1–S12, Notes 1–4) was not available: the arXiv listing has no ancillary files and the paper has no published version. Claims whose evidence is only there are marked Cannot Evaluate.

## 1. Summary

The paper reports that MoSe2/(PEA)2PbI4 stacks show a broad, long-lived emission band near 1.45 eV at 77 K, with an average photoluminescence quantum yield (PLQY) of 35.2% over 34 devices, and proposes that it comes from self-trapped interlayer excitons (IXs) coupled to a soft perovskite lattice. The measurements establish a bright, broad interlayer-type band that is present only in the stacks, has IX-like lifetime, power shift and intralayer quenching, and whose linewidth grows with temperature in a way compatible with strong coupling (B-03, C-01, C-09, E-07). What is not established is (i) the absolute PLQY and its ratios, because the method sits entirely in an unsupplied supplementary note and the raw integrated intensities are about 3 times smaller than the quoted ratios imply (C-06 to C-08), (ii) the "two orders of magnitude" over direct IXs, which rests on a model-based correction and on unencapsulated, unannealed comparison devices (D-02, D-03), and (iii) self-trapping as the cause: the fit used cannot tell the model from a straight line, the calculated relaxed emission lies near 0.98 eV against 1.45 eV measured, and defect or trap emission is not excluded (B-05, E-01). The single most important reason is that the title claim, self-trapping, is supported by one linewidth fit and a calculation whose own numbers disagree with the measured band.

**In plain language.** The authors stack a thin flake of a semiconductor (MoSe2) on a layered perovskite crystal and find that the stack gives off far more light than the semiconductor alone, in a broad band of colours. They suggest this is because electrons and holes, sitting in different layers, distort the soft perovskite lattice around them and get stuck, and that the sticking helps them emit light. The extra brightness is plausible and appears in many devices, but the way the brightness was converted to an absolute efficiency is in a supplement we could not see, and the stuck-exciton explanation is a hypothesis: the paper's own calculation does not match the measured colour of the light, and other explanations were not ruled out.

## 2. What the paper establishes

- A broad emission band near 1.45 eV, with a width of about 150 meV, appears in the MoSe2/PEA stacks and not in either layer alone (B-02, C-01).
- It has the features expected of interlayer recombination: a lifetime of 4.2 and 43 ns, intralayer MoSe2 emission reduced roughly 4–6 times, and a power-dependent blueshift of about 80 meV (B-03, B-07, B-10; opened sources C-001, C-004). The type-II band alignment is what the calculation shows (B-01).
- In a single device the integrated IX emission is about 11 times the monolayer's intralayer emission at the same excitation and collection (my reading of Fig. 2a; used in group C), and every one of 34 devices has an IX PLQY of about 10% or more on the authors' scale (C-09). The IX PLQY falls faster with power than the monolayer's (C-04).
- Compared with the authors' own unencapsulated WSe2/MoSe2 stacks, the MoSe2/PEA IX is about 36 times stronger in integrated PL in one device, and 59–70 times higher in mean PLQY (D-04); the exclusion of undetectable devices is stated.
- The 11-point linewidth series gives a strong-coupling fit (S ≈ 13–27, depending on the phonon energy) against a small value for the WSe2/MoSe2 IX (E-07, E-09), and the calculated density of the MoSe2/PEA excitonic polaron is more compact than that of WSe2/MoSe2 (E-04, E-05).
- Methods done well: the 34-device and 27-device statistics with their selection stated (Fig. 2f); a monolayer reference measured in the same device; a same-device comparison of bilayer and trilayer regions; the fit of Fig. 3e reproduces from the printed points.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The headline PLQY values rest on an unsupplied procedure (C-03, C-06, C-07, C-08, F-02)

The text gives no formula, absorptance, collection efficiency or uncertainty for any PLQY; all of it is in Supplementary Note 2. From the printed spectra in Fig. 2a the integrated IX band is 10.8 ± 1.5 times the integrated intralayer emission of the neighbouring monolayer, whereas the PLQY ratio at the same power from Fig. 2c is ≈ 36, so the quoted values include a correction of ≈ 3.3 (2.5–4.6) in favour of the heterostructure's brightness. The 35.2% average, the "over 50 times" ratio (35.2/0.6 = 58.7), the 65.3% best device (Fig. S11) and the values of Fig. 4b scale linearly with that factor and with the monolayer's PLQY (≈ 0.6%). A factor of 1 would give ≈ 7%, of 3.3 ≈ 22%, of 5 ≈ 34% at the monolayer's 0.63%. Nothing found suggests an error: the numbers agree across figures and with the lifetime (the implied radiative lifetime is 11–110 ns). They cannot be checked. What would resolve it: Note 2 with the absorptance for MoSe2 on SiO2 and on 65 nm PEA/SiO2 at 633 nm, the collection efficiency, a reference emitter, and a per-device table with spreads.

#### I-2: Two orders of magnitude over direct IXs relies on a model correction and an unrepresentative comparison (D-02, D-03)

The raw ratio of integrated IX intensities in the two bilayer regions of the trilayer device is ≈ 36 at 12.5 µW; the plotted "effective radiative efficiency ratio" is ≈ 255 there (maximum ≈ 298 at 4 µW, 116 at 140 µW, second device ≈ 160), about 7 times larger through the correction of Supplementary Note 3. In the trilayer region itself, the band near 1.40 eV (attributed to IX_T/T) is about 2.5 times the 1.47 eV shoulder (D-01), so the text's "simultaneous" comparison is not what Fig. 2d shows at face value. The comparison class is "momentum-direct IXs in monolayer TMD/TMD heterostructures", but only WSe2/MoSe2 devices without hBN encapsulation or annealing were measured, and the stacking angle is not stated; the literature cited on p. 2 says encapsulation and annealing are what produce bright IX. For the authors' own devices, the two-orders figure holds after correction and in the PLQY means; for direct IXs as a class it is not shown. What would resolve it: Note 3, the trilayer decomposition (Fig. S9), and the same measurement on best-practice WSe2/MoSe2 stacks.

#### I-3: Self-trapping as the origin of the brightness is untested, and the paper's numbers disagree with it (E-01, E-11, F-03)

(a) The paper's calculation (Fig. 3d) puts the relaxed state's emission (both curves share one energy axis) at 1.38 − 0.40 ≈ 0.98 ± 0.03 eV and the unrelaxed IX at 1.47 eV; the measured band is at 1.44–1.47 eV. If the band were the self-trapped emission, the calculated Stokes shift of 0.47 eV (0.41 eV from the fitted S and ħω) would put the free IX near 1.9 eV, 0.2–0.3 eV above the MoSe2 A exciton, against the type-II alignment of Fig. 1c. The paper does not compare the calculated and measured emission energies and shows no PLE or absorption edge for the free IX. (b) The fit of Fig. 3e (11 points, 80–180 K) fixes mainly the product Sħω ≈ 205 meV; S and ħω are 99.8% correlated, acceptable fits cover S = 13–27 for ħω = 8–15 meV, and a straight line (rms 2.0 meV) or an LO-phonon law (1.8 meV) fits as well as the self-trapping law (2.3 meV). The fitted phonon energy (11.3 meV) is 1.6–1.9 times lower than the ground-state curvature of Fig. 3d (≈ 18 meV), and Sħω differs from the calculated E_d by a factor 2. (c) The only test against defect or trap emission is a uniformity map at micrometre scale (B-05, itself rated Minor: the interlayer origin stands on B-03, but the map says nothing about a uniformly distributed trap population); a uniformly distributed trap population, state-filling blueshift and the observed long decay all remain open. (d) The blueshift (B-06) and the annihilation reading of the PLQY roll-off (C-05) presuppose mobile, delocalized IXs. (e) The soft-lattice origin (E-11) rests on an unopened citation for the 91 cm⁻¹ mode and a control that does not isolate the perovskite; F-03 repeats the inference for five more stacks from broadness alone. What would resolve it: the Stokes shift (PLE or absorption edge), the calculated emission energy beside the measured one, PL intensity and lifetime against temperature to 300 K, FWHM(T) from 4 K, Raman of the stack and bare PEA, and a comparison with a stiff-lattice partner.

#### I-4: The momentum-delocalization mechanism is a schematic (E-02)

The key step, that self-trapping lets a momentum-indirect IX emit, is shown by Fig. 3b and a citation to GaAsP:N (not opened). Nothing is calculated. For a Gaussian envelope of width σ the weight at the K-point wavevector (1.26 Å⁻¹) is exp(−Δk²σ²/2): 0.04 for σ = 2 Å, 8 × 10⁻⁴ for 3 Å, 2 × 10⁻⁹ for 5 Å; so only atomic-scale localization provides momentum by itself (assumes a Gaussian envelope and ignores Bloch factors), and at the supercell scale of Fig. 3c (≈ 0.9 × 2.0 nm) the contribution would come from lattice umklapp or phonons. What would resolve it: the calculated oscillator strength and momentum content of the relaxed state against the unrelaxed one.

#### I-5: Generality rests on one device per combination (F-01)

Fig. 4 shows six stacks with one PLQY each (10.3–43.4%), no counts or spreads, spanning 1.39–1.80 eV with four of six at ≈ 1.48 eV; WSe2/BA and WSe2/HA are present in the figure data but not visible in the printed figure. What would resolve it: device statistics per combination, as in Fig. 2f.

## 4. Minor and cosmetic points

- A-04, A-05: the twist-angle and annealing independence is cited to ref. [14] (not opened) and no twist-angle-resolved data are shown.
- B-04, B-08, B-09: PLE (Fig. S2) and the TA monolayer reference (Fig. S4) were not supplied; the 2.4 eV bleach is not visible in the printed Fig. 1f, where a MoSe2 C-exciton label sits at about the same energy; the claim that the bleach "can only arise from the transfer of photogenerated holes" needs a bare-PEA control and a fluence series.
- B-05: the PL map shows uniformity at micrometre scale only, the criterion used in ref. [6]; it does not exclude a uniformly distributed trap population (carried under E-01).
- B-06: the blueshift is shown and sized plausibly (≈ 45 meV per 10¹² cm⁻² in a parallel-plate estimate with d = 1 nm, ε = 4) but state filling is not excluded.
- C-05, C-10, G-03, G-04: explanations offered without a test (annihilation, clean interface, many-body physics, design route).
- D-01, D-05: the trilayer-region statement and "dominates" for the WSe2/MoSe2 region overstate Fig. 2d.
- E-04 to E-10, E-12: the calculated density is supercell-sized and the hole delocalized along the displayed row; S = 18.3 has no stated definition and a phonon energy different from the fit; "consistent" holds for S only; [36] reports S = 1.6–3.1 for MoSe2/WSe2 IX and describes strong coupling, contrary to the use in E-09; the 91 cm⁻¹ assignment is by citation; "favorable S" has no threshold.
- F-04, G-01, G-02: "universal" is hedged but outruns six single-device combinations; all data are at 77 K; the perovskite/TMD platform is not new (refs. [14]–[16]).
- Cosmetic: the abstract says "two orders of magnitude" for the IX oscillator strength, the text "two to three"; "increases by nearly three orders of magnitude" for a power range of ≈ 2.4 decades (Fig. 2b); the IX FWHM is "approximately 150 meV" in the text and measures ≈ 144 (Fig. 2a), ≈ 121 (Fig. 2d) and ≈ 139 meV (Fig. 3e, same device as Fig. 2d); "~400 meV below the PEA bandgap" is 0.44 eV below the 2.4 eV exciton and further below the gap; the monolayer count is missing from Fig. 2f; "approximately 300" matches Fig. 2e (≈ 298).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given (the run was automated and the intake question could not be asked).

## 6. References

Of 42 references, all records match their Crossref entries; one, [11] (Jin et al., Nature 2019), carries a correction notice in its Crossref record (background reference, content not read). I read nine in depth (Phase 4): [6], [7], [36] in full text; [19], [29], [35] at abstract level; [14], [31], [37] only at the level of their record because the publisher pages refused access. Findings: [6] supports its use (IX criteria); [7] supports its use (IX decay components of ~10 ns and ~1 µs, at 2.3 K and high field; the record of its conditions was corrected in Phase 7); [36] does not support its use (E-09: it reports S = 1.6–3.1 and strong coupling for MoSe2/WSe2 IX); [35] supports in part (S < 1 for a different species); [29] supports in part (the method is used for a self-trapped exciton in a bulk perovskite, with a restricted fit range); [19] supports in part (repulsive IX–IX interaction); [14], [31], [37] could not be read. The PLQY benchmarks [21] (a MoS2 measurement by its title) and [22] (a radiative-lifetime study by its title) were not opened.

## 7. Methods

Detailed in 05_methods.md. In brief: PLQY (gap: method unsupplied, correction ≈ ×3.3), IX identification (sound for interlayer origin, untested for the nature of the state), peak decomposition and the efficiency ratio (gap), the linewidth fit (reproduced; degenerate in S and ħω), DFT/ROKS (gap: emission energy not compared with the measurement), statistics (34-device sample with stated selection is good practice; no spreads), availability (gap).

## 8. What would settle the open questions

Most decisive first; the smallest set that resolves the Major findings is items 1–4.

1. Supplementary Note 2, with absorptance, collection efficiency, a reference emitter and a per-device PLQY table with spreads (I-1).
2. The Stokes shift: PLE or absorption of the IX band, and the calculated emission energy compared with the measured one (I-3).
3. PL intensity, lifetime and FWHM against temperature from 4 K to 300 K, to separate S from ħω and show thermal quenching (I-3).
4. Supplementary Note 3, the trilayer decomposition (Fig. S9), and the WSe2/MoSe2 comparison on best-practice stacks (I-2).
5. A calculated oscillator strength and momentum content of the relaxed state in larger cells (I-4).
6. Power-saturation over four decades, density-dependent lifetimes and a stiff-lattice partner, to test trap emission and the soft-lattice role (I-3).
7. Raman of the stack and bare PEA; a bare-PEA TA control and fluence series (E-10, B-09).
8. Device counts and spreads for each combination in Fig. 4 (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: the ~1.45 eV band is IX emission | established |
| C-06: average IX PLQY of 35.2% | not established (cannot be evaluated: method in the missing supplement) |
| C-07: over 50 times the monolayer | not established (cannot be evaluated; the raw integrated ratio is ≈ 11) |
| C-08: 13 of 34 above 40%, maximum 65.3% | not established (cannot be evaluated) |
| D-03: two orders of magnitude over direct IXs | established in part (for the authors' own WSe2/MoSe2 stacks, after correction) |
| E-01: brightness originates from self-trapping | established in part (strong coupling is compatible with the data; self-trapping as the origin is untested) |
| F-01: high-PLQY IX in diverse combinations | established in part (six single-device stacks) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | exhibit large exciton binding energies and long lifetimes | 1 | Supported | none | Medium |
| A-02 | the spatially separated electron–hole nature of IXs reduces their… | 1 | Supported | none | Low |
| A-03 | Achieving high-efficiency IX emission remains challenging and requires optimal… | 1 | Supported | none | Low |
| A-04 | Previous studies have demonstrated that robust momentum-indirect IX emission… | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Regardless of the twist-angle, stable IX emission can be… | 2 | Unsupported | Minor | Medium |
| B-01 | the MoSe2/PEA heterostructure exhibits a type-II band alignment, with… | 1 | Supported | none | Medium |
| B-02 | a broad emission peak centered around 1.45 eV on… | 1 | Supported | none | High |
| B-03 | attributed to IX emission according to previous reports | 2 | Supported | none | Medium |
| B-04 | The presence of resonances associated with both constituent layers… | 1 | Cannot Evaluate | Minor | Low |
| B-05 | indicates that IX emission is rather uniform across the… | 2 | Partially Supported | Minor | Medium |
| B-06 | the IX emission peak undergoes a continuous blueshift, which… | 2 | Partially Supported | Minor | Medium |
| B-07 | the TRPL measurements reveal a significantly long PL decay… | 1 | Supported | none | Medium |
| B-08 | a PEA ground-state bleaching at ~2.4 eV appears exclusively… | 2 | Cannot Evaluate | Minor | Low |
| B-09 | the PEA bleaching observed in the heterostructure can only… | 2 | Unsupported | Minor | Medium |
| B-10 | the heterostructure exhibits a faster initial decay, consistent with… | 1 | Supported | none | Medium |
| C-01 | The IX peak (blue) exhibits a FWHM of approximately… | 1 | Supported | none | High |
| C-02 | The PLQY of monolayer MoSe2 is below 1%, consistent… | 1 | Supported | none | Low |
| C-03 | the PLQY of IX emission is much higher, reaching… | 3 | Cannot Evaluate | Major | Low |
| C-04 | the PLQY of IX emission decreases faster than that… | 1 | Supported | none | High |
| C-05 | making them more susceptible to high-density accumulation that induces… | 1 | Unsupported | Minor | Medium |
| C-06 | the average PLQY of IX emission in MoSe2/PEA heterostructures… | 3 | Cannot Evaluate | Major | Low |
| C-07 | over 50 times higher than that of the corresponding… | 2 | Cannot Evaluate | Major | Low |
| C-08 | among the 34 MoSe2/PEA heterostructures measured, 13 devices exhibit… | 3 | Cannot Evaluate | Major | Low |
| C-09 | This suggests the robust and reproducible nature of the… | 1 | Supported | none | Medium |
| C-10 | Such a high PLQY likely arises from the combined… | 1 | Unsupported | Minor | Medium |
| D-01 | Remarkably, the PL intensity of the momentum-indirect IXT/P is… | 2 | Partially Supported | Minor | Medium |
| D-02 | the effective radiative efficiency ratio of IXT/P to IXT/T… | 3 | Cannot Evaluate | Major | Low |
| D-03 | the radiative recombination efficiency of this momentum-indirect IX exceeds… | 3 | Partially Supported | Major | Medium |
| D-04 | representing an enhancement of approximately two orders of magnitude… | 2 | Supported | none | Medium |
| D-05 | strong IX emission dominates the PL spectra of the… | 1 | Partially Supported | Minor | Medium |
| E-01 | We suggest that the remarkably bright IX emission in… | 2 | Partially Supported | Major | Medium |
| E-02 | enabling quasi-direct radiative recombination of our momentum-indirect IX | 2 | Unsupported | Major | Medium |
| E-03 | The self-trapped states can strongly suppress nonradiative recombination pathways,… | 1 | Supported | none | Medium |
| E-04 | It is evident that the IXs in the MoSe2/PEA… | 2 | Partially Supported | Minor | Medium |
| E-05 | The self-trapping energy Est and lattice-deformation energy Ed were… | 2 | Supported | none | Medium |
| E-06 | a Huang–Rhys factor of S = 18.3 confirms the… | 2 | Partially Supported | Minor | Medium |
| E-07 | The fitting in Fig. 3e yields an effective Huang–Rhys… | 2 | Partially Supported | Minor | Medium |
| E-08 | Both experiment and calculation reveal a Huang–Rhys factor exceeding… | 2 | Partially Supported | Minor | Medium |
| E-09 | the same fitting of IXs in the WSe2/MoSe2 heterostructure… | 1 | Partially Supported | Minor | Medium |
| E-10 | matching the inorganic octahedral distortion modes of PEA | 2 | Cannot Evaluate | Minor | Low |
| E-11 | This consistency indicates that the strong exciton–phonon coupling of… | 2 | Unsupported | Major | Medium |
| E-12 | this Huang–Rhys factor is favorable for efficient broadband self-trapped… | 1 | Unsupported | Minor | Medium |
| F-01 | we show that such high-PLQY IX emission can be… | 2 | Partially Supported | Major | Medium |
| F-02 | high PLQY IX emission is consistently observed across all… | 2 | Partially Supported | Major | Medium |
| F-03 | they all exhibit similar broadband emission characteristics, indicating the… | 2 | Unsupported | Major | Medium |
| F-04 | high PLQY IX emission formed between 2D perovskites and… | 2 | Partially Supported | Minor | High |
| G-01 | Our findings, to some extent, overcome the limitations of… | 2 | Partially Supported | Minor | Medium |
| G-02 | By significantly enhancing the PLQY of momentum-indirect IXs, we… | 2 | Partially Supported | Minor | Medium |
| G-03 | Our results offer new insights into the study of… | 1 | Unsupported | Minor | Medium |
| G-04 | our work motivates the exploration of new soft-lattice hybrid… | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rivera et al., Nat. Commun. 6, 6242 (2015) | full_text | confirmed |
| C-002 | Soubelet et al., Nat. Commun. 16, 8735 (2025) | full_text | confirmed |
| C-003 | Luo et al., Nature 563, 541 (2018) | abstract | confirmed |
| C-004 | Jiang et al., Nat. Commun. 9, 753 (2018) | full_text | corrected |
| C-005 | Lin et al., Nat. Nanotechnol. 19, 196 (2024) | abstract | confirmed |
| C-006 | Sun et al., Nature 610, 478 (2022) | abstract | confirmed |
| C-007 | Chen et al., ACS Nano 14, 10258 (2020) | metadata | unverified |
| C-008 | Li et al., Chin. Opt. Lett. 19, 103001 (2021) | metadata | unverified |
| C-009 | Holonyak et al., J. Appl. Phys. 44, 5517 (1973) | metadata | unverified |
| C-010 | Amani et al., Science 350, 1065 (2015) | metadata | unverified |
| C-011 | Mohamed et al., Appl. Phys. Express 11, 015201 (2018) | metadata | unverified |
| C-012 | Ross et al., Nano Lett. 17, 638 (2017) | metadata | unverified |
| C-013 | Yu, Liu and Yao, 2D Mater. 5, 035021 (2018) | metadata | unverified |
| C-014 | Stroyuk et al., Chem. Rec. 24, e202300241 (2024) | metadata | unverified |
| C-015 | Li et al., J. Phys. Chem. Lett. 10, 1999 (2019) | metadata | unverified |
| C-016 | Williams and Song, J. Phys. Chem. Solids 51, 679 (1990) | metadata | unverified |
| C-017 | Kowalczyk et al., J. Chem. Phys. 138, 164101 (2013) | metadata | unverified |
| C-018 | Soni et al., ACS Appl. Mater. Interfaces 16, 35841 (2024) | metadata | unverified |
| C-019 | Paper ref. [1], Mak et al., Phys. Rev. Lett. 105, 136805 (2010) | metadata | unverified |
| C-020 | Paper ref. [2], Ugeda et al., Nat. Mater. 13, 1091 (2014) | metadata | unverified |
| C-021 | Paper ref. [3], Pace et al., J. Phys. Mater. 4, 024002 (2021) | metadata | unverified |
| C-022 | Paper ref. [4], Dong et al., ACS Nanosci. Au 4, 115 (2024) | metadata | unverified |
| C-023 | Paper ref. [5], Regan et al., Nat. Rev. Mater. 7, 778 (2022) | metadata | unverified |
| C-024 | Paper ref. [10], Tebyetekerwa et al., Cell Rep. Phys. Sci. 2, 100509 (2021) | metadata | unverified |
| C-025 | Paper ref. [11], Jin et al., Nature 567, 76 (2019) | metadata | unverified |
| C-026 | Paper ref. [12], Nayak et al., ACS Nano 11, 4041 (2017) | metadata | unverified |
| C-027 | Paper ref. [13], Tongay et al., Nano Lett. 14, 3185 (2014) | metadata | unverified |
| C-028 | Paper ref. [15], Yao et al., Nano Lett. 22, 7230 (2022) | metadata | unverified |
| C-029 | Paper ref. [16], Yang et al., Adv. Opt. Mater. 11, 2300398 (2023) | metadata | unverified |
| C-030 | Paper ref. [17], Xu, Acta Phys. Sin. 68, 166301 (2019) | metadata | unverified |
| C-031 | Paper ref. [18], Blancon et al., Nat. Nanotechnol. 15, 969 (2020) | metadata | unverified |
| C-032 | Paper ref. [23], Tan et al., Phys. Rev. Lett. 129, 247401 (2022) | metadata | unverified |
| C-033 | Paper ref. [24], Seyler et al., Nature 567, 66 (2019) | metadata | unverified |
| C-034 | Paper ref. [25], Barré et al., Science 376, 406 (2022) | metadata | unverified |
| C-035 | Paper ref. [26], Toyozawa, J. Lumin. 24–25, 23 (1981) | metadata | unverified |
| C-036 | Paper ref. [28], Roux et al., Phys. Rev. X 15, 021067 (2025) | metadata | unverified |
| C-037 | Paper ref. [33], Huang and Rhys, Proc. R. Soc. Lond. A 204, 406 (1950) | metadata | unverified |
| C-038 | Paper ref. [38], Novoselov et al., Science 353, aac9439 (2016) | metadata | unverified |
| C-039 | Paper ref. [39], Li et al., ACS Nano 14, 2156 (2020) | metadata | unverified |
| C-040 | Paper ref. [40], Kresse and Furthmüller, Comput. Mater. Sci. 6, 15 (1996) | metadata | unverified |
| C-041 | Paper ref. [41], Perdew et al., Phys. Rev. Lett. 77, 3865 (1996) | metadata | unverified |
| C-042 | Paper ref. [42], Grimme et al., J. Chem. Phys. 132, 154104 (2010) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S12 and Notes 1–4 were not supplied (no ancillary files; no published version). Claims that depend on them (PLE, TA monolayer reference, PLQY and ratio methods, ROKS details, temperature series, best device) are Cannot Evaluate or limited.
- Nine references were read in depth; three of them ([14], [31], [37]) only as records because the publisher hosts refused access from this environment; [8], [9], [21], [22], [27], [30], [32], [34], [20] were not opened. Statements that rest on them are marked unverified; no Contradicted verdict or Critical severity rests on an unverified source (there is no Critical finding).
- Values read off figures come from vector data in the PDF or 600 dpi crops; reading uncertainties are given where used. The temperature-series points of Fig. 3e were digitized from a plot (±4 meV).
- No benchmark of IX PLQY in encapsulated or annealed TMD/TMD stacks was opened, so I-2's comparison with best-practice devices is not checked against the literature.
- Estimates labelled calculations (density, blueshift, momentum weight, radiative lifetime) use assumptions stated where they appear.
