# Review of "Single Graphene Quantum dots in a single molecular nanoparticle"

| | |
|---|---|
| Paper | arXiv:2611.41095, version v2 (4 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-19; no correction, expression of concern, retraction or ancillary file) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper makes nanoparticles of a dendrimer (C78) that carry graphene quantum dots (GQDs, C114tBu10) and measures single emitters in them by photon correlation, lifetime and spectroscopy at room temperature and at about 12 K. What holds: single-photon emitters with the GQD's spectrum are associated with individual dendrimer particles (85% of 67 bright spots, g2(0) below 0.5; one SEM-imaged particle), their lifetimes are 3.2 ± 0.6 ns and longer than the paper's radiative-lifetime estimates in polystyrene and solution, the 12 K spectrum shows a few-meV zero-phonon line with resolved vibronic replicas, and one emitter in a larger-particle preparation had a steady line about 0.7 meV wide. What does not: the paper does not show that the GQD is inside the particle, it does not measure the quantum yield it concludes is "preserved" (a longer total lifetime with a longer radiative lifetime gives no lower bound), and the claim that a larger size reduces spectral jitter rests on one emitter per preparation, with unequal integration times and unmeasured particle sizes. The three Major findings follow from these points; no finding is Critical, because a narrower form of every headline claim stands.

**In plain language.** The authors put single light-emitting carbon molecules inside tiny plastic-like grains and show that each grain, in most cases measured, gives off one photon at a time. They also show that, at very low temperature, the colour of the light is steadier in one example from bigger grains. They have not shown that the molecule is really inside the grain rather than on its surface, they did not measure how efficiently the molecule turns light into light, and the result that bigger grains are steadier is one example against one example.

## 2. What the paper establishes

- A single GQD-like emitter, by antibunching and spectrum, is co-localised with a near-spherical C78 particle imaged by SEM (A-03), and 57 of 67 bright spots on one sample give g2(0) below 0.5 (A-06, A-05). The room-temperature photostability statistics (22 of about 35 spots last beyond 300 s, B-04) and mean size (A-02) reproduce from the figures.
- The paper states a first step towards host control that is modest in scope (A-09): nanoparticles with single GQD-like emitters were prepared, with spectra of the expected type.
- The NP lifetimes average 3.2 ns with a 0.6 ns spread (B-05, B-06, C-05), longer than the estimated radiative lifetimes in solution and polystyrene, so the radiative lifetime in the particles is longer than in those hosts whatever the quantum yield (C-06).
- At about 12 K the zero-phonon line is a few meV wide and the low- and high-frequency vibronic replicas are resolved (D-01); the lifetime at 12 K is comparable with room temperature (D-03); Fig. 4a shows a wandering, blinking line with excursions of about 5 meV (E-01, E-02, E-03), and Fig. 4c a steadier line from one emitter of the larger-particle preparation (E-10).
- The introduction's context statements agree with the review article that was opened (F-01, F-02, F-04, F-08, F-09), and the NV-centre example is supported by its source (E-06).
- Methods done well: the time-resolved spectroscopy of the 12 K emission is the right way to show spectral diffusion; correlated optical, PL and SEM images identify the particle in Fig. 1; the reported descriptive statistics reproduce from the supplementary histograms; the supplementary information is bound into the file.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A single emitter is shown, its position inside the particle is not (A-08)

The title, the abstract ("isolating a single graphene quantum dot within a single nanoparticle", "embedding") and the conclusion say that the GQD is within the particle. The evidence is antibunching (Figs. 2a, 3a, S1, S4) and one SEM-imaged particle (Fig. 1). These establish a single emitter associated with a particle. No measurement locates it in depth: the authors say TEM is "planned" (p. 6), the crystallinity is unknown, the particles form by co-precipitation, and their own lifetime argument places over half the emitters near the surface (p. 5). A surface-adsorbed or surface-near GQD would give the same g(2) and spectrum. The 85% figure is for bright spots on one sample, not for particles (A-07, Minor). What would resolve it: cross-sectional TEM or another depth-resolving probe on particles characterized by PL, and SEM-correlated g(2) on a set of particles.

#### I-2: The "preserved" quantum yield is inferred from lifetimes, which cannot give it (C-07, C-08, D-04)

The conclusion says the high quantum yield in solution "is preserved in the solid-state C78 dendrimer nanoparticle". Two arguments are offered: the NP lifetime is longer than in polystyrene (p. 4), and the lifetime does not change on cooling (pp. 5–6). QY is τ/τR. The same paper concludes that the radiative lifetime in the NP is changed (C-06), so τR in the NP is unknown and the total lifetime gives only QY ≤ 1: for a mean τ of 3.2 ns, τR of 3.2, 4.0, 5.0 or 6.4 ns gives QY of 1.0, 0.8, 0.64 or 0.5, all consistent with the data (my calculation from the definition). Flat lifetime on cooling excludes thermally activated quenching only. In the polystyrene reference the "82% to 99%" is a result of the assumed 1/n scaling: with two other standard local-field forms (my calculation, no source opened for the formulas) the implied QY reaches or exceeds 100% (C-04, Minor); the abstract of [13], the paper's source for the scaling, names the real-cavity form, which gives 89–108%. The narrower statement that stands: the NP lifetimes are not shortened relative to solution or PS, so no large new fast non-radiative channel is indicated. What would resolve it: an absolute QY of the particles, or an independent τR.

#### I-3: The claims that size reduces jitter and that deeper, more crystalline particles will narrow the line rest on one pair of emitters (E-12, E-13)

The abstract says "we show that increasing nanoparticle size reduces spectral jitter". The data are one emitter per preparation (Fig. 4a, b, 3 s per spectrum, 24 s; Fig. 4c, d, 1 s per spectrum, 170 s). The sizes of the particles that hosted these emitters are not given, and the size histograms (Fig. S8, 24 and 25 particles) overlap between about 600 and 800 nm; the integration times differ by a factor of three, so 1.5 and 0.7 meV are not comparable; no PS benchmark under the same conditions is shown; the concentration change that enlarges the particles also changes other things; and the SI gives the concentrations in two incompatible ways. The text itself calls the results "preliminary" and says "statistical measurements are now needed" (p. 6). The 0.7 meV line is also bounded by the stated resolution, which is asserted, not measured (E-11). The conclusion's "will lead to a significant reduction in the linewidth" (E-13) rests on this pair and on two untested mechanisms, surface proximity (E-09) and crystallinity (E-08), neither of which has been measured. The narrower form that stands: one emitter of the larger-particle preparation was steady over about 170 s with a line about 0.7 meV wide at 1 s. What would resolve it: linewidth and jitter at equal integration time for at least 20 emitters per preparation, each tied to a measured particle size, plus a PS benchmark.

## 4. Minor and cosmetic points

- A-01: the GQD:C78 ratio is not given; Fig. S3 (not cited in the text) lists ODs of 1e−4 and 6e−6 with a mislabelled caption (panels (a) and (b), caption names (a) and (c)).
- A-04, A-07: "almost all nanoparticles emit" and the 85% yield come from one field and 67 selected spots, not from counts of SEM-identified particles; fused dimers, trimers and agglomerates are present (Fig. S2).
- B-01, B-02, B-03: the 666 ± 3.7 nm statistic and the PS reference values (ZPL 664 nm, lifetime 2.3 ± 0.1 ns, C-02) have no data, no n and no citation; the ± is undefined; "barely modifies the optical transitions" holds for the ZPL energy only (the S7 replica intensities and the lifetime differ).
- B-05: the text says 18 lifetimes, Fig. S4 shows 17; "over 70" emitters against 67 spots.
- C-01, C-09: the solution lifetime 2.6 ns is not shown (the QY above 90% agrees with [2]); 2.89 ns is an upper bound; the surface-proximity reading of the lifetimes (C-09) uses an assumed τR and a 20 nm literature case for ≈600 nm particles.
- D-02: replica positions match PS but intensities and the ZPL shape do not.
- E-04, E-05, E-07: "known to be the main cause" of jitter is untested here; the carbon-nanotube magnitude and the thickness dependence in [19] could not be confirmed from what was opened.
- E-11: the instrument resolution is not described; Fig. 4c shows an unexplained weaker line 4 nm to the blue of the main line, and no g(2) for that emitter.
- Decay fits (B-06): the plotted fits contain an undisclosed constant background; without it τ would be about 3.8 and 4.0 ns.
- F-05, F-06, F-07: no undoped-NP spectrum; one cited comparison (DBATT, 11 K to 3 K, [20]) could not be checked; [3] was not opened and the abstract of [4] does not settle F-07.
- Cosmetic: "Supporting Information Available" has no text; typographical slips ("naphtalene", "asses", "recorded a standard nanoparticle" in Fig. 4 caption); the SI says "1mg/mL ... 2mg/mL" and "0.1mg/mL ... 0.2mg/mL" for the same experiment; the "0-1" replica is not defined.

## 5. Concerns raised at intake

Not applicable: this is a standard review; the intake question was not asked because the run was automated.

## 6. References

Opened in full: [1] (arXiv version; supports the context claims), [2] (supports the solution QY of 91% and the tunability; the dipole and the C114-tBu10 solution lifetime were not found in its main text), [18] (supports the NV example). Opened at abstract level: [17] (qualitatively supports the cause, magnitude not confirmed), [19] (one sentence; cannot judge), [4] (does not name host or structure) and [13] (the abstract names the real-cavity local-field model, not a 1/n scaling, as the one that explains its Tm3+ nanocrystal data; full text not read). Bibliographic record only: [3], [5]–[12], [14]–[16] and [20]; the source behind the surface-proximity mechanism [14] could not be read (publisher host blocked), so the review's findings on it do not rest on that source. All 20 records matched by identifier lookup in Phase 7 (the paper prints no identifiers; DOIs were found by a Crossref title search and checked against first author, year and title).

## 7. Methods

Single-emitter identification by g(2) is sound for the spots measured (the plateau above 1 is unexplained but does not matter at g2(0) below 0.5); particle characterization stops at size (no depth, structure or control). Lifetime fits are consistent with the figures but include an undisclosed offset; reference data (PS, solution) are not shown; the QY inference is the main gap; the 12 K time traces are the right method but resolution, integration time and statistics are inadequate for the abstract's causal claim; no data or code statement. Details are in `05_methods.md`.

## 8. What would settle the open questions

1. Smallest set that would resolve the Major findings: (a) an absolute quantum yield or an independent radiative lifetime for the particles (I-2); (b) cross-sectional TEM or an equivalent depth probe on PL-characterized particles, with g(2) on SEM-identified particles (I-1); (c) a series of at least 20 emitters per preparation at equal integration time, each tied to a measured particle size, with the instrument resolution measured (I-3).
2. The PS and solution reference data (ZPL, lifetime, QY) with n, handled by the same fit procedure as the NP data (C-02, B-02).
3. Lifetime against particle size and against jitter for the same emitters, which tests the surface-proximity reading (C-09, E-09).
4. An undoped-C78 control (spectrum, map) and the GQD:C78 ratio of each sample (A-01, A-04, F-05).
5. A power series of the 12 K jitter to test the charge-noise attribution (E-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: "We demonstrate the possibility of isolating a single graphene quantum dot within a single nanoparticle." | established in part (single emitter per particle shown; position inside not shown) |
| A-09: "…a first step in this direction by embedding graphene quantum dots into nanoparticles…" | established |
| C-08: "The high fluorescence quantum yield of the GQD in solution is preserved in the solid-state C78 dendrimer nanoparticle" | established in part (no lifetime shortening; QY not measured) |
| E-12: "…increasing nanoparticle size reduces spectral jitter and yields linewidths close to the spectral resolution…" | established in part (one emitter per condition) |
| E-13: "…will lead to a significant reduction in the linewidth by decreasing spectral jittering…" | established in part (a suggestion from preliminary data) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | procedure given, but the GQD proportion is unquantified and the SI concentrations disagree. | 1 | Partially Supported | Minor | High |
| A-02 | the histogram reproduces the stated mean. | 1 | Supported | none | High |
| A-03 | one SEM-imaged particle with g2(0) = 0.26 ± 0.08 shows single-emitter behaviour. | 2 | Supported | none | Medium |
| A-04 | the figure shows many emitting particles in one field, not that all contain GQDs. | 1 | Partially Supported | Minor | Medium |
| A-05 | the plotted minimum is about 0.1, well below 0.5, whatever the normalization. | 1 | Supported | none | Medium |
| A-06 | 57 of 67 spots (85%) have g2(0) below 0.5. | 1 | Supported | none | High |
| A-07 | 85% of 67 selected spots on one sample is a spot-level, not a nanoparticle-level yield. | 2 | Partially Supported | Minor | Medium |
| A-08 | single-emitter antibunching on SEM-imaged particles is shown; location inside the particle is not. | 2 | Partially Supported | Major | Medium |
| A-09 | nanoparticles hosting single GQD-like emitters were made; the word "first step" is modest. | 1 | Supported | none | Medium |
| B-01 | the 666 ± 3.7 nm statistic has no data shown and an undefined ±. | 1 | Unsupported | Minor | Medium |
| B-02 | the two means are close if taken as stated, but the PS value is shown without data. | 1 | Partially Supported | Minor | Medium |
| B-03 | it holds for the ZPL energy only; lifetime and replica intensities differ. | 1 | Partially Supported | Minor | Medium |
| B-04 | 22 of about 35 spots exceed 300 s, as stated. | 1 | Supported | none | High |
| B-05 | mean and spread reproduce, but the figure shows 17 emitters, the text 18. | 1 | Partially Supported | Minor | High |
| B-06 | the plotted fit reproduces 3.1 ns when a constant offset of about 10 counts is included. | 1 | Supported | none | Medium |
| C-01 | the QY agrees with [2], the 2.6 ns lifetime is unshown, and 2.89 ns is an upper bound. | 1 | Partially Supported | Minor | Medium |
| C-02 | the PS reference lifetimes are given without data or citation. | 1 | Unsupported | Minor | Medium |
| C-03 | the arithmetic reproduces 2.57 ns. | 1 | Supported | none | High |
| C-04 | consistent with 1/n scaling and unchanged QY, but the "QY 82–99%" is a model output. | 2 | Partially Supported | Minor | Medium |
| C-05 | at least 10 of 17 NP lifetimes exceed the PS-based radiative lifetime. | 1 | Supported | none | Medium |
| C-06 | τ ≤ τR and a mean τ of 3.2 ns put τR above the solution and PS values. | 2 | Supported | none | Medium |
| C-07 | a longer total lifetime with a longer radiative lifetime gives no lower bound on QY. | 2 | Unsupported | Major | High |
| C-08 | QY in the NPs is not measured, and lifetimes alone leave it unconstrained from below. | 2 | Partially Supported | Major | High |
| C-09 | the surface-proximity reading rests on assumed τR and a 20 nm literature case against ≈600 nm particles. | 2 | Unsupported | Minor | Medium |
| D-01 | the 12 K spectrum shows a ≈3 meV ZPL and resolved low- and high-frequency replicas. | 1 | Supported | none | High |
| D-02 | replica positions match; replica intensities and the ZPL shape do not. | 1 | Partially Supported | Minor | Medium |
| D-03 | the one decay shown and the quoted range lie within the room-temperature spread. | 1 | Supported | none | Medium |
| D-04 | a flat lifetime excludes thermally activated quenching only; it does not make the QY "close to unity". | 2 | Unsupported | Major | High |
| E-01 | Fig. 4a shows a wandering, blinking line. | 1 | Supported | none | High |
| E-02 | the plotted excursion is 4–6.5 meV for the one emitter in Fig. 4a. | 1 | Supported | none | Medium |
| E-03 | the plotted FWHM of the narrowest 3 s spectrum is ≈1.4 meV. | 1 | Supported | none | High |
| E-04 | an unquantified, generally phrased claim with sources that were not opened. | 1 | Partially Supported | Minor | Low |
| E-05 | the cause is confirmed by the abstract; the quoted size and temperature are not. | 1 | Partially Supported | Minor | Low |
| E-06 | [18] reports tens-of-GHz jumps for NV centres 14 ± 5 nm deep and attributes them to nearby charge traps. | 1 | Supported | none | High |
| E-07 | the source's title fits, its content could not be read. | 1 | Cannot Evaluate | Minor | Low |
| E-08 | no structural data; the authors present it as a possibility. | 2 | Unsupported | Minor | High |
| E-09 | it adds no evidence of its own: the lifetime reading it leans on is itself unsupported. | 2 | Unsupported | Minor | Medium |
| E-10 | the larger-NP emitter in Fig. 4c is visibly steadier than the one in Fig. 4a. | 2 | Supported | none | Medium |
| E-11 | the plotted width is ≈0.3 nm (0.7–1 meV), near the printed 0.7 meV; the equality to the resolution is asserted. | 1 | Partially Supported | Minor | Medium |
| E-12 | two emitters, one per preparation, with unequal integration times and unmeasured particle sizes. | 2 | Partially Supported | Major | High |
| E-13 | a prediction resting on two untested mechanisms and one pair of emitters. | 2 | Partially Supported | Major | Medium |
| F-01 | [1] lists five guest PAHs with lifetime-limited lines. | 1 | Supported | none | Medium |
| F-02 | the review [1] supports lifetime-limited lines for DBT and DBATT hosts; the cited originals were not opened. | 1 | Supported | none | Medium |
| F-03 | consistent with [1]; the cited original was not opened. | 1 | Supported | none | Low |
| F-04 | the ring-count ratios agree (3.2 and 3.3) and [1] supports the 1-for-3 substitution in anthracene. | 1 | Supported | none | Medium |
| F-05 | no host-emission data; the red spectra show none. | 1 | Partially Supported | Minor | Medium |
| F-06 | the direction agrees with [1]; the stated factor and temperatures are unverified. | 1 | Cannot Evaluate | Minor | Low |
| F-07 | [2] supports it for related GQDs; the abstract of [4] does not name host or structure; [3] was not opened. | 1 | Partially Supported | Minor | Low |
| F-08 | [1] treats lifetime-limited emission as the requirement for coherent photon applications. | 1 | Supported | none | Medium |
| F-09 | [1] ties linewidth to host and environment, including polymers. | 1 | Supported | none | Medium |

## Appendix B: Sources

Citation ids are the paper's reference numbers (C-001 is [1], and so on).

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [1] Toninelli et al., Nature Materials 20, 1615 (2021) (arXiv:2011.05059v2) | full_text | confirmed |
| C-002 | [2] Medina-Lopez et al., Nature Communications 14, 4728 (2023) | full_text (main text) | confirmed |
| C-003 | [3] Levy-Falk et al., phys. status solidi (b) 260, 2300310 (2023) | metadata | unverified |
| C-004 | [4] Zhao et al., Nature Communications 9, 3470 (2018) | abstract | unverified |
| C-005 | [5] Kozankiewicz, Bernard, Orrit, J. Chem. Phys. 101, 9377 (1994) | metadata | unverified |
| C-006 | [6] Liu et al., J. Chem. Phys. 156 (2022) | metadata | unverified |
| C-007 | [7] Lombardi et al., Applied Physics Letters 118 (2021) | metadata | unverified |
| C-008 | [8] Jelezko, Lounis, Orrit, J. Chem. Phys. 107, 1692 (1997) | metadata | unverified |
| C-009 | [9] Nicolet et al., ChemPhysChem 8, 1929 (2007) | metadata | unverified |
| C-010 | [10] Orrit, Bernard, Phys. Rev. Lett. 65, 2716 (1990) | metadata | unverified |
| C-011 | [11] Lavie et al., Helvetica Chimica Acta 106, e202300034 (2023) | metadata | unverified |
| C-012 | [12] Thorat, Dalvi, Chemical Engineering Journal 181-182, 1 (2012) | metadata | unverified |
| C-013 | [13] He et al., Luminescence 25, 66 (2010) | abstract | confirmed |
| C-014 | [14] Chen et al., Optics Express 23, 32986 (2015) | metadata | unverified |
| C-015 | [15] Orrit et al., Chemical Physics Letters 196, 595 (1992) | metadata | unverified |
| C-016 | [16] Reigue, Hostein, Voliotis, Semicond. Sci. Technol. 34, 113001 (2019) | metadata | unverified |
| C-017 | [17] Noé et al., Nano Letters 18, 4136 (2018) | abstract | unverified |
| C-018 | [18] Fu et al., Applied Physics Letters 96, 121907 (2010) (arXiv:1001.5449) | full_text | confirmed |
| C-019 | [19] Gmeiner et al., PCCP 18, 19588 (2016) | abstract | unverified |
| C-020 | [20] Tamarat et al., J. Phys. Chem. A 104, 1 (2000) | metadata | unverified |

## Appendix C: Limits of this review

- Not read: the full text of [3]–[17] (except the abstracts of [4], [13] and [17]), [19] (abstract only) and [20]; the Supplementary Information of [2]. Statements resting on them are marked unverified: E-04, E-05, E-07, F-03, F-06, F-07, and the surface-proximity and 1/n arguments (C-04, C-09), on which no verdict depends on a negative reading of a source.
- The local-field factors used in the sensitivity test in C-04 (virtual- and real-cavity forms) were applied from memory of the standard forms; no source for the formulas was opened, and the result is labelled as the reviewer's calculation. Only the abstract of [13] was read: it names the real-cavity model as the one that explains its data, which is the form giving 89–108% for the PS quantum yield.
- Values read off plots (jitter, linewidths, g(2) plateaus, decay slopes, histogram counts) carry the reading uncertainties given in the claim blocks.
- The raw data (spectra, decays, correlation traces, SEM lists) are not available; the review could check only what is printed in the paper and SI. The SI cannot be compared with any published version (none exists).
- Phase 7 was done by a separate agent; see `07_verification.md`.
