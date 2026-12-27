# Review of "Electrodeposited Co and Ni Hexacyanoferrates: Insights into Structure and Morphology"

| | |
|---|---|
| Paper | arXiv:2609.21819v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper electrodeposits iron, cobalt and nickel hexacyanoferrate films on gold and compares their morphology, composition, structure and spectra. The films, their contrasting morphologies, their distinct voltammograms and the shift of the cyanide Raman bands are well shown. The finer conclusions are established only in part: lattice contraction and its cause, the oxidation-state shift, the composition and the surface oxide. The most important single reason is that the quantitative evidence behind them is not controlled: the XPS energies of the iron film sit several eV above the others with no charge reference, and the composition tables disagree with each other far beyond the 1 % the paper mentions.

**In plain language.** The authors grew three related thin films and looked at them with many instruments. It is clear that the films formed and that the nickel one cracked while the other two grew as small pyramids. Several of the finer conclusions about chemistry and atomic spacing are weaker than written. One extra X-ray signal taken as a sign of rust-like oxide may come from the silicon support underneath.

## 2. What the paper establishes

- Films containing each added metal were made by one potentiostatic recipe (A-01, A-03), with clearly different voltammograms (A-04, A-05).
- FeHCF and CoHCF grow as dense pyramidal grains; NiHCF is cracked with blocky clusters (B-01, B-02). Elements show no lateral segregation at EDX and EELS map resolution (B-06, C-05).
- The films are crystalline; TEM fringes and XRD positions are consistent with a cubic-type framework of a about 10.0-10.1 Å (C-01, C-04, D-01). The paper states that TEM cannot resolve the contraction (C-03).
- The cyanide stretching bands move from 2150 cm^-1 in the Fe film to 2087-2135 cm^-1 bands in the Co and Ni films (E-01, E-02, E-05), and Co2+ and Ni2+ are detected by XPS (F-01).
- Methods done well: FIB cross-sections of all three films, two composition techniques, and reflection positions that reproduce on re-reading the figure.

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands at least in a narrower form.

### 3.2 Major

#### I-1: XPS cannot carry the oxidation-state comparison (F-02, F-03, F-04, F-07)

Cyanide N 1s sits at about 403 eV in the FeHCF spectrum against 400.0 and 399.5 eV for Co and Ni, and C 1s at 289 against 286 eV (Fig. 11e,f). No charge reference is stated. A related study referencing N 1s to 398 eV places Fe(II) at 708.8 and Fe(III) at 710.5 eV [C-005], so shifting the FeHCF data by 3-5 eV changes what its components mean. Table 3 also gives K 2p splittings of 5.9, 2.0 and 2.3 eV for one element, which points to unconstrained fits (F-05, Minor). Spectra were taken after 3 keV argon sputtering, which may reduce iron (a risk, not verified for this material). Raman still supports mixed valence in the Fe film and more low-frequency cyanide in the Co and Ni films. That all films are "predominantly" Prussian white is not shown, and the FeHCF data point the other way. Resolution: reference all spectra, refit with constrained doublets, measure unsputtered films.

#### I-2: The composition numbers do not support the charge-balance arguments (B-07, B-09, F-08)

EDX and STEM-EELS disagree by up to 19.5 at.%. The EELS FeHCF row sums to 107.2 %. In the EELS table C/N is 1.5-1.8 where cyanide requires 1, and K/Fe in the Co and Ni films is 2.5, above the framework maximum of 2. The 1 % variation quoted for background subtraction is unsupported and far below the total error (C-08, Minor); the near-stoichiometry of the Co film holds only for Fe:Co (C-06, Minor). The K increase is large by EDX (per metal pair 0.60, 1.78, 1.49) but small by EELS (2.42, 2.60, 2.80). Water is expected in such materials [C-016] but not measured. Resolution: ICP analysis, a water measurement, EELS standards and propagated uncertainties.

#### I-3: The surface oxide is not identified, and the extra XRD peak may be from the substrate (D-06, D-07, B-11)

The films sit on Si(100). The basis-forbidden Si(200) reflection, which often appears in such scans and depends strongly on azimuth [C-004], falls at 38.46° for Co Kα (d = 5.431/2 Å; sin θ = 1.78896/5.431). With the +0.19° offset seen on the Au peak this is 38.65°, where the sharp peak is (the paper says 38.0°). This is a hypothesis: rotating the sample would test it, and a peak that stays unchanged would rule it out. EELS does show oxygen enrichment at the Co and Ni surfaces, but no oxide phase, and a 50 nm thickness is reported for CoHCF only.

#### I-4: Lattice contraction and its cause are stated too firmly (C-02, D-02, D-03)

Recomputed a from (111)/(222): Fe 10.121/10.146, Co 10.030/10.081, Ni 9.985/10.000 Å. The two orders differ by up to 0.05 Å, the uncorrected Au offset is worth about 0.05 Å, and the Co (222) shoulder implies a near 9.95 Å, below Ni. Fe above Ni is likely; Co above Ni is not secure. Ionic radii (recalled Shannon values, not opened here [C-022]) order Co2+ above Ni2+, but Fe3+ (0.645 Å) is smaller than both, and the paper assigns much of the FeHCF iron to Fe3+. Resolution: internal-standard refinement with uncertainties and controlled oxidation state.

#### I-5: The cause of NiHCF cracking is assumed (B-03)

Cracks show tensile stress at some time, but drying, vacuum or beam exposure are not separated from growth stress.

#### I-6: No deposition parameter was varied (G-01)

Every film used 0.30 V, 30 mC and one bath composition, so the findings speak to metal substitution only.

## 4. Minor and cosmetic points

- CV window is written as -0.2 mV to 0.6 V; Fig. 1 shows -0.2 to 0.75 V (A-02).
- K+ cannot by itself explain peak shifts between baths that all hold 1 M KCl (A-07); the Ni2+ standard-potential argument is undeveloped (A-06).
- There are no organic cations in these films, and reference [38] concerns a perovskite (B-04). Reference [52] concerns a CoP catalyst.
- Film thickness differs between techniques (B-10): the 2 µm bars in Fig. 3 give about 1.7-2.3 µm for FeHCF and 1.4 µm for NiHCF, against 0.7 and 0.3 µm from the TEM lamellae, and the line-scan arrows span about 9.5 µm while the axes end at 6 and 8 µm. No conclusion uses a thickness.
- The K 2p doublets in Table 3 are not physical as fitted (F-05); the Fig. 11 caption swaps panels (e) and (f).
- Line scans run parallel to the substrate, not through the thickness (B-08). Fe:Ni is testable only to about a factor of two (C-07).
- Extra reflection is at 38.6°, not 38.0° (D-05). No width analysis supports microstrain (D-04).
- Not shown: mechanism of cluster formation (B-05), beam stability (C-09), NiHCF disorder (E-03), confinement of oxide from absent Raman bands (E-04), interstitial site of K (F-06), route to tailored electrodes (G-02).
- The literature-gap statement was not evaluated (G-03).
- Raman power of 0.4 mW exceeds the 0.005-0.06 mW range reported safe for Prussian blue [C-003].
- Figure numbering skips Figure 4; there is no data availability statement.

## 6. References

[38] and [52] do not support their use. [55], [65], [51], [67] and [37] support a narrower statement. [33] and [24] support their use. [35], [36] and [47]-[49] could not be settled from abstracts. [31], [39], [41], [42], [50], [53], [54], [57]-[61] and [63] were checked at most as records.

## 7. Methods

Sound: one clearly described recipe, FIB cross-sections, complementary techniques. Gaps: no replicate films (Topic 1); unreconciled composition (Topic 2); no displacement correction or substrate check in XRD (Topic 3); no XPS referencing (Topic 4); mismatched thickness scales (Topic 5); no data availability (Topic 6).

## 8. What would settle the open questions

No finding is Critical. In order of effect on the conclusions:

1. Charge-reference and refit the existing XPS data; repeat without sputtering.
2. Rotate the XRD sample in azimuth or scan a bare substrate; refit with the Au peak as standard.
3. ICP analysis of dissolved films and a water measurement.
4. Verify scale bars and specimen identity for Figs. 3 and 5.
5. Grow a potential or charge series, with replicate films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Three films electrodeposited | established |
| A-04: Distinct voltammograms | established |
| B-01: Pyramidal Fe and Co films | established |
| B-02: Cracked Ni film with cubic clusters | established |
| B-03: Cracking due to residual stress | established in part |
| B-06: Homogeneous element distribution | established |
| B-11: 50 nm oxidized layer on all films | established in part |
| C-02: Cubic lattice in all films | established in part |
| D-02: Contraction 10.13, 10.06, 10.01 Å | established in part |
| D-03: Contraction explained by ionic radius | established in part |
| D-07: Metal oxide layer on Co and Ni films | established in part |
| E-02: C≡N bands shift down | established |
| F-03: Co and Ni films mostly Fe2+ | established in part |
| F-04: Shift toward Fe2+ | established in part |
| F-08: K+ charge balance and much water | established in part |
| G-01: Metal and deposition parameters tune properties | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three films electrodeposited | 1 | Supported | none | High |
| A-02 | CV window and optimisation | 1 | Contradicted | Minor | High |
| A-03 | 0.30 V used for all films | 1 | Supported | none | High |
| A-04 | Distinct voltammograms | 1 | Supported | none | High |
| A-05 | Two Co reduction features | 1 | Supported | none | Medium |
| A-06 | Ni2+ standard potential argument | 1 | Unsupported | Minor | Medium |
| A-07 | Shift attributed to K+ | 2 | Unsupported | Minor | High |
| B-01 | Pyramidal Fe and Co films | 1 | Supported | none | High |
| B-02 | Cracked Ni film with cubic clusters | 1 | Supported | none | High |
| B-03 | Cracking due to residual stress | 2 | Partially Supported | Major | Medium |
| B-04 | Organic cations volatilizing | 1 | Contradicted | Minor | High |
| B-05 | Cluster and stress mechanism | 2 | Unsupported | Minor | Medium |
| B-06 | Homogeneous element distribution | 1 | Supported | none | Medium |
| B-07 | More K in Co and Ni films | 2 | Partially Supported | Major | High |
| B-08 | Uniform throughout the film | 1 | Partially Supported | Minor | High |
| B-09 | PB/PW mixture from K ratio | 2 | Unsupported | Major | High |
| B-10 | Film thickness | 1 | Partially Supported | Minor | Medium |
| B-11 | 50 nm oxidized layer on all films | 2 | Partially Supported | Major | Medium |
| C-01 | Crystalline FeHCF grain | 1 | Supported | none | High |
| C-02 | Cubic lattice in all films | 2 | Partially Supported | Major | Medium |
| C-03 | TEM too coarse for contraction | 1 | Supported | none | High |
| C-04 | TEM lattice constants | 1 | Supported | none | Medium |
| C-05 | Uniform FeHCF EELS maps | 1 | Supported | none | Medium |
| C-06 | Near-stoichiometric Co film | 2 | Partially Supported | Minor | High |
| C-07 | Fe:Ni ratio | 1 | Partially Supported | Minor | Medium |
| C-08 | EELS error of 1 % | 2 | Unsupported | Minor | Medium |
| C-09 | Beam stability | 1 | Unsupported | Minor | Medium |
| D-01 | Reflection positions | 1 | Supported | none | High |
| D-02 | Contraction 10.13, 10.06, 10.01 Å | 2 | Partially Supported | Major | High |
| D-03 | Contraction explained by ionic radius | 2 | Partially Supported | Major | Medium |
| D-04 | Microstrain and point defects | 2 | Unsupported | Minor | High |
| D-05 | Position of the extra peak | 1 | Contradicted | Minor | High |
| D-06 | Extra peak from surface oxide | 2 | Unsupported | Major | Medium |
| D-07 | Metal oxide layer on Co and Ni films | 2 | Partially Supported | Major | Medium |
| E-01 | Cyanide stretching bands | 1 | Supported | none | High |
| E-02 | C≡N bands shift down | 1 | Supported | none | Medium |
| E-03 | NiHCF disorder | 2 | Unsupported | Minor | Medium |
| E-04 | Oxide confined to surface | 2 | Unsupported | Minor | Medium |
| E-05 | Framework modified | 1 | Supported | none | Medium |
| F-01 | Co2+ and Ni2+ present | 1 | Supported | none | Medium |
| F-02 | FeHCF Fe3+/Fe2+ mixture | 2 | Partially Supported | Major | Medium |
| F-03 | Co and Ni films mostly Fe2+ | 2 | Partially Supported | Major | Medium |
| F-04 | Shift toward Fe2+ | 2 | Partially Supported | Major | Medium |
| F-05 | Table of binding energies | 2 | Contradicted | Minor | High |
| F-06 | Interstitial K | 2 | Partially Supported | Minor | Medium |
| F-07 | Films are Prussian white | 2 | Unsupported | Major | Medium |
| F-08 | K+ charge balance and much water | 2 | Partially Supported | Major | Medium |
| G-01 | Metal and deposition parameters tune properties | 2 | Partially Supported | Major | High |
| G-02 | Route to tailored electrodes | 2 | Unsupported | Minor | High |
| G-03 | Gap in the literature | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Boosting mechanical durability under high humidity by bioinspired multisite polymer for high-efficiency flexible perovskite solar cells, Nature Communications 16, 1771 (2025) | full_text | confirmed |
| C-002 | Rahman et al., Engineering Zeolitic-Imidazolate-Framework-Derived Mo-Doped Cobalt Phosphide for Efficient OER Catalysts, ACS Omega (2024) | full_text | confirmed |
| C-003 | Moretti and Gervais, Raman spectroscopy of the photosensitive pigment Prussian blue, J. Raman Spectrosc. 49, 1198 (2018) | abstract | confirmed |
| C-004 | Zaumseil, High-resolution characterization of the forbidden Si 200 and Si 222 reflections, J. Appl. Crystallogr. 48, 528 (2015) | full_text | confirmed |
| C-005 | Lummen et al., Bulk and surface switching in Mn-Fe-based Prussian Blue Analogues, arXiv:0810.0175 (2008) | full_text | confirmed |
| C-006 | Diao, Lin and Dawson, Experimental Electrochemical Potentials of Nickel Complexes, Synlett 32, 1606 (2021) | abstract | confirmed |
| C-007 | Kamlesh et al., Electrochemistry of Nickelocene-Ferrocene Organometallic Complexes for Electrodeposition of Nickel-Iron-Based Nanostructured Film, ACS Appl. Nano Mater. 7, 24455 (2024) | abstract | confirmed |
| C-008 | Adak et al., Thermal expansion in 3d-metal Prussian Blue Analogs - A survey study, J. Solid State Chem. 184, 2854 (2011) | abstract | confirmed |
| C-009 | Le et al., Prussian Blue Analogues of A2[Fe(CN)6] and Their Composition-Dependent Sorption Performances, J. Nanomater. 2021, 5533620 (2021) | abstract | corrected |
| C-010 | Steen, Jeerage and Schwartz, Raman Spectroscopy of Redox Activity in Cathodically Electrodeposited Nickel Hexacyanoferrate Thin Films, Appl. Spectrosc. 56, 1021 (2002) | abstract | confirmed |
| C-011 | Ojwang et al., Moisture-Driven Degradation Pathways in Prussian White Cathode Material for Sodium-Ion Batteries, ACS Appl. Mater. Interfaces 13, 10054 (2021) | abstract | confirmed |
| C-012 | Pohlitz and Müller, Study of Growth and Properties of Electrodeposited Sodium Iron Hexacyanoferrate Films, Materials 15, 7491 (2022) | full_text | confirmed |
| C-013 | Phadke, Mysyk and Anouti, Effect of cation in aqueous electrolyte on the electrochemical redox of Prussian blue analogue cathodes, J. Energy Chem. 40, 31 (2020) | abstract | confirmed |
| C-014 | de Avila et al., Nanoscale Resistive Switching in Electrodeposited MOF Prussian Blue Analogs Driven by K-Ion Intercalation Probed by C-AFM, arXiv:2601.04724 (2026) | full_text | confirmed |
| C-015 | Baggio et al., Morphology and Structure of Electrodeposited Prussian Blue and Prussian White Thin Films, Materials 12, 1103 (2019) | abstract | confirmed |
| C-016 | Cheng et al., Optimized synthesis and electrochemical behaviors of Prussian blue analogues cathodes for potassium-ion batteries, Mater. Rep. Energy 5, 100331 (2025) | abstract | confirmed |
| C-017 | Li et al., Author Correction: Boosting mechanical durability under high humidity ..., Nature Communications (2026) | full_text | confirmed |
| C-018 | Yang et al., Vanadium Hexacyanoferrate Prussian Blue Analogs for Aqueous Proton Storage, Small 20, 2305386 (2024) | abstract | corrected |
| C-019 | Martins et al., Probing the Electronic Structure of Prussian Blue and Analog Films by Photoemission and Electron Energy Loss Spectroscopies, ChemPhysChem 25, e202300590 (2024) | abstract | confirmed |
| C-020 | Huff, Review Paper: Residual Stresses in Deposited Thin-Film Material Layers for Micro- and Nano-Systems Manufacturing, Micromachines 13, 2084 (2022) | abstract | confirmed |
| C-021 | Elsayed et al., Substrate Signal Inhibition in Raman Analysis of Microplastic Particles, ACS Omega 8, 9854 (2023) | abstract | confirmed |
| C-022 | Shannon, Acta Crystallogr. A32, 751 (1976) | none | unverified |
| C-023 | Chen, J. Electroanal. Chem. (2002), ref. [31] | metadata | unverified |
| C-024 | Malik et al., Electrochim. Acta (2004), ref. [39] | metadata | unverified |
| C-025 | Ma et al., J. Energy Chem. (2023), ref. [41] | metadata | unverified |
| C-026 | Zi et al., J. Mater. Chem. A (2024), ref. [42] | metadata | unverified |
| C-027 | Zhang et al., Fuel (2024), ref. [63] | metadata | unverified |

## Appendix C: Limits of this review

- No raw data were available to check; values from plots carry the reading errors stated.
- Many cited sources were read as abstracts or not beyond the record (section 6). [67] was read as its preprint.
- Shannon ionic radii, the K 2p splitting value, the 2:1 doublet ratio and ion-sputter reduction of iron are unverified background: the pages tried for them were not reachable or no source was found. No Contradicted verdict rests on them (F-05 rests on the three films disagreeing with each other).
- The Si(200) explanation is a hypothesis that the paper's data cannot confirm or exclude.
