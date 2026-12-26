# Review of "Layer Architecture Shapes Electronic, Magnetic, and Lattice Interactions in Ruddlesden-Popper Nickelates"

| | |
|---|---|
| Paper | arXiv:2609.04532, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares three layered nickelates by Ni L3 and O K RIXS: the alternating monolayer–trilayer and bilayer forms of La3Ni2O7 (LNO-1313, LNO-2222) and trilayer La4Ni3O10. The measured comparison holds: LNO-1313 and La4Ni3O10 give similar spectra and LNO-2222 differs, and the effective interlayer exchange is lower in the trilayer, in agreement with independent spin-wave analyses. Two abstract claims do not stand. No comparison shows an advantage of the entangled-dimer model over spin-wave theory, and raw phonon peak heights do not establish stronger electron-phonon coupling. The most consequential finding concerns the model itself: with the printed LNO-2222 parameters its ground state is a singlet product state with zero static magnetic moment, although the compound orders magnetically.

**In plain language.** The researchers shone tuned X-rays on three related crystals and measured what energy was lost. Two of the crystals behave much alike and the third differs, and that part is well supported. The explanations offered for the magnetism and for how strongly electrons couple to lattice vibrations go further than the measurements and calculations shown.

## 2. What the paper establishes

- **Similarity of LNO-1313 and La4Ni3O10, and difference from LNO-2222** (F-01, B-01, B-03, B-05). X-ray absorption line shapes, the dd excitations and the low-energy spectra show it. The new data were taken on one instrument with matched geometry.
- **New momentum-resolved magnetic dispersions** for LNO-1313 and La4Ni3O10, with line cuts and fits shown for every in-plane momentum (C-01, C-07, C-08, C-11). The two agree within a few meV over most momenta, with exceptions listed in section 4.
- **A lower effective interlayer exchange in the trilayer** (F-02). The paper compares couplings from two different models, but published spin-wave fits of the same kind agree in direction: about 20–22 meV for La4Ni3O10 (arXiv:2604.01902, arXiv:2604.04643) against about 40–74 meV for LNO-2222 (arXiv:2605.03448; Nat. Commun. 15, 9597).
- **Interlayer coupling much larger than in-plane coupling in LNO-2222** (D-02), and a gap obtained without an anisotropy term within the constrained dimer fit (D-03).
- **Oxygen phonons at O K** below 75 meV in all three, with the 70 meV feature strongest in LNO-2222 (E-01, E-06, E-07, E-11).

## 3. Main problems

### 3.1 Critical

#### I-1: No demonstrated advantage for the dimer description, and its ground state does not order (D-04, D-05, D-10, D-11, D-12)

**Established from the paper.** No conventional spin-wave fit, goodness of fit or residual is shown. Section V says the entangled-unit formalism "performs better"; section VII says fit quality alone cannot establish that it is superior. Published spin-wave analyses already describe the same RIXS data (Nat. Commun. 15, 9597) and, with one anisotropy term, the neutron spectra including the gaps (arXiv:2605.03448).

**Reviewer's calculation.** For S=1 dimers in harmonic bond-operator theory, with energies in meV:

    w(k)^2 = Jc^2 + (8/3) Jc J(k)
    J(k) = 2 J3 (cos 4πH + cos 4πK) + 2 J2a cos 2π(H+K) + 2 J2b cos 2π(H−K)

The printed values (J2a = 1.23, J2b = 0.1, J3 = 4.3, Jc = 52.6) give 74.5 at Γ, 52.6 at (0.25, 0), and 6.1 and 25.9 at (0.25, ±0.25), matching Figs. 4(b) and S12. A real, positive gap means the singlet state is stable: the fitted |J(Q)| is 19.5 meV and condensation needs 3Jc/8 = 19.7 meV. The static moment is therefore zero. The same follows without the geometry: the Hamiltonian is isotropic, so an ordered state would have a gapless mode, and the plotted band has a 5 meV gap. LNO-2222 has a measured moment of 0.67(3) μB per ordered Ni and a transition near 151 K (arXiv:2605.03448). Figure 4(a) draws a stripe order that the fitted state does not contain, and the "small ordered moment" is not accounted for.

**Assumptions and sensitivity.** The calculation assumes the exchange geometry of Fig. 4(a) and an expansion about a product of bond states, as in the paper's method; the computed energies match the figures. A numerical minimisation over all states of an S=1 pair confirms the singlet at the printed values. The margin to condensation is about 1 % in |J(Q)|, but the measured moment needs about 21 meV against 19.5 meV fitted, and that ordered state would lose the gap. The finding would be wrong if the model behind Fig. 4 contained unprinted terms or parameters, or gave a nonzero dipole moment. A Sunny.jl rerun was not done.

**Consequences.** The abstract's "natural description" holds only as an effective parametrization of the energies. The claimed advantage is not established. The statements that the excitations are better described as triplons, and that a dimer description is more appropriate, have no discriminating test.

**What would resolve it.** Fit both models to identical data (RIXS, gaps, L dependence), report χ², parameter count and predicted ordered moment, and overlay both on the data.

#### I-2: Stronger electron-phonon coupling is not shown (E-05)

The evidence is the height of the 53 meV feature at the π resonance in Fig. 5(g): about 0.69 (La4Ni3O10), 0.52 (LNO-1313) and 0.44 (LNO-2222, a bump near 45 meV on the elastic tail), read from the plot (±0.03). LNO-2222 was measured at 529.3 eV and the others at 528.3 eV, on different elastic tails, without fits. Measured above each curve's continuum near 150 meV (a crude estimate), the heights are about 0.47, 0.34 and 0.36. The paper's other mode, 70 meV, is stronger in LNO-2222. RIXS phonon intensity depends on detuning, lifetime and matrix elements as well as coupling, and no coupling constant is extracted. What holds is that the raw 53 meV signal is higher in the trilayer-containing compounds under these conditions, clearly so only for La4Ni3O10.

**What would resolve it.** An incident-energy detuning series for all three compounds, with fitted intensities and one cross-section model.

### 3.2 Major

#### I-3: The trilayer model departs from the data, and the regime argument is inverted (D-06, D-09)

The model is never shown against the data. Overlaid, it follows the energy scale for momenta beyond about 0.15 but falls far below the fitted peaks near the zone centre (for example 17 against 52 meV at (0.042, 0.042)), where model intensity is weak. Along L the bands are flat and weight shifts between them, so the sense of the trend is reproduced but not its size (colour-weighted mean about 69 to 38 meV, data 72 to 57). Separately, the model's in-plane coupling is about five times beyond the dimer condensation value (|J(Q)| = 42 against 8 meV), so an expansion about ordered moments is the expected tool, contrary to the statement that neither expansion is controlled.

![Trilayer model of Fig. 4(e) with the measured Fig. 2 energies overlaid](figures/fig4e_overlay.png)

*What to look at. Compare symbols with lines near the zone centre. From Fig. 4(e) of He et al., arXiv:2609.04532; cropped, and overlaid by the reviewer with the energies of Fig. 2 (black circles La4Ni3O10, magenta squares LNO-1313). Lines are the paper's model bands for its two twin domains.*

**What would resolve it.** Simulated spectra fitted the same way as the data, with residuals.

#### I-4: Enhanced ligand-hole character is inferred by analogy (B-06)

Broader, less polarization-dependent dd features resemble those of other nickelates. No model fit or ligand-hole weight is given, and itinerancy, lifetime broadening and octahedral distortion are not excluded. The observation stands; the ground-state statement needs cluster or impurity-model fits.

#### I-5: Second harmonics and even-order overtones are not established (E-04, E-09, E-10)

Figure 5(g) shows no peak at 106 meV in LNO-1313 or LNO-2222, and a broad shoulder in La4Ni3O10. The ladder at 140–560 meV is a set of weak bumps in one spectrum of one sample, on a rising background, marked at preset multiples, with odd orders absent. The cuprate precedent cited shows all orders with a smooth envelope (arXiv:2505.00223). The inference of strong coupling rests on these features. Repeats at several incident energies, with fits, would decide it.

#### I-6: The monolayer is not shown to be silent (F-05)

A failed 3:1 superposition of La4Ni3O10 and La2NiO4 does not show that the monolayer contributes nothing; it may contribute differently from bulk La2NiO4. No upper limit on its signal is given.

## 4. Minor and cosmetic points

- A-01: phase purity is not quantified. A-02: twin equality is shown for LNO-1313 only.
- A-03: a 32 meV elastic width is stated in SM §S6, while the L scan has 38 meV resolution.
- A-04: the data statement is contradicted by Ref. [91], which is a placeholder.
- B-02, B-04, B-07: occupancy, the Ni-edge onset offset and metallicity are not quantified.
- C-02: the 160 meV component is fully fixed in the fit. C-03, C-12, C-13: the two compounds differ by up to 16 meV near Γ, by a factor of 2.1 in intensity at L*=0.5 (3.59±0.48 against 7.38±0.42), and by about 1.5 near H≈−0.3 (Fig. S7b).
- C-04, C-05, C-06, C-10: the "opposite" trend holds at small momentum only; spin order in LNO-1313 is not bracketed by a momentum peak (muon work, arXiv:2512.22371, reports order but no wavevector); the film comparison mixes rare earth and strain.
- D-01: the quoted ±0.6 meV on Jc is a fit-only error; a neutron spin-wave fit gives SJc = 39.9 meV (different model and data). The paper calls the couplings renormalized parameters.
- D-07, D-08: exchange errors are fit-only; the M/0/M alternative is not simulated, though diffraction supports M/0/M for La4Ni3O10.
- D-13, F-06: the "more than a factor of two" compares unlike couplings; Refs. [89, 90] agree only in part.
- E-02: an uncited O K study (arXiv:2509.20727) already resolved phonons near 22, 50 and 70 meV in La4Ni3O10, so "for the first time" needs narrowing.
- E-03, E-08, E-12: mode assignment, the 3 meV shift and the ARPES kink link are weakly tested.
- F-04, F-08: the superposition test amplifies noise; the Tc statement is speculation.
- F-07: the statement attributed to Ref. [85] was not found in its preprint; the published version was not read.
- §III says "Such polarization-dependent fluorescence signals" right after reporting very small polarization dependence.

## 6. References

- Read and consistent with their use: [54] (gaps, order), [51] (wavevector, inner-layer node), [84] (conductivity), [71] (overtones exist, though with a different pattern).
- Consistent in part: [17] (its own spin-wave analysis fits the data), [89] and [90] (similar magnetic excitations, with differences), [86] (kink in a related film, La2PrNi2O7).
- Not confirmed: [85] (preprint read; statement not found).
- Not cited but relevant: arXiv:2509.20727 and arXiv:2512.22371. arXiv:2509.20727 also estimates an interlayer exchange near 56 meV from a bimagnon, which disagrees with 22 meV and should be discussed.
- All references with a DOI or arXiv link were checked against registry records; no wrong record was found.

## 7. Methods

Sound: matched measurements of three compounds, line cuts with fits and error bars for the dispersions, and domain averaging and resolution broadening in the model. Gaps: no quantitative sample characterization; one fixed elastic width for two resolutions; no model comparison or data overlay; phonons and overtones not fitted; no XAS saturation correction stated; data not deposited.

## 8. What would settle the open questions

The first two items are the smallest set that addresses the Critical findings.

1. Dimer and ordered-state (with anisotropy) fits to identical data, with χ², predicted moment and overlays.
2. O K detuning series with fitted phonon intensities for all three compounds.
3. Simulated trilayer spectra fitted like the data.
4. Repeated, higher-statistics post-edge spectra at several incident energies.
5. Cluster or impurity-model fits of XAS and RIXS for ligand-hole weights.
6. Deposit of data and model inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: 1313 and 4310 similar, 2222 distinct | established |
| B-03: weaker orbital polarization | established |
| B-06: enhanced 3d8L character | established in part |
| F-02: reduced out-of-plane exchange scale | established |
| E-05: stronger electron-phonon coupling | not established |
| D-04: dimer scenario is a natural description | established in part |
| D-05: advantage over spin-wave theory | not established |
| F-09: experimental constraints for theory | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity | 1 | Partially Supported | Minor | Medium |
| A-02 | Equal twin populations | 1 | Partially Supported | Minor | Medium |
| A-03 | Elastic width fixed at 32 meV | 1 | Partially Supported | Minor | Medium |
| A-04 | Data availability | 1 | Contradicted | Minor | High |
| B-01 | Similar XAS in 4310 and 1313 | 1 | Supported | none | High |
| B-02 | Comparable orbital occupancy | 2 | Partially Supported | Minor | Medium |
| B-03 | Weaker orbital polarization than 2222 | 1 | Supported | none | Medium |
| B-04 | Leading edge 0.2 eV lower in π | 1 | Partially Supported | Minor | Low |
| B-05 | Changes in dd excitations | 1 | Supported | none | Medium |
| B-06 | Enhanced 3d8L character | 2 | Partially Supported | Major | Medium |
| B-07 | Enhanced metallicity | 2 | Unsupported | Minor | Medium |
| C-01 | Magnetic origin of the 60 meV feature | 2 | Supported | none | Medium |
| C-02 | 160 meV shoulder as higher-order magnetic | 2 | Unsupported | Minor | Medium |
| C-03 | In-plane dispersions track each other | 2 | Partially Supported | Minor | Medium |
| C-04 | Trend opposite to 2222 along (H,0) | 2 | Partially Supported | Minor | Medium |
| C-05 | Softening and elastic enhancement near (1/3,1/3) | 2 | Partially Supported | Minor | Medium |
| C-06 | Similar spin order in LNO-1313 | 2 | Unsupported | Minor | Medium |
| C-07 | No peak at (0.25,0.25) | 1 | Supported | none | Medium |
| C-08 | First RIXS evidence of resemblance to 4310 | 2 | Supported | none | Low |
| C-09 | About 10 meV above the Nd4Ni3O10 film | 1 | Supported | none | Medium |
| C-10 | Difference attributed to strain | 2 | Unsupported | Minor | Medium |
| C-11 | Energy and intensity rise at smaller L* | 2 | Supported | none | High |
| C-12 | Very similar energies and intensities with L | 2 | Partially Supported | Minor | High |
| C-13 | Intensities closely match | 1 | Partially Supported | Minor | Medium |
| D-01 | LNO-2222 exchange constants | 2 | Partially Supported | Minor | High |
| D-02 | Interlayer coupling an order of magnitude larger | 2 | Supported | none | Medium |
| D-03 | Gap without an anisotropy term | 2 | Supported | none | High |
| D-04 | Dimer scenario as natural description | 2 | Partially Supported | Major | High |
| D-05 | Advantage over conventional spin-wave theory | 2 | Unsupported | Critical | High |
| D-06 | Trilayer model reproduces the data | 2 | Partially Supported | Major | Medium |
| D-07 | Trilayer exchange constants | 2 | Partially Supported | Minor | Medium |
| D-08 | M/0/M configuration | 2 | Partially Supported | Minor | Medium |
| D-09 | Neither expansion is controlled | 2 | Unsupported | Major | Medium |
| D-10 | Accounts for small ordered and large fluctuating moment | 2 | Unsupported | Major | High |
| D-11 | Triplons rather than magnons | 2 | Unsupported | Major | Medium |
| D-12 | Dimer description more appropriate | 2 | Unsupported | Major | Medium |
| D-13 | Out-of-plane scale reduced by more than two | 2 | Partially Supported | Minor | Medium |
| E-01 | Sharp low-energy features are phonons | 1 | Supported | none | Medium |
| E-02 | First identification of the two phonon modes | 2 | Partially Supported | Minor | Medium |
| E-03 | 53 meV as bond buckling | 2 | Partially Supported | Minor | Medium |
| E-04 | Second harmonic at 106 meV | 2 | Unsupported | Major | Medium |
| E-05 | Stronger electron-phonon coupling | 2 | Unsupported | Critical | Medium |
| E-06 | 70 meV as bond stretching | 1 | Supported | none | Medium |
| E-07 | 70 meV peak stronger in 2222 | 1 | Supported | none | Medium |
| E-08 | 3 meV blue shift | 2 | Unsupported | Minor | High |
| E-09 | Ladder of even-order overtones | 3 | Unsupported | Major | Medium |
| E-10 | Overtones indicate strong coupling | 3 | Unsupported | Major | Medium |
| E-11 | Similar one-phonon energies and intensities | 1 | Supported | none | Medium |
| E-12 | Kink energy points to EPC origin | 2 | Partially Supported | Minor | Medium |
| F-01 | 1313 and 4310 similar, 2222 distinct | 2 | Supported | none | Medium |
| F-02 | Reduced out-of-plane exchange scale | 2 | Supported | none | Medium |
| F-03 | First comprehensive RIXS of LNO-1313 | 1 | Supported | none | Low |
| F-04 | Superposition cannot account for 1313 | 2 | Partially Supported | Minor | Medium |
| F-05 | Monolayer block spectroscopically silent | 3 | Unsupported | Major | High |
| F-06 | Agreement with Refs. [89, 90] | 1 | Partially Supported | Minor | Medium |
| F-07 | ARPES outer-outer coupling in 1313 | 2 | Cannot Evaluate | Minor | Medium |
| F-08 | Speculation linking Tc to interlayer exchange | 2 | Unsupported | Minor | High |
| F-09 | Constraints for theory | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. [17], Nat. Commun. 15, 9597 | full_text | confirmed |
| C-002 | Ref. [54], arXiv:2605.03448 | full_text | confirmed |
| C-003 | Ref. [89], arXiv:2604.01902 | full_text | confirmed |
| C-004 | Ref. [90], arXiv:2604.04643 | full_text | confirmed |
| C-005 | Ref. [51], read as arXiv:2004.07897 | full_text | confirmed |
| C-006 | Ref. [85], read as arXiv:2502.20450 | full_text | confirmed |
| C-007 | Ref. [84], read as arXiv:2601.08997 | full_text | confirmed |
| C-008 | Ref. [71], arXiv:2505.00223 | full_text | confirmed |
| C-009 | arXiv:2509.20727 | full_text | confirmed |
| C-010 | arXiv:2512.22371 | full_text | confirmed |
| C-011 | arXiv:1109.2646 | full_text | confirmed |
| C-012 | arXiv:2612.35323 (cites the paper under review) | full_text | corrected |
| C-013 | Ref. [86], read as arXiv:2504.16372 | full_text | confirmed |
| C-014 | Ref. [24], read as arXiv:2504.07268 | full_text | confirmed |
| C-015 | Ref. [32], PRL 118, 156402, read as arXiv:1612.06903 | full_text | confirmed |
| C-016 | Ref. [75], read as arXiv:2404.19089 | full_text | confirmed |
| C-017 | Ref. [37], read as arXiv:2312.15727 | full_text | confirmed |
| C-019 | Ament et al., EPL 95, 27008, read as arXiv:1010.3565 | full_text | confirmed |
| C-018, C-020 to C-028, C-030, C-031 | Checklist benchmarks | metadata | unverified |
| C-029 | ASA press release (checklist benchmark) | none | unverified |
| C-032 to C-046 | Other references of the paper named in the review ([11], [18], [30], [31], [34]–[36], [39], [52], [65]–[69], [88]) | metadata | unverified |

## Appendix C: Limits of this review

- The spin model was not rerun; the conclusion on its ground state rests on the reviewer's bond-operator and product-state calculations.
- No raw data are available; values were read from the PDF's plots.
- Several sources were read as arXiv versions, not the published ones; the published Ref. [85] was not read.
- References [31], [39], the cuprate phonon papers [65]–[69] and the checklist benchmarks were checked only as records.
- Values estimated from colour maps (Fig. 4e,f) are approximate.
- Searches for earlier work were limited; priority statements judged Supported have low confidence.
- No human has checked this review.
