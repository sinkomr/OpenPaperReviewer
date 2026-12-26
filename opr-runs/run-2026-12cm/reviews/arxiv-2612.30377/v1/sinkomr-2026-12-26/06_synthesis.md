# Review of "Phase separation on fluctuating fluid membranes: interplay of osmotic tension and polymer grafting"

| | |
|---|---|
| Paper | arXiv:2612.30377, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a hypotonic down-shock raises the fraction of phase-separated giant vesicles, that PEG-grafted lipids lower it, and that a free-energy model with a tension-dependent fluctuation term explains both. The two experimental trends are visible in the data. The model reproduces their directions, and its figures were reproduced independently for this review. The quantitative side does not hold: the stated inputs do not give the quoted S range, the tension used is above reported rupture tensions, the cited panel shows a shift of about 2.4 K rather than 5 K, the grafting term is about an order of magnitude too weak at the experimental PEG fraction, and the model's preference for grafting on the saturated lipid reverses at the other temperature the paper uses. The numerical errors can be corrected without overturning the qualitative conclusions. The most important reason for caution is that membrane tension, the variable both the experiments and the model are about, is never measured.

**In plain language.** Adding water outside sugar-filled vesicles makes more of them split into two kinds of membrane patches, and attaching polymer to some lipids makes fewer of them do so. A simple theory gets these directions right. It does not yet get the sizes right, and the study does not show that membrane stretching, rather than other changes caused by the added water, is responsible.

## 2. What the paper establishes

- A dilution giving Δc = 180 mM raises the two-phase fraction where it is not already near saturation (B-02, B-03) and shifts the fitted transition curves to higher temperature (B-07).
- Replacing lipid by PEG-lipid lowers the separated fraction monotonically and lowers the miscibility temperature (B-04, B-05, B-08), in agreement with prior work [C-001]. The DO-PEG data show this without removing DPPC.
- The 1:1 DP/DO mixture separates more than either pure PEG-lipid without down-shock (C-02).
- The Gaussian-fluctuation free energy and its expansion coefficients follow (D-01). The model's tension shift (D-04, D-05) and suppression by grafting (E-01) were reproduced numerically.
- Independent-experiment counts and SD bars are given for Figs. 2b and 3.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Down-shock effect is attributed to membrane tension without a test (B-01)

The dilution changes tension, pressure difference, external glucose and possibly, through pore opening, internal contents. No tension is measured and no isotonic mock dilution is described. Micropipette aspiration [C-003] and a molecular theory [C-004] find that tension lowers the miscibility temperature. These do not show the paper is wrong about its down-shock, but they make the attribution something to test. What would resolve it: isotonic control, and tension measured after the down-shock.

#### I-2: The fluctuation mechanism and the two-term picture are properties of the model, not findings about the vesicles (D-06, F-04)

The fluctuation term is the only place tension enters, so the model cannot discriminate it from other routes. Neither fluctuations nor bending modulus is measured. The grafting term is also about an order of magnitude too weak at the experimental PEG fraction (E-02). The paper says the model is meant for mechanism and not for quantitative reproduction (p. 8), which answers the size mismatch on its own but not the lack of a test of the mechanism. Flickering spectra before and after the down-shock would test it.

#### I-3: The model's grafting-site conclusion depends on temperature (E-03, E-05)

- Fig. 6 (T = 1.05 T_A) shows stronger suppression for grafting on A. At T = 1.1 T_A, used in Fig. 5, the order reverses: u_max 0.54 (A) against 0.44 (B). At x = 0.43-0.55 near the demixing temperature, B-grafting also lowers it more (u = 0.1: 1.8 against 0.4-0.9 K).
- The Discussion (p. 16) repeats the result without the temperature condition and relates it to Fig. 3.
- The measured ordering (6±9 against 22±11 % without down-shock) stands; partitioning is not measured (C-01).

Model results at several temperatures and at the experimental x and u would resolve it.

## 4. Minor and cosmetic points

**Numbers in the tension estimate (D-02, D-07, F-01).** These are Contradicted as written, but correcting them leaves the conclusions standing:

- Note [38] inputs give S = 0.030 × 0.7e-18 / 1e-19 = 0.21 at the low end, not 0.4. Appendix A defines s0 = (b/π)², which would make S ten times smaller again.
- The 30-130 mN/m "critical tension" is above the 1-25 mN/m rupture range stated by Evans et al. [C-002]. The cited source [34] was read only as an abstract [C-005].
- Eq. (B3) with the quoted numbers gives δT = 0.026 T (about 8 K), not 0.02 T; the full fluctuation term gives about 4.7 K at S = 0.5.
- Fig. 2c, cited for agreement, shows 29.6 → 31.9 °C, about 2.4 K (±0.4 K). With S ≤ 0.18 the same model gives at most 2.8 K, close to it. It does need a measured tension.

![Fig. 2c: fitted curves for ungrafted vesicles with and without down-shock](figures/fig2c.png)

*Compare the two curves at 50 %: about 29.6 and 31.9 °C. From Fig. 2c of Yamazaki et al., arXiv:2612.30377v1; cropped.*

**Model size against data (E-02).** At u = 0.05 and x = 0.43 the model lowers the demixing temperature by about 0.4 K (0.2-0.9 K over x = 0.3-0.55, reviewer calculation); Fig. 2c→d shows about 7 K. The model keeps two phases up to u ≈ 0.55 (Fig. 5b), while the data have almost none at u = 0.1. The agreement is in direction only.

**Other points.**

- A-01: "vesicle size did not substantially affect" has no data.
- A-03: the cited work supports Lo preference of DPPE-PEG; DO-PEG is by analogy.
- B-06, C-04: the down-shock enhancement is not resolved at u = 0, 0.01, or for the 1:1 mixture.
- C-01: the grafting-site difference is at one composition and not resolved with down-shock.
- C-03: the explanation of the mixture result is untested.
- D-03: the b2 change cancels about 40 % of the shift from the linear term.
- E-04: the 1/(2x) coefficient differs by about 1 % between the two cases and cannot explain their difference.
- F-02: the ungrafted shift (2.4 K) is below the 5-10 °C it is called comparable to.
- No Tm or α values, uncertainties or replicate counts for Fig. 2c,d.
- Typos: "choresterol", "tile" for tilt; "Using Eq. (4)" on p. 16 should refer to the expansion of Eqs. (8)-(9).

## 6. References

Imam et al. supports suppression by PEG-lipids and DPPE-PEG partitioning [C-001]. Zeno et al. uses protein crowders, an analogy for DP/DO partitioning [C-013]. Komura et al. is the stated base model [C-007]. Portet et al. and Uline et al. are reported correctly [C-003, C-004]. The 30-130 mN/m value could not be checked: only the abstract of [34] was read [C-005]. Gunderson's 5-10 °C was not checked [C-014]. The bioRxiv preprint [37] could not be opened.

## 7. Methods

Counting with independent-experiment SDs and temperature control are sound. Missing: isotonic control and tension measurement; classification rule, illumination protocol (photo-oxidation can enlarge domains [C-011]) and blinding; fitted values; measured partitioning and a second composition for the grafting-site comparison; code and data deposit. The model figures are reproducible from the printed equations.

## 8. What would settle the open questions

1. Isotonic mock dilution and a measured tension (the smallest set, with item 2, for I-1 and I-2).
2. Flickering analysis of bending modulus and tension before and after down-shock.
3. Tm ± uncertainty at several u, compared with model Tm(u, S) in kelvin (I-2).
4. DP and DO-PEG at more than one composition with measured partitioning; model at several T (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: tension enhances phase separation | established in part |
| B-04: crowding counteracts it | established |
| D-05: model qualitatively captures the features | established |
| D-06: tension acts through fluctuation suppression | established in part |
| E-01: model predicts suppression by grafting | established |
| F-04: simple physical picture of the interplay | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | vesicle size | 1 | Unsupported | Minor | Medium |
| A-02 | phase identification | 1 | Supported | none | Medium |
| A-03 | expected partitioning of the PEG-lipids | 2 | Partially Supported | Minor | Medium |
| B-01 | tension enhances phase separation | 2 | Partially Supported | Major | Medium |
| B-02 | fraction of two-phase PEG-free vesicles rises | 1 | Supported | none | High |
| B-03 | down-shock can enhance separation in PEG vesicles | 1 | Supported | none | High |
| B-04 | crowding counteracts it | 1 | Supported | none | Medium |
| B-05 | suppression grows with u | 1 | Supported | none | High |
| B-06 | enhancement at each u | 2 | Partially Supported | Minor | High |
| B-07 | fitted curves move to higher temperature | 2 | Supported | none | High |
| B-08 | PEG-lipid lowers miscibility temperature | 1 | Supported | none | High |
| C-01 | stronger suppression when grafted on the domain-forming lipid | 2 | Partially Supported | Minor | Medium |
| C-02 | 1:1 mixture suppresses least | 2 | Supported | none | Medium |
| C-03 | explanation of the mixture result | 2 | Unsupported | Minor | Medium |
| C-04 | down-shock raises the fraction in each condition | 2 | Partially Supported | Minor | High |
| D-01 | Gaussian fluctuation free energy | 1 | Supported | none | High |
| D-02 | S = 0.4-0.9 | 2 | Contradicted | Minor | High |
| D-03 | higher coefficients unchanged, linear field dominates | 2 | Partially Supported | Minor | High |
| D-04 | coexistence region moves up with S | 2 | Supported | none | High |
| D-05 | model captures the observed features | 2 | Supported | none | Medium |
| D-06 | tension acts through fluctuation suppression | 2 | Partially Supported | Major | Medium |
| D-07 | predicted shift of about 5 K agrees with Fig. 2c | 2 | Contradicted | Minor | High |
| E-01 | model predicts suppression by grafting | 1 | Supported | none | High |
| E-02 | model results accord with experiment | 2 | Partially Supported | Minor | High |
| E-03 | A-grafting suppresses more | 2 | Partially Supported | Major | High |
| E-04 | explanation by the two-body coefficient | 2 | Unsupported | Minor | Medium |
| E-05 | model difference consistent with DP/DO data | 2 | Partially Supported | Major | Medium |
| F-01 | tension comparable to 30-130 mN/m | 2 | Contradicted | Minor | Medium |
| F-02 | comparison with Gunderson | 1 | Partially Supported | Minor | Medium |
| F-03 | aspiration result | 1 | Supported | none | Medium |
| F-04 | overall physical picture | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Imam, Kenyon, Carrillo, Espinoza, Nagib, Stachowiak, Steric pressure among membrane-bound polymers opposes lipid phase separation, Langmuir 32, 3774 (2016) | full_text | confirmed |
| C-002 | Evans, Heinrich, Ludwig, Rawicz, Dynamic tension spectroscopy and strength of biomembranes, Biophys. J. 85, 2342 (2003) | full_text | confirmed |
| C-003 | Portet, Gordon, Keller, Increasing membrane tension decreases miscibility temperatures, Biophys. J. 103, L35 (2012) | full_text | confirmed |
| C-004 | Uline, Schick, Szleifer, Phase behavior of lipid bilayers under tension, Biophys. J. 102, 517 (2012) | full_text | confirmed |
| C-005 | Evans, Heinrich, Dynamic strength of fluid membranes, C. R. Physique 4, 265 (2003) | abstract | unverified |
| C-006 | Nagle, Tristram-Nagle, Structure of lipid bilayers, Biochim. Biophys. Acta 1469, 159 (2000) | full_text | confirmed |
| C-007 | Komura, Shirotori, Olmsted, Andelman, Lateral phase separation in mixtures of lipids and cholesterol, Europhys. Lett. 67, 321 (2004) | full_text | confirmed |
| C-008 | Wongsirojkul, Shimokawa, Opaprakasit, Takagi, Hamada, Osmotic-tension-induced membrane lateral organization, Langmuir 36, 2937 (2020) | abstract | confirmed |
| C-009 | Yamazaki, Fujita, Mizuno, Hamada, Osmotic pressure-induced lipid membrane phase separation within macromolecular environments, J. Phys. Chem. B 130, 2157 (2026) | abstract | confirmed |
| C-010 | Gordon, Deserno, Andrew, Egelhaaf, Poon, Adhesion promotes phase separation in mixed-lipid membranes, Europhys. Lett. 84, 48003 (2008) | abstract | confirmed |
| C-011 | Ayuyan, Cohen, Lipid peroxides promote large rafts, Biophys. J. 91, 2172 (2006) | abstract | confirmed |
| C-012 | Veatch, Keller, Separation of liquid phases in giant vesicles of ternary mixtures of phospholipids and cholesterol, Biophys. J. 85, 3074 (2003) | full_text | corrected |
| C-013 | Zeno, Johnson, Sasaki, Risbud, Longo, Dynamics of crowding-induced mixing in phase separated lipid bilayers, J. Phys. Chem. B 120, 11180 (2016) | full_text | confirmed |
| C-014 | Gunderson, Honerkamp-Smith, Liquid-liquid phase transition temperatures increase when lipid bilayers are supported on glass, BBA Biomembranes 1860, 1965 (2018) | abstract | unverified |
| C-015 | Yoon, Hale, Petrov, Cicuta, Mechanical properties of ternary lipid membranes near a liquid-liquid phase separation boundary, J. Phys. Condens. Matter 22, 062101 (2010) | abstract | confirmed |
| C-016 | Hamada et al., Soft Matter 7, 9061 (2011), ref. [18] | metadata | unverified |
| C-017 | Kuroyanagi et al., bioRxiv (2026), ref. [37] | none | unverified |

## Appendix C: Limits of this review

- [34] was read only as an abstract; the rupture-tension benchmark is a statement in the introduction of a related paper.
- Several sources were read only as abstracts or in part (see Appendix B). Ref. [37] (bioRxiv) and ref. [18] were not opened.
- Plot values were read from figures (about ±2 % and ±0.4 °C). Raw counts are not available.
- The model reproduction and the temperature and composition scans are the reviewer's own numerics (Topic 5); demixing-temperature values carry about ±0.3 K numerical resolution, and the mapping of the experimental composition to the model's x omits cholesterol.
- t values quoted are approximate Welch values from plotted SD and n.
