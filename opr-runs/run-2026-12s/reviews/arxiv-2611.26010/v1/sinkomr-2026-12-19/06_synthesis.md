# Review of "Lattice dynamics study of (Bi1-xSbx)2Te3 compounds: Comparative compositional study of force constants and Grüneisen parameters"

| | |
|---|---|
| Paper | arXiv:2611.26010, v1 (19 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-19; no correction, withdrawal or ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6). Phase 7 ran in a separate sub-agent, Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Two outside sources were opened in full: Pradhan et al. [18] and, as its arXiv preprint, Huang et al. [29]. The records of the others were matched in Crossref, but their content was not reachable from this session, so statements that lean on them are marked unverified.

## 1. Summary

The paper reports Raman spectra of seven (Bi1−xSbx)2Te3 compositions at ambient pressure and of three (x = 0.2, 0.7, 0.9) up to about 7–8 GPa. From these it derives (a) "relative force constants" for the four Raman modes with a harmonic effective-mass model, and (b) mode Grüneisen parameters γT from the pressure slopes and literature bulk moduli, and concludes that the three-mode average γT has a "clear maximum" at x = 0.7 that is "directly related to the optimal ZT". What holds: the ambient Raman frequencies and their shift with Sb; the standard γT arithmetic (all fifteen Table I entries recompute); and the observation that A1g1 and Eg2 have their largest γT at x = 0.7 among the compositions measured. What does not: the thermal-transport conclusion, because the paper contains no thermal-conductivity or ZT data, uses optical-mode γT where Slack's expression needs the acoustic one, and states this itself; the "clear" maximum of the average, which is about one plotted standard deviation above its neighbours (about three if the bar is propagated from the mode bars), with error bars of unstated origin, and rests on three measured compositions; and the A1g2 "stiffening", which depends on assumed eigenvectors that are not given and on peak positions uncertain by about 2 cm⁻¹. The single most important reason is the missing link between Raman-mode γT and thermal conductivity.

**In plain language.** The authors measured how the vibration frequencies of a thermoelectric alloy change with its antimony content and how they shift under squeezing. The measurements and the basic calculation look sound. The claim that one composition is best because its vibrations respond more strongly to pressure is not shown: no heat-conduction or efficiency data are presented, and the evidence for the peak at that composition is thin.

## 2. What the paper establishes

- All four Raman modes move to higher frequency as Sb replaces Bi, with A1g2 shifting most, 134 to 165 cm⁻¹ (A-03, A-05); this is mostly a mass effect (A-04). The ambient spectra are consistent with the R-3m structure across the series (A-01).
- Under pressure all tracked modes shift upward (C-01), within a range deliberately limited to one phase (C-02). The γT formula is applied correctly: every Table I entry recomputes (C-04).
- For A1g1 and Eg2, γT is highest at x = 0.7 among the five compositions shown, by about five times the plotted error bar of the individual mode (C-07).
- The model-dependent Eg2 index falls by about 10 % and the A1g1 index is flat within about 4 % under the stated vector choices (B-03, B-04, partly).
- Methods done well: low laser power and a stated resolution; a hydrostatic medium and a stated pressure range limited to one phase; one B0 treatment applied to all datasets; and open acknowledgement of the model dependence of the force constants on p. 10.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The thermal-transport link is not demonstrated (D-02, D-03, D-04)

The abstract and conclusion say the γT maximum is "directly related to the optimal ZT values" (D-02), that the analysis gives "a clear indication about the origin of the lower thermal conductivity for BST-07" (D-03), and that the study is "a solid framework" towards "the microscopic origin of thermoelectric optimization" (D-04). The paper contains no κ, κl or ZT data for its samples and cites none for the series; the lower κ at x = 0.7 is taken as a premise (p. 14). The γT used is that of three zone-centre optical modes, while the paper says on p. 13–14 that thermal conductivity is mainly correlated with acoustic phonons and that further studies are needed. Slack's expression has other composition-dependent factors; the mean atomic mass alone changes by 5–11 % between the measured compositions (my calculation), comparable with the 26 % change in 1/γ² implied by the 12 % higher mean γT. The introduction itself says the correspondence "does not imply that the Grüneisen parameter alone determines the thermoelectric figure of merit" (p. 5). What stands: x = 0.7 lies within 0.05 in x of the high-performance p-type compositions named in the cited literature, and x = 0.7 has the highest three-mode mean γT among the five compositions shown (narrower forms of D-02 and D-04). What would resolve it: κl(x) and ZT(x) on the same powders (or a cited series), acoustic-mode γ, and the Debye temperature and mean mass per composition.

#### I-2: The "clear maximum" of the average γT rests on three measured compositions and error bars of unstated origin (C-09)

The mean of the three mode γT is 1.75, 1.71, 1.92, 1.72, 1.39 at x = 0, 0.2, 0.7, 0.9, 1 (printed Table I entries; 1.42 at x = 1 in Fig. 5). The x = 0.7 value is 0.21 above the mean of its two neighbours; the plotted bars on the average are about ± 0.14–0.15, so the difference is about one combined standard deviation. The origin of the bars is not stated: the plotted average bar equals the quadrature sum of the three mode bars (0.14), whereas the error of a mean of three independent values would be a third of that (0.05), which would make the difference about three standard deviations. Either way no B0 error, replicate run or sample scatter is included. No composition between 0.2 and 0.9 was measured, so the position of the maximum is not located, and A1g2 γT has its minimum at x = 0.7 (the text calls it composition independent, C-08, Contradicted, Minor). The end members come from other laboratories, and the fitted pressure range contains an electronic topological transition that the authors' own reference [18] reports for Bi2Te3 near 3.6 GPa and the paper does not discuss. What stands: A1g1 and Eg2 γT are individually highest at x = 0.7 among those measured (C-07). What would resolve it: runs at x = 0.5 and 0.8, repeats at each composition, and γT uncertainties that include B0 and the fit.

#### I-3: The A1g "stiffening" and the "diverging response" depend on assumed eigenvectors and unresolved peak positions (B-02, B-05, D-07)

The A1g displacement vectors are those of Sb2Te3 applied to all x and are not given numerically (B-02, Unsupported); the cited source [29] (opened as its arXiv preprint) gives A1g eigenvectors for Bi2Te3 and Bi2Se3 only and none for Sb2Te3. With the A1g2 frequencies of Fig. 1b, the index at x = 1 relative to x = 0 is 1.52, 1.13, 1.07, 1.00 and 0.89 for cation mass shares of 0, 0.5, 0.61, 0.74 and 1 (my calculation), so the sign of the "stiffening" depends on the share. The non-monotonic shape (a maximum near x = 0.7, 1.4–2.3 % above its neighbours) is smaller than the effect of a ± 2 cm⁻¹ error in the broad, noisy A1g2 band (± 2.5 %), and the paper's two ambient values for this band at x = 0.7 differ by 2.2 cm⁻¹ (157.1 in Fig. 1b, 159.2 in Table I). Recomputing Fig. 2 with cation share 0.61 reproduces it (to 0.003) only if the Table I value is used at x = 0.7; with the Fig. 1b value the x = 0.7 point is not a maximum (my calculation). The paper states on p. 10 that the trends are "model-dependent variations" but the abstract and conclusion do not (B-05, D-07). What stands: the Eg2 index falls by about 10 % under equal displacement and the A1g2 frequency rises faster than mass scaling predicts. What would resolve it: the numerical weights, Fig. 2 recomputed for Bi2Te3 vectors and with calculated eigenvectors, and fitted peak positions with uncertainties.

## 4. Minor and cosmetic points

- Eg1 is visible in Fig. 1a only for x = 0 and 0.2, and plotted for x = 1.0; the text says all four modes are resolved (A-02); Eg1 constancy rests on three compositions (B-03).
- A1g2 ω0 differs by 1.1–2.1 cm⁻¹ between Table I and Fig. 1b, and the text gives about 134 for Bi2Te3 against 132.1 in Table I; Sb2Te3 γT in Fig. 5 is 2–3 % above Table I (C-03).
- Table I has no uncertainties and no second-order coefficients; only the x = 0.7 fit is shown (C-03).
- B0 for Bi2Te3 differs by about 25 % between this paper (45.0 GPa) and the value used in [18] (36.1 GPa); uncertainties in B0 are not carried (C-05).
- The agreement with [13] for the low modes is built into a mass-scaling model and does not validate the A1g2 and Eg2 results (B-07); the Eg2 softening is half the 20 % the paper quotes from [13] (B-06, unverified).
- The "profound softening" is a 10 % model-dependent index (B-04); the explanations in B-08 and D-05 are untested, and D-05 starts from a premise that Table I contradicts.
- The sentence giving a first-principles macroscopic γ of about 1.56 cites [18], which is an experimental Raman paper with no such value (E-01); the neutron-diffraction statement for [30] could not be checked (E-02).
- The reference list has incomplete entries ([16] volume and page; [31] year, and its title prints "Sb2Te2" where Crossref has Sb2Te3); the "Average" in Fig. 5 is defined nowhere.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Opened in full: [18] Pradhan et al. (C-002), the arXiv preprint of the cited work. It does not support the sentence it is cited for in E-01 (experiment, no 1.56), and it reports an electronic topological transition at 3.6 GPa inside the paper's pressure range. [29] Huang et al. (C-007), as its arXiv preprint: it gives A1g vectors for Bi2Te3 and Bi2Se3, none for Sb2Te3, so it does not contain what the paper cites it for (B-02). Not opened (records matched in Crossref, content not reachable from this session): [8], [13], [32]–[34], [38], [39], and the Raman and thermal-transport statements that rest on them; they are marked unverified. Records found by title search in Phase 7 (the paper gives no identifier) but not opened: [9]–[11], [20], [27], [28], [30], [31], [35]. No reference carries a correction or retraction notice in the records checked. The published versions of [18] and [29] were not compared with the preprints.

## 7. Methods

Sound in part: a low-power, stated-resolution Raman setup; Ne medium with a stated pressure range limited to one phase; standard γT arithmetic applied consistently. Gaps: no peak-fit procedure or position uncertainty; no replication or pressure uncertainty; no uncertainties in Table I or in the force-constant plot; the fit range includes a reported transition; end members from other laboratories; the force-constant model's eigenvector choices not given or tested; no thermal data; data on request only (05_methods.md, Topics 1–8).

## 8. What would settle the open questions

Smallest set resolving the Major findings (I-1 to I-3), most decisive first:

1. κl(x) and ZT(x), measured on the same powders (hot-pressed) or taken from a cited series, with the mean mass, Debye temperature and volume per atom per composition; acoustic-mode γ (I-1).
2. Pressure runs at x = 0.5 and 0.8, repeat runs at x = 0.2, 0.7, 0.9, one stated B0 and slope uncertainty per composition, and error propagation into the average (I-2).
3. Fitted Raman peak positions with uncertainties at every x; the numerical A1g and Eg weights; Fig. 2 recomputed for Bi2Te3 vectors, and for eigenvectors from a lattice-dynamics calculation (I-3).
4. Eg1 positions at all compositions; end-member Raman slopes measured on the same setup and in neon.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: all four modes blue-shift with Sb | established |
| B-05: A1g2 force constant stiffens, maximum near x = 0.7 | established in part |
| C-07: A1g1 and Eg2 γT maximum at x = 0.7 | established |
| C-09: average γT has a "clear maximum" at BST-07 | established in part |
| D-02: the maximum is "directly related" to the optimal ZT | established in part |
| D-04: "a solid framework" towards the origin of TE optimization | established in part |
| D-07: "diverging response" of the force constants beyond PDOS scaling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure of the series | 1 | Supported | none | Medium |
| A-02 | All four modes resolved | 1 | Partially Supported | Minor | High |
| A-03 | Blue shift with Sb | 1 | Supported | none | High |
| A-04 | Mass explanation | 1 | Supported | none | Medium |
| A-05 | A1g2 shift 134 to 165 | 1 | Supported | none | High |
| B-01 | The harmonic effective-mass estimate | 2 | Partially Supported | Minor | Medium |
| B-02 | Sb2Te3 A1g vectors for the whole series | 2 | Unsupported | Major | Medium |
| B-03 | Eg1 and A1g1 constant | 2 | Partially Supported | Minor | Medium |
| B-04 | Eg2 softening of about 10 % | 2 | Partially Supported | Minor | Medium |
| B-05 | A1g2 stiffening with maximum near x = 0.7 | 2 | Partially Supported | Major | Medium |
| B-06 | Agreement of Eg2 softening with [13] | 2 | Partially Supported | Minor | Low |
| B-07 | Agreement for the low modes "strengthens the validity" | 2 | Unsupported | Minor | Medium |
| B-08 | Sensitivity to local structure | 2 | Unsupported | Minor | Medium |
| C-01 | Monotonic blue shift under pressure | 1 | Supported | none | Medium |
| C-02 | Pressure range set by the phase boundary | 1 | Supported | none | Medium |
| C-03 | Table I summarises the results | 2 | Partially Supported | Minor | High |
| C-04 | The γT formula | 1 | Supported | none | High |
| C-05 | Fixing B0′ = 4 "minimizes the effect" of B0 variation | 2 | Partially Supported | Minor | Medium |
| C-06 | γT determined as a function of composition | 2 | Partially Supported | Minor | Medium |
| C-07 | A1g1 and Eg2 γT peak at x = 0.7 | 2 | Supported | none | Medium |
| C-08 | A1g2 γT "practically composition independent" | 1 | Contradicted | Minor | High |
| C-09 | "Clear maximum" of the average γT at x = 0.7 | 2 | Partially Supported | Major | Medium |
| D-01 | Slack's equation, κ ∝ 1/γT² | 1 | Partially Supported | Minor | Low |
| D-02 | "Directly related to the optimal ZT" | 2 | Partially Supported | Major | Medium |
| D-03 | The origin of "the lower thermal conductivity for BST-07" | 2 | Unsupported | Major | Medium |
| D-04 | "A solid framework … towards establishing the microscopic origin" | 2 | Partially Supported | Major | Medium |
| D-05 | A1g2 γT independence "related to the stiffening" | 1 | Unsupported | Minor | Medium |
| D-06 | x = 0.7 near the high-performance regime | 1 | Supported | none | Low |
| D-07 | "Diverging response of the force constant … beyond the PDOS scaling" | 2 | Partially Supported | Major | Medium |
| E-01 | First-principles γ of about 1.56 for Bi2Te3 [18, 27] | 1 | Unsupported | Minor | Low |
| E-02 | Neutron diffraction bond-length contraction [30] | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Bessas, I. Sergueev, H.-C. Wille, J. Persson, D. Ebling, R. P. Hermann, Lattice dynamics in Bi2Te3 and Sb2T | metadata | unverified |
| C-002 | G. K. Pradhan, A. Bera, P. Kumar, D. V. S. Muthu, A. K. Sood, Raman signatures of pressure induced electronic  | full_text | confirmed |
| C-003 | R. Vilaplana, O. Gomis, F. J. Manjon, A. Segura, et al., High-pressure vibrational and optical study of Bi2Te3 | metadata | unverified |
| C-004 | G. A. Slack, Nonmetallic crystals with high thermal conductivity, J. Phys. Chem. Solids 34, 321 (1973) | metadata | unverified |
| C-005 | E. J. Skoug, J. D. Cain, D. T. Morelli, Structural effects on the lattice thermal conductivity of ternary anti | metadata | unverified |
| C-006 | C. Wei, M. Dawod, W. Lu, H. Zou, B. Sun, et al., Comparative high-pressure structural and electrical transport | metadata | unverified |
| C-007 | Y. Huang, J. D. Querales-Flores, S. W. Teitelbaum, et al., Ultrafast measurements of mode-specific deformation | full_text | confirmed |
| C-008 | K. Syassen, Ruby under pressure, High Pressure Res. 28, 75 (2008) | metadata | unverified |
| C-009 | S. Klotz, J.-C. Chervin, P. Munsch, G. Le Marchand, Hydrostatic limits of 11 pressure transmitting media, J. P | metadata | unverified |
| C-010 | R. J. Angel, M. Alvaro, J. Gonzalez-Platas, EosFit7c and a Fortran module (library) for equation of state calc | metadata | unverified |
| C-011 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertaint | metadata | unverified |
| C-012 | F. Serrano-Sanchez, M. Gharsallah, N. M. Nemes, et al., Enhanced figure of merit in nanostructured (Bi,Sb)2Te3 | metadata | unverified |
| C-013 | R. R. Urkude, U. A. Palikundwar, Phonon dynamics of (Bi1-xSbx)2Te3 topological insulators by Raman spectroscop | metadata | unverified |
| C-014 | J. Mertens, P. Kerres, Y. Xu, M. Raghuwanshi, D. Kim, C. Schon, et al., Confinement-induced phonon softening a | metadata | unverified |
| C-015 | S. Souza, C. Poffo, D. Triches, J. de Lima, T. Grandi, A. Polian, M. Gauthier, High pressure monoclinic phases | metadata | unverified |
| C-016 | M. Einaga, A. Ohmura, A. Nakayama, F. Ishikawa, Y. Yamada, S. Nakano, Pressure-induced phase transition of Bi2 | metadata | unverified |
| C-017 | N. Sakai, T. Kajiwara, K. Takemura, S. Minomura, Y. Fujii, Pressure-induced phase transition in Sb2Te3, Solid  | metadata | unverified |
| C-018 | Y. Yu, D.-S. He, S. Zhang, et al., Simultaneous optimization of electrical and thermal transport properties of | metadata | unverified |
| C-019 | F.-X. Bai, H. Yu, D. Peng, et al., Strong acoustic-optical phonon coupling in high-performance thermoelectric  | metadata | unverified |
| C-020 | B. Poudel, Q. Hao, Y. Ma, et al., High-thermoelectric performance of nanostructured bismuth antimony telluride | metadata | unverified |
| C-021 | S. I. Kim, K. H. Lee, H. A. Mun, et al., Dense dislocation arrays embedded in grain boundaries for high-perfor | metadata | unverified |
| C-022 | G. C. Sosso, S. Caravati, M. Bernasconi, Vibrational properties of crystalline Sb2Te3 from first principles, J | metadata | unverified |

## Appendix C: Limits of this review

- Only [18] and [29] (both as arXiv preprints) were opened in full. [8], [13], [27]–[28], [30]–[35], [38], [39] and the benchmark sources of the ad hoc checklist items were not read (publisher hosts and repositories were refused by this session's network, or no identifier is given in the paper); verdicts that mention them state which statements are unverified.
- The companion X-ray paper [8] was not available, so sample composition, phase purity, the R-3m limit and the B0 values are taken as printed.
- The numerical A1g and Eg displacement weights are not given in the paper; the cation mass shares quoted in B-02 and B-05 are my inversion of Fig. 2, not the authors' values.
- Values from plots are read from the 300 dpi crops of pp. 8, 9, 12, 13, 15 with the uncertainties stated in `00_extraction.md`.
- The form of Slack's expression, the statement about alloy mass-disorder scattering and the nature of the Eg and A1g eigenvectors are from general knowledge, were not checked against a source opened in this run, and no verdict rests on them.
- No supplementary material was referred to or supplied; the data are available on request only, so the underlying peak positions and fits could not be checked.
