# Review of "Canonical spin glass behavior and memory effects in van der Waals magnet (Fe0.55Ni0.45)3GaTe2"

| | |
|---|---|
| Paper | arXiv:2611.22781, version v1 (17 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports dc magnetization, ac susceptibility, relaxation and memory measurements on single crystals of (Fe1−xNix)3GaTe2 with x ≈ 0.45, and concludes that the compound is a canonical spin glass with Tf ≈ 45.5 K, that the glassy state is collective and not superparamagnetic, and that its response to temperature cycles favours the hierarchical model over the droplet model. The first layer of this holds: the data show spin-glass-like freezing, with a frequency-dependent χ′ maximum, slow relaxation, and a memory dip after zero-field stops that independent moments do not give. The step to "canonical" holds only in part: it rests on placing fitted parameters inside literature windows, and the key parameter, τ0, is not reproduced by the paper's own Fig. 3(b), carries no uncertainty, and moves by many decades with an unstated fit parameter. The choice between the hierarchical and droplet models does not hold: the asymmetry it rests on is reproduced by non-interacting, thermally activated moments, as published Comments on the source protocol and the paper's own Ref. [58] show. The single most important reason is that the classification and the model choice rest on tests that cannot discriminate, while the measurements that can discriminate (the ZFC memory test) support only the weaker statement.

**In plain language.** The material does freeze into a disordered magnetic state below about 46 K, and the paper shows this in several convincing ways. The paper goes further and says which kind of frozen state it is and which theory describes it. Those two further steps are not established: one relies on fitted numbers that do not match the paper's own plot and are very uncertain, and the other relies on an experiment that gives the same result for much simpler systems. The measurements themselves look sound; the conclusions drawn from them go beyond what they can show.

## 2. What the paper establishes

- **Freezing with irreversibility (B-01, B-02, B-03).** ZFC and FC curves peak at 45.5 ± 0.5 K and separate below; M(H) at 5 K is weakly hysteretic and unsaturated at 5 T. Shown directly in Fig. 2.
- **Net ferromagnetic interaction (B-04 in part, B-05).** A modified Curie-Weiss fit gives θCW ≈ +79 K; the sign is robust.
- **Frequency-dependent χ′ maximum (C-01, C-02).** The maximum moves from 46.4 K at 1 Hz to 47.4 K at 999 Hz. With the memory result this indicates a spin-glass-like state.
- **A small frequency shift (C-03 in part, C-04).** δTf ≈ 0.005 to 0.007, of the size reported for canonical spin glasses and far below that of a superparamagnet.
- **Slow, non-exponential relaxation (D-01, D-02 in part, D-03, D-06).** Clean relaxation curves over 10⁴ s, described by a stretched exponential and, for the thermoremanent decay, by a power-law rate with n ≈ 0.86.
- **FC and ZFC memory (E-01, E-02, E-03, E-04).** The ZFC memory dips of Fig. 8 are the strongest measurement in the paper: the test is the one that separates interacting from independent moments, the paper notes that FC memory alone would not, and the dip at 25 K is about 5 % of the signal against a run-to-run mismatch of about 0.5 %. The glassy state is collective.
- **Response to temperature cycles, as observations (E-05, E-06, E-07).** Relaxation at 20 K resumes unchanged after an interval at 10 K and is erased by an interval at 30 K.
- **Sample characterization (A-03, A-04; A-01 and A-02 in part).** c-oriented plates with (Fe+Ni):Ga:Te near 3:1:2; the composition was measured and differs from the feed.

## 3. Main problems

### 3.1 Critical

#### I-1: The temperature-cycling asymmetry cannot choose between the hierarchical and droplet models (E-09)

The paper's last headline claim is that the asymmetric response to negative and positive temperature cycles favours the hierarchical model. The asymmetry is shown (Figs. 9 to 11). The inference is not supported, for the following reasons.

- The protocol and the argument are those of Ref. [63]. Two Comments on that Letter show that every one of its curves is reproduced by non-interacting particles with a spread of barriers, by calculation [C-002] and by experiment on dilute Co particles [C-003]; a later analysis reproduces the absence of memory after heating with independent two-state particles [C-004]; and the paper's own Ref. [58] derives the same and states that the effects specific to glasses are well interpreted by the droplet theory [C-001]. The same asymmetry is reported for a cluster glass in the paper's Ref. [19] [C-013]. An effect that needs no spin-glass physics cannot discriminate between two pictures of the spin-glass phase.
- The cycle amplitude is 10 K, 0.22 of Tf, in a range where the magnetization itself changes by tens of per cent with temperature (Fig. 2). Heating in field moves M towards the larger value at 30 K, and cooling keeps it; with the field off the remanence decays at 30 K and cannot return. Fig. 11 shows exactly this, including flat curves after the return to 20 K (E-08), which is the behaviour derived for independent blocked moments [C-001].
- Temperature-cycling experiments on spin glasses that are read within these pictures use steps of a few per cent of the freezing temperature and an effective-age analysis [C-005]. None is made here.
- The ZFC memory result (E-04) shows that the moments here interact, so this is not the independent-particle case of the Comments. That does not rescue the inference. For the asymmetry to favour one picture, the other must predict something else, and the premise that the droplet model restores the earlier state after heating to 30 K (0.66 Tf) is stated on p. 7 without derivation. A review of these experiments relates rejuvenation and memory in the droplet theory to temperature chaos [C-005].

The primary papers on the two models, Refs. [59] to [62], could not be read; the finding does not depend on them. What would resolve it: small-amplitude cycles in ac susceptibility or TRM with an effective-age analysis, or removal of the claim.

### 3.2 Major

#### I-2: The dynamic-scaling parameters are not reproducible from the paper's figure and are not determined well enough to classify the glass (C-05, C-07, C-11)

The abstract states τ0 = 2 × 10⁻¹³ s and zν = 8.1 and concludes that the characteristic parameters "lie well within the range associated with a canonical spin glass".

- Fig. 3(b), the only evidence for τ0, does not give that value. The 1 Hz point sits at log t = −1.685, so with zν = 8.1 the intercept is τ0 = 2.2 × 10⁻¹⁴ s; the drawn line (slope −8.6, intercept −14.4) gives 4 × 10⁻¹⁵ s. Reading uncertainty is ±0.03 in the intercept. The line for the stated pair lies on average 0.96 decade above the plotted points, whose scatter about their own best line is 0.14 decade; with τ0 held at 2 × 10⁻¹³ s the points would need zν = 7.5. These values lie outside the canonical window the paper quotes (10⁻¹² to 10⁻¹³ s).
- TSG, on which τ0 depends steeply, is not reported. Fitting Eq. 2 to the Tf values of Fig. 3(c) gives τ0 from 4 × 10⁻¹⁸ s at TSG = 45.5 K to 6 × 10⁻¹¹ s at 46.2 K, with fits of similar quality, and no TSG returns both stated numbers (methods Topic 3). A shorter τ0 is not a stronger case for a canonical glass: at the TSG that the abscissae of Fig. 3(b) imply (45.2 to 45.5 K) the fit gives 10⁻¹⁸ to 10⁻²⁰ s, far below the single-spin times the paper quotes, so the data do not fix τ0. The whole frequency shift is about 1 K, read from data spaced 0.5 K apart.
- The Vogel-Fulcher fit fixes f0 at 1/τ0 without saying so, and its ratio Ea/kBT0 (1.65 to 1.88, ±0.3) lies below the 2 to 3 window quoted (C-08, C-10). zν lies in a window the paper itself gives for spin glasses in general (C-06).

What stands: the frequency shift is small, δTf ≈ 0.005 to 0.007, and compatible with critical slowing down with a microscopic attempt time. What would resolve it: a table of Tf(f) with uncertainties on a finer temperature grid and a wider frequency range, the TSG used, and a three-parameter fit with confidence intervals.

#### I-3: "Canonical" is not established against a cluster or reentrant glass (D-08, F-01)

The paper defines a canonical spin glass as freezing of individual atomic spins, as against correlated clusters. Beyond the windows of I-2, its argument is that the TRM exponent n is independent of temperature and field, cited to Ref. [56].

- Ref. [56], read as a preprint, does not say that [C-006]. It groups a "true spin-glass" with "strongly interacting particles with fixed diameter and concentration" as the constant-n cases, so constancy does not tell the two kinds of glass apart; it found n near 1 at low temperature and low field in its own cluster system and higher towards the freezing temperature (1.24 and 1.50 at 0.69 and 0.72 T*; the paper measures up to 0.33 Tf); and it reports n ≥ 1 as the spin-glass criterion of the underlying model; the paper finds 0.86.
- The paper's own numbers point towards correlated regions. The susceptibility at Tf is 5.5 emu mol⁻¹ Oe⁻¹, about 74 times the Curie value C/Tf for the fitted C; θCW is 1.7 times Tf; M(T) rises steeply between 70 and 50 K; and the FC magnetization falls by 30 % below the maximum. Ref. [37] describes the series as ferromagnets whose TC falls to about 50 K at x = 0.28 [C-008]. None of this is discussed.
- The ZFC memory test (E-04) excludes independent moments; it does not tell atomic spins from interacting clusters [C-001].

What stands: spin-glass-like collective freezing near 45.5 K. What would resolve it: a measurement of the magnetic correlation length between 40 and 80 K (diffuse neutron scattering or μSR), the non-linear susceptibility near Tf, and the items listed under I-2.

## 4. Minor and cosmetic points

- **A-01.** The quoted EDXS percentages give Ni/(Fe+Ni) = 0.47, at the edge of 0.45 ± 0.02; the composition is called "nominal" although the feed was x = 0.33; the number of crystals is not given.
- **A-02.** Homogeneity is shown at the micrometre scale in one area.
- **B-04.** The Curie-Weiss fit range is not stated; quoted uncertainties are fit statistics only.
- **C-03.** δTf has no uncertainty; it is 0.0050 without the 999 Hz point.
- **C-06.** zν read from Fig. 3(b) is 8.6 (line) or 9.1 (points), not 8.1; no uncertainty.
- **C-08.** The fitted Vogel-Fulcher intercept is 43.6 to 43.9 K, not 43 K; with the stated pair Eq. 4 gives Tf(1 Hz) = 45.8 K against the plotted 46.4 K.
- **C-10.** Ea/kBT0 lies below, not within, the window quoted; Refs. [51], [52] were not opened.
- **D-02.** No fit uncertainties. The ZFC magnetization at 5 K is 0.043 to 0.047 emu/g in Fig. 5(a) but ≈ 0.075 emu/g in Fig. 2; the inset of Fig. 5(b) shows a 28 % relaxation where Fig. 5(a) shows 4 %.
- **D-04, D-05.** S(t) is shown for one waiting time, has no scatter, and matches the logarithmic derivative of the fitted stretched exponential, whose maximum is the fitted τ by construction. The fitted τ is about 3000 s for tw = 100, 3000 and 5000 s, so the maximum is not shown to follow tw. Aging is nevertheless evidenced by the ZFC memory dips.
- **D-07.** n is constant only over 0.11 to 0.33 Tf and a factor of two in field.
- **E-07 (note).** M at 30 K in Fig. 11 exceeds the FC value of Fig. 2, and M_ZFC + M_TRM at 20 K (0.54 emu/g) exceeds the FC value of Fig. 2 (0.40 emu/g).
- **E-08.** After the heating cycle the curves are flat; "rejuvenates the magnetic relaxation" does not describe Fig. 11.
- **F-02.** How Ref. [35] identified the glass could not be checked (abstract only).
- **Not stated anywhere:** the field direction relative to the c axis. If it was along c, the height of the M(T) maximum equals the demagnetization limit for a plate of the stated dimensions (reviewer's estimate, methods Topic 2).
- **Cosmetic.** "Parkin et al.", "Kurebayashi et al.", "Zhang et al." and "Chen et al." are named in the text for references whose listed first authors are others; Ref. [51] lacks an article number; the title of Ref. [44] is garbled; the formula is written both as (Fe1−xNix)3GaTe2 and (NixFe1−x)3GaTe2; "non-equillibrium" is misspelt.

## 6. References

- **Support their use:** [58] (ZFC memory as the test against superparamagnetism) [C-001]; [19] (the parameter windows) [C-013]; [37] (Ni site occupancy) [C-008].
- **Support in part:** [63], abstract only: it used this protocol and drew this inference, in a nanoparticle system [C-010]; [35], abstract only: supports the statement that Ni doping leads to spin-glass states, not the statement about how the glass was identified [C-009].
- **Does not support:** [56], for constant n as a signature of a canonical spin glass [C-006].
- **Could not be read:** [41] (the δTf table; two of its four values were confirmed through [C-013]); [55] beyond its abstract [C-007]; [48] beyond its abstract [C-011]; [59] to [62]; [49] to [52].
- **Brought in by the review:** two Comments on [63] and a later analysis [C-002], [C-003], [C-004], and a review of aging and temperature-cycling experiments [C-005]. A reader would expect the Comments wherever the argument of [63] is used.
- Record checks: 33 references were looked up; all match, one ([37]) differing only in year between preprint and journal. No correction or retraction was found on any.

## 7. Methods

- **Crystals and composition (Topic 1):** growth and instruments are described; the composition was measured. The number of crystals, their spread, and which crystal gave which figure are not stated.
- **dc magnetometry (Topic 2):** reference curves reproduce between figures. The field direction is not stated; magnitudes for the same nominal state differ by 20 to 40 % between the M(T) curves and the relaxation figures.
- **ac susceptibility and scaling (Topic 3):** raw χ′(T) curves are shown and the shift is visible. Tf(f) has no stated procedure or uncertainty; TSG is not reported; the fits are not constrained.
- **Curie-Weiss (Topic 4):** sound apart from the unstated fit range.
- **Relaxation and aging (Topic 5):** relaxation data are of good quality; the aging analysis uses one waiting time and a derived curve.
- **Memory protocols (Topic 6):** sound; the ZFC stop test is done with a reference run.
- **Temperature cycling (Topic 7):** clean measurements; no discriminating power as a test between models.
- **Uncertainties and replication (Topic 8):** none for any dynamic parameter; no repeat reported.
- **Data availability (Topic 9):** no statement.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical finding and the τ0 finding.

1. For I-1: temperature cycles of a few per cent of Tf, in ac susceptibility or TRM, with an effective-age analysis and a search for rejuvenation on cooling and memory on reheating; or withdrawal of the model choice.
2. For I-2: the table of Tf(f) with uncertainties and the peak-finding procedure, χ′ and χ″ on a finer grid and a wider frequency range, the TSG used, and a three-parameter power-law fit with confidence intervals.
3. For I-3: the magnetic correlation length between 40 and 80 K (diffuse neutron scattering or μSR); the non-linear susceptibility near Tf; n(T) up to near Tf.
4. The field direction for every figure, the crystal used for each, and the magnet-reset procedure; this would also explain the differences in magnitude between figures.
5. S(t) computed from the measured relaxation for three or more waiting times.
6. The raw data files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ZFC and FC curves peak near 45.5 K and bifurcate below | established |
| C-01: the χ′ maximum shifts to higher temperature with frequency | established |
| C-02: the shift indicates a spin-glass state | established |
| C-11: the characteristic parameters lie well within the canonical range | established in part |
| E-03: relaxation and memory confirm the glassy behaviour | established |
| E-04: ZFC memory shows a cooperative state, not superparamagnetism | established |
| E-09: the cycling asymmetry favours the hierarchical over the droplet model | not established |
| F-01: the compound is established as a canonical spin glass | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDXS ratio; x = 0.45 ± 0.02 | 1 | Partially Supported | Minor | High |
| A-02 | homogeneous element distribution | 1 | Partially Supported | Minor | High |
| A-03 | only (00l) peaks; c-oriented | 1 | Supported | none | High |
| A-04 | Ni on Ni3 and Fe2 sites | 1 | Supported | none | Medium |
| B-01 | ZFC/FC maximum at 45.5 K, bifurcation | 1 | Supported | none | High |
| B-02 | small hysteresis, no saturation at 5 T | 1 | Supported | none | High |
| B-03 | possible spin-glass-like phase | 1 | Supported | none | High |
| B-04 | C = 3.402(3), θCW = 78.60(8) K | 1 | Partially Supported | Minor | High |
| B-05 | interaction is ferromagnetic | 1 | Supported | none | High |
| C-01 | χ′ maximum shifts with frequency | 1 | Supported | none | High |
| C-02 | shift indicates a spin-glass state | 2 | Supported | none | Medium |
| C-03 | δTf = 0.0072 | 2 | Partially Supported | Minor | High |
| C-04 | comparable to canonical spin glasses | 1 | Supported | none | Medium |
| C-05 | τ0 = 2 × 10⁻¹³ s | 2 | Contradicted | Major | Medium |
| C-06 | zν = 8.1 | 2 | Partially Supported | Minor | Medium |
| C-07 | τ0 and zν within canonical range | 2 | Partially Supported | Major | Medium |
| C-08 | Ea/kB = 81 K, T0 = 43 K | 2 | Partially Supported | Minor | High |
| C-09 | α = 0.055, within spin-glass range | 1 | Supported | none | Medium |
| C-10 | Ea/kBT0 = 1.88, around 2 to 3 | 2 | Partially Supported | Minor | Medium |
| C-11 | parameters well within canonical range | 2 | Partially Supported | Major | Medium |
| D-01 | steps at halting temperatures | 1 | Supported | none | High |
| D-02 | τ and β of the stretched exponential | 1 | Partially Supported | Minor | High |
| D-03 | β matches glassy systems | 1 | Supported | none | Medium |
| D-04 | S(t) maximum at 3000 s | 2 | Partially Supported | Minor | High |
| D-05 | system ages, remembers waiting time | 2 | Unsupported | Minor | Medium |
| D-06 | n = 0.86, 0.865, 0.853 | 1 | Supported | none | High |
| D-07 | n almost independent of T and H | 1 | Partially Supported | Minor | High |
| D-08 | constant n is a canonical signature | 2 | Unsupported | Major | Medium |
| E-01 | FC memory upturns | 1 | Supported | none | High |
| E-02 | ZFC memory dips at 10 and 25 K | 1 | Supported | none | High |
| E-03 | dynamics confirm glassy behaviour | 2 | Supported | none | High |
| E-04 | ZFC memory: cooperative, not superparamagnetic | 2 | Supported | none | Medium |
| E-05 | M returns after intermediate cooling | 1 | Supported | none | High |
| E-06 | single fit across t1 and t3; memory | 1 | Supported | none | Medium |
| E-07 | no return after intermediate heating | 1 | Supported | none | High |
| E-08 | heating rejuvenates; no memory | 1 | Partially Supported | Minor | High |
| E-09 | asymmetry favours hierarchical model | 2 | Unsupported | Critical | Medium |
| F-01 | established as canonical spin glass | 2 | Partially Supported | Major | Medium |
| F-02 | earlier work used only the frequency shift | 1 | Cannot Evaluate | Minor | Low |
| F-03 | Ni substitution gives a spin glass | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sasaki, Jönsson, Takayama, Mamiya, Phys. Rev. B 71, 104405 (2005); read as arXiv:cond-mat/0406546 | full_text | confirmed |
| C-002 | Sasaki, Jönsson, Takayama, Nordblad, Comment on "Memory Effects in an Interacting Magnetic Nanoparticle System", arXiv:cond-mat/0311264 (2003); published as Phys. Rev. Lett. 93, 139701 (2004) | full_text | corrected |
| C-003 | Zheng and Zhang, Comment on "Memory Effects in an Interacting Magnetic Nanoparticle System", arXiv:cond-mat/0403368 | full_text | confirmed |
| C-004 | Bandyopadhyay and Dattagupta, Memory in nanomagnetic systems: Superparamagnetism versus Spinglass behavior, arXiv:cond-mat/0606233 | full_text | confirmed |
| C-005 | Vincent, Aging, rejuvenation and memory: the example of spin glasses, arXiv:cond-mat/0603583 | full_text | confirmed |
| C-006 | Rivadulla, López-Quintela, Rivas, Phys. Rev. Lett. 93, 167206 (2004); read as arXiv:cond-mat/0403686 | full_text | confirmed |
| C-007 | Ulrich, García-Otero, Rivas, Bunde, Phys. Rev. B 67, 024416 (2003) | abstract | confirmed |
| C-008 | Yuan et al., Direct visualization of the impurity occupancy roadmap in Ni-substituted van der Waals ferromagnet Fe3GaTe2, arXiv:2405.07156 | full_text | confirmed |
| C-009 | Zhu, Wang, Deng, Tian, Lei, Chen, Phys. Rev. B 109, 104402 (2024) | abstract | confirmed |
| C-010 | Sun, Salamon, Garnier, Averback, Phys. Rev. Lett. 91, 167206 (2003) | abstract | confirmed |
| C-011 | Souletie and Tholence, Phys. Rev. B 32, 516 (1985) | abstract | confirmed |
| C-012 | Mydosh, Spin glasses: an experimental introduction (1993) | none | unverified |
| C-013 | Bag, Baral, Nath, Phys. Rev. B 98, 144436 (2018); read as arXiv:1810.03890 | full_text | confirmed |

C-002 is marked corrected because Phase 7 changed its record: the year (2003 for the arXiv record, not 2004) and the published version, which the review had said the record did not give. What the review takes from it is unchanged.

The only statement that rests on the unverified source C-012 is that the comparison values quoted for AgMn and AuFe in C-04 agree with the standard table; no negative verdict rests on it.

## Appendix C: Limits of this review

- No supplementary material exists; none was missing.
- The publisher's pages of the American Physical Society could not be opened. Refs. [58], [56], [19] and [37] were read as preprints, which may differ from the published versions; Refs. [63], [55], [35] and [48] were read as abstracts only.
- The Comments [C-002] and [C-003] and the analysis [C-004] were read as arXiv preprints; their journal versions (Phys. Rev. Lett. 93, 139701 and 139702; Phys. Rev. B 74, 214410) were not opened.
- Not read: Ref. [41] (book) and Refs. [40], [42] for the δTf values; Refs. [59] to [62], the primary papers on the droplet and hierarchical models; Refs. [49], [50] (range of α); Refs. [51], [52] (window for Ea/kBT0); Refs. [53], [54], [57].
- Ref. [32] was not found by a title search and its record was not checked; background references without identifiers were not checked.
- All values read from plots carry the reading uncertainties stated in the extraction. The embedded image of Fig. 3 has a resolution of about 210 ppi; marker centres in Fig. 3(b) and 3(c) were located to about ±2 pixels of an 800 dpi rendering.
- The density, demagnetizing factor and susceptibility ratios in methods Topic 2 and in F-01 are the reviewer's estimates from the paper's numbers and the lattice parameters in [C-008]; the field direction, on which the demagnetization estimate depends, is not known.
- The raw data are not available, so the sensitivity tests in methods Topic 3 use Tf values digitized from Fig. 3(c).
- No person has checked this review.
