# Review of "Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2"

| | |
|---|---|
| Paper | arXiv:2611.13363v1 (submitted 9 November 2026), main text and Supplementary Information in one PDF |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-20) |
| Review | standard; 2026-12-20 to 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Web access in this run was partial: arXiv, Crossref and Semantic Scholar records and nature.com could be opened; publisher sites and reference tables could not. Three sources (C-010, C-011, C-012) were reached only as bibliographic records and are unverified; no verdict rests on them.

## 1. Summary

The paper reports transient extreme-ultraviolet reflection spectra of Re6Se8Cl2 crystals at the Re O2 and Se M4,5 edges after 400 nm excitation, and reads them, with a state-filling Bethe–Salpeter model, as fast hole thermalisation, almost no electron thermalisation (hence flat conduction bands and electron localisation), transfer of hot holes from Re to Se, and a coherent cluster-twisting phonon that the hole transfer drives. The measurement holds: both edges are recorded in one experiment, positive and negative features are distinguished at each, and the plotted traces bear out time constants of 0.7–0.9 ps. The interpretations built on it do not hold as written. The most important reason is that the paper's own figures disagree with its text at the points that carry the argument: the electron feature at the Se edge falls to about half its size with a 0.8 ps constant that the caption itself calls thermalisation (Fig. 3d), and the fit curve drawn for the oscillation has a period of 0.56 ps, twice the stated 270 fs (Fig. 4a). Beyond that, the model is compared with the data by eye on a four-point grid, gives the two edges incompatible carrier distributions, and omits effects that matter at the stated excitation of about one electron–hole pair per cluster.

**In plain language.** The authors flash a crystal with a laser pulse and watch, with a second pulse, how the rhenium and selenium atoms respond over the next two picoseconds. They do see both elements respond, and they see the signals change within about one picosecond. Their explanation of what the charges are doing, and their claim that moving charges set the crystal vibrating, go further than the measurements shown; in two places the graphs do not match what the text says about them. More measurements, especially at lower laser power, would be needed to tell the proposed picture from simpler ones.

## 2. What the paper establishes

- **Both edges are measured in one experiment (A-05).** One 40–60 eV probe records transient and static reflectivity at a Re core edge and at the Se 3d edge of a bulk crystal. The unprocessed maps are shown (Figs. 2a, 3a).
- **The band-edge positions (A-02).** The calculated indirect gap, with the valence-band maximum at Γ and the conduction-band minimum at T, agrees with a published calculation read in full (C-001).
- **The Se-edge observations (C-01, C-02).** A positive feature near 56.5 eV and negative features near 58.1 and 59.3 eV at early times; by 2.3 ps the 58.1 eV dip is gone and a positive feature has grown at 57.5 eV.
- **Time constants of the plotted traces (C-05; in narrower form B-06, C-06).** The fixed-window traces change with constants of 0.8 ± 0.2 ps (Re, 44–45 eV), 0.9 ± 0.2 and 0.7 ± 0.3 ps (Se, hole-assigned) and 0.8 ± 0.4 ps (Se, electron-assigned). The raw points are plotted with the fits.
- **Electrons have weight on both atoms (C-08).** A bleach above the edge appears at both edges from time zero, in keeping with the calculated conduction-band character.
- **The qualitative sign pattern (B-03, C-03, in narrower form).** Positive signal below and negative signal above each edge is what hole and electron state filling would give, and the model reproduces that pattern.
- **The background framing (F-06).** The cited prior work does report hierarchical coherent phonons and unusual exciton transport in this compound.
- Methods that serve the paper well: a reflection geometry usable on bulk crystals, source-noise referencing, an ab initio core-level calculation for each edge checked against static spectra, and an explicit statement that the model's cutoff energies are phenomenological and ignore carrier density.

## 3. Main problems

### 3.1 Critical

#### I-1: No evidence that charge transfer drives the phonon, and the stated timescales argue against it (F-01, F-07)

The abstract says the photodynamics "are dominated by charge transfer between metallic sites which drives phonon coupling", and p. 11 that hole transport "displacively excites coherent cluster twisting phonons, which facilitate energy transfer". No measurement connects the two processes; the connection is the schematic in Fig. 4c. The paper's own numbers are against it. The hole process has a time constant of 0.8 ± 0.2 ps (Fig. 2d). The oscillation is said to start with cosine phase at time zero with a period of 270 fs, or 0.56 ps on the drawn fit. A force that builds up over 0.8 ps drives a mode at 3.6 THz to 5.5% of the amplitude a sudden force would give, and at 1.8 THz to 11%, in both cases with a sine-like start (lag of 84–87°); this follows from the response of a harmonic mode to a force rising as 1 − exp(−t/τ), amplitude factor 1/√(1 + ω²τ²). A cosine-like oscillation from time zero points to a force set up by the excitation itself, not by a process that takes 0.8 ps. The schematic also places the phonon after 1 ps while Fig. 4a shows the modulation from the first 0.2 ps. "Dominated by" is not supported by any comparison with other channels, and the last step, energy transfer between clusters, has no evidence. Each link in the chain is separately unestablished (I-3, I-4). Resolving it needs the oscillation's amplitude and phase followed against fluence and pump photon energy together with the hole-feature kinetics.

### 3.2 Major

#### I-2: Minimal electron thermalisation, flat conduction bands and electron localisation (B-05, C-04, D-01, D-05)

The flat-band inference (abstract; p. 2) and the title's "Electron Localization" rest on electrons showing little or no thermalisation at both edges.

- At the Se edge the premise is not shown, and caption and text disagree about it (C-04). Fig. 3d shows the electron-assigned feature at 59.3 eV falling from about −2.6 to −1.4 ×10⁻⁴, to 0.54 of its size, at the same rate as the hole features, and the caption gives it "a thermalization time constant of 0.8 ± 0.4". The feature keeps its energy (59.4 eV in both lineouts of Fig. 3b), so the fall may be loss of population and not cooling; the paper does not separate the two. Its model does not account for the fall: a fixed electron cutoff gives none (Fig. S5c), and a cutoff lowered from 3.1 to 2.5 eV gives a ratio of 0.63 together with a 0.3 eV shift that is not seen (Fig. S5b).
- At the Re edge (B-05) the electron cutoff is 2.0 eV already at 0.07 ps, which is 0.8 eV above the conduction-band minimum when the pump can reach 1.9 eV. An unchanged cutoff cannot tell "no cooling" from "cooling before the first lineout", and the instrument response is not given.
- The two edges are fitted with electron cutoffs of 2.0 and 3.1 eV at the same delay. One population cannot have both, and the Re-edge calculation is sensitive to the difference (Fig. S4b).
- Even granted, slow electron cooling would not show flat bands or localisation (D-01, D-05): nothing measured here responds to dispersion or spatial extent.

What stands is narrower: relatively flat conduction bands are a known DFT result for this compound (C-001, C-002; Fig. 1c), with a calculated electron mass about twice the hole mass (C-001), and the spectra do not conflict with that. Settling it needs the instrument response, a fluence series, and a fit of both edges to one carrier distribution with the electron cutoff free.

#### I-3: Hole transfer from Re to Se is a re-description through DFT orbital weights, not a measured transfer (C-07, D-02)

The transfer claim (abstract; pp. 9, 11) combines three things: hot holes start mainly on Re; holes relax towards Γ where the calculated Se weight is higher; and the Se-edge spectral crossing shares a timescale with the Re-edge decay. The starting imbalance (C-07) is a 0.6 eV difference between hole cutoffs, which is one step of a four-point grid chosen by eye, from a model that by its own description "does not account for carrier density" and so cannot give populations. The Se-edge hole signal does not grow as the Re-edge one falls: the two hole-assigned Se features sum to about 2.35 ×10⁻⁴ early and 2.0 ×10⁻⁴ late (Fig. 3d). The page that makes the argument describes the valence-band top both as having "strong Re orbital contributions, particularly near the top" and as having "increasing contributions from Se atoms" (D-03). And the paper states that "the net effect of hot hole thermalization is equivalent to hot hole transfer", which makes the transfer a relabelling of energy relaxation. What stands: hole-assigned features at both edges evolve on a common 0.7–0.9 ps timescale, and in the calculation relaxation towards Γ raises the Se share of the hole state. Population decay (Auger recombination is reported in this compound, C-006) and lattice heating are not excluded. Settling it needs cross-section-normalised, integrated hole signals at both edges against delay, at several fluences.

#### I-4: The coherent phonon: frequency, mode, mechanism and hole mediation (E-01, E-02, E-03, E-04, E-05)

- **Frequency (E-01, contradicted).** The text gives 270 fs (3.6 THz). The sine fit drawn in Fig. 4a has maxima at 0.045, 0.59, 1.175 and 1.73 ps: a period of 0.56 ± 0.02 ps, or 1.8 THz. The Fourier transform's tallest vertex is at 3.5 THz, but the record is 1.9 ps long, so the resolution is 0.5 THz, and three other maxima reach 63–86% of its height with no noise floor shown.
- **Mode (E-02).** The assignment to the cluster-twisting mode matches that unsettled frequency to an unsourced range of 1.69–5.25 THz. The cited source confirms that such a mode exists (C-005, abstract only); its frequencies could not be read.
- **Mechanism (E-03).** No fitted phase or time-zero uncertainty is given. One sampling step, 70 fs, is a quarter of the stated 270 fs period, which is the whole difference between a cosine and a sine.
- **Hole mediation (E-04).** Only one energy window is shown. In Fig. 2a the bleach near 47.3–48 eV is modulated at the same delays, and the reference cited for hole mediation, read in full, does not attribute the displacive force to holes (C-007).
- **The observation itself (E-05).** One data set shows, in one window, a modulation of about ±1.4 ×10⁻⁴ over three cycles, its swing 1.6 times the spread of the pre-zero points, with no error bars or repeats.

What stands: a modulation with a period near 0.5–0.6 ps is visible, and a phonon origin is plausible given prior optical work. Settling it needs longer, repeated scans; fitted frequency, phase and damping with uncertainties; and the Fourier amplitude and phase across both edges.

#### I-5: The decomposition into electron, hole, band-gap and phonon contributions (B-07, B-08, F-02)

The abstract claims a decomposition "into the contributions of electron, hole, band gap, and phonon dynamics occurring around Re and Se atoms". The decomposition is an SVD of the Re-edge map only. A single SVD component is one fixed spectrum times one time trace and cannot represent thermalisation; Fig. S2a shows component 1 with the same shape at every delay, and it includes the negative lobe the text assigns to electrons. Components 2 and 3 are shown only as a weighted average with unstated weights, so their separate labels, electrons and band-gap renormalisation, cannot be examined; no singular values are given. The band-gap term (B-08) is a derivative-like residual a tenth the size of component 1, with no measured edge shift, and its cited source reports blue shifts in ZnO (C-009, abstract). Band-gap and phonon dynamics are not shown at the Se edge at all. What stands: hole-like and electron-like features are distinguished at both edges. Settling it needs a model-based global fit at both edges.

## 4. Minor and cosmetic points

- A-01: the 1.2 eV PBE gap is called "similar to measured" values; the measured gap is about 1.6 eV (C-001, C-003). The cutoffs are referenced across this gap.
- A-04: the carrier density has no stated inputs or uncertainty; it corresponds to about 1.2 pairs per formula unit on the paper's own cell.
- A-06: calculated and measured static reflectivity agree in minimum position, not in line shape; at the Se edge they diverge above 57.7 eV.
- A-08: no characterisation of the measured crystals beyond a photograph; no number of crystals or scans; no data or code statement.
- B-01, B-06: the "blueshift" of the ~45 eV feature and its "~0.4 eV" size are not shown; Fig. 2d is an amplitude trace in a fixed window.
- B-02: the bleach near 47.8 eV is said not to lose amplitude; Fig. S2a shows about a third lost by 1.5 ps.
- B-03, B-04: the hole assignment is qualitative; the modelled lower peak is 1.0 eV from the measured one.
- C-03: the stated spin–orbit partners show opposite kinetics; the model attributes the 57.5 eV growth to cooled holes.
- C-06: the caption's "0.8 ± 0.4" lacks a unit and calls the decay thermalisation, against the text.
- D-03, D-04: contradictory statements about the valence-band top; "hole diffusion at Se sites" is undefined and unmeasured.
- F-03, F-04: significance statements name no testable insight; the experiment runs 2,300–9,100 times above the saturation density reported for the transport behaviour they invoke (C-002).
- Cosmetic: "Re 6d" should be Re 5d (A-03); reference [36] is about Ir L edges, not Se 3d levels (A-07); "mobility exceeding Si" rewords a comparison of displacement (F-05); the Fig. 2 caption and the text give different hole cutoffs for 1.7 ps (1.5 and 2.0 eV); the SI defines "Ee" twice; "CMB" for CBM; 1/(270 fs) is 3.7 THz, not 3.6; references [40] and [41] are not cited in the text; "metallic sites" is unexplained.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Twelve references were examined; details are in `04_references/`.

- **Support their use:** [24] (band edges; full text, C-001); [9] (superconductivity on doping; full text, C-003); [6] (carrier dynamics, as background; abstract, C-006).
- **Support in part:** [17] (transport in this compound, but displacement not mobility, exciton not thermal transport, and a density regime three orders of magnitude lower; full text, C-002); [35] (carrier-induced screening in ZnO with blue shifts, not gap narrowing with a red shift; abstract, C-009); SI [3] (describes the instrument, and sets out a fuller analysis than the paper applies; full text, C-004).
- **Do not support:** [39] for "DECP is hole-mediated" (full text, C-007); [36] for the Se 3d splitting (abstract, C-008).
- **Could not be read:** [18] beyond its abstract (C-005: confirms a twisting coherent phonon exists, no frequencies); [5] (C-012), [37] (C-010) and [38] (C-011), records only.

Records for all 48 references checked by identifier match. References [40] and [41] are uncited.

## 7. Methods

- **Measurement (Topic 1).** Sound in design. Missing: instrument response, time zero, energy calibration, and the conversion of calculated spectra to reflectivity, which the spectrometer's own description calls necessary (C-004).
- **Excitation regime (Topic 2).** One fluence, 9 mJ/cm². On the paper's numbers this is about 1.2 electron–hole pairs per cluster. This review estimates a surface temperature rise of roughly 560–900 K within the absorption depth (assumptions: stated density, classical heat capacity, the paper's cell volume; good to a factor of about two). A source the paper cites reports surface chlorine loss from about 385 °C (C-003). No fluence series or damage check is shown.
- **Model (Topic 3).** The right kind of calculation, applied on a four-point grid by eye, with different carrier distributions at the two edges and without density-dependent effects.
- **SVD (Topic 4).** Reconstructs the map; physical labels unsupported.
- **Kinetic fits (Topic 5).** Raw data shown, constants plausible; fit model unstated. All four constants agree within uncertainty, which is what one common process would give.
- **Oscillation (Topic 6).** Record too short and too coarsely sampled for the stated frequency; fit and text disagree.
- **Samples and availability (Topic 7).** Growth described; no characterisation, replication or data.

Of 31 checklist items, 2 comply, 4 lack the detail to tell, 1 does not apply and 24 depart.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical finding.

1. **A fluence series** (a decade or more below 9 mJ/cm²) of both maps, with a before-and-after check of the probed spot. It separates state filling from heating and from density-driven recombination, and shows whether the oscillation and the 0.8 ps kinetics scale together.
2. **A proper oscillation analysis:** longer and repeated scans with finer steps; fitted frequency, phase and damping with uncertainties; an independently measured time zero and instrument response; Fourier amplitude and phase against probe energy at both edges; a noise floor.
3. **A joint, quantitative fit** of both edges at each delay to one carrier distribution on a fine grid, with residuals, including screening and the conversion to reflectivity; electron and hole energies reported against delay with uncertainties.
4. **Integrated, cross-section-normalised hole and electron signals** at each edge against delay, to test transfer against relaxation and against population loss.
5. **A global, model-based decomposition** in place of SVD labels, at both edges, with singular values shown.
6. **Peak positions against delay** for the ~45 eV feature, to show the claimed shift.
7. **Disclosure:** sample characterisation, numbers of crystals and scans, fit functions, calibration, the inputs to the carrier density, the DFT cell, and the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: both edges measured simultaneously | established |
| F-02: decomposition into electron, hole, band-gap and phonon dynamics at Re and Se | established in part |
| B-05: strong hole thermalisation, minimal electron thermalisation | established in part |
| D-01: flat conduction bands inferred from the two edges | established in part |
| D-02: hot-hole transfer from Re to Se | established in part |
| D-05: valence bands more dispersive and delocalised; electron localisation | established in part |
| E-05: phonon oscillations driven by hole-mediated displacive excitation | established in part |
| F-01: charge transfer dominates and drives the phonon coupling | not established |

"Established in part" means the narrower statement given in the claim's block: for B-05, that the hole-assigned Re feature decays while the bleach changes less; for D-01 and D-05, that the data do not conflict with calculated band flatness; for D-02, a common 0.7–0.9 ps evolution at both edges; for E-05, a visible modulation near 0.5–0.6 ps; for F-02, hole-like and electron-like features at both edges.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | DFT gap 1.2 eV, similar to measured | 1 | Partially Supported | Minor | Medium |
| A-02 | Indirect gap, VBM at Γ, CBM at T | 1 | Supported | none | High |
| A-03 | CB mainly Re 6d; VB Re 6d and Se 4p | 1 | Partially Supported | Cosmetic | High |
| A-04 | 9 mJ/cm² gives 4.1 × 10²¹ cm⁻³ | 1 | Partially Supported | Minor | Medium |
| A-05 | Both edges measured simultaneously | 2 | Supported | none | Medium |
| A-06 | BSE ground state agrees with reflectivity | 1 | Partially Supported | Minor | High |
| A-07 | Se 3d doublet, ~1 eV spacing [36] | 1 | Partially Supported | Cosmetic | High |
| A-08 | Details are in the SI | 1 | Partially Supported | Minor | High |
| B-01 | ~45 eV feature blueshifts and decays | 1 | Partially Supported | Minor | Medium |
| B-02 | Bleach at 47.8 eV steady in position and amplitude | 1 | Partially Supported | Minor | Medium |
| B-03 | 44–46.5 eV signal primarily from holes | 2 | Partially Supported | Minor | Medium |
| B-04 | Model agrees well at 0.07 ps | 1 | Partially Supported | Minor | High |
| B-05 | Holes thermalise, electrons minimally (Re) | 2 | Partially Supported | Major | Medium |
| B-06 | Shift in 0.8 ± 0.2 ps, ~0.4 eV | 2 | Partially Supported | Minor | High |
| B-07 | SVD components are holes, BGR, electrons | 2 | Unsupported | Major | Medium |
| B-08 | BGR observed at ~46.5 eV | 2 | Unsupported | Major | Medium |
| C-01 | Early Se-edge features | 1 | Supported | none | High |
| C-02 | Later Se-edge features | 1 | Supported | none | High |
| C-03 | Assignment of four Se features | 2 | Partially Supported | Minor | Medium |
| C-04 | Little to no electron thermalisation (Se) | 2 | Unsupported | Major | Medium |
| C-05 | Se hole time constants | 1 | Supported | none | Medium |
| C-06 | Se electron time constant 0.8 ± 0.4 | 1 | Partially Supported | Minor | High |
| C-07 | Hot holes mainly on Re; 0.6 eV cutoff difference | 2 | Unsupported | Major | Medium |
| C-08 | Electrons on both Re and Se | 1 | Supported | none | Medium |
| D-01 | Flat conduction bands inferred | 2 | Partially Supported | Major | Medium |
| D-02 | Hot-hole transfer from Re to Se | 2 | Partially Supported | Major | Medium |
| D-03 | Hole states Re-like, particularly at VB top | 1 | Partially Supported | Minor | High |
| D-04 | Transfer slows hole diffusion at Se | 2 | Unsupported | Minor | Medium |
| D-05 | VBs more dispersive; electrons localised | 2 | Partially Supported | Major | Medium |
| E-01 | Period 270 fs (3.6 THz) | 2 | Contradicted | Major | High |
| E-02 | Period matches cluster-twisting mode | 2 | Unsupported | Major | Medium |
| E-03 | Cosine phase, hence DECP | 2 | Unsupported | Major | Medium |
| E-04 | Only in positive signal, hence hole-mediated | 2 | Unsupported | Major | Medium |
| E-05 | Phonon oscillations by hole-mediated DECP | 2 | Partially Supported | Major | Medium |
| F-01 | Charge transfer dominates and drives phonons | 2 | Unsupported | Critical | Medium |
| F-02 | Decomposition at Re and Se | 2 | Partially Supported | Major | Medium |
| F-03 | Insight into enhanced thermal transport | 2 | Unsupported | Minor | Medium |
| F-04 | Insights for optoelectronic applications | 1 | Unsupported | Minor | High |
| F-05 | Prior work: mobility exceeding Si | 1 | Partially Supported | Cosmetic | High |
| F-06 | Background on superatomic crystals | 1 | Supported | none | Medium |
| F-07 | Hole transport excites phonons that carry energy | 2 | Unsupported | Major | Medium |

Counts: 7 Supported, 21 Partially Supported, 12 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shih & Berkelbach, J. Chem. Phys. 160, 204705 (2024); arXiv:2401.14312 | full text | confirmed |
| C-002 | Tulyagankhodjaev et al., Science 382, 438 (2023); arXiv:2306.07808 | full text | confirmed |
| C-003 | Telford et al., Nano Lett. 20, 1718 (2020); arXiv:1906.10785 | full text | confirmed |
| C-004 | Liu et al., J. Phys. Chem. Lett. 14, 2106 (2023); arXiv:2108.02262 | full text | confirmed |
| C-005 | Lee et al., Adv. Mater. 31, 1903209 (2019) | abstract | confirmed |
| C-006 | Kim et al., Appl. Phys. Lett. 116, 201109 (2020) | abstract | confirmed |
| C-007 | Adelman et al., Phys. Rev. B 111, 184315 (2025); arXiv:2411.09035 | full text | confirmed |
| C-008 | Clancy et al., Phys. Rev. B 86, 195131 (2012); arXiv:1205.6540 | abstract | confirmed |
| C-009 | Rossi et al., Commun. Mater. 6, 191 (2025) | abstract | confirmed |
| C-010 | Zeiger et al., Phys. Rev. B 45, 768 (1992) | metadata | unverified |
| C-011 | Stevens, Kuhl & Merlin, Phys. Rev. B 65, 144304 (2002) | metadata | unverified |
| C-012 | Zhong et al., Nano Lett. 18, 1483 (2018) | metadata | unverified |
| C-013 | Klein et al., J. Phys. Chem. C 127, 1077 (2023); arXiv:2209.06347 | abstract | confirmed |

## Appendix C: Limits of this review

- **Sources not reached.** Publisher sites were not reachable. Reference [18] was read only as an abstract, so its phonon frequencies, pump conditions and discussion of mechanism are unknown to this review; references [5], [37] and [38] were reached only as records. Whether cosine phase alone separates displacive from impulsive Raman generation in an absorbing crystal was therefore not judged.
- **A question left for a specialist.** Whether other rhenium core levels (4f) fall in the 40–49 eV window and contribute to the "Re O2" signal could not be checked, because no binding-energy table could be opened. It is raised in A-05 and does not enter any verdict.
- **Figures.** All figure values were read from embedded raster images at 278–366 px per inch; reading uncertainties are stated where values are used. No underlying data are available.
- **Estimates.** The pairs-per-cluster and heating estimates use the paper's own cell dimensions and a classical heat capacity; the true cell volume was not checked against a source opened in this run.
- **Versions.** Four sources were read as arXiv versions, which may differ in detail from the published articles.
- **Verification.** Phase 7 was done by a separate agent. It opened ten of the thirteen sources again, recomputed the numbers and re-read the figure values behind the Critical and Major findings, and lowered C-04 from Contradicted to Unsupported; the log is `07_verification.md`. Values behind Minor findings were checked only in a sample.
- **No person has checked this review.** It is a draft for a qualified reader.
