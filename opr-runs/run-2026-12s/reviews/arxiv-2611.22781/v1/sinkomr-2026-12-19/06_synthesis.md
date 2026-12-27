# Review of "Canonical spin glass behavior and memory effects in van der Waals magnet (Fe0.55Ni0.45)3GaTe2"

| | |
|---|---|
| Paper | arXiv:2611.22781, version v1 (submitted 17 Nov 2026) |
| Notices on the paper | none found (arXiv listing checked 2026-12-19; no comment, journal reference or notice) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: eight outside sources were opened in full text and support the statements attached to them (C-001 to C-008, with C-007 the preprint of the paper's [37]); the paper's own sources [40]–[42] (canonical δTf values), [62], [63], [55], [35], [19] and the ranges for τ0, zν, Ea/kBT0, α and β were not opened. No Critical or Contradicted verdict rests on an unopened source.

## 1. Summary

The paper reports dc magnetization, ac susceptibility, relaxation and memory measurements on one (Fe0.55Ni0.45)3GaTe2 crystal and concludes that it is a canonical spin glass with Tf ≈ 45.5 K, whose ZFC memory excludes superparamagnetism and whose asymmetric response to temperature cycles favours the hierarchical over the droplet model. The measurements establish glassy freezing near 45.5 K: a ZFC/FC maximum, a χ′ peak that moves by about 1 K over three decades of frequency (δTf ≈ 0.0071, recomputed), slow relaxation, and FC and ZFC memory. They do not establish the stronger readings. The most important reason is that the discriminating step is missing in each: the power-law and Vogel-Fulcher parameters that are said to classify the glass are not reproduced by the paper's own figure or are set by an unstated f0 (I-2); nothing separates an atomic spin glass from interacting ferromagnetic clusters, in a compound with θCW = +78.6 K and a large 5 K magnetization (I-3); and the temperature-cycling protocol used to choose between hierarchical and droplet models is reproduced by non-interacting particles and was applied at one temperature and one step per sign (I-1).

**In plain language.** The authors cooled a metallic magnetic crystal and showed that its magnetism freezes into a disordered, glass-like state near 45 K, and that it remembers parts of its temperature history. That much is well supported. They go further and say it is a particular, textbook kind of glass, and that its memory behaviour decides between two theories of glasses. The measurements shown cannot make either of those calls, because the same signals appear in other, simpler systems, and the numbers they use to classify the glass depend on choices the paper does not state.

## 2. What the paper establishes

- Sample and structure (A-03, A-05): c-axis oriented plates with (Fe+Ni):Ga:Te close to 3:1:2 (A-01 gives x = 0.47 from the table, at the edge of the printed 0.45 ± 0.02); Ni site occupancy follows the earlier work [37] (checked in its preprint, C-007).
- dc magnetization (B-01 to B-04): a common ZFC/FC maximum at 45.5 K with bifurcation below about 35 K, an open, non-saturating M(H) loop at 5 K (13.7 emu/g at 5 T, 1.2 µB per formula unit), and a Curie-Weiss fit that reproduces the plotted line (1/χ at 350 K recomputes to 79.8 against about 82 read). The hedged statement of a "possible spin-glass-like phase" at Tf = 45.5 K stands (B-03).
- ac susceptibility (C-01, C-03, C-04): the χ′ peak moves up by 0.99 ± 0.04 K between 1 and 999 Hz; δTf recomputes to 0.0071 (the paper gives 0.0072, quoted without uncertainty, about ±10% by my estimate), within the 0.0045 to 0.01 range the paper quotes. T0 ≈ 43 to 44 K is robust to the fit choices (C-08).
- Relaxation and memory (D-01, D-03, D-06, D-07, E-01 to E-03, E-05, F-02): slow, stretched-exponential relaxation at 5 K (β ≈ 0.35); a TRM exponent n of 0.85 to 0.87 between 5 and 15 K and two fields; FC memory steps and ZFC memory dips (about 1.4% at 10 K, 4% at 25 K); return to the earlier magnetization after a −10 K step and no return after a +10 K step. The claim that the dynamics are glassy (F-02) stands.
- Methods done well: the growth recipe and magnetometry protocols are described step by step and are repeatable in principle; the paper itself states that FC memory is not specific to spin glasses, and it uses the ZFC stopped-cooling test, which is the one of its protocols that separates interacting from non-interacting systems (C-001); numbers such as δTf, α and Ea/kBT0 recompute from the paper's own values.

## 3. Main problems

### 3.1 Critical

#### I-1: Temperature-cycling results do not choose between the hierarchical and droplet models (F-04, E-06, F-05)

The headline claim F-04 is that the asymmetric response to negative and positive cycles "favors the hierarchical model of memory effects over the droplet model". The evidence is Figs. 9 to 11: after a −10 K step at 20 K the magnetization returns to its earlier value (E-03), after a +10 K step it does not (E-05). Four problems.
(a) The protocol is the one of Sun et al. [63], and the opened literature shows that its outcomes are produced without spin-glass dynamics: Sasaki et al. (C-001) find all the results of Sun et al. "qualitatively reproducible" in non-interacting superparamagnets and write that these effects "are not a sufficient proof for the existence of spin-glass dynamics"; Sasaki et al. (C-003) and Zheng and Zhang (C-004) reproduce the curves with isolated and with dilute Co particles. A broad barrier distribution freezes under cooling and relaxes further under heating, whatever model describes the interactions.
(b) The model premise is not established (F-05): the paper says the droplet model restores the original configuration after heating, without saying which variant of the model it means. Jönsson, Yoshino and Nordblad (C-005) analyse a canonical spin glass with the droplet model including temperature chaos and report that "positive and negative temperature shifts cause an equivalent restart of aging (rejuvenation) in terms of dynamical length scales", and note that the droplet picture also allows memory ("ghost domains"). The statement fits the droplet model without chaos (fully accumulative aging). For the variant with chaos and ghost domains no source opened here states the prediction for a +10 K step, and C-005 studied only small shifts (|ΔT/Tg| < 0.012, against 0.22 here), so (b) weakens the paper's premise but does not by itself decide the matter; the finding rests on (a), (c) and (d).
(c) The "rejuvenation" in the positive cycle (E-06) is not visible: in Fig. 11 the t3 curves are flat (ZFC changes by about 0.4%, against 23% in t1), so the data show lost memory but no restart of relaxation.
(d) One temperature (T/Tf = 0.44), one |ΔT| = 10 K (|ΔT|/Tf = 0.22) and no quantitative analysis; the claim is of tier 3 (it takes a side in an open question about spin-glass models) and needs the strongest evidence.
What would resolve it: a series of positive and negative steps at several temperatures, analysed against both models, with a non-interacting particle control measured the same way (section 8).

### 3.2 Major

#### I-2: The dynamic-scaling parameters are not reproduced or constrained (C-05, C-08)

The abstract's τ0 = 2×10−13 s, zν = 8.1, T0 = 43 K, Ea/kB = 81 K and Ea/kBT0 = 1.88 are said to lie "well within the range associated with a canonical spin glass". Read from Fig. 3(b) at 600 dpi, the drawn line has slope −8.5 ± 0.3 and, extended to log t = 0, gives τ0 ≈ 5×10−15 s (about 2.5×10−14 s with slope 8.1); a least-squares line through the seven plotted points gives zν = 9.3 and τ0 ≈ 3×10−16 s. The fit has three free parameters (τ0, zν, TSG; TSG is not stated, the plotted t values imply 45.3 ± 0.1 K), no uncertainties are given, and the points cover only 0.35 decade of reduced temperature, so the extrapolated τ0 moves by about 1.5 decades per unit of zν; a grid over TSG leaves zν between about 3 and 50 at nearly equal fit quality. For the Vogel-Fulcher fit, f0 is not stated; the x axis of Fig. 3(c) implies f0 ≈ 5×10^12 Hz, with which I reproduce Ea/kB = 81 K and T0 = 43.6 K, but over f0 = 10^9 to 10^16 Hz Ea/kB runs from 36 to 137 K and Ea/kBT0 from 0.8 to 3.2 at equal fit quality. T0 and δTf are the robust results. The τ = 1/f convention (against 1/2πf) also shifts τ0 by 0.8 decade. The conclusion that τ0 is orders below the cluster-glass range stands; its use as a precise classification does not. What would resolve it: TSG, f0, uncertainties and covariance, and a wider frequency range.

#### I-3: "Canonical" is not separated from an interacting-cluster glass (F-01, D-08, F-03)

Glassy freezing is shown; a canonical spin glass (frozen individual atomic spins) is a stronger statement, and the evidence does not separate it from a cluster or superspin glass. δTf = 0.0072 lies in the middle of the quoted canonical values (0.0045 to 0.01) and the paper gives no δTf range for cluster glasses; the fit parameters are not constrained (I-2); Ea/kBT0 = 1.88 lies below the quoted 2 to 3; the TRM exponent test (D-08) uses T/Tf ≤ 0.33, below the range in which the cited cluster-like system is reported to change (n = 1.01 at 0.2 T* and about 1 at low fields, 1.24 at 0.69 T*, nothing in between; C-002), so constancy over 5 to 15 K does not test the contrast, and it uses a nanoparticle-assembly model; and the ZFC memory dips (F-03) exclude a non-interacting superparamagnet (as in C-001) but C-001's own interacting example is a nanoparticle superspin glass. Against this, θCW = +78.6 K ≫ Tf, M(5 K) ≈ 10 emu/g at 1 T with an open loop, and a ferromagnetic neighbour at x = 0.28 with Tc ≈ 50 K (C-007) point to substantial ferromagnetic correlations. None of the usual discriminating measurements is shown: non-linear susceptibility with critical scaling, field dependence of Tf, heat capacity, local probes. The claim should be narrowed to glassy freezing with parameters in the spin-glass range; "establishes" for the ZFC memory (F-03) should be narrowed to "excludes a non-interacting superparamagnet". What would resolve it: χ3 or Tf(H), with a reference canonical and cluster glass.

#### I-4: Aging is not demonstrated (D-05)

The S(t) curve is shown for one waiting time (3000 s) with its maximum at 3000 s. For the stretched exponential of Eq. 5, S(t) peaks at t = τ whatever tw; the paper's fits give τ = 2797 s (tw = 100 s) and 3411 s (tw = 5000 s). The ratio 1.22 for a 50-fold change in tw corresponds to an effective-time exponent of about 0.05, against 0.8 to 0.9 and an S(t) maximum following tw in canonical spin glasses (C-006); the two M(t) curves differ in level by as much as their relaxation amplitude. This is an order-of-magnitude comparison, since the fitted τ is not the effective age. The statement of aging in the abstract's dynamics paragraph and conclusion should be dropped or backed by several waiting times. What would resolve it: relaxation at three to five waiting times.

## 4. Minor and cosmetic points

- A-01: Ni/(Fe+Ni) from the EDXS table is 0.472; the "nominal" x from the flux is 0.33; no spread over crystals is given and the measured crystal is not identified.
- A-02, A-04: the maps are at 10 µm scale and a (00l) scan shows orientation, not in-plane single-crystallinity.
- B-05: "found to be ferromagnetic" (conclusion) against "suggests" (text); θCW gives the net sign only.
- C-02, C-07, C-09: a frequency-dependent peak does not separate glass types; "well within the range" (abstract) against "around the range 2-3" (text) for Ea/kBT0 = 1.88.
- D-02, E-04: halting steps show slow relaxation, not a glass-specific property; memory robustness is shown at one temperature and one step.
- E-02: the ZFC memory dips carry no noise estimate and the cooling rate of the reference run is not stated; the 10 K dip is about as large as the 3 K baseline offset.
- G-01: the claim that earlier evidence was "only" the ac peak shift could not be checked ([35] was not reachable).
- Not stated: field direction relative to c, sample mass, number of crystals, remanent-field handling, Curie-Weiss fit range, how Tf was extracted from χ′(T) on a 1 K grid, data and code availability.
- Absolute levels do not line up across figures (section 7, Topic 6): 0.045 emu/g (Fig. 5a) against ZFC(5 K) = 0.08 (Fig. 2); ZFC + TRM at 20 K = 0.56 to 0.57 against FC(20 K) = 0.40; ZFC(30 K) in Fig. 11 (0.55) above FC(30 K) in Fig. 2 (0.46). Not shown to be errors; Fig. 5(b)'s inset shows 30% relaxation against 4 to 5% in Fig. 5(a).
- Cosmetic: 1/χ axis unit printed as emu mol−1 Oe−1; "Parkin et al.", "Chen et al.", "Kurebayashi et al." and "Zhang et al." in the introduction differ from the first authors of [32], [35], [28], [29]; "non-equillibrium"; Tf is used for both the dc and ac peak.

## 5. Concerns raised at intake

Not applicable: standard review. The intake question could not be asked (automated run).

## 6. References

- [58] Sasaki et al. (C-001, opened): supports the use of ZFC memory to exclude a non-interacting superparamagnet; does not separate atoms from interacting clusters, and reports the cycling-protocol results in superparamagnets (supports in part).
- [56] Rivadulla et al. (C-002, opened as preprint): the qualitative contrast in n holds, in a temperature window the paper does not reach (supports in part).
- [63] Sun et al.: not opened; three published Comments were (C-003, C-004, C-008) and report the protocol's results in non-interacting systems.
- [37] Yuan et al. (C-007, opened as preprint): supports the site-occupancy statement.
- [62], [40]–[42], [55], [35], [19], [48], [51]–[54]: not opened; records match where checked (19 DOIs through the record check; none carries a notice).
- Outside sources the paper does not cite but the findings use: C-003, C-004, C-005 (Jönsson et al.), C-006 (Vincent et al.), C-008.
- Phase 7 (separate context): the quotations of C-001 to C-008 were re-checked against the saved texts; the records of all sources with an identifier were looked up (32 of 39 entries match; the other seven have no identifier, one of them, the book [41], has only a reprint record). C-016 to C-039 are the paper's other references named in phases 1 to 6; all stay unverified.

## 7. Methods

- Growth and characterisation: repeatable recipe; composition spread, in-plane crystallinity and nanoscale distribution not shown.
- dc magnetometry: results as stated; field direction, mass, remanent field and fit range not given.
- ac scaling: δTf and T0 are sound; τ0, zν, Ea and Ea/kBT0 are not constrained or are not reproduced by the plotted line.
- Relaxation and aging: one waiting time for S(t); n measured over a narrow T range.
- Memory protocols: the ZFC stopped-cooling test is the informative one; the cycling protocol is not specific.
- Cross-figure consistency: levels do not line up (section 4).
- Replication and statistics: one crystal; no parameter uncertainties; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical finding (I-1): positive and negative temperature steps of several sizes at two or three temperatures, analysed quantitatively, with a non-interacting-particle control.
1. For I-1: that series, plus the relaxation rate in the third interval compared with a fresh quench at the same temperature.
2. For I-2: TSG, f0, uncertainties and covariance for both fits; peak positions with uncertainties; a wider frequency range (for example 0.1 Hz to 10 kHz).
3. For I-3: non-linear susceptibility χ3 with critical scaling, or the field dependence of Tf; heat capacity; reference canonical and cluster glasses measured the same way; TRM n up to T/Tf ≈ 0.7.
4. For I-4: ZFC relaxation at three to five waiting times with S(t) against tw.
5. Disclosure: field direction, mass, magnet reset, fit ranges, cooling rates of reference runs, noise on ΔM, number of crystals, raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: possible spin-glass-like phase, Tf ≃ 45.5 K | established |
| C-03: δTf = 0.0072 | established |
| C-05: τ0 = 2×10−13 s, zν = 8.1 | established in part |
| C-08: Ea/kB = 81 K, T0 = 43 K | established in part |
| F-01: canonical spin glass | established in part |
| F-02: non-equilibrium dynamics confirm glassy behaviour | established |
| F-03: ZFC memory shows cooperative interaction, not superparamagnetism | established in part |
| F-04: asymmetry favours hierarchical over droplet model | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition x = 0.45 ± 0.02 | 1 | Partially Supported | Minor | High |
| A-02 | Homogeneous distribution | 1 | Partially Supported | Minor | High |
| A-03 | c-axis orientation | 1 | Supported | none | High |
| A-04 | XRD confirms single-crystalline nature | 1 | Partially Supported | Minor | High |
| A-05 | Ni site occupancy | 1 | Supported | none | Medium |
| B-01 | ZFC and FC maximum and bifurcation | 1 | Supported | none | High |
| B-02 | M(H) at 5 K | 1 | Supported | none | High |
| B-03 | Spin-glass-like phase and Tf = 45.5 K | 1 | Supported | none | High |
| B-04 | Curie-Weiss parameters | 1 | Supported | none | Medium |
| B-05 | Ferromagnetic interaction | 1 | Partially Supported | Minor | Medium |
| C-01 | Peak shifts with frequency | 1 | Supported | none | High |
| C-02 | Peak shift indicates a spin glass | 1 | Partially Supported | Minor | High |
| C-03 | δTf = 0.0072 | 1 | Supported | none | Medium |
| C-04 | Comparison with canonical δTf values | 1 | Supported | none | Medium |
| C-05 | τ0 = 2×10−13 s and zν = 8.1 | 2 | Partially Supported | Major | Medium |
| C-06 | Ranges for canonical and cluster glasses | 1 | Supported | none | Low |
| C-07 | Parameters "well within" the canonical range | 2 | Partially Supported | Minor | Medium |
| C-08 | Vogel-Fulcher parameters | 2 | Partially Supported | Major | Medium |
| C-09 | Ea/kBT0 = 1.88 "around" 2 to 3 | 1 | Partially Supported | Minor | Medium |
| C-10 | Tholence α = 0.055 | 1 | Supported | none | Low |
| D-01 | Steps at the halts | 1 | Supported | none | High |
| D-02 | Steps show glassy dynamics | 1 | Partially Supported | Minor | High |
| D-03 | Stretched-exponential fit values | 1 | Supported | none | Medium |
| D-04 | β matches glassy systems | 1 | Supported | none | Low |
| D-05 | The system ages and retains memory of tw | 2 | Partially Supported | Major | Medium |
| D-06 | TRM exponents | 1 | Supported | none | Medium |
| D-07 | n independent of T and field | 1 | Supported | none | Medium |
| D-08 | Constant n signals a canonical spin glass | 2 | Unsupported | Major | Medium |
| E-01 | FC memory | 1 | Supported | none | High |
| E-02 | ZFC memory dips | 1 | Supported | none | Medium |
| E-03 | Negative cycle returns to the earlier value | 1 | Supported | none | High |
| E-04 | Memory is robust below Tf | 1 | Partially Supported | Minor | High |
| E-05 | Positive cycle shows no memory | 1 | Supported | none | High |
| E-06 | Heating "rejuvenates" the relaxation | 2 | Unsupported | Major | Medium |
| F-01 | A canonical spin glass | 2 | Partially Supported | Major | Medium |
| F-02 | Non-equilibrium dynamics confirm glassy behaviour | 1 | Supported | none | Medium |
| F-03 | ZFC memory excludes superparamagnetism | 2 | Partially Supported | Major | Medium |
| F-04 | Asymmetry favours the hierarchical model | 3 | Unsupported | Critical | Medium |
| F-05 | What the droplet model predicts | 2 | Partially Supported | Major | Low |
| G-01 | Prior work on glassy behaviour in (Ni,Fe)3GaTe2 | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sasaki, Jönsson, Takayama, Mamiya, Aging and memory effects in superparamagnets and superspin glasses, PRB 71, 104405 (2005); arXiv:cond-mat/0406546 (the paper's [58]) | full text (preprint) | confirmed |
| C-002 | Rivadulla, López-Quintela, Rivas, Origin of the glassy magnetic behavior of the phase segregated state of the perovskites, PRL 93, 167206 (2004); preprint arXiv:cond-mat/0403686 (the paper's [56]) | full text (preprint) | confirmed |
| C-003 | Sasaki, Jönsson, Takayama, Nordblad, Comment on "Memory Effects in an Interacting Magnetic Nanoparticle System", arXiv:cond-mat/0311264 | full text | confirmed |
| C-004 | Zheng, Zhang, Comment on "Memory Effects in an Interacting Magnetic Nanoparticle System", PRL 93, 139702 (2004); arXiv:cond-mat/0403368 | full text | confirmed |
| C-005 | Jönsson, Yoshino, Nordblad, Symmetrical temperature-chaos effect with positive and negative temperature shifts in a spin glass, PRL 89, 097201 (2002); arXiv:cond-mat/0203444 | full text | confirmed |
| C-006 | Vincent, Hammann, Ocio, Bouchaud, Cugliandolo, Slow dynamics and aging in spin-glasses, arXiv:cond-mat/9607224 | full text | confirmed |
| C-007 | Yuan et al., Direct visualization of the impurity occupancy road map in Ni-substituted van der Waals ferromagnet Fe3GaTe2, Nano Lett. 25, 4260 (2025); preprint arXiv:2405.07156 (the paper's [37]) | full text (preprint) | confirmed |
| C-008 | Chakravarty, Frydman, Bandyopadhyay, Dattagupta, Sengupta, Comment on "Memory Effects in an Interacting Magnetic Nanoparticle System", arXiv:cond-mat/0403574 | full text | confirmed |
| C-009 | Sun, Salamon, Garnier, Averback, Memory effects in an interacting magnetic nanoparticle system, PRL 91, 167206 (2003) (the paper's [63]) | metadata | unverified |
| C-010 | Lefloch, Hammann, Ocio, Vincent, Can aging phenomena discriminate between the droplet model and a hierarchical description in spin glasses?, EPL 18, 647 (1992) (the paper's [62]) | metadata | unverified |
| C-011 | Mulder, van Duyneveldt, Mydosh, Frequency and field dependence of the ac susceptibility of the AuMn spin-glass, PRB 25, 515(R) (1982) (the paper's [40]) | metadata | unverified |
| C-012 | Zhu et al., Effect of Co or Ni substitution on magnetism in the layered van der Waals ferromagnet Fe3GaTe2, PRB 109, 104402 (2024) (the paper's [35]) | metadata | unverified |
| C-013 | Ulrich, García-Otero, Rivas, Bunde, Slow relaxation in ferromagnetic nanoparticles: Indication of spin-glass behavior, PRB 67, 024416 (2003) (the paper's [55]) | metadata | unverified |
| C-014 | Souletie, Tholence, Critical slowing down in spin glasses and other glasses: Fulcher versus power law, PRB 32, 516(R) (1985) (the paper's [48]) | metadata | unverified |
| C-015 | Bag, Baral, Nath, Cluster spin-glass behavior and memory effect in Cr0.5Fe0.5Ga, PRB 98, 144436 (2018) (the paper's [19]) | metadata | unverified |
| C-016 | J. A. Mydosh, Spin glasses: an experimental introduction (Taylor & Francis / CRC Press, 1993) (the paper's reference, named in phases 1 to 6) | none | unverified |
| C-017 | C. Tien, C. H. Feng, C. S. Wur, J. J. Lu, Ce2CuGe3: A nonmagnetic atom-disorder spin glass, Phys. Rev. B 61, 12151 (2000) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-018 | P. C. Hohenberg, B. I. Halperin, Theory of dynamic critical phenomena, Rev. Mod. Phys. 49, 435 (1977) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-019 | R. Laiho, E. Lähderanta, J. Salminen, K. Lisunov, V. Zakhvalinskii, Spin dynamics and magnetic phase diagram of La1-xCaxMnO3, Phys. Rev. B 63, 094405 (2001) (the paper's reference, named in phases 1 to 6) | none | unverified |
| C-020 | A. Malinowski, V. Bezusyy, R. Minikayev, P. Dziawa, Y. Syryanyy, M. Sawicki, Spin-glass behavior in Ni-doped La1.85Sr0.15CuO4, Phys. Rev. B 84, 024409 (2011) (the paper's reference, named in phases 1 to 6) | none | unverified |
| C-021 | D. Nam, R. Mathieu, P. Nordblad, N. Khiem, N. Phuc, Spin-glass dynamics of La0.95Sr0.05CoO3, Phys. Rev. B 62, 8989 (2000) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-022 | S. Ghara, B.-G. Jeon, K. Yoo, K. H. Kim, A. Sundaresan, Reentrant spin-glass state and magnetodielectric effect in the spiral magnet BiMnFe2O6, Phys. Rev. B 90, 024413 (2014) (the paper's reference, named in phases 1 to 6) | none | unverified |
| C-023 | Y. Yeshurun, J. Tholence, J. Kjems, B. Wanklyn, Spin dynamics in the anisotropic spin glass Fe2TiO5, J. Phys. C 18, L483 (1985) (the paper's reference, named in phases 1 to 6) | none | unverified |
| C-024 | J.-L. Tholence, Recent experiments about the spin-glass transition, Physica B+C 126, 157 (1984) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-025 | N. Khan, A. Midya, P. Mandal, D. Prabhakaran, Critical exponents and irreversibility lines of La0.9Sr0.1CoO3 single crystal, J. Appl. Phys. 113 (2013) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-026 | J. Lago, S. Blundell, A. Eguia, M. Jansen, T. Rojo, Three-dimensional Heisenberg spin-glass behavior in SrFe0.90Co0.10O3, Phys. Rev. B 86, 064412 (2012) (the paper's reference, named in phases 1 to 6) | none | unverified |
| C-027 | D. Chu, G. Kenning, R. Orbach, Dynamic measurements in a Heisenberg spin glass: CuMn, Phys. Rev. Lett. 72, 3270 (1994) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-028 | S. Pakhira, C. Mazumdar, R. Ranganathan, S. Giri, M. Avdeev, Large magnetic cooling power involving frustrated antiferromagnetic spin-glass state in R2NiSi3 (R=Gd, Er), Phys. Rev. B 94, 104414 (2016) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-029 | N. Khan, P. Mandal, D. Prabhakaran, Memory effects and magnetic relaxation in single-crystalline La0.9Sr0.1CoO3, Phys. Rev. B 90, 024421 (2014) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-030 | D. S. Fisher, D. A. Huse, Nonequilibrium dynamics of spin glasses, Phys. Rev. B 38, 373 (1988) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-031 | H. Yoshino, A. Lemaître, J.-P. Bouchaud, Multiple domain growth and memory in the droplet model for spin-glasses, Eur. Phys. J. B 20, 367 (2001) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-032 | V. S. Dotsenko, Fractal dynamics of spin glasses, J. Phys. C 18, 6023 (1985) (the paper's reference, named in phases 1 to 6) | none | unverified |
| C-033 | G. Zhang et al., Above-room-temperature strong intrinsic ferromagnetism in 2D van der Waals Fe3GaTe2 with large perpendicular magnetic anisotropy, Nat. Commun. 13, 5067 (2022) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-034 | B. Pal et al., Realization of a spin glass in a two-dimensional van der Waals material, Science 392, 624 (2026) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-035 | S. Gupta, S. Chakraborty, S. Pakhira, A. Biswas, et al., Experimental observation of spin glass state in the highly disordered quaternary Heusler alloy FeRuMnGa, Phys. Rev. B 107, 184408 (2023) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-036 | S. Mugiraneza, A. M. Hallas, Tutorial: a beginner's guide to interpreting magnetic susceptibility data with the Curie-Weiss law, Commun. Phys. 5, 95 (2022) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-037 | A. K. Hartmann, A. P. Young, Lower critical dimension of Ising spin glasses, Phys. Rev. B 64, 180404 (2001) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-038 | S. Khan et al., Spin-glass states generated in a van der Waals magnet by alkali-ion intercalation, Adv. Mater. 36, 2400270 (2024) (the paper's reference, named in phases 1 to 6) | metadata | unverified |
| C-039 | G. Drachuck et al., Effect of nickel substitution on magnetism in the layered van der Waals ferromagnet Fe3GeTe2, Phys. Rev. B 98, 144434 (2018) (the paper's reference, named in phases 1 to 6) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists for the paper; none was missing. Data and code are not available, so every number from a figure in this review was read from the PDF (the reading uncertainty is stated where used) and the refits in I-2 use those readings.
- Sources not opened: [62], [63], [40]–[42], [55], [35], [19], [44]–[54], [57], [59]–[61]. Statements in the paper that rest on them (the canonical δTf values, the τ0, zν, Ea/kBT0, α and β ranges, the droplet-model prediction in its original form) were judged on arithmetic or on the opened sources and carry Low or Medium confidence where noted. The manufacturer's low-field magnetometry notes were not reachable, so P-30 rests on judgement.
- Two sources were read as arXiv preprints and may differ from the published versions (C-002, C-007; C-001 is the v2 preprint).
- Values read from the figures (Figs. 2, 3, 5, 8, 11) carry ± 0.01 emu/g, ± 0.03 K and ± 0.003 in log t as stated; the S(t) and M(0) questions (Q-7) could not be settled without the data.
- This is an AI-assisted draft for a qualified person to check.
