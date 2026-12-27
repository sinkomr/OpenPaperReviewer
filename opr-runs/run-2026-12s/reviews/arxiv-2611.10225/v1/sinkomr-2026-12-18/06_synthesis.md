# Review of "Temperature-Driven Evolution of Magnetization Dynamics in Cobalt-Doped Fe5GeTe2"

| | |
|---|---|
| Paper | arXiv:2611.10225, version v1 (6 Nov 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-18; no correction, expression of concern or retraction; a v2 of 16 Dec 2026 exists and was not reviewed) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports broadband field-swept FMR (2-17 GHz) and in-plane magnetometry on one Co-doped Fe5GeTe2 crystal (about 28% Co, TC = 335 K). Above 200 K a single mode follows the in-plane Kittel relation, giving an effective g of 2.45 and an effective damping of about 0.15 at 300 K; below about 100-125 K the spectra show additional field-dispersive structure that M(T) at 200 and 1000 Oe does not show. The room-temperature values and the presence of extra structure at low temperature are supported. The quantitative temperature dependence of the anisotropy (K_U reaching -2.5e6 erg/cm^3 at 200 K) and of g_eff rests on a Kittel fit in which g and the effective magnetization cannot be separated below about 275 K, and the 200 K fit misses the paper's own 14 GHz resonance field by 410 Oe. The "two-mode" description, the onset at "approximately 200 K", the abstract's linewidth contrast between the branches, and the labelling of the change as a "dynamical crossover" that magnetometry cannot see go beyond the evidence: at 50 K there are three or four features, no model comparison or onset criterion is shown, the paper's own text calls the individual linewidths unconstrained, and in-plane saturated M(T) is insensitive to the anisotropy and domain changes that move an FMR line. The single most important reason is that the headline interpretation rests on one unresolved crystal and on a decomposition that is not shown to be unique.

**In plain language.** The authors measured how a magnetic crystal absorbs microwaves as it is cooled. At room temperature the response is one broad line, and the numbers derived from it are reasonable. Below about 100 K it develops several lines. The authors call it a "crossover" that ordinary magnetization measurements miss. That the spectrum gets more complicated is clear; how many lines there are, where it starts, how the anisotropy changes, and whether it is a new kind of crossover are not settled by what is shown.

## 2. What the paper establishes

- The sample's Curie temperature is about 335 K (A-02), above the undoped value (A-03), and the room-temperature in-plane resonance follows the Kittel relation with an effective g of about 2.45 and an effective damping of 0.13-0.15 (B-01, B-02, B-03, B-05). The paper labels both as effective, shows the fit and the spectra with their noise, and reproduces them from the quoted parameters to within the reading uncertainty.
- From 225 to 350 K the Kittel parameters of Fig. 5 reproduce the 14 GHz single-mode resonance field of Fig. 4(b) to within 30 Oe (C-01), and the single-mode resonance field falls on cooling (C-01), the linewidth rises toward TC (C-09), and the frequency-dependent linewidth falls on cooling (C-04, narrower form).
- Below about 100 K the 14 GHz spectra show at least two resolved, field-dispersive features (D-02), the low-field branch moves by about 730 Oe on cooling while the high-field branch stays within about 300 Oe (D-04), and the in-plane M(T) curves shown are smooth through 200 K (E-01, E-03, E-04).
- The paper states its limits where it states them: the origin of the mode is not identified (F-05), g_eff and 4 pi M_eff are strongly correlated, the damping is an effective value (B-04, C-02 text), and the points above TC are effective parameters. The measured damping is far above that of Permalloy and CoFeB and above the values for undoped Fe5GeTe2 in the sources opened (C-05, G-06).
- Imported statements that match the cited source: G-02, G-03, G-07 (G-06 matches in range and low-temperature value but not at 300 K).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: Anisotropy and g_eff below about 275 K come from a degenerate fit whose 200 K point misses the paper's own data (C-07, C-08)

At 200-275 K the fitted 4 pi M_eff (5.8-17.7 kOe) is several times the resonance field (2.0-2.5 kOe at 14 GHz), so the frequency dependence fixes mainly the product g^2 M_eff (paper p. 13 says the correlation is strong). Parameter pairs (g, M_eff) = (1.80, 17.7 kOe) and (2.45, 9.55 kOe) give resonance fields that differ by 20 Oe at 9 GHz, 90 Oe at 14 GHz and 170 Oe at 17 GHz against linewidths of about 1 kOe. K_U = (Ms/2)(4 pi Ms - 4 pi M_eff) then depends on the chosen g: from the 14 GHz single-mode field at 200 K (2.01 kOe), K_U = -0.27e6 erg/cm^3 for g = 2.45, -0.85e6 for g = 2.1 and -1.65e6 for g = 1.8, against the plotted -2.5e6. The Kittel pair at 200 K (g = 1.80, 17.7 kOe) predicts 1.60 kOe at 14 GHz against 2.01 kOe in Fig. 4(b), 410 Oe off, whereas the pairs at 225-350 K agree to within 30 Oe (Phase 3, C-01, C-07). Fig. 5(d) has no error bars (the M_eff error alone gives +-0.7e6), the Ms conversion (density) is not stated and with the density derived from [15] gives 5.8 rather than 4.9 kOe, and the quantity is named "magnetocrystalline" although it includes all non-shape terms. The sign (easy-plane) and the growth of |K_U| on cooling hold for fixed or falling g (by a factor of about 9 for g = 2.45 and 2.6 for g = 2.1 between 300 and 200 K, from the 14 GHz single-mode field alone); the size of the change, the -2.5e6 value and the 200 K point do not follow from the data. What would resolve it: Hr(f) at 200-275 K with covariances, the fit repeated with g fixed at its 300 K value, M(H) along c, and error bars on K_U. The same degeneracy qualifies the fall of g_eff to 1.8 (C-02, Minor), alpha at 200 K (C-04, Minor) and M_eff at 200 K (C-06, Minor).

#### I-2: The two-mode description and the onset near 200 K are not shown to be unique or defined (D-01, D-03)

At 50 K and 14 GHz the raw spectrum has a narrow feature at 100-400 Oe, strong features near 1150 and 2050 Oe, and a weak broad one near 3000 Oe (Fig. 3(b), 4(a)); two windowed single-line fits are made, no residual or one-, two- and three-component comparison is shown, and the paper itself says the windowing "biases Hr, and especially ∆H". Between 125 and 175 K the separation of the two fitted components (340-640 Oe) is 0.3-0.6 of their mean widths (about 1100-1250 Oe) and at 175 K is non-monotonic across 13-17 GHz (Fig. S5(a)); T* of about 200 K has no criterion, and the extracted parameters, which stop at 200 K, show no kink there (D-07). What the data do establish is extra dispersive structure below about 100-125 K. What would resolve it: model-comparison fits with residuals over 25-250 K, a stated onset temperature with an uncertainty, spectra from a second cooldown (D-06, Minor) and from a second crystal or field orientation.

#### I-3: The "dynamical crossover" that is "not readily apparent from bulk magnetometry" and the sensitivity statement outrun the comparison (E-02, F-07)

The comparison is one crystal, in-plane saturated M(T) at 200 and 1000 Oe, and a "crossover" that has no onset criterion. Saturated in-plane M(T) measures Ms; it is insensitive to a change in the easy-plane anisotropy or in domain structure, which are the quantities that move an FMR line (and which the paper itself lists as explanations); the 200 Oe curve is below saturation (Fig. S1 caption) and could register such changes, but a gradual change would leave no feature in it either, and no hard-axis or ac measurement is shown. The statement is general ("chemically substituted van der Waals ferromagnets") but no undoped crystal, no second composition and no other substitution was measured, and in the undoped crystal of [8] linewidth broadening at low temperature (attributed to domains) and a drop of the ab-plane FC magnetization between 200 and 100 K occur, although [8] reports no additional resonance. Quench-induced phase separation [39], random Co distribution [30] and stacking disorder in this composition [15] are inhomogeneity candidates the paper does not list. What would resolve it: M(H) and M(T) along c and ac susceptibility on the same crystal; the same protocol on an undoped crystal and a second Co content; field-orientation dependence.

## 4. Minor and cosmetic points

- The abstract says the two branches "exhibit different temperature dependences of their ... linewidths" (D-09, Unsupported, Minor). On p. 13 the text says that below T* "the tail of the neighboring mode broadens the fitted line", assigns no physical meaning to the 150 K maximum, and uses the linewidth "only to show that both components are broad" (0.5-1.5 kOe). The caption of Fig. S5(b) says the individual linewidths "are not well constrained" and the high-minus-low difference "scatters between about -1300 and +650 Oe without systematic dependence". The abstract clause should be removed; the resonance-field contrast (D-04) stands, no other claim or conclusion in the paper depends on the linewidth contrast, and the paper itself states the caveat in the text and the Fig. S5 caption, so the correction leaves every conclusion standing (severity lowered from Major in Phase 7).
- The quoted fit values for alpha (0.15) and Delta H0 (63 Oe) differ from the line drawn in Fig. 2(d) (about 0.134 and 95 Oe) and from a regression on its points (0.127 +- 0.011 and 145 +- 54 Oe); no uncertainty on alpha is given (B-02, B-04).
- The frequency of Fig. 4(b,c) is not stated (14 GHz by recomputation); single-mode Delta H at 300 K is 1480 Oe in Fig. 4(c) and about 1150-1190 Oe at 14 GHz in Fig. 2(d) (C-01, C-09).
- Text units for 4 pi M_eff are wrong by 1000 ("2.7 ± 0.3 Oe at 350 K to 17 ± 3 Oe at 200 K" for kOe); the 200 K uncertainty is 3 in the text and 3.6 in Figs. 5(c), S2(b); alpha at 200 K is 0.096 in the text and 0.091 in Fig. 5(b); the uncertainty on 4 pi Ms in Fig. S2 (+-0.0006 kOe) is not credible (C-04, C-06, Topic 2).
- Fig. S5 caption quotes a range (750 Oe at 12 GHz to 1800 Oe at 17.5 GHz) that is not in its plot (13-17 GHz; 860 to 1400 Oe at 50 K) (D-08).
- Reproducibility over "multiple thermal cycles" is asserted without data (D-06).
- Citation corrections: [16] does not report the statements it is attached to in G-04 and G-05 ([15] does); [30] is a Hall-effect study with no damping in its abstract and is cited for damping (C-05; abstract only, so the full text is not shown to lack damping data); [29] concerns CrX3 and could not be read (C-02, C-03). The Fe1 site preference is a DFT result in [15], and [15] reports stacking disorder at 28% and a change from rhombohedral to primitive stacking with increasing Co, not stabilisation of rhombohedral stacking (G-01). [8] gives alpha_eff of about 0.026 at 300 K (Fig. 5b), peaking at 0.032 near 200 K and falling to 0.007 at 10 K, not the 0.035 at 300 K that the paper attaches to it (G-06).
- The room-temperature g_eff and alpha are 19% and 2.5 times those of undoped Fe5GeTe2 measured in plane in [17], the nearest FMR benchmark, which the paper does not compare against (B-01, B-02, ref [17]).
- The TC of 335 K is 7-12 K above [15]'s 323-328 K by a different definition (A-02).
- The CFGT composition is that of the batch, not of the measured crystal (A-01); there is no data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened in full text this run: [15] (supports G-02, G-03, TC and easy-plane; the Fe1 preference is DFT and the 28% crystal has stacking disorder), [8] (supports the damping range of 0.007-0.032 but not the 0.035 at 300 K, where Fig. 5b gives about 0.026; reports g = 2.05-2.23 and low-temperature domain-related broadening in the undoped crystal), [16] (does not report what [16] is cited for in G-04, G-05), [25] (supports g about 2.1 for Permalloy and the finite-range caution), [17] (undoped room-temperature g = 2.061, alpha = 0.0603, not compared by the paper). Abstract only: [39] (supports in part; quench-induced phase separation in the undoped crystal), [30] (Hall-effect study; could not access for damping). Not reached: [29], [31]. [22], [21], [27], [32]-[35] were checked as records only. All 38 records with a DOI match their entries; no notice on any of them.

## 7. Methods

The room-temperature measurement and analysis (Topics 1, 3 and 5 for 300 K) are sound and clearly described: field-swept dP/dH with lock-in detection, derivative-Lorentzian fits, a Kittel fit whose parameters reproduce the plotted dispersion, linear Delta H(f), and an explicit statement that g and alpha are effective values. The paper labels the points above TC as effective parameters of a field-polarised state and the dependence of g and M_eff on each other as a limit. The gaps are the sample (no characterisation of the measured piece, no geometry), the low-temperature decomposition (no residuals, no model comparison), the Kittel degeneracy at 200-275 K, the comparison with magnetometry (200 Oe curve below saturation, in-plane only), uncertainties on derived quantities, and the absence of a data statement. See 05_methods.md.

## 8. What would settle the open questions

Smallest set that resolves the Major findings (marked *):

1. * Hr(f) with fit covariances at 200-275 K and a K_U(T) with error bars, with g fixed at its 300 K value for comparison (I-1).
2. * One-, two- and three-component fits with residuals and an information criterion over 25-250 K, a stated onset temperature, and spectra from two cooldowns (I-2).
3. Removal of the linewidth-contrast clause from the abstract, or linewidths from a joint fit with covariances (D-09, Minor).
4. * M(T) and M(H) along c, ac susceptibility and the saturation field versus T on the same crystal (I-3).
5. The same FMR protocol on the undoped crystal and a second Co content; field-orientation dependence of the low-temperature lines; a second crystal (I-2, I-3).
6. EDS and diffraction of the measured crystal, and its dimensions and axis orientation (A-01, F-04).
7. Orbital moment by XMCD (B-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: g_eff of approximately 2.45 | established (effective value) |
| B-02: effective damping of approximately 0.15 | established (0.13-0.15; no uncertainty quoted) |
| C-07: anisotropy evolves strongly, increasingly easy-plane toward 200 K | established in part |
| D-01: additional resonance below about 200 K, two-mode response to 25 K | established in part |
| D-04: different temperature dependences of the resonance fields | established |
| E-01: no comparably pronounced anomaly in static magnetization | established |
| E-02: a dynamical crossover not readily apparent from magnetometry | established in part |
| F-07: sensitivity of FMR to chemically substituted vdW ferromagnets | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the crystals used for the FMR measurements correspond to a Co substitution level of app... | 1 | Partially Supported | Minor | Medium |
| A-02 | The minimum of dM/dT evaluates the Curie temperature (TC ) = 335 K. | 1 | Supported | none | High |
| A-03 | This is higher than the 310 K reported for undoped F5GT [6], consistent with the enhanc... | 1 | Supported | none | High |
| B-01 | yield an effective g factor of approximately 2.45 | 2 | Supported | none | Medium |
| B-02 | an effective Gilbert damping parameter of approximately 0.15 near room temperature | 2 | Supported | none | Medium |
| B-03 | The frequency (f) dependence of Hr is well described by the in-plane Kittel relation [2... | 1 | Supported | none | High |
| B-04 | A linear fit of ∆H versus f [Eq. 4] gives a Gilbert damping parameter α = 0.15 and inho... | 1 | Partially Supported | Minor | Medium |
| B-05 | Both gef f and α are large compared with those of conventional 3d ferromagnets. | 2 | Supported | none | Medium |
| B-06 | suggesting a sizable orbital contribution to the magnetic moment mediated by spin orbit... | 2 | Unsupported | Minor | Medium |
| C-01 | the resonance field of the single mode decreases substantially upon cooling, from appro... | 1 | Supported | none | High |
| C-02 | It reaches a maximum of about 2.45 ± 0.03 between 300 and 330 K. It then falls to about... | 2 | Partially Supported | Minor | Medium |
| C-03 | Such a temperature dependence suggests that the effective gyromagnetic response evolves... | 2 | Unsupported | Minor | Medium |
| C-04 | Gilbert damping (α) gradually decreases from ∼ (0.18 − 0.19) at 340-320 K to (∼ 0.096) ... | 2 | Partially Supported | Minor | Medium |
| C-05 | The damping observed in CFGT is relatively large in comparison to both conventional met... | 2 | Supported | none | Medium |
| C-06 | which increases with cooling, from 2.7 ± 0.3 Oe at 350 K to 17 ± 3 Oe at 200 K [Fig. 5(c)] | 2 | Partially Supported | Minor | Medium |
| C-07 | The effective magnetic anisotropy evolves strongly with temperature, with an increasing... | 2 | Partially Supported | Major | Medium |
| C-08 | its magnitude increases considerably upon cooling, reaching approximately (-2.5× 106 ) ... | 2 | Partially Supported | Major | Medium |
| C-09 | Although it decreases overall on cooling, a pronounced broadening is also observed arou... | 1 | Supported | none | Medium |
| D-01 | Below approximately 200 K, an additional resonance emerges and evolves into a distinct ... | 2 | Partially Supported | Major | Medium |
| D-02 | Multiple resonance features are clearly observed and shift systematically with microwav... | 2 | Supported | none | High |
| D-03 | Two distinct resonance features are required to reproduce the experimental response, co... | 2 | Partially Supported | Major | Medium |
| D-04 | The two branches exhibit different temperature dependences of their resonance fields | 2 | Supported | none | Medium |
| D-05 | Below T ∗ , we use the linewidth only to show that both components are broad (∆H ∼ 0.5-... | 1 | Supported | none | Medium |
| D-06 | The low-temperature multimode response was reproducibly observed over multiple thermal ... | 1 | Unsupported | Minor | Medium |
| D-07 | The appearance of the additional mode below approximately 200 K coincides with the temp... | 2 | Unsupported | Minor | Medium |
| D-08 | The resonance fields are more reliable. At 50-100 K, they shift smoothly with frequency... | 1 | Partially Supported | Minor | Medium |
| D-09 | The two branches exhibit different temperature dependences of their ... linewidths | 2 | Unsupported | Minor | High |
| E-01 | the emergence of the additional mode is not accompanied by a comparably pronounced anom... | 2 | Supported | none | Medium |
| E-02 | These results reveal a dynamical crossover in CFGT that is not readily apparent from bu... | 2 | Partially Supported | Major | Medium |
| E-03 | The absence of a comparable feature in static magnetization therefore argues against si... | 2 | Supported | none | Medium |
| E-04 | the composition x ≈ 0.28 does not exhibit the pronounced static low-temperature magneti... | 1 | Supported | none | High |
| F-01 | the low-field mode is unlikely to originate simply from the measurement noise or fittin... | 2 | Partially Supported | Minor | Medium |
| F-02 | instead indicates a modification of the magnetic state or magnetic energy at low temper... | 2 | Unsupported | Minor | Medium |
| F-03 | indicating a genuine dynamical excitation rather than an artifact of spectral broadening | 2 | Partially Supported | Minor | Medium |
| F-04 | the complex and inequivalent Fe/Co magnetic environments of CFGT provide a plausible se... | 2 | Unsupported | Minor | Medium |
| F-05 | the present measurements do not uniquely identify the microscopic origin of the additio... | 1 | Supported | none | High |
| F-06 | The concurrent evolution of the anisotropy and the emergence of the multimode FMR respo... | 2 | Unsupported | Minor | Medium |
| F-07 | highlight the sensitivity of FMR to the magnetic behavior of chemically substituted van... | 2 | Partially Supported | Major | Medium |
| F-08 | the temperature-dependent spin dynamics and magnetic relaxation processes of (CFGT) rem... | 1 | Supported | none | Medium |
| G-01 | Cobalt (Co) preferentially occupies Fe1 sites and has been reported to stabilize a rhom... | 1 | Partially Supported | Minor | High |
| G-02 | For a Co concentration of x ≈ 0.28, the magnetic easy axis changes from out-of-plane in... | 1 | Supported | none | High |
| G-03 | the low-temperature magnetic anomaly observed near 120 K in pristine F5GT is suppressed... | 1 | Supported | none | High |
| G-04 | The absence of a corresponding anomaly in static magnetization suggests that the magnet... | 1 | Partially Supported | Minor | High |
| G-05 | Co-doped in F e5 GeT e2 (CFGT) provides a route to stabilizing an easy-plane ferromagne... | 1 | Partially Supported | Minor | High |
| G-06 | bulk metallic F e5 GeT e2 shows a considerably larger of approx. 0.035 at 300 K, decrea... | 1 | Partially Supported | Minor | High |
| G-07 | the typical value of gef f ≈ 2.1 for 3d metals [25] | 1 | Supported | none | Medium |
| G-08 | conventional in-plane metallic ferromagnets typically show damping values one to two or... | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [15] A. F. May et al., Phys. Rev. Mater. 4, 074008 (2020); arXiv:2006.10116 | full_text | confirmed |
| C-002 | [8] L. Alahmed et al., 2D Mater. 8, 045030 (2021); arXiv:2103.13433 | full_text | corrected |
| C-003 | [16] J. Sampaio et al., Nano Lett. 25, 14341 (2025); arXiv:2503.18689 | full_text | confirmed |
| C-004 | [25] J. M. Shaw et al., J. Appl. Phys. 114, 243906 (2013); arXiv:1310.7515 | full_text | confirmed |
| C-005 | [17] A. Bera et al., Phys. Rev. B 110, 224401 (2024); arXiv:2406.13273 | full_text | confirmed |
| C-006 | [39] H. Ni et al., Adv. Mater. 38, e15150 (2026) | abstract | confirmed |
| C-007 | [30] Z. Wu et al., Appl. Phys. Lett. 123, 192403 (2023) | abstract | confirmed |
| C-008 | [29] N. Jiang et al., Phys. Rev. B 113, 184437 (2026) | metadata | unverified |
| C-009 | [31] X. Shen et al., J. Magn. Magn. Mater. 528, 167772 (2021) | metadata | unverified |
| C-010 | [22] S. S. Kalarickal et al., J. Appl. Phys. 99, 093909 (2006) | metadata | unverified |
| C-011 | [21] M. Harder et al., Phys. Rev. B 84, 054423 (2011) | metadata | unverified |
| C-012 | [27] R. D. McMichael et al., Phys. Rev. Lett. 90, 227601 (2003) | metadata | unverified |
| C-013 | [33] Y. Zhao et al., Sci. Rep. 6, 22890 (2016) | metadata | unverified |
| C-014 | [34] X. Liu et al., J. Appl. Phys. 110, 033910 (2011) | metadata | unverified |
| C-015 | [35] A. Conca et al., J. Appl. Phys. 113, 213909 (2013) | metadata | unverified |
| C-016 | [32] S. Pal et al., Rev. Sci. Instrum. 93, 083909 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- The paper's own raw data and fit residuals were not available; every number is read from a figure (+-30 Oe on the 300 dpi crops) or from the text, and the recomputations (Kittel, K_U, alpha decomposition) use those readings. They are not a refit.
- Sources not opened: [29], [31] (could not be reached), [22], [21], [27], [32]-[35] (records only); [30] and [39] were read at abstract level through the Crossref record. Statements that rest on them are marked unverified or Medium/Low confidence (B-05, C-05, G-08).
- v2 of the paper (16 Dec 2026) exists on arXiv and was not read; this review applies to v1.
- The literature search for earlier FMR work on Co-doped Fe5GeTe2 was limited to arXiv (F-08).
- Densities and the g-moment relation used in some checks are from [15] (cell parameters) and from textbook recall (flagged where used); the sign conventions in K_U follow the paper.
- Phases 0-6 were run in one context; Phase 7 is by a separate agent (see 07_verification.md).
