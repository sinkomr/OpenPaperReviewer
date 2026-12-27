# Review of "Observation of stacked vortex structure with number controllable Majorana zero mode in Bi2Te3/FeTe heterojunction"

| | |
|---|---|
| Paper | arXiv:2610.17701, version v1 (submitted 13 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 19 Dec 2026; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (skill, commit 1fbbf50, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6). Phase 7 sub-agent: claude-sonnet-5-5; effort: none exposed (the setting was not visible to the sub-agent, which the Agent tool started without an explicit effort) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material the paper cites (Figs. S2-S11) and the Methods section it points to were not in the arXiv file or its source, so claims that rest on them are marked Cannot Evaluate or are judged on the main text alone. Nine outside sources were opened (C-001 to C-009); fourteen others the review mentions were checked by their records only and are marked unverified (Appendix B).

## 1. Summary

The paper reports STM/STS on a 1QL Bi2Te3/FeTe heterostructure: a moiré modulation of the gap, a star-shaped vortex with high-energy dispersive states, and at the core of one vortex an unsplit zero-bias peak with roughly equally spaced further levels, interpreted as a Majorana zero mode (MZM) from a second, FeTe-derived "layer" of a stacked vortex, with one, two and three vortices at 1.0, 1.5 and 2.0 T. The observations in Fig. 1-3 are real data of ordinary quality and several stand: the gap modulation with the moiré period, the dispersive branch, an unsplit zero-bias peak at one core. The interpretation outruns them. Spectra are shown for one vortex only, yet "MZMs are observed in all measured vortices" and "one, two and three Majorana vortices" are claimed; the level sequence in the text differs from Fig. 3G for one level and cannot separate integer from half-odd spacing by ratio; the standard tests for a zero mode (tunnel-barrier dependence, temperature and field dependence, absolute conductance, several vortices) are absent; the "stoichiometric" and "layer-derived" labels are assumptions; and the topological origin rests on ARPES in unsupplied figures from other films. The single most important reason is that the Majorana identification is carried by one vortex and one line of argument, without the controls the same research community uses for this claim.

**In plain language.** The authors imaged tiny magnetic whirlpools (vortices) in a very thin two-material stack and found, at the centre of one whirlpool, an electronic signal that fits a long-sought exotic particle, the Majorana mode. They also say they can tune how many such whirlpools exist with the magnetic field. The images and signals are real, but the paper shows the key signal for only one whirlpool, does not run the usual tests that tell this signal from an ordinary one, and does not measure what the layers are made of, so the strong wording is not yet earned.

## 2. What the paper establishes

- **Moiré and gap modulation (A-05, partly A-06).** One line cut shows the extracted inner gap varying by about 12% (1.55-1.85 meV) with a period near the 2.9 nm moiré period, with sine fit and error bars (Fig. 1H-I).
- **Interface superconductivity framework (A-02).** The statement that neither constituent is superconducting is consistent with ref 33 [C-004] and with ref 56 for as-grown (Fe-rich) FeTe; refs 31 and 32 were not opened (C-019, C-020).
- **A dispersive, X-shaped high-energy branch (B-04).** Fig. 3B and 3F show peaks moving outward linearly with distance over 10-20 nm from the core, as for ordinary CdGM-like states.
- **An unsplit zero-bias peak at one core (C-02).** Two perpendicular line cuts through one vortex show a single zero-bias feature that fades without splitting.
- **A zero-bias peak with a larger, roughly equal-spaced ladder of levels in one vortex (C-01, C-03 in the narrower form).** Levels at about 0, +/-0.8-1.0 and +/-2.0 meV, with a spacing that matches Delta^2/E_F = 0.97 meV for the paper's own Delta = 4.4 meV and E_F = 20 meV.
- **No gapless Dirac state at 1QL (E-01).** Established, and supported by ARPES on Bi2Te3 films [C-009].
- **Counts of zero-energy features that rise with field (D-01, narrower form).** About 2 additional features per tesla in a 68 nm window, in line with flux quantisation (2.2 per tesla).

Methods done well: the figure captions give set points and modulation for every map; the paper states the temperature and the energy resolution for the main vortex; Fig. 3B-E show spectra as colour plots and waterfalls, so the raw behaviour can be seen next to the fits; the moiré claim comes with error bars and a fit.

## 3. Main problems

### 3.1 Critical

No finding is rated Critical. Each headline claim survives in a narrower form (see section 9).

### 3.2 Major

#### I-1: The Majorana identification rests on one vortex and lacks the standard tests (C-05, C-08)

"Compelling spectroscopic evidence" for MZMs (C-05) and "MZMs are observed in all measured vortices" (C-08) are supported by core spectra for one vortex (Fig. 2I, 3; it is not stated whether these are the same vortex). The number of vortices measured is never given. Missing against the standard in the same material class [C-001, C-006]: the dependence of the peak on tunnel coupling (a plateau near 2e^2/h), temperature and field dependence, absolute conductance (the plots are in arbitrary units), and spectra at the other vortices. Machida et al. [C-002] find the zero state in about 80% of vortices at 1 T and 40% at 3 T in Fe(Se,Te), so "all" at 1.5-2 T would need to be shown. Trivial near-zero states are not excluded by any measurement. What the data support: a robust unsplit zero-bias peak with roughly equally spaced further levels in one vortex, consistent with, but not establishing, an MZM. This would be resolved by a coupling series, temperature and field series, and a table of all vortices and their spectra.

#### I-2: The level sequence is only approximately integer, and the text and Fig. 3G disagree for one level (C-03)

The text gives L-2 = -2.1 +/- 0.13 meV; Fig. 3G reads about -2.35 to -2.4 meV (0.25-0.3 meV, about 2 sigma, apart; the markers sit at the axis limit and may be clipped). From the text, |L2|/|L1| = 2.26 +/- 0.37 and 2.48 +/- 0.60 (2 for integer, 3 for half-odd): 0.7 and 0.8 sigma from 2, 2.0 and 0.9 sigma from 3, so the ratios only mildly favour integer spacing. The presence of a zero level with near-equal spacing about it is the discriminator, and it is present; what is missing is a repeat in other vortices and a resolution well below the spacing (0.37 meV against 0.8-1.0 meV). The spacing agrees with Delta^2/E_F = 0.97 meV only if Delta is the 4.4 meV "dip" energy, not the coherence-peak energy (2.92 or 1.85 meV give 0.43 or 0.17 meV). Ref 50, cited for "integer quantized" levels, reports the half-odd sequence (peaks at +0.45, +1.2, +1.9 meV, ratio 1:2.7:4.2, assigned to mu = 1/2, 3/2, 5/2) [C-008]; ref 51 supports integer quantisation with 0:1:2:3 (levels for one vortex, ratios summarised for seven) [C-001]. Resolution: levels for several vortices with the same analysis, Delta and E_F from independent data, and the text corrected against Fig. 3G.

#### I-3: "Number controllable" Majorana vortices are counted, not shown (D-01, D-02, D-03)

Fig. 4B-D are zero-energy maps with no spectra; the 1.5 and 2.0 T panels are ambiguous (one bright and one faint spot; three patches). The counts agree with flux quantisation (2.2 additional vortices per tesla through the 68 nm window against 2 observed), which supports reading them as vortices, but not as Majorana vortices. No data vary the island size (the abstract and summary claim it); the island in Fig. 3A holds one vortex although about 5 flux quanta would pass through it at 1.0 T (area about 1.1 x 10^4 nm^2 from the 20 nm scale bar, +/-30%, so 3.7-6.9; the caption gives no field for Fig. 3, and the text gives 1.0 T for the island on p. 4). The platform claim (D-03, "establish ... a controlled platform for fuse MZMs") stands only as: islands confine vortices and the number rises with field. Resolution: core spectra at each vortex in the field series, and vortex counts in islands of several sizes.

#### I-4: "Layer-derived" and "stacked-core" are inferred, not measured (C-06, C-07)

The two bound-state families (anisotropic, long-range, E_F about 300 meV; isotropic, 11 nm, E_F = 20 meV) are shown at one vortex. Their assignment to the Bi2Te3 and FeTe layers is "a natural assignment" and a schematic (Fig. 4A). Two bands or channels in one layer would also give two families. The Dirac-state analogy used for the dispersive branch (ref 49 [C-007]) does not apply to a 1QL film, which the paper itself says has no Dirac state, and for 1-3QL films on NbSe2 the cited work finds conventional splitting. Resolution: a bilayer BdG calculation and a layer-selective measurement.

#### I-5: "Stoichiometric" and the topological origin are assumed (A-07, E-02, E-03)

The word "stoichiometric" (title-level pitch) has no measurement; the paper itself calls the film as-grown Fe1+yTe and the Te-annealing effect a hypothesis. Yan et al. [C-003] show Te-rich conditions can give superconducting stoichiometric FeTe, a plausible mechanism but not measured here. The topological argument rests on Te-annealed films' ARPES in Figs. S6-S7 (not supplied; E-02 Cannot Evaluate) and a growth hypothesis (E-05); no band structure or pairing of the FeTe under Bi2Te3 is shown (E-03 Unsupported). Resolution: interstitial-Fe counts and band structure of the heterostructure itself.

## 4. Minor and cosmetic points

- A-01: the thickness (1QL) and the 20 UC layer are stated, not shown; no Methods section exists although the text refers to one.
- A-03: confinement of superconductivity to the islands rests on Fig. S3D-F (not supplied); Fig. 3A is consistent.
- A-04: the inner coherence peak in the 0 T spectrum of Fig. 2I reads about 2.2 meV, 0.35 meV above the quoted 1.85 meV; no uncertainties on the gap values.
- A-06: only the inner gap is analysed; "two distinct gaps" and "induces" go beyond Fig. 1I.
- B-01: the "six directions" over more than 40 nm is not evident in Fig. 2A (a 50 nm window) and weak in Fig. 3A.
- B-02, B-03: hedged and plausible attributions (Fermi surface; pair-breaking QPI) on a 6 meV window with a non-dispersing ring and an unsupplied reference.
- B-05: k_F about 0.3 nm^-1 with E_F about 300 meV gives v_F = 1.5 x 10^6 m/s, 3.3 times the ARPES value for a 1 QL film (4.6 x 10^5 m/s, Fig. 4 of [C-009]), and the QPI ring in Fig. 2F has radius 0.31 Angstrom^-1; a unit misprint (Angstrom^-1) would reconcile them.
- B-06: dispersive states assigned to the Bi2Te3 layer by analogy.
- C-01: the Fig. 2I ZBCP has FWHM about 1.0 meV and height about 1.5 times the conductance outside the gap, against "about 0.5 meV" and "approximately twice".
- C-04: the two decay lengths (10.68 and 11.32 nm) have no uncertainties.
- D-04: Majorana edge modes and braiding are an outlook with no data.
- E-04: ref 57 (a skyrmion paper on a garnet/Pt system) does not support the "charge transfer and enhanced SOC" sentence [C-005].
- E-05: Te-rich growth acting like annealing is a hypothesis.
- F-01: no homogeneity or occurrence statistic is compared with Fe(Te,Se), so the "advantage over alloyed Fe(Te,Se)" is not tested; the sentence (p. 7) contrasts the route with alloyed systems in which inhomogeneity "can obscure" Majorana signatures, and no other claim rests on it, so it calls for softer wording only. The premise is contested in the cited literature (Machida et al. [C-002] find no correlation with disorder; Kong et al. [C-001] take the opposite view), and the paper's own gap is modulated by about 12% across the moiré cell. Resolution: zero-mode occurrence across vortices and islands, measured the same way as in an Fe(Te,Se) reference.
- F-02: the earlier report of star-shaped vortices (ref 42) was not read.
- F-03: the premise on alloy inhomogeneity is contested in the literature (C-001, C-002).
- Reference list: refs 14 and 49 are one article; ref 54 is never cited; the sentence on Dirac-like states "detected by our ARPES measurements and another group" has no citation; "Fig. S8" is used for two different items. Ref 51 carries an author correction (2020); ref 10 has an erratum (Crossref, Dec 2026).
- Wording: "fuse MZMs" in the abstract; "a spatially unsplit MZMs"; "enter a topological superconducting phase, provides".

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated, and no concerns were given.

## 6. References

References opened and compared with the paper's use (Phase 4): [51] Kong: supports integer quantisation in FeTe0.55Se0.45 (Supports in part; it also sets the wider standard); [50] Chen 2018: reports the half-odd sequence, not integer (Does not support); [49] = [14] Xu 2015: conventional splitting for 1-3QL (Supports in part); [56] Yan: supports Te-rich conditions giving superconducting FeTe, not topology (Supports in part); [48] Li 2010: 1QL film gapped, v_F 3.3 x 10^5 m/s; quoted parameters do not match without a unit correction (Supports in part); [25] Machida: no correlation of the zero state with disorder; 80% and 40% of vortices at 1 and 3 T (Contradicts the causal link as stated; see F-03); [57] Shao: unrelated (Does not support); [33] Yi: relevant (Supports in part). Record check of all 61 references: all matched; notices: author correction on ref 51; erratum on ref 10; duplicates 14 and 49; ref 54 uncited. Not opened: refs 24, 31, 32, 34, 35, 41, 42, 43, 47, 52, 53, 54, 55, 58 (the ones the review discusses); the rest were checked by record only.

## 7. Methods

Eight topics (05_methods.md). Sound: the captions give acquisition parameters for each map; moiré modulation is shown with error bars; spectra are shown as colour plots and waterfalls beside the fits; the temperature and resolution are stated for the main vortex. Gaps: no Methods section, no calibration of the resolution, no fit descriptions, one vortex and no count of vortices, no coupling, temperature or field series, two parameter sets (E_F = 300 and 20 meV; Delta = 4.4 meV against measured 1.85 and 2.92 meV) with no reconciliation, a 6 meV QPI window, and data and code only on request.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings on the Majorana identification (marked *):

1. *The zero-bias peak conductance against tunnel coupling (plateau near 2e^2/h), with the finite-energy levels as a contrast, in several vortices; temperature and field series (I-1).
2. *A table of every vortex measured with core spectra, including each vortex in the 1.5 T and 2.0 T maps (I-1, I-3).
3. *Level fits for several vortices with uncertainties, the text values reconciled with Fig. 3G, and Delta and E_F from independent data (I-2).
4. Vortex counts in islands of several sizes at fixed field (I-3).
5. A bilayer BdG calculation and a layer-selective measurement (I-4).
6. Interstitial-Fe counts and the band structure of the FeTe under a Bi2Te3 island, with Figs. S2-S11 and the Methods (I-5).
7. A same-method occurrence comparison with an Fe(Te,Se) reference (F-01, Minor; optional).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: gap modulated with the moiré period | established (one line cut) |
| A-07: "stoichiometric" 1QL Bi2Te3/FeTe interface | established in part (a non-alloyed heterostructure; interstitial-Fe-free stoichiometry not measured) |
| C-02: ZBCP unsplit along different directions | established (one vortex, two cuts) |
| C-03: five levels, integer-quantized sequence | established in part (equally spaced levels; integer vs half-odd not decided; text and Fig. 3G differ) |
| C-05: compelling spectroscopic evidence for MZMs | established in part (consistent with an MZM in one vortex; tests missing) |
| C-07: stacked-core vortex with two layer-derived branches | established in part (two families at one vortex; layers inferred) |
| C-08: MZMs in all measured vortices | established in part (one vortex shown) |
| D-01: one, two and three Majorana vortices | established in part (number of zero-energy features rises with field) |
| D-03: a controlled platform for isolated and few-vortex Majorana configurations | established in part (confinement and field-tuned count; Majorana character, size control and fusion not shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The heterostructure comprises a 20 unit cell FeTe layer grown first... | 1 | Partially Supported | Minor | Medium |
| A-02 | In this heterojunction, neither FeTe nor Bi2Te3 is superconducting on its... | 1 | Supported | none | Medium |
| A-03 | Superconductivity is confined to the Bi2Te3 covered heterostructure regions and is... | 1 | Cannot Evaluate | Minor | Low |
| A-04 | coherent peak is located at ±1.85 meV and ±2.92 meV, and... | 1 | Partially Supported | Minor | Medium |
| A-05 | the superconducting gap size and the amplitude of coherent peaks along... | 2 | Supported | none | Medium |
| A-06 | This moiré potential imprints a periodic modulation on two distinct superconducting... | 2 | Partially Supported | Minor | Medium |
| A-07 | Here we realize a stoichiometric moiré superconducting interface by growing high-quality... | 2 | Partially Supported | Major | Medium |
| B-01 | A well-defined vortex is observed 1QL-Bi2Te3/FeTe and exhibits a pronounced anisotropic... | 1 | Partially Supported | Minor | Medium |
| B-02 | We therefore associate the star-shaped vortex primarily with the anisotropic Fermi... | 2 | Partially Supported | Minor | Medium |
| B-03 | These results suggest a common origin for the normal-state QPI and... | 2 | Partially Supported | Minor | Medium |
| B-04 | A higher energy feature evolves into an X-shaped dispersion away from... | 1 | Supported | none | Medium |
| B-05 | The extracted parameters ( 𝑘𝐹 ~0.3 nm-1, 𝐸𝐹 ~300 meV) are... | 2 | Partially Supported | Minor | Low |
| B-06 | suggesting that the dispersing high energy states originate from the vortex... | 2 | Partially Supported | Minor | Medium |
| C-01 | a pronounced zero bias conductance peak (ZBCP) with a full width... | 1 | Partially Supported | Minor | Medium |
| C-02 | whereas the ZBCP remains unsplit along different directions from the core... | 2 | Supported | none | Medium |
| C-03 | we extract five discrete states at −2.1 ± 0.13 meV (L-2),... | 2 | Partially Supported | Major | Medium |
| C-04 | The decay length of the ZBCP is nearly identical along different... | 2 | Partially Supported | Minor | Medium |
| C-05 | These observations provide compelling spectroscopic evidence for the presence of Majorana... | 3 | Partially Supported | Major | Medium |
| C-06 | a natural assignment is that this branch originates from the first... | 2 | Partially Supported | Major | Medium |
| C-07 | Magnetic vortices exhibit a stacked-core structure with two layer-derived bound-state branches | 2 | Partially Supported | Major | Medium |
| C-08 | Notably, MZMs are observed in all measured vortices | 2 | Partially Supported | Major | High |
| D-01 | we further realize controllable configurations containing one, two and three Majorana... | 2 | Partially Supported | Major | Medium |
| D-02 | enabling the vortex number to be tuned by the island size... | 2 | Partially Supported | Major | Medium |
| D-03 | These results establish stoichiometric 1QL-Bi2Te3/FeTe as a patterned superconducting interface that... | 3 | Partially Supported | Major | Medium |
| D-04 | This tunable MEMs satisfy the basic requirements for braiding MEM by... | 3 | Unsupported | Minor | High |
| E-01 | In the single quintuple limit, strong inter-surface quantum tunneling induces a... | 1 | Supported | none | High |
| E-02 | In samples with reduced interstitial Fe (Te annealed), a Dirac cone... | 2 | Cannot Evaluate | Major | Low |
| E-03 | These observations support a scenario in which the FeTe layer underneath... | 3 | Unsupported | Major | Medium |
| E-04 | On the other hand, the top layer Bi2Te3 may provide a... | 1 | Partially Supported | Minor | Medium |
| E-05 | During the growth of top layer Bi2Te3 on FeTe, the additional... | 2 | Unsupported | Minor | Medium |
| F-01 | Our results further establish a stoichiometric heterostructure route to Majorana physics,... | 2 | Unsupported | Minor | Medium |
| F-02 | Similar star-shaped vortices have previously been reported in 1QL-Bi2Te3/Fe (Te, Se),... | 1 | Cannot Evaluate | Minor | Low |
| F-03 | The archetypal Fe(Te, Se) system suffers from alloy-induced chemical inhomogeneity, leading... | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Kong et al., Half-integer level shift of vortex bound states in an iron-based superconductor, Nat. Phys.... | full_text | confirmed |
| C-002 | T. Machida et al., Zero-energy vortex bound state in the superconducting topological surface state of Fe(Se... | full_text | confirmed |
| C-003 | Z.-J. Yan et al., Stoichiometric FeTe is a superconductor, Nature 652, 342-348 (2026) | full_text | confirmed |
| C-004 | H. Yi et al., Dirac-fermion-assisted interfacial superconductivity in epitaxial topological-insulator/iron-... | abstract | confirmed |
| C-005 | Q. Shao et al., Topological Hall effect at above room temperature in heterostructures composed of a magneti... | full_text | confirmed |
| C-006 | S. Zhu et al., Nearly quantized conductance plateau of vortex zero mode in an iron-based superconductor, Sc... | full_text | confirmed |
| C-007 | J.-P. Xu et al., Experimental detection of a Majorana mode in the core of a magnetic vortex inside a topolo... | full_text | confirmed |
| C-008 | M. Chen et al., Discrete energy levels of Caroli-de Gennes-Matricon states in quantum limit in FeTe0.55Se0.... | full_text | confirmed |
| C-009 | Y.-Y. Li et al., Intrinsic topological insulator Bi2Te3 thin films on Si and their thickness limit, Adv. Ma... | full_text | corrected |
| C-010 | K. Chen et al., Superconductivity and vortex structure in Bi2Te3/FeTe0.55Se0.45 heterostructures with varyi... | metadata | unverified |
| C-011 | B. D. Oli et al., Atomic-scale electronic inhomogeneity in single-layer iron chalcogenide alloys revealed b... | metadata | unverified |
| C-012 | K. Owada et al., Electronic structure of a Bi2Te3/FeTe heterostructure: Implications for unconventional sup... | metadata | unverified |
| C-013 | N. B. Kopnin, I. M. Khaymovich, A. S. Mel'nikov, Predicted multiple cores of a magnetic vortex threading a ... | metadata | unverified |
| C-014 | V. S. Stolyarov et al., Expansion of a superconducting vortex core into a diffusive metal, Nat. Commun. 9, ... | metadata | unverified |
| C-015 | Z. Wang et al., Moire engineering of Cooper-pair density modulation states, Nature 652, 335-341 (2026) | metadata | unverified |
| C-016 | P. Sessi et al., Visualizing spin-dependent bulk scattering and breakdown of the linear dispersion relation... | metadata | unverified |
| C-017 | C. Caroli, P. G. De Gennes, J. Matricon, Bound fermion states on a vortex line in a type II superconductor,... | metadata | unverified |
| C-018 | N. Hayashi, T. Isoshima, M. Ichioka, K. Machida, Low-lying quasiparticle excitations around a vortex core i... | metadata | unverified |
| C-019 | Q. L. He et al., Two-dimensional superconductivity at the interface of a Bi2Te3/FeTe heterostructure, Nat. Commun. 5, 4247 (2014) | metadata | unverified |
| C-020 | H. Qin et al., Superconductivity in Single-Quintuple-Layer Bi2Te3 Grown on Epitaxial FeTe, Nano Lett. 20, 3160-3168 (2020) | metadata | unverified |
| C-021 | L. L. Zhao et al., Dirac-cone-like electronic states on nematic antiferromagnetic FeSe and FeTe, J. Phys.: Condens. Matter 34, 325801 (2022) | metadata | unverified |
| C-022 | H. Xu et al., Reversible Tuning of Magnetic Order and Intrinsic Superconductivity in Strained FeTe Films via Stoichiometry Control, ACS Nano 20, 16426-16434 (2026) | metadata | unverified |
| C-023 | M. Chen et al., Superconductivity with twofold symmetry in Bi2Te3/FeTe0.55Se0.45 heterostructures, Sci. Adv. 4, eaat1084 (2018) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (Figs. S2-S11) and the Methods section were not available; claims A-03, B-05, E-02 and D-04 depend on them, and others are judged from the main text alone.
- Fourteen sources were checked by their bibliographic records only (C-010 to C-023): refs 24, 34, 35, 41, 42, 43, 52, 53, 58, 31, 32, 54, 55 and 47 of the paper. Statements about them in the review are marked "not opened".
- The texts of refs 48 and 57 were read as arXiv preprints whose titles differ from the published ones (identity rests on author list and subject); the correction and erratum notices (refs 51 and 10) were not read; the other opened sources were read as arXiv preprints with matching titles, apart from ref 50 (open-access journal text).
- Values taken from the figures (peak and level positions, widths, the QPI ring radius, the island area) were read from 300 dpi crops of images embedded at about 200 ppi; the reading uncertainties are stated where used (about +/-0.05 meV for energies, +/-30% for the island area). A possible clipping of the L-2 points at the axis limit in Fig. 3G cannot be excluded.
- Statements about "established" values of Bi2Te3 (surface-state velocity) are from the cited ARPES paper [C-009] only.
- This is an AI-assisted draft for a qualified person to check; no person has checked it.
