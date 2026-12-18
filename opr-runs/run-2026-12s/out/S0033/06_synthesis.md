# Review of "Colossal reversible conductivity switching by room-temperature oxygen-vacancy ordering in Aurivillius oxide films"

| | |
|---|---|
| Paper | arXiv:2609.02629, v1 (2 Sep 2026) |
| Notices on the paper | none found (arXiv listing opened in this run; no correction, retraction, ancillary files or journal version listed) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a 3 min room-temperature nitrogen-plasma treatment turns transparent, insulating Bi₂WO₆ films black and conducting, with a current ratio of at least 1.4×10⁹ at 5 V that is repeatedly reversed by oxygen plasma, and attributes this to a "long-range-ordered oxygen-vacancy superstructure" confined to the [WO₄]²⁻ layers, which it calls the direct atomic-scale cause of the switching and also finds in Bi₂MoO₆. The macroscopic effect is well documented: the conductance change, the colour change, the loss of PL, SHG and PFM contrast and the W reduction are all shown, and the transport numbers largely recompute. What is not established is the atomic-scale interpretation. Images show a regular change of oxygen-column contrast, but no measurement of the oxygen (or hydrogen) content, no superlattice evidence and no layer-resolved analysis accompany them; no experiment separates the ordering from simple electron doping; hydrogen incorporation (the H₂ and NH₃ plasmas contain it) and a Bi⁰ XPS component that the paper's own figure labels are not discussed; and structural reversibility and Bi₂MoO₆ structure are not shown at all. The single most important reason is that the vacancy-order claims rest on one technique, iDPC images, interpreted without controls or quantification.

**In plain language.** The authors blacken a clear oxide film with a gentle plasma and make it conduct electricity, then clear it again with a different plasma, and the switch is real in their data. They explain it by oxygen atoms leaving the crystal in a regular pattern. Their pictures are consistent with that, but they never measure how much oxygen leaves, and other explanations (hydrogen getting in, metallic bismuth forming) fit the same data. So the useful switch looks solid, while the claimed atomic-scale cause is not yet shown.

## 2. What the paper establishes

- A 150 nm Bi₂WO₆ film on SrTiO₃ carries ≈ 1.4 mA at 5 V after the nitrogen plasma against a pristine current at the pA instrument floor, so the current ratio is at least 1.4×10⁹; the treated sample is dark and Ohmic (A-01, A-02, A-03).
- Oxygen plasma returns the film to a transparent state with a pA-level current (B-01), over ten plotted cycles (B-02, in the narrower form).
- The PL band, the SHG signal and PFM domain contrast of the pristine film are absent after treatment (A-05, D-04), the polarised-Raman selection rules of the 699 cm⁻¹ line differ (D-01), W⁶⁺ is partly reduced to W⁵⁺ (F-09) and a new Bi 4f component appears (F-11), and the film's cation framework and epitaxy are unchanged within XRD resolution (C-01, C-03).
- Transport numbers for a 500 nm film recompute: n ≈ 1.2×10¹⁹ cm⁻³ from the Hall slope, ρ(1.8 K)/ρ(300 K) ≈ 5 (F-01 in part, F-03), with R(T) approximately ∝ T⁻⁰·³ (F-04).
- The ideal ordered Bi₂WO₅.₅ model in DFT is metallic with its states at E_F on the W-O layers (E-05, E-04 in the narrower form).
- A Bi₂MoO₆ film also turns black and conducting with the same treatment (G-05, G-04, G-01 in the narrower form).
- Done well: the treatment is simple and its parameters are stated; the key ratio is correctly a lower bound set by the instrument floor; several independent probes (optical, structural, electrical) show a change at the same time; polarised Raman was a good choice; the Hall, resistivity and R(T) numbers are mutually consistent; and the paper itself states the limits of its DFT-experiment match and the counter-intuitive kinetics.

## 3. Main problems

### 3.1 Critical

None. For every headline claim a narrower form that the evidence supports stands, so the rubric puts the headline claims at Major.

### 3.2 Major

#### I-1: Oxygen vacancies, a superstructure, long-range order and layer selectivity are not separately demonstrated (C-06, C-09)

The iDPC images (Fig. 2d-f, S2, S3) show a regular change of the oxygen-column contrast, but the paper gives no measurement of oxygen (or H, N) content; the in-plane periodicity of the treated images looks unchanged and no superlattice reflection in diffraction, FFT or XRD is shown; "long-range" rests on three few-nm windows of a 500 nm film; and the arrowed Bi-O rows and the Bi 4f spectrum also change, so layer selectivity is open. The treated images are visibly smoother and lower in detail than the pristine ones, with no dose, thickness, simulation or intensity quantification given. The paper's own DFT model relaxes to a more symmetric structure, so a symmetrisation of the oxygen positions by electron doping is a live alternative. What would resolve it: quantified, dose-matched iDPC against image simulations with indexed superlattice reflections, an oxygen and hydrogen content measurement (EELS/EDS, RBS/NRA, SIMS) on the same films, and a layer-resolved analysis.

#### I-2: No experiment shows that the order, rather than electron doping, causes the conductivity or the symmetry change (C-10, D-06, H-06)

The conductivity and the image contrast coexist in one treated film; nothing varies one at fixed other. By the paper's own account the real film hops, has only 0.1 % of the model's electrons mobile and is not metallic as the ordered DFT model is (F-07, E-04). "Symmetry purification" from vacancy order is asserted with no symmetry analysis of the model (D-06; Raman keeps all pristine XX modes, Fig. 2g, S4). The "new paradigm" statement (H-06) therefore reduces to what the data show: a simple plasma procedure that reversibly switches the conductance of the film. Resolution: plasma-dose series with conductivity, W⁵⁺, H and O content and iDPC on the same pieces; a disordered, thermally reduced film of the same conductivity imaged in the same way; selection-rule calculations for the proposed structure.

#### I-3: Hydrogen incorporation and other reductants are not excluded (G-08)

The H₂ and NH₃ plasma comparison removes nitrogen as the specific cause but supplies hydrogen in both, and hydrogen insertion alone makes tungsten oxide coloured and metallic under ambient conditions [C-012]. No H, N or O is measured in any film, and Fig. S9 shows photographs only. Resolution: SIMS or nuclear-reaction analysis for H and N, an Ar-plasma control, and a treated bare substrate [C-011 for why the substrate control matters].

#### I-4: A Bi⁰-labelled component in the Bi 4f spectrum is explained without a test (F-12)

Fig. 4f labels the new doublet at 156.7 and 162.0 eV as Bi⁰ and it is about 0.3-0.5 of the Bi³⁺ area; the text reads it as charge redistribution within the [Bi₂O₂]²⁺ layers. Metallic bismuth, if present, would bear on the black colour, the conductivity and the "phase-pure" and "isostructural" statements, and the XRD scale of Fig. 1e would not show a few percent of it. Resolution: depth-profiled XPS and grazing-incidence XRD or TEM for metallic Bi.

#### I-5: Structural reversal is not shown (B-03)

The reversal under oxygen plasma and the reconstruction under a second nitrogen plasma are shown only as current and colour (Fig. 1b, 1g). No STEM, Raman, SHG, PFM, XPS or XRD is shown after an oxygen-plasma step. Resolution: the same structural measurements on films after oxygen plasma and after the following nitrogen plasma.

#### I-6: Bi₂MoO₆ shows a similar blackening and conductivity, not the vacancy superstructure or reversibility, and two compounds do not establish a family trend (G-05, G-06)

For Bi₂MoO₆ the evidence is a photograph, one I-V pair, PL and SHG (Fig. 5); the pristine film only in Fig. S8. No structural data, no reversal, no cycling. Both compounds are n = 1, Bi-based, d⁰ layered phases. Resolution: iDPC and cycling on Bi₂MoO₆, and members with other layer number or B-site chemistry, for example SrBi₂Ta₂O₉, which Fig. 1a draws.

#### I-7: The transport interpretation overreaches (F-05, F-07)

A well-defined 2D Mott VRH crossover below 20 K is not shown: T₀/T ≤ 2.3, the points curve around the line, and my refit of the digitised Fig. 4c points (reading ± 0.008 in ln R) gives rms residuals of 0.017 for T^-1/3 and 0.008 for ln R against ln T, with slope −0.29, essentially the paper's own power law. And "99.9 % of the electrons are localised" compares the Hall density with a model concentration (≈ 10²² cm⁻³) that was not measured; the W⁵⁺ fraction in XPS and the iDPC description imply other values. With k_F l ≈ 0.14 [C-014] the Hall density is not a simple count of carriers. Resolution: R(T) below 1.8 K with a logarithmic-derivative analysis, and a measured vacancy or electron concentration.

## 4. Minor and cosmetic points

- A-04: the two sources cited for "among the most extreme" modulation report three (and seven at 10 K) orders [C-005] or could not be read [C-004]; no ranking is shown.
- A-06: the 100-1000 nm thickness series is asserted without data.
- A-07: sample temperature during plasma is not measured.
- B-02: the text says "dozens" of cycles; Fig. 1g shows ten with all bars identical.
- C-02: "isostructural" conflicts with the paper's own symmetry-change claims. C-04: an image cannot confirm stoichiometry. C-05, C-07, C-08: image-level claims with no quantification or context.
- D-02: the 699 cm⁻¹ assignment is supported in part [C-008]. D-03, D-05: absence of a signal is shown, not a symmetry increase (absorption of the 532 nm harmonic, screening, leakage, domain change not excluded).
- E-01, E-02, E-03, E-04: model details and symmetry not stated; no image simulation; a PBE gap above the measured gap is unexpected [C-015]; the idealised model's metallic state follows from doping.
- F-01: mobility recomputes to 5.1 not 4.24 cm²/V·s. F-02, F-04, F-06 (ξ is fixed only to a factor ≈ 3 by the normalisation of N(EF)), F-08, F-10, F-14.
- G-01, G-02, G-03, G-07; H-01, H-02 (no formation energies in the cited figures), H-03, H-04, H-05, H-10.
- H-09 (Cosmetic): ref. 31 is on nickelates, not Bi₂WO₆ [C-003]. Fig. S5 colour bars carry the unit "mm". Fig. 1c is cited for the restored state but its red line is the as-grown film. The "Fig.3/S6" citation is for formation energies that those figures do not contain.

## 5. Concerns raised at intake

Not applicable (standard review; the intake question was not asked because the run was automated).

## 6. References

Of the 43 references, all have a bibliographic record that matches (one, ref. 4, carries two published corrections and is cited only as background). Opened and compared with the paper's use: ref. 21 supports its use (abstract) [C-002]; ref. 31 supports in part (nickelates, not Bi₂WO₆) [C-003]; ref. 33 supports in part (three orders at room temperature, seven at 10 K, no ranking) [C-005]; ref. 39 supports in part (the ≈ 700 cm⁻¹ line has B₁+A₂ symmetry and is an antisymmetric O stretch; "equatorial WO6" not confirmed) [C-008]. Could not be accessed beyond metadata or a non-informative abstract: refs 32, 34, 38, 41, 43 and 42 (the constant 13.8 was not seen). Refs 35 and the remaining background references were not read. Sources the review brought in: Beekman et al. [C-011], Chen et al. [C-012], Gruverman et al. [C-013], Gunnarsson et al. [C-014], Perdew et al. [C-015] (full text); Greczynski and Hultman [C-016] (abstract). Benchmarks C-017 to C-022 (and the background references C-023, C-024) were not opened and are unverified; no finding rests on them.

## 7. Methods

Sound: a complete growth and plasma recipe; a correct lower-bound treatment of the current ratio; mutually consistent resistivity and Hall numbers; multiple probes of the changed state; a good polarised-Raman design. Gaps: no controls (bare substrate, inert plasma, time series), no composition measurement, unquantified microscopy with unmatched imaging conditions, a transport analysis that does not discriminate hopping laws, an XPS Bi⁰ component not discussed, DFT model and normalisation not specified, no sample counts or data availability. See `05_methods.md`.

## 8. What would settle the open questions

The smallest set that would resolve the Major findings I-1, I-2, I-3 and I-5:

1. Oxygen, hydrogen and nitrogen content of untreated, nitrogen-, H₂- and Ar-plasma-treated films (EELS/EDS on lamellae, nuclear reaction analysis or SIMS), plus a treated bare substrate.
2. Dose-matched, quantified iDPC against simulations on pristine and treated regions of one lamella, with diffraction showing indexed superlattice reflections.
3. The same structural measurements after oxygen plasma and after a following nitrogen plasma.
4. A plasma-time series of conductivity, W⁵⁺ fraction, composition and structure on the same pieces, with a thermally reduced film as a disordered comparison.

Then, for the rest: depth-profiled XPS and grazing-incidence XRD for metallic Bi (I-4); iDPC and cycling on Bi₂MoO₆ and other family members (I-6); R(T) below 1.8 K with a logarithmic-derivative analysis, Hall data in both field signs, and the DFT structure files (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: the treated film turns black and Ohmic | established |
| A-03: conductivity change of more than nine orders of magnitude | established (as a lower bound for one 150 nm device at 5 V) |
| B-03: oxygen plasma removes the superstructure and restores the initial state | established in part (electrical and optical reversal only) |
| C-06: room-temperature formation of a long-range-ordered oxygen-vacancy superstructure | established in part (an ordered change of oxygen-column contrast; vacancies, superstructure and long-range order not separately shown) |
| C-09: vacancies order selectively within the [WO₄]²⁻ layers | established in part |
| C-10: the superstructure is the direct atomic-scale cause of the switching | established in part (coexistence only) |
| G-05: the phenomenon also occurs in Bi₂MoO₆ | established in part (colour, conductivity, PL and SHG only) |
| G-06: generality across the Aurivillius family | established in part (two similar compounds) |
| H-06: a new paradigm for atomic-scale defect engineering | established in part (the electrical switching; not the ordered defect lattice) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | As-grown epitaxial BWO thin films (grown by pulsed laser deposition) a… | 1 | Supported | — | High |
| A-02 | After exposure to nitrogen plasma, the film turns uniformly black and … | 1 | Supported | — | High |
| A-03 | At 5 V, the current reaches the milliampere scale—an increase in condu… | 2 | Supported | — | High |
| A-04 | This magnitude of change places the transition among the most extreme … | 2 | Partially Supported | Minor | Medium |
| A-05 | The as-grown film shows a pronounced emission peak centered at 467 nm … | 1 | Supported | — | Medium |
| A-06 | the above experimental observations are preserved for film thickness i… | 1 | Unsupported | Minor | High |
| A-07 | All treatments were performed at room temperature. | 1 | Partially Supported | Minor | Medium |
| B-01 | Switching from nitrogen to oxygen plasma restores both the film's tran… | 2 | Supported | — | Medium |
| B-02 | Alternating nitrogen- and oxygen-plasma exposures toggles the film bet… | 2 | Partially Supported | Minor | High |
| B-03 | Oxygen-plasma treatment removes the vacancy superstructure and restore… | 2 | Partially Supported | Major | High |
| C-01 | X-ray diffraction (XRD) θ–2θ scans (Fig. 1e) show only the (00l) refle… | 1 | Supported | — | Medium |
| C-02 | These structural probes demonstrate that the resistivity modulation pr… | 2 | Partially Supported | Minor | High |
| C-03 | revealed that the fundamental Aurivillius framework of alternating bis… | 1 | Supported | — | Medium |
| C-04 | all oxygen atom columns are clearly resolved without noticeable defici… | 2 | Partially Supported | Minor | Medium |
| C-05 | the characteristic “armchair” arrangement of two oxygen pairs flanking… | 2 | Partially Supported | Minor | Medium |
| C-06 | we report the room-temperature formation of a long-range-ordered oxyge… | 3 | Partially Supported | Major | Medium |
| C-07 | This ordered oxygen-deficient pattern is not a local phenomenon but ex… | 2 | Partially Supported | Minor | Medium |
| C-08 | in partially transformed films, a sharp phase boundary separating the … | 2 | Partially Supported | Minor | Medium |
| C-09 | the vacancies selectively order within the perovskite-like [WO₄]²⁻ lay… | 3 | Partially Supported | Major | Medium |
| C-10 | our observation of a global, long-range ordered oxygen-vacancy superst… | 3 | Partially Supported | Major | Medium |
| D-01 | In the parallel (XX) configuration, the OvS state exhibits a distinct … | 1 | Supported | — | Medium |
| D-02 | the 699 cm-1 mode, which has been assigned to asymmetric stretching of… | 1 | Partially Supported | Minor | Medium |
| D-03 | The complete absence of XY-polarized Raman response in the highly cond… | 2 | Partially Supported | Minor | Medium |
| D-04 | The strong SHG signal of the pristine ferroelectric BWO is significant… | 1 | Supported | — | Medium |
| D-05 | The loss of both SHG response and ferroelectric contrast confirms the … | 2 | Partially Supported | Minor | Medium |
| D-06 | This symmetry “purification” aligns perfectly with the formation of a … | 2 | Unsupported | Major | Medium |
| E-01 | Upon full structural relaxation, the system converges to a state with … | 2 | Partially Supported | Minor | Medium |
| E-02 | These relaxed structural features are in excellent agreement with the … | 2 | Unsupported | Minor | Medium |
| E-03 | The pristine insulating phase exhibits a clear bandgap of ~2.9 eV (Fig… | 1 | Partially Supported | Minor | Medium |
| E-04 | the bandgap closes completely, and the Fermi level cuts through the co… | 2 | Partially Supported | Minor | High |
| E-05 | the conduction is predominantly confined within the tungsten–oxygen la… | 1 | Supported | — | Medium |
| F-01 | we obtain a carrier concentration of n = 1.24×1019 cm−3 and a Hall mob… | 2 | Partially Supported | Minor | High |
| F-02 | The measured carrier concentration confirms that the oxygen vacancies … | 2 | Partially Supported | Minor | Medium |
| F-03 | The resistance increases from 7918 Ω at 300 K to 39261 Ω at 1.8 K, cor… | 1 | Supported | — | High |
| F-04 | Over a wide temperature range, the resistance is empirically described… | 2 | Partially Supported | Minor | High |
| F-05 | at temperatures below 20 K, the system crosses over to a well-defined … | 2 | Unsupported | Major | Medium |
| F-06 | This yields a localization length ξ ≈ 16.5 nm, corresponding to approx… | 2 | Partially Supported | Minor | Medium |
| F-07 | the Hall carrier density of 1.24×10¹⁹ cm⁻³ is only ~0.1% of the nomina… | 2 | Unsupported | Major | Medium |
| F-08 | Spatial fluctuations in the local degree of vacancy ordering, together… | 2 | Unsupported | Minor | High |
| F-09 | a low-binding-energy shoulder emerges on the W 4f core level (Fig. 4g)… | 1 | Supported | — | Medium |
| F-10 | which provides direct evidence for electron transfer from oxygen vacan… | 2 | Partially Supported | Minor | Medium |
| F-11 | a new component appears in the Bi 4f spectrum at ~162.0 eV and 156.7 e… | 1 | Supported | — | Medium |
| F-12 | a fraction of the electrons released by oxygen vacancies are redistrib… | 2 | Unsupported | Major | Medium |
| F-13 | all core levels exhibit a rigid shift of approximately 0.6 eV toward h… | 1 | Supported | — | Medium |
| F-14 | This uniform shift is consistent with the Fermi level moving toward th… | 2 | Partially Supported | Minor | Medium |
| G-01 | the film transforms from an insulating state to a highly conductive st… | 2 | Partially Supported | Minor | Medium |
| G-02 | even one order of magnitude larger than the modulation achieved in BWO… | 1 | Partially Supported | Minor | High |
| G-03 | This enhanced response is consistent with the narrower bandgap of BMO … | 1 | Unsupported | Minor | High |
| G-04 | After nitrogen-plasma treatment, this PL signal is largely suppressed … | 1 | Supported | — | Medium |
| G-05 | The phenomenon is also observed in another Aurivillius member, Bi₂MoO₆ | 2 | Partially Supported | Major | High |
| G-06 | We further observe the same phenomenon in other Aurivillius members Bi… | 3 | Partially Supported | Major | High |
| G-07 | The same reversible resistivity switching and optical transition were … | 2 | Partially Supported | Minor | High |
| G-08 | This consistency strongly indicates that the key mechanism is the redu… | 2 | Unsupported | Major | Medium |
| H-01 | We rationalize this counter-intuitive observation as a cooperative def… | 3 | Unsupported | Minor | High |
| H-02 | Because the oxygen-vacancy formation energy decreases with rising Ferm… | 2 | Unsupported | Minor | High |
| H-03 | This picture is further supported by our observation of atomically-sha… | 2 | Unsupported | Minor | Medium |
| H-04 | The reversibility of the transition under O₂ plasma — which restores o… | 2 | Unsupported | Minor | High |
| H-05 | The OvS state is not a metastable artifact; it is a robust, cyclable p… | 2 | Partially Supported | Minor | High |
| H-06 | These findings establish a new paradigm for atomic-scale defect engine… | 3 | Partially Supported | Major | Medium |
| H-07 | Recently, electric-thermal treatment has achieved vacancy ordering in … | 1 | Supported | — | Medium |
| H-08 | Yet, in most oxides, oxygen vacancies exist as randomly distributed po… | 1 | Supported | — | Medium |
| H-09 | a high susceptibility to oxygen content modulation | 1 | Partially Supported | Cosmetic | High |
| H-10 | The reversible, room-temperature operation, coupled with the simplicit… | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ortuño et al., phys. status solidi (b) 259, 2100340 (2022), paper's ref. 42 | abstract | unverified |
| C-002 | Chen et al., Nature Materials 24, 835 (2025), ref. 21 | abstract | confirmed |
| C-003 | Ferenc Segedin et al., JACS 148, 5873 (2026), ref. 31 | full text (arXiv preprint) | confirmed |
| C-004 | Zhang et al., Phys. Rev. Materials 8, 035001 (2024), ref. 32 | metadata | unverified |
| C-005 | Hong et al., Interdiscip. Mater. 3, 358 (2024), ref. 33 | full text (arXiv preprint) | confirmed |
| C-006 | Liu et al., J. Mater. Chem. C 4, 7563 (2016), ref. 34 | abstract | unverified |
| C-007 | Maczka et al., Appl. Phys. Lett. 92, 112911 (2008), ref. 38 | abstract | unverified |
| C-008 | Djani et al., J. Phys. Chem. C 118, 13514 (2014), ref. 39 | full text (arXiv preprint) | confirmed |
| C-009 | Corby et al., JACS 140, 16168 (2018), ref. 41 | abstract | unverified |
| C-010 | Liu et al., J. Mater. Sci. Technol. 56, 45 (2020), ref. 43 | abstract | unverified |
| C-011 | Beekman et al., arXiv:0705.1962 (2007) | full text | confirmed |
| C-012 | Chen et al., Commun. Mater. 2, 34 (2021) | full text (arXiv preprint) | confirmed |
| C-013 | Gruverman et al., Nat. Commun. 10, 1661 (2019) | full text | confirmed |
| C-014 | Gunnarsson et al., Rev. Mod. Phys. 75, 1085 (2003) | full text (arXiv preprint) | confirmed |
| C-015 | Perdew et al., PNAS 114, 2801 (2017) | full text (arXiv preprint) | confirmed |
| C-016 | Greczynski and Hultman, Prog. Mater. Sci. 107, 100591 (2020) | abstract | confirmed |
| C-017 | JCGM 100:2008 (checklist benchmark P-23) | none | unverified |
| C-018 | Lazić et al., Ultramicroscopy 160, 265 (2016), ref. 35 (benchmark P-26) | metadata | unverified |
| C-019 | Egerton et al., Micron 35, 399 (2004) (benchmark P-27) | metadata | unverified |
| C-020 | Denev et al., J. Am. Ceram. Soc. 94, 2699 (2011) (benchmark P-28) | abstract | unverified |
| C-021 | Rosenbaum, Phys. Rev. B 44, 3599 (1991) (benchmark P-33) | metadata | unverified |
| C-022 | Freysoldt et al., Rev. Mod. Phys. 86, 253 (2014) (benchmark P-37) | metadata | unverified |
| C-023 | Evans et al., Nat. Mater. 19, 1195 (2020), ref. 4 (two published corrections; background only) | metadata | unverified |
| C-024 | Zhang et al., Nat. Commun. 12, 1853 (2021), ref. 36 | metadata | unverified |

## Appendix C: Limits of this review

- Phase 7 was done in a separate sub-agent; its findings are in `07_verification.md`.
- Several cited sources could not be opened (refs 32, 34, 38, 41, 43; the full text of ref. 42; and all checklist benchmarks marked unverified); the network proxy refused several publisher hosts. Verdicts do not rest on them.
- The raw data of every figure are not available; values were read from plots (readings of ± 0.05-0.15 in the quantity's units are stated where used) and the VRH refit uses my digitisation of Fig. 4c.
- Supplementary Figs. S1-S9 were available (bundled in the PDF); STEM image files, DFT structure files and XPS fit files were not.
- The reading of the XPS positions, the Bi⁰ area fraction and the cell normalisation in F-06 are my estimates from figures and from the stated Methods; they are labelled as such where used.
- This is an AI-assisted draft for a qualified person to check.
