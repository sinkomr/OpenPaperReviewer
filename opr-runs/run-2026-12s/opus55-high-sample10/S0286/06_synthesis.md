# Review of "Electrolyte Dependent Structure Transport Relationships in Electrodeposited Prussian Blue Analogue Thin Films"

| | |
|---|---|
| Paper | arXiv:2609.26008v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 to 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper electrodeposits Fe-, Co- and Ni-hexacyanoferrate films from KCl, NaCl, NH4Cl and LiCl. It characterizes them by XRD, Raman, SEM and EDS, and measures scan-rate CVs and impedance on three KCl films. It claims that electrolyte identity induces structural disorder, and that this disorder correlates with transport dispersion through lower b values and CPE exponents. It also claims that defect-network connectivity, not lattice expansion, governs transport. The structural part largely holds. Electrolyte identity changes the lattice parameters, ν(CN) spectra, O content and cracking of the films, most strongly for NaCl CoHCF and NiHCF (B-02, B-06, C-01, C-03). Impedance rises about 15-fold from KCl FeHCF to KCl NiHCF (E-03). The structure–transport claims do not hold, for two reasons. First, transport was never measured on films from any electrolyte other than KCl, so the headline correlation is untested (I-2). Second, the NiHCF values that anchor both trends, b = 0.29 and n = 0.60, are contradicted by the paper's own Fig. 6c and Fig. 8 (I-1). Defects, vacancies and microstrain are inferred but not measured (I-3).

**In plain language.** The authors grew thin films of a battery-type material from four different salt solutions. They show convincingly that the choice of salt changes the films' structure. They then say that more disordered films move ions less well. But they measured ion movement only on films grown from one salt. And for the key film, two of their headline numbers do not agree with their own plotted data. The structural findings stand; the link to ion transport has not yet been shown.

## 2. What the paper establishes

- **Electrolyte changes structure.** Lattice parameters and ν(CN) spectra differ with electrolyte beyond reading uncertainty (B-02, B-11). NaCl gives visibly more heterogeneous CoHCF and NiHCF spectra and morphology (B-06), and K+ and NH4+ films are more coherent than NaCl ones (B-05). NaCl films are all cracked (C-01), and they have the highest O content with measurable Na (C-03). LiCl FeHCF has a contracted lattice (A-09). Sharp XRD can coexist with heterogeneous Raman (B-10).
- **Cubic PBA phase.** All films are cubic Prussian-blue analogues (A-01, in part).
- **Impedance.** The spectra show no resolved semicircle, a steeper-than-45° low-frequency branch (E-01, E-09), the same Rs for all films (E-10), and a model-free ≈15-fold rise in low-frequency impedance from FeHCF to NiHCF (E-03).
- **Sound interpretive caution in the body.** The b values and the CPE exponent are explicitly called empirical descriptors (§3.4.1, §3.5; E-08, consistent with Hirschorn et al., C-001). The body states that electrolyte-specific kinetics are outside the paper's scope (§3.4.1, p. 9) and that defect concentration was not measured (§3.2). The ν(CN) widths of isolated bands in Table 2 agree with the plotted spectra to within 1 cm⁻¹ (Topic 2).
- **Breadth of characterization.** Ten deposition conditions are each examined by four structural techniques, giving a useful comparative data set (Topic 6).

## 3. Main problems

### 3.1 Critical

#### I-1: The NiHCF transport values that anchor the trends contradict the paper's own data (D-07, D-08, E-05, E-07, F-01, F-03, F-08)

The structure–transport trends rest on three KCl films. NiHCF is the end-member in each trend: the broadest Raman, the lowest b, the lowest n.

- **b.** Fig. 7 plots NiHCF currents (0.0060, 0.0097, 0.0091 mA cm⁻²) that do not appear in Fig. 6c, and it omits the 100 mV s⁻¹ point. The Fig. 6c peaks rise from ≈0.008 to ≈0.032 mA cm⁻² anodic over 10–50 mV s⁻¹ (b ≈ 0.86) and from ≈0.008 to ≈0.133 mA cm⁻² cathodic over 10–100 mV s⁻¹ (b ≈ 1.2). The best-defined peak is at 100 mV s⁻¹, so "peaks disappear at higher scan rates" is contradicted (D-07). Even taking Fig. 7 at face value, its slope is 0.28 ± 0.18. The b trend Fe > Co > Ni therefore fails at Ni (D-08). The Fe–Co difference (0.7 ± 0.2 vs ≈0.6) is within uncertainty (D-06).
- **n.** In Rs + (R‖CPE) + W, the phase can never exceed max(n·90°, 45°). NiHCF's lowest-frequency point (Z′ ≈ 4.0 × 10³ Ω, −Z″ ≈ 9.35 × 10³ Ω) is at ≈67°, so n ≥ 0.74. The tabulated 0.60 is impossible, and the bound is above CoHCF's 0.72 (E-07). The "systematic" n decrease, and its correlation with Raman broadening, do not survive (F-01).
- **Fits.** The Table 6 parameters, simulated, reproduce none of the three spectra under either reading of W (Fe: 141 − 15j or 1434 − 1308j Ω against data at ≈270 − 600j Ω; Ni: 1645 − 1488j or 2537 − 2380j Ω against ≈4000 − 9350j Ω at 0.1 Hz). The drawn fits deviate by 12–18 % at low frequency, against "below 10%" (E-05). The 68-fold R increase rests on these fits (E-06). Table 5 also gives NiHCF's −Z″ as Z′ (E-04).

What survives is a model-free ≈15-fold rise in impedance across Fe → Co → Ni, alongside a rise in ν2 width (F-03, F-08 in part). That is a metal-to-metal comparison. It is confounded with redox chemistry and an ≈80-fold difference in electroactive content (D-10).

**Resolve by:** tabulate peak currents at all four scan rates from the plotted CVs with b ± SE. Refit the impedance with stated weighting, confidence intervals and residuals, and check that the tabulated parameters regenerate the plotted lines. Deposit the raw data.

#### I-2: Electrolyte is never varied in the transport measurements (F-02, F-06, F-09, F-11, D-04)

All scan-rate CVs and impedance spectra are from three KCl films (§2.3; Figs. 6–8). The paper says: "Electrolyte-specific kinetic effects therefore remain outside the scope of the present study" (§3.4.1, p. 9). The abstract nevertheless states: "we demonstrate that electrolyte identity induces structural disorder, which correlates with transport dispersion measured under identical electrochemical conditions" (F-02). The only electrolyte-resolved electrochemistry is in deposition-bath CVs. Those mix film redox with solution redox and growth on films of different loading, so they do not isolate insertion kinetics (D-04). It follows that "KCl films exhibit … the lowest transport resistance" among electrolytes has no comparison (F-09). "Optimal performance … rather than lattice expansion" cannot be tested either (F-06). In the only transport series, lattice parameter co-varies with transport (FeHCF 10.12 Å has the lowest impedance, NiHCF 9.99 Å the highest). That ordering is what lattice expansion alone would predict. No performance metric is reported. The "mechanistic framework" in the conclusions therefore lacks its electrolyte–transport link (F-11).

**Resolve by:** CV and EIS on films of at least one metal (CoHCF, whose structure changes most) grown from each electrolyte, rinsed and measured in a common 1 M KCl, with Raman on the same films.

#### I-3: Defects, vacancies and microstrain are inferred but not measured (A-07, B-03, F-05, A-06)

The abstract reports "variations in … defect concentration" as observed (B-03), but §3.2 says defect concentration was not measured. "Na+ … promotes vacancy formation and microstrain" (A-07) and "electrolyte identity controls … the organization and connectivity of defect networks" (F-05) rest only on indirect indicators: XRD widths, Raman widths, O content and cracking. Each has other causes (C-04). The XRD broadening offered as evidence is itself not seen. In Fig. 1, the NaCl CoHCF (111) is narrower (≈0.28°) than KCl's (≈0.47°), and NaCl CoHCF shows two cubic lattices (A-06, A-02). No vacancy fraction (composition by ICP or TGA), no width analysis (Williamson–Hall) and no structural refinement is reported (Topic 1).

**Resolve by:** vacancy fractions from ICP-OES and TGA; Williamson–Hall analysis with an instrumental standard; full-pattern refinement; and, for the connectivity claim, diffuse scattering or PDF.

### 3.2 Major

#### I-4: The films used for electrochemistry are not the films characterized, and are not shown to be equivalent (D-10, D-11)

Structure was measured on 0.6–1.7 µm films and electrochemistry on "∼200 nm" films "prepared using the same electrodeposition protocol". The only protocol stated, deposition to 50 mC on ∼0.5 cm², deposits ≈1.66 µm of KFe[Fe(CN)6] (calculation in group D), matching the thick films. A 200 nm film needs ≈12 mC cm⁻². So the protocols differ, and the difference is not stated (D-11). The thin-film thickness is not measured. The three KCl films differ ≈80-fold in peak current at 50 mV s⁻¹ (Fig. 6), so they are not "identical" in electroactive content (D-10). **Resolve by:** state the thin-film charge; measure thickness and redox charge; run Raman and grazing-incidence XRD on the thin films.

#### I-5: "Na+ induces lattice expansion" holds clearly only for the main CoHCF phase (A-04)

NaCl − KCl lattice differences in Table 1 are +0.04 Å (Fe), +0.21 Å (Co) and −0.01 Å (Ni). From (111) alone, with no displacement correction, a sample-height error of 0.1 mm moves a by ≈0.03 Å (Topic 1). Only the CoHCF change is resolved, and NaCl CoHCF contains a second lattice near 10.0 Å (A-05). **Resolve by:** full-pattern refinement with a displacement correction and uncertainties, on replicate films.

#### I-6: KCl is not distinguished from NH4Cl as "most structurally coherent" (F-07)

Against NaCl and LiCl, KCl films are more coherent (B-04, C-07). Against NH4Cl they are not. NH4Cl FeHCF bands are narrower (10.1/11.1 vs 20.0/13.4 cm⁻¹), NH4Cl CoHCF ν2 is narrower (21.1 vs 33.6 cm⁻¹), and NiHCF is equal within reading (Table 2). KCl CoHCF and NiHCF XRD peaks are not sharper than NH4Cl ones (A-08). The CV and EIS invoked in the conclusion do not compare electrolytes (I-2). **Resolve by:** replicate XRD and Raman widths with uncertainties for KCl and NH4Cl films.

#### I-7: "Coupled ion–electron transport" is not separated from ionic transport (F-04)

The spectra are distributed and non-Fickian (E-01, E-09). The circuit used, however, contains no electronic element. No transmission-line fit, thickness series or potential series isolates an electronic contribution (E-02). The spectral shape is also consistent with finite-length diffusion in a thin redox film. **Resolve by:** a transmission-line fit with separate ionic and electronic rails, or spectra at several thicknesses and potentials.

## 4. Minor and cosmetic points

- Reference sticks labelled PDF 01-0239 are not a cubic pattern at one wavelength and differ between panels (A-03). The peak labelled (311) at ≈29° is (220) (A-01). "Phase purity under all conditions" conflicts with the split NaCl CoHCF peaks (A-02). Higher-order weak reflections attributed to Co Kα fluorescence are asserted, and doubtful from recall (unverified, C-013) (A-10). KCl CoHCF and NiHCF peaks are not sharper than NH4Cl ones (A-08).
- Table 2: the NaCl CoHCF FWHM of 269 cm⁻¹ is twice the plotted envelope (B-07). The NaCl NiHCF width of 137.7 cm⁻¹ against a plotted ≈42 cm⁻¹ (B-08). LiCl FeHCF has the broadest FeHCF bands, not "moderate" broadening (B-09). Third components plotted in Fig. 2 are missing from the table. "Superior coherence" holds only against NaCl and LiCl (B-04).
- Morphology and EDS: crack growth under vacuum is described but not shown (C-02, C-08). The strongest thickness dependence is NiHCF's, not CoHCF's (C-05). NH4Cl films are not closer to stoichiometry (C-06). Homogeneity of O distribution rests on maps not shown (C-07). The porosity of LiCl FeHCF is not measured (C-09). "Hydrated, defect-rich" for NaCl is inferred from O content (C-04).
- CV: the stated window (0.0–0.6 V) differs from the plotted one (−0.2–0.6 V) (D-01). There is no substrate blank, despite steep anodic tails at 0.6 V (D-02). "Sharpest features" in KCl is visible only for FeHCF (D-03). LiCl, NaCl and NH4Cl peak descriptions are given without values (D-05). The CoHCF b uses non-peak currents (D-06). The interpretation of NiHCF b as power-law breakdown explains a value the CVs do not show (D-09).
- EIS: the Table 5 NiHCF Z′ is −Z″, so the rise is ×15 rather than ×35 (E-04). The R increase depends on fits that do not reproduce the data (E-06). "Distributed ionic and electronic transport" is stronger than the spectra show (E-02).
- Mechanism: the LiCl desolvation explanation is asserted, and the sources cited for it ([50], [68]) do not address it (F-10).
- References: 15 records mismatch their citation, including [7] (a chimera), [57] and [60] (duplicates of [18] and [32] under other titles), and [73] (different authors and year). Nine are not found, including [33], the source for Eq. 2. Three are irrelevant to their use: [50], [53], [68]. [83] carries a published correction (doi:10.1149/1945-7111/acf346).
- The arXiv listing abstract differs from the PDF abstract ("under identical electrochemical conditions"; "direct correlation").

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Seven references were deep-dived (04_references/).
- **Supports:** [62] Hirschorn et al. 2010 (abstract; C-001) supports a distribution-based, non-unique reading of CPE behaviour, consistent with the descriptor-only use the paper adopts in §3.5.
- **Supports in part:** [56] Kettle et al. 2011 (abstract; C-002) supports interpreting ν(CN) bands as localized MCNM′ vibrations. The abstract does not itself state a width–disorder relation, and does not license comparing widths across metals. The paper's entry omits one author (Marchese).
- **Could not access:** [76] Dunn et al. 2011. Its abstract describes a review of grid battery systems and does not mention b-value analysis; the full text was not read. [61], [77] and [78] were reached as metadata only, and their titles fit their use. [33] Marcus 1994 could not be found as cited (C-014): Crossref's closest match is a different Chem. Rev. 1994 article in another issue.
- No verdict rests on an unverified outside source except A-10 (C-013, recall), which is Unsupported, Minor, Low confidence.

## 7. Methods

- **XRD (Topic 1):** gap. Lattice parameters come from (111) alone, with no displacement correction or uncertainty. The reference positions are wrong, and there is no width analysis behind the microstrain claims. The cubic phase and the large LiCl contraction are sound.
- **Raman (Topic 2):** gap. The fitting model is unstated, positions are quantized at ≈3.7 cm⁻¹, and some widths conflict with the plotted spectra. Narrow, isolated band widths are reliable.
- **Film preparation (Topic 3):** gap. The thin-film protocol and thickness are unstated, and structure transfer between thick and thin films is assumed.
- **CV and b (Topic 4):** gap. Kinetics are compared in the deposition bath, there is no substrate blank, and NiHCF currents do not match the CVs. The FeHCF b and the descriptive caution are sound.
- **EIS (Topic 5):** gap. The fits do not reproduce the data, the NiHCF n is impossible for its spectrum, and there are no uncertainties. The spectral description, Rs and the cautious CPE reading are sound.
- **Design (Topic 6):** gap. Electrolyte is not varied in the transport measurements. Metal identity is confounded with disorder.
- **Statistics (Topic 7):** gap. There are no replicates and no uncertainties, and the correlations rest on three points.
- **Consistency and availability (Topic 8):** gap. There are several table–figure conflicts, data are available only on request, and the reference list has many errors.

## 8. What would settle the open questions

1. **(Resolves I-2, and with item 2, the core of I-1 and F-01–F-03.)** Scan-rate CV and EIS on films of one metal (e.g. CoHCF) grown from each electrolyte, rinsed and measured in a common 1 M KCl, with Raman and XRD on the same films. *Smallest set for the Critical findings: items 1–3.*
2. **(Resolves I-1.)** Re-extract NiHCF peak currents from Fig. 6c at all four scan rates, with b ± SE. Refit all impedance spectra with stated weighting, confidence intervals and residuals, check that the tabulated parameters regenerate the plotted lines, and correct Table 5.
3. **(Resolves I-3.)** Vacancy fractions by ICP-OES and TGA, Williamson–Hall analysis with an instrumental standard, and full-pattern refinement, for films from each electrolyte. Add diffuse scattering or PDF if connectivity is to be claimed.
4. **(Resolves I-4.)** State the thin-film deposition charge, measure thin-film thickness and redox charge, and normalize b, R and n comparisons to them.
5. **(Resolves I-5, I-6.)** Replicate films, at least three per condition, with uncertainties on a, Raman widths and EDS.
6. **(Resolves I-7.)** A transmission-line fit, or a thickness and potential series of impedance spectra.
7. Deposit raw XRD, Raman, CV and EIS data and fit files, and correct the reference list.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Na+ induces lattice expansion | established in part |
| A-07: Na+ promotes vacancy formation and microstrain | not established |
| B-02: Electrolyte-dependent lattice parameters and local coordination | established |
| B-03: Electrolyte-dependent defect concentration observed | not established |
| B-05: K+ and NH4+ give more coherent frameworks (vs NaCl) | established |
| B-06: Na+ promotes structural heterogeneity | established |
| D-08: b decreases Fe → Ni, indicating disorder-related dispersion | contradicted |
| E-03: Impedance rises by more than an order of magnitude Fe → Ni | established |
| F-01: CPE exponent falls with Raman broadening; strong correlation | contradicted |
| F-02: Electrolyte-induced disorder correlates with transport dispersion | not established |
| F-03: Broader Raman distribution accompanied by more dispersed electrochemistry | established in part |
| F-04: Charge storage governed by coupled ion–electron transport | established in part |
| F-05: Electrolyte controls organization and connectivity of defect networks | not established |
| F-06: Performance from coherence and pathways rather than lattice expansion | not established |
| F-07: KCl gives the most structurally coherent frameworks | established in part |
| F-08: Disorder accompanied by higher impedance, lower b, distributed transport; defect-governed | established in part |
| F-11: Electrolyte selection as defect engineering; mechanistic framework | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cubic PBA structure and indexed reflections | 1 | Partially Supported | Minor | High |
| A-02 | Phase purity under all conditions | 1 | Contradicted | Minor | Medium |
| A-03 | Reference pattern converted to Co Kα | 1 | Contradicted | Minor | High |
| A-04 | Na+ induces lattice expansion | 1 | Partially Supported | Major | Medium |
| A-05 | CoHCF lattice parameter 10.01 → 10.22 Å | 1 | Partially Supported | Minor | Medium |
| A-06 | Peak broadening in NaCl-derived CoHCF and NiHCF | 1 | Contradicted | Major | Medium |
| A-07 | Na+ promotes vacancy formation and microstrain | 2 | Unsupported | Critical | High |
| A-08 | KCl films give sharp diffraction peaks | 1 | Partially Supported | Minor | Medium |
| A-09 | LiCl FeHCF has a contracted lattice | 1 | Supported | none | Medium |
| A-10 | Weak higher-order reflections from Co Kα fluorescence | 1 | Unsupported | Minor | Low |
| B-01 | Linewidth broadening as a distribution of environments | 1 | Supported | none | Medium |
| B-02 | Electrolyte-dependent lattice parameters and local coordination | 1 | Supported | none | Medium |
| B-03 | Electrolyte-dependent variations in defect concentration | 2 | Unsupported | Critical | High |
| B-04 | KCl films have narrow bands and superior coherence | 1 | Partially Supported | Minor | High |
| B-05 | K+ and NH4+ give more coherent frameworks | 1 | Supported | none | Medium |
| B-06 | Na+ promotes structural heterogeneity | 1 | Supported | none | Medium |
| B-07 | NaCl CoHCF FWHM ≈ 269 cm⁻¹ | 1 | Contradicted | Minor | Medium |
| B-08 | NaCl NiHCF collapses to a single broad band | 1 | Partially Supported | Minor | Medium |
| B-09 | LiCl FeHCF shows "moderate" broadening | 1 | Contradicted | Minor | High |
| B-10 | Long-range order does not imply local homogeneity | 1 | Supported | none | Medium |
| B-11 | Electrolyte influences local coordination chemistry | 1 | Supported | none | Medium |
| C-01 | NaCl films crack regardless of composition | 1 | Supported | none | Medium |
| C-02 | Crack growth under vacuum means retained water | 1 | Unsupported | Minor | Medium |
| C-03 | NaCl films have the highest O content and measurable Na | 1 | Supported | none | Medium |
| C-04 | NaCl promotes highly hydrated, defect-rich frameworks | 2 | Partially Supported | Minor | Medium |
| C-05 | CoHCF has the strongest thickness dependence | 1 | Contradicted | Minor | High |
| C-06 | NH4Cl films are closer to the expected stoichiometry | 1 | Contradicted | Minor | Medium |
| C-07 | KCl films have lower O and more homogeneous distribution | 1 | Partially Supported | Minor | Medium |
| C-08 | NiHCF cracks form during growth | 1 | Unsupported | Minor | Medium |
| C-09 | LiCl FeHCF compact, reduced porosity | 1 | Partially Supported | Minor | Medium |
| D-01 | CV window 0.0–0.6 V vs SCE | 1 | Contradicted | Minor | High |
| D-02 | Substrate contributes negligibly | 1 | Unsupported | Minor | Medium |
| D-03 | KCl gives the sharpest features and highest currents | 1 | Partially Supported | Minor | Medium |
| D-04 | KCl CVs indicate fast kinetics and efficient insertion | 2 | Unsupported | Major | Medium |
| D-05 | LiCl, NaCl and NH4Cl voltammetric descriptions | 1 | Unsupported | Minor | Medium |
| D-06 | FeHCF b ≈ 0.71 and CoHCF b ≈ 0.55 | 1 | Partially Supported | Minor | Medium |
| D-07 | NiHCF b ≈ 0.29, peaks disappearing at high scan rate | 1 | Contradicted | Major | Medium |
| D-08 | Decrease of b Fe → Ni indicates disorder-related dispersion | 2 | Contradicted | Critical | Medium |
| D-09 | Low NiHCF b reflects breakdown of power-law scaling | 2 | Unsupported | Minor | Medium |
| D-10 | Identical films, so differences are intrinsic to the framework | 2 | Unsupported | Major | Medium |
| D-11 | Same protocol, so structure transfers between thick and thin films | 2 | Unsupported | Major | Medium |
| E-01 | Depressed response, no clear semicircle, quasi-linear tail | 1 | Supported | none | High |
| E-02 | Distributed transport rather than single charge transfer | 2 | Partially Supported | Minor | Medium |
| E-03 | Impedance rises > one order Fe → Ni | 1 | Supported | none | High |
| E-04 | Z′ 2.6 × 10² → 9.0 × 10³ Ω, ~1.5 orders | 1 | Contradicted | Minor | High |
| E-05 | Fits reproduce spectra within 10 % | 1 | Contradicted | Major | High |
| E-06 | Transport resistance up almost two orders | 1 | Unsupported | Minor | Medium |
| E-07 | CPE exponent falls 0.80 → 0.60 | 1 | Contradicted | Major | High |
| E-08 | CPE exponent as empirical descriptor | 1 | Supported | none | Medium |
| E-09 | No 45° region, not semi-infinite diffusion | 1 | Supported | none | High |
| E-10 | Rs ≈ 18–20 Ω for all films | 1 | Supported | none | Medium |
| F-01 | CPE exponent falls with Raman broadening; strong correlation | 2 | Contradicted | Critical | Medium |
| F-02 | Electrolyte-induced disorder correlates with transport dispersion | 2 | Unsupported | Critical | High |
| F-03 | Broader Raman accompanied by more dispersed electrochemistry | 2 | Partially Supported | Major | Medium |
| F-04 | Charge storage governed by coupled ion–electron transport | 2 | Partially Supported | Major | Medium |
| F-05 | Electrolyte controls organization and connectivity of defect networks | 3 | Unsupported | Critical | High |
| F-06 | Performance from coherence rather than lattice expansion | 2 | Unsupported | Critical | High |
| F-07 | KCl gives the most structurally coherent frameworks | 1 | Partially Supported | Major | Medium |
| F-08 | Disorder with higher impedance, lower b; defect-governed | 2 | Partially Supported | Major | Medium |
| F-09 | K+ best balance; KCl lowest transport resistance | 2 | Unsupported | Major | High |
| F-10 | LiCl limits growth via Li+ desolvation | 2 | Unsupported | Minor | Medium |
| F-11 | Electrolyte selection as defect engineering; mechanistic framework | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hirschorn et al., J. Electrochem. Soc. 157, C452 (2010), doi:10.1149/1.3499564 | abstract | corrected |
| C-002 | Kettle et al., J. Raman Spectrosc. 42, 2006 (2011), doi:10.1002/jrs.2944 | abstract | confirmed |
| C-003 | Augustyn, Simon, Dunn, Energy Environ. Sci. 7, 1597 (2014), doi:10.1039/c3ee44164d | metadata | unverified |
| C-004 | Brug et al., J. Electroanal. Chem. 176, 275 (1984), doi:10.1016/S0022-0728(84)80324-1 | metadata | unverified |
| C-005 | Dunn, Kamath, Tarascon, Science 334, 928 (2011), doi:10.1126/science.1212741 | abstract | corrected |
| C-006 | Córdoba-Torres et al., J. Phys. Chem. C 119, 4136 (2015), doi:10.1021/jp512063f | metadata | unverified |
| C-007 | Phadke, Mysyk, Anouti, J. Energy Chem. 40, 31 (2020), doi:10.1016/j.jechem.2019.01.025 (record found for cited [73]) | metadata | unverified |
| C-008 | Cattermull et al., Mater. Horiz. (2021), doi:10.1039/d1mh01124c (record for [18] and the DOI matched by [57]) | metadata | unverified |
| C-009 | Hurlbutt et al., Joule 2 (2018), doi:10.1016/j.joule.2018.07.017 (record for [32] and the DOI matched by [60]) | metadata | unverified |
| C-010 | Pasta et al., Nat. Commun. 5, 3007 (2014), doi:10.1038/ncomms4007 (record found for cited [5]) | metadata | unverified |
| C-011 | Simonov et al., Nature 578, 256 (2020), doi:10.1038/s41586-020-1980-y | metadata | unverified |
| C-012 | Woodford, Chiang, Carter, J. Electrochem. Soc. 157, A1052 (2010), doi:10.1149/1.3464773; erratum J. Electrochem. Soc. 170, 099001 (2023), doi:10.1149/1945-7111/acf346 | abstract | confirmed |
| C-013 | X-ray Data Booklet (LBNL), Co K-edge and fluorescence energies | none | unverified |
| C-014 | Marcus, "Thermodynamics of ion hydration", Chem. Rev. 94(5), 1445 (1994), as cited by the paper ([33]); no matching record | none | unverified |
| C-015 | He, Powder Diffraction 18, 71 (2003), doi:10.1154/1.1577355 (the paper's [53]) | abstract | confirmed |
| C-016 | Wang et al., Chem. Eng. Sci. 326, 123455 (2026), doi:10.1016/j.ces.2026.123455 (the paper's [50]) | metadata | unverified |
| C-017 | SSRN record doi:10.2139/ssrn.5589107 (Myung et al., 2025), found for the paper's [68] | metadata | unverified |

Statements resting on unverified sources: the record-level facts in the reference triage (C-007 to C-010, C-016, C-017, from Crossref metadata), including that [50] and [68] do not address Li+ desolvation (F-10, from titles); that [33] could not be found (C-014); the use of C-003, C-004 and C-006 as method background (no verdict rests on them); Simonov 2020 as an example of a direct vacancy-network measurement (F-05, context only); and A-10, from recall (C-013).

## Appendix C: Limits of this review

- No supplementary material exists, and no raw data are deposited. All numbers read from figures carry reading uncertainties: about ±10 % for Fig. 6, which is embedded at 198 ppi, and ±2 % of full scale and ±2° phase for Fig. 8.
- Publisher sites (RSC, Wiley, Elsevier, ACS, Science) and xdb.lbl.gov were blocked from this environment. Only abstracts were read for C-001, C-002, C-005, C-012 and C-015 (C-012 and C-015 in the verification phase), and only metadata for the other sources. No full text of any cited reference was read.
- Four record lookups failed with rate limits ([14], [74], [75], [82]); their records are unchecked.
- The XRD fluorescence point (A-10) rests on recall of Co Kα and Kβ energies, not on a source read in this run.
- Sources [55], [79], [80], [81] and the PBA-electrolyte papers [71], [73], [74] were not opened.
- The review has no access to the authors' fit files. The forward simulation of Table 6 assumes the standard circuit definitions and two readings of W.
