# Review of "Fermiology of the kagome compound LuNb6Sn6 probed by de Haas-van Alphen oscillations"

| | |
|---|---|
| Paper | arXiv:2607.15248v1 |
| Notices on the paper | none found on the arXiv record or in the Crossref record of the published version (Phys. Rev. B 114, 185132); publisher page not opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports torque and magnetization de Haas–van Alphen (dHvA) measurements on LuNb6Sn6, with heat capacity and pristine-phase DFT. It establishes a transition at about 85 K and two strong oscillation frequencies near 20 and 204 T for fields in the ab plane, seen in three crystals. It does not establish the nontrivial Berry phase of the low-frequency pocket, and so not the topological reading. The single most important reason: in Fig. 8 the two pockets are indexed by opposite rules, and the rule used for the low-frequency pocket contradicts the paper's own expression for the magnetization. The ellipsoidal shape of the pockets and the role of the charge density wave (CDW) hold only in weaker form.

The review covers arXiv v1. A published version exists; only its abstract was read, and it keeps the Berry-phase statement.

**In plain language.** The measurements show that electrons in this crystal orbit in a magnetic field in two clear, repeatable ways, and that the crystal changes its structure below about 85 K. The paper also says one group of electrons has a special "topological" property. That conclusion comes from counting the peaks of a wiggly signal, and the counting was done one way for one group and the other way for the other. Counted consistently, the special property is not shown.

## 2. What the paper establishes

- A sharp transition at 84–85 K in torque and heat capacity of one crystal, well above the 68 K reported before (A-03), first order when read with the earlier structural work (A-04).
- Clear dHvA oscillations above 2 T (B-01); two dominant frequencies near 20 and 204 T for H∥ab in magnetization of three crystals (B-02), with fan slopes that agree (B-09).
- Light effective masses of about 0.05–0.3 electron masses (C-01, C-02), and a clear anisotropy of the low-frequency orbit's mass, Dingle temperature and quantum mobility in crystal S3 (C-05, C-07).
- A pristine-phase band structure with Dirac crossings and van Hove points near the Fermi level and Nb d character, consistent with published ARPES and DFT (E-02, E-04, E-05, E-10), and a plain statement that it does not reproduce the β angle dependence (E-07).
- Fair statements of prior work on the transition, pressure dependence and ScV6Sn6 (F-03, F-04, F-05).

Done well, as shown: the heat-capacity confirmation of the transition on the torque crystal, the repetition of magnetization on three crystals, and the side-by-side raw and subtracted torque.

## 3. Main problems

### 3.1 Critical

#### I-1: The Berry phase and topology rest on inconsistent Landau-level indexing (D-04, D-05, D-01, D-02, D-06)

The text states M_osc ∝ −sin[2π(F/B + ϕ)] and then places maxima at F/B + ϕ = n + 1/4. That expression is at its minimum there: −sin(π/2) = −1. Maxima are at n − 1/4 (equivalently n + 3/4). In Fig. 8, read at 600 dpi, the low-frequency (α) maxima are indexed n + 1/4, following the text, while for the high-frequency (β) pocket the first point, a minimum, is n = 14.25 and maxima are n + 3/4, following the formula. The same expression and sign are used for a related compound [C-003].

![Landau fan panels of Fig. 8](figures/fig8_landau_fans.png)

*Compare circles (maxima) and squares (minima) in panels (a) and (d) with their indices in (b) and (e): α maxima start at n = 1.25, while β starts with a minimum at n = 14.25. From Fig. 8 of Beekmann et al., arXiv:2607.15248v1; cropped and resized.*

Re-indexing α like β shifts its phase by half a cycle, from −0.2 to about +0.3 (± 0.1). The Berry phase ΦB = 2π(ϕ + 1/2 − δ) of α then becomes about 1.35π for δ = +1/8, or 1.85π (that is, −0.15π) for δ = −1/8, not 0.35π or 0.85π.

The strongest reply is that the paper's picture survives for one choice: with δ = +1/8 for both pockets, α stays nontrivial and β trivial. With δ = −1/8, however, α is within its uncertainty of trivial and β is 0.5π. Nothing in the paper fixes δ, and for β the paper itself calls the character inconclusive on exactly this ground (p. 8). The same standard applies to the corrected α result. The agreement of three crystals shows that the analysis repeats, not that its convention is right. The quoted uncertainty ±0.02π is also ten times smaller than ϕ = −0.2(1) allows.

Consequences: the headline Berry-phase and topology claims (D-04, D-05) and the statement that Dirac-like quasiparticles survive in the CDW state (D-06) are not established. This does not show the pocket is trivial.

Resolution: refit both bands with one rule, or fit the unfiltered M(H) with a two-band Lifshitz–Kosevich expression with signs fixed; then determine δ (carrier and extremum type) and state the spin-damping sign assumed.

### 3.2 Major

#### I-2: Ellipsoidal, three-dimensional pockets are shown only in part (B-06, F-07)

The α angle dependence is described reasonably by an anisotropic closed pocket. For β: the points at 30° and 150°, equal by symmetry, differ by 28 T; from about 50° to 130° a cylinder fits as well or better, although the data near c rule a simple cylinder out; and the masses change opposite to the orbit areas (m(ab)/m(c) = 1.27 ± 0.12 against F(ab)/F(c) = 0.57), which a single ellipsoidal pocket does not give. Only one rotation plane was measured. A published 41 T study by an overlapping group reports multiple branches and a quasi-two-dimensional Fermi surface [C-007]; only its abstract was read, and it does not say how the 20 and 200 T branches behave. So "two small ellipsoidal pockets" as the low-energy Fermi surface is not shown. Resolution: finer angles near c, two azimuths, and higher field.

#### I-3: CDW reconstruction as the explanation is plausible but untested here (E-09)

Only the pristine phase was calculated, with rigid ±20 meV shifts. The measured orbits are tiny (the 11 T orbit is about 0.08 % of the basal zone), so DFT error is a competing explanation. The later abstract [C-007] reports that CDW-phase calculations agree with its data, which favours the paper's suggestion; published ARPES finds only small changes of the Nb d states [C-006]. What is shown is the body text's weaker form, that the distortion "may reconstruct" the surface (p. 9), not that reconstruction "plays a crucial role". Resolution: CDW-phase frequencies compared with the measured angle dependence.

## 4. Minor and cosmetic points

- A-02: XRD and EDS results are described but not shown.
- A-05: nitrogen needs roughly 500 torr to condense at 74 K (Clausius–Clapeyron estimate), so the artefact explanation is not supported.
- B-03: Fig. 5(b) shows Fα near 19 T in all three crystals, but Table I gives 18.60, 20.98 and 19.75 T with uncertainties of 0.02–0.07 T.
- B-04: torque data exist for S1 only, not three crystals.
- B-05: at θ = 0, Fβ is about 390 T in torque and 360 T in VSM.
- B-07: printed α fit parameters give 20.5 T at 90°; the plotted curve gives 19.0 T.
- B-08: a 40–50 T peak is in every spectrum of Fig. 3(c), sometimes larger than Fβ, and one near 120 T at 75° and 90°.
- C-03, C-04: Dingle temperatures and several Table I uncertainties are too small; for example vF = 3.22(2) × 10⁵ m/s cannot follow from m* = 0.088(4).
- C-06: "enhanced carrier mobility along the out-of-plane direction" holds for the field direction (H∥c), as the Table I caption uses the words; the carriers concerned move in the ab plane.
- C-08: the kagome comparisons concern resistivity anisotropy of magnets.
- D-03: "ϕ = 1/8" should read about −3/8.
- E-01: the "flat band near the Fermi level" is about 0.65 eV above it.
- E-03: the spin-orbit gap at K in Fig. 9(c) is about 40 meV, not 120 meV.
- E-06: Band 93 has frequencies above 500 T in Fig. 10(a).
- E-08: no spectrum reaches the calculated 4000–7000 T orbits.
- F-01: a preprint of June 2026 already shows dHvA of a nearly stoichiometric Lu crystal [C-002].
- F-02, F-06: some grouped citations are about other compounds or report other numbers of frequencies.
- Cosmetic: the text calls the black dashed background a "solid red curve", cites a Fig. 2(c) that does not exist and "Figure 8(c)" for Fig. 9(d); reference [2] has a wrong volume and [73] omits the first author.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Opened sources support the statements on the earlier transition temperature and structure [C-001], pressure [C-011], growth method [C-012], band features [C-006] and ScV6Sn6 [C-003, C-009, C-010]. Anisotropy references for magnetic kagome metals support only a weaker comparison [C-016, C-017]. The two-frequency comparison is only partly supported [C-009, C-020, C-021]. Shoenberg's book was not opened, and the 70 K value attributed to ref. [52] could not be checked from its abstract.

## 7. Methods

Sound: flux growth that yields oscillating crystals; two thermodynamic probes of the transition; magnetization on three crystals; DFT bands consistent with ARPES. Gaps: no characterization data; unstated FFT windows and sweep rates; one rotation plane; underestimated uncertainties; inconsistent fan indexing; no CDW-phase calculation; data on request only.

## 8. What would settle the open questions

1. Re-index or refit both pockets with one rule, and determine δ and the spin-damping sign (for example, carrier type from Hall data). **This decides the Critical issue.**
2. Deposit M(H) and τ(H) data.
3. Two-azimuth, finely stepped angle dependence and higher field.
4. CDW-phase DFT frequencies.
5. State FFT windows and Dingle ranges; recompute Table I; correct the α fit parameters and the wording on mobility direction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: CDW transition at 85 K | established |
| A-04: first-order character | established |
| B-02: two frequencies near 20 and 200 T (H∥ab) | established |
| B-06: ellipsoidal pockets | established in part |
| C-05: anisotropic quantum transport | established |
| D-04: nontrivial Berry phase of α | not established |
| D-05: possible nontrivial topology | not established |
| E-09: CDW reconstruction plays a crucial role | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal size and growth gain | 1 | Supported | none | Medium |
| A-02 | Phase purity and composition | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | CDW at 85 K | 2 | Supported | none | High |
| A-04 | First-order character | 1 | Supported | none | Medium |
| A-05 | 74 K feature as liquid-nitrogen artefact | 1 | Unsupported | Minor | Medium |
| B-01 | Oscillations above 2 T in torque | 1 | Supported | none | High |
| B-02 | Two major frequencies | 2 | Supported | none | High |
| B-03 | Frequencies across samples | 1 | Partially Supported | Minor | High |
| B-04 | Three-sample consistency in both techniques | 1 | Partially Supported | Minor | High |
| B-05 | VSM agrees with torque | 1 | Partially Supported | Minor | High |
| B-06 | Ellipsoidal pockets from angle dependence | 2 | Partially Supported | Major | Medium |
| B-07 | Printed ellipsoid parameters | 1 | Contradicted | Minor | High |
| B-08 | Third frequency near 41 T | 1 | Contradicted | Minor | High |
| B-09 | Landau-fan frequencies agree with FFT | 1 | Supported | none | High |
| C-01 | Effective masses | 2 | Supported | none | Medium |
| C-02 | Light carriers | 1 | Supported | none | Medium |
| C-03 | Dingle temperatures | 1 | Partially Supported | Minor | Medium |
| C-04 | Uncertainty propagation | 1 | Contradicted | Minor | High |
| C-05 | Anisotropic quantum transport | 1 | Supported | none | Medium |
| C-06 | Mobility enhanced out of plane | 1 | Partially Supported | Minor | Medium |
| C-07 | Mobility ratio | 1 | Supported | none | High |
| C-08 | Anisotropic transport in other materials | 1 | Partially Supported | Minor | Medium |
| D-01 | Extremum indexing rule | 1 | Contradicted | Critical | High |
| D-02 | α phase and Berry phase values | 2 | Contradicted | Critical | High |
| D-03 | Trivial phase of β | 2 | Partially Supported | Minor | Medium |
| D-04 | Nontrivial Berry phase of α | 2 | Unsupported | Critical | Medium |
| D-05 | Possible nontrivial topology | 2 | Unsupported | Critical | Medium |
| D-06 | Dirac-like quasiparticles survive in CDW state | 2 | Unsupported | Major | Medium |
| E-01 | Flat band, vHS and Dirac crossings near EF | 1 | Partially Supported | Minor | High |
| E-02 | One vHS at EF | 1 | Supported | none | High |
| E-03 | SOC gap at K | 1 | Contradicted | Minor | High |
| E-04 | Nb d states dominate | 1 | Supported | none | High |
| E-05 | Fermi surface of bands 93 and 94 | 1 | Supported | none | Medium |
| E-06 | Band 93 frequencies below 500 T | 1 | Contradicted | Minor | High |
| E-07 | Angular disagreement for β | 1 | Supported | none | Medium |
| E-08 | Band 94 frequencies not observed | 1 | Partially Supported | Minor | Medium |
| E-09 | CDW reconstruction crucial | 2 | Partially Supported | Major | Medium |
| E-10 | Calculations consistent with previous reports | 1 | Supported | none | Medium |
| F-01 | Oscillations not previously reported | 1 | Contradicted | Minor | Medium |
| F-02 | Quantum oscillation studies of AV3Sb5 | 1 | Partially Supported | Cosmetic | High |
| F-03 | Earlier transition temperature and structure | 1 | Supported | none | High |
| F-04 | Pressure dependence | 1 | Supported | none | High |
| F-05 | ScV6Sn6 comparison | 1 | Supported | none | High |
| F-06 | Two frequencies in RV6Sn6 | 1 | Partially Supported | Minor | Medium |
| F-07 | Simple low-energy Fermi surface | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ortiz et al., Stability frontiers in the AM6X6 kagome metals, J. Am. Chem. Soc. 147, 5279 (2025) | full_text | confirmed |
| C-002 | Avers et al., Quantum oscillations and Dirac dispersion in tunable kagome lattice Lu1-yYy(Nb1-xTax)6Sn6 (2026) | full_text | confirmed |
| C-003 | Zheng et al., Quantum oscillations evidence for topological bands in kagome metal ScV6Sn6, J. Phys.: Condens. Matter 36, 215501 (2024) | full_text | confirmed |
| C-004 | Hu et al., Nearly massless Dirac fermions and strong Zeeman splitting in nodal-line semimetal ZrSiS, Phys. Rev. B 96, 045127 (2017) | full_text | confirmed |
| C-005 | Ando, Topological insulator materials, J. Phys. Soc. Jpn. 82, 102001 (2013) | full_text | confirmed |
| C-006 | Lou et al., Orbital-selective band modifications in a charge-ordered kagome metal LuNb6Sn6 (2025) | full_text | confirmed |
| C-007 | Beekmann et al., Electronic structure of LuNb6Sn6 probed by high-field torque magnetometry up to 41 T and first-principles calculations, Phys. Rev. B 114, 175127 (2026) | abstract | confirmed |
| C-008 | Beekmann et al., Fermiology of the kagome compound LuNb6Sn6 probed by de Haas-van Alphen oscillations, Phys. Rev. B 114, 185132 (2026) | abstract | confirmed |
| C-009 | Yi et al., Quantum oscillations revealing topological band in kagome metal ScV6Sn6, Phys. Rev. B 109, 035124 (2024) | full_text | confirmed |
| C-010 | Shrestha et al., Electronic properties of kagome metal ScV6Sn6 using high-field torque magnetometry, Phys. Rev. B 108, 245119 (2023) | full_text | confirmed |
| C-011 | Meier et al., Pressure suppresses the density wave order in kagome metal LuNb6Sn6, Phys. Rev. Mater. 9, L082001 (2025) | full_text | confirmed |
| C-012 | Yan et al., Flux growth in a horizontal configuration: an analog to vapor transport growth, Phys. Rev. Mater. 1, 023402 (2017) | full_text | confirmed |
| C-013 | Yang et al., Fermi-surface driven frustrations in charge ordered kagome metal LuNb6Sn6, Phys. Rev. B 112, 245113 (2025) | abstract | confirmed |
| C-014 | Dhital et al., Fermi surface of the magnetic kagome compound GdV6Sn6, Phys. Rev. B 109, 235145 (2024) | full_text | confirmed |
| C-015 | Shrestha et al., Nontrivial Fermi surface topology of the kagome superconductor CsV3Sb5, Phys. Rev. B 105, 024508 (2022) | full_text | confirmed |
| C-016 | Prodan et al., Anisotropic charge transport in the easy-plane kagome ferromagnet Fe3Sn, Phys. Rev. B 110, 094407 (2024) | abstract | confirmed |
| C-017 | Ma et al., Anisotropic transport properties and topological Hall effect in the annealed kagome antiferromagnet FeGe, Sci. China Phys. Mech. Astron. 68, 237412 (2025) | abstract | confirmed |
| C-018 | Miertschin et al., Anisotropic quantum transport in ZrSiS probed by high-field torque magnetometry, Phys. Rev. B 110, 085140 (2024) | abstract | confirmed |
| C-019 | Shoenberg, Magnetic Oscillations in Metals (1984) | none | unverified |
| C-020 | Phillips et al., Electrical transport and torque magnetometry studies of the kagome compound LuV6Sn6, Phys. Rev. B 111, 155136 (2025) | abstract | confirmed |
| C-021 | Shtefiienko et al., Electronic structure of YV6Sn6 probed by de Haas-van Alphen oscillations and density functional theory, APL Quantum 2, 016118 (2025) | abstract | confirmed |
| C-022 | Phillips et al., Fermi surface reconstruction under pressure in the kagome metal CsV3Sb5, Phys. Rev. B 110, 205135 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- The published version (Phys. Rev. B 114, 185132) and any supplemental material there were not read beyond its abstract; findings may have been changed in it.
- The 41 T study [C-007] was read as an abstract only.
- Shoenberg 1984 [C-019] was not opened. The statements about δ and about cyclotron mass scaling with area for an ellipsoidal pocket rest on the paper and on standard theory, not on a source checked here.
- The published abstract [C-008] adds electrical transport and resistivity data and says the parameters "suggest" anisotropic transport.
- Several comparison references were read as abstracts only. References read as preprints are marked in the citations table.
- Raw data are not available; values read from figures carry the stated reading uncertainties.
- The Clausius–Clapeyron enthalpy for nitrogen and the typical PPMS chamber pressure are recalled values, not checked against a source.
- Source records other than the cited references were looked up in Crossref and OpenAlex.
