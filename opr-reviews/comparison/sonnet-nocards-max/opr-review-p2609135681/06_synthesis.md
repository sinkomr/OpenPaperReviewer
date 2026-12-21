# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568v1 (v1, submitted 11 September 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-15: one version, no journal reference, no correction, withdrawal or retraction notice) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified for an ablation test: all technique and claim checklist cards were removed and only the seven core cards were used (see `prompt.md`) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: max |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows 200 nm ZrN films by nitrogen ion-beam-assisted sputtering (IBAS) and reports that more nitrogen flow raises sheet resistance, lowers Tc and gives non-metallic conduction (B-01); that XRD shows no measurable change of crystallinity (C-01); that transport between 15 and 50 K is 3D Mott variable-range hopping with a characteristic temperature T0 that rises monotonically with sheet resistance over four decades (E-03, E-07); that Tc does not depend on T0, read as a decoupling of localization from the superconducting energy scale (F-01, F-02); that Hc2(T) follows a free-exponent power law and not the BCS or dirty-limit WHH forms, with Hc2(0) of 6.4 T and a coherence length of 7 nm (D-03, D-05, D-11, D-06, D-07); and that the results establish IBAS ZrN as a tunable platform for disorder-driven localization (G-01, G-02). What holds is the measured material: resistance rises and Tc falls with nitrogen flow (B-01), column width falls as sheet resistance rises (C-04), the plotted Hc2 points follow a smooth power law (D-03) and T0 rises with sheet resistance (E-07). What does not hold is the interpretation built on T0. The hopping assignment rests on a window where resistance changes by 7 to 15 per cent, with T0 values 4 to 10 orders of magnitude below those of a benchmark hopping study, and a weak power law fits as well (E-03); T0 is not shown to measure localization (E-09), so the statements that the scaling confirms disorder-driven localization (G-02) and that localization is decoupled from superconductivity (F-02) do not follow. The single most important reason is that the physical interpretation hangs on one analysis, T0 from a very small resistance change, with no uncertainties, no independent measure of localization or disorder, and no controls that separate the ion beam, nitrogen content and sputtering power. These four findings (E-03, E-09, F-02, G-02) are Critical. The rejection of the BCS and WHH forms (D-05, D-11) tests incomplete forms and is Major.

**In plain language.** Zirconium nitride becomes superconducting at low temperature. The authors made thin films with a nitrogen ion beam, showed that adding more nitrogen makes them more resistive and less superconducting, and then argued that the way their resistance changes with temperature shows electrons getting trapped by disorder, that this trapping does not affect the superconductivity, and that the field that destroys superconductivity follows an unusual curve. The measured trends are real, but the trapping law is fitted over a tiny change in resistance, nothing measured shows that the fitted number reflects trapping, and the standard theories were tested only in simplified forms. The conclusions are therefore stronger than the data shown.

## 2. What the paper establishes

Eight claims have the verdict Supported. Numbers read from figures are my digitisation of the PDF and are marked "my reading".

- **Literature on IBAS (A-01; Supported, High).** Both cited papers report a higher Tc with ion-beam assistance for room-temperature NbN and TiN films, each against a no-beam control (C-001, C-002; files ref_4 and ref_18).
- **The nitrogen-flow trend (B-01, B-02; Supported).** In Fig. 1 resistance rises and Tc falls from about 3.0 to 2.7 K with a broader transition between 1.1 and 2 sccm; at 3 sccm only a downturn at the base temperature is seen, at 4 sccm a transition near 0.1 K, and at 6 sccm the film is insulating-like (my reading). One film per flow is shown and the other growth parameters are not stated, so this is a trend across six films and not a controlled series (B-04).
- **Column width and sheet resistance (C-04; Supported, Medium).** In Fig. 3d (nine films, my count) the column width falls from about 34 to 21 nm while R rises from 53 to 1300 Ohm/sq, roughly linearly (R2 about 0.89); the measurement protocol and uncertainty are not given.
- **Field suppression and the shape of Hc2(T) (D-01, D-03; Supported).** The transition moves down and broadens with field (half-resistance point near 2.7 K at 0.25 T and 1.8 K at 5 T, my reading), and a three-parameter power law describes the 15 plotted Hc2 points closely (my refit R2 0.9995). As a description of the shape this stands; n is constrained only to about 0.3 and no uncertainty is given.
- **Fig. 5 (E-04; Supported, Medium).** Of the three forms plotted, ln R is most linear against T^-1/4. This is a statement about the plotted forms only; Section 3.1.1 explains why it does not establish Mott hopping.
- **T0 and sheet resistance (E-07; Supported, Medium).** In Fig. 7, T0 rises with R across 25 films (rank correlation 0.97, log-log slope 2.4, my reading) with a factor-2 scatter and 6 per cent of pairs reversed. As a descriptive correlation this stands; what it means does not (E-08, E-09).

Established in part: the films span a wide range of R (14.5 to 1300 Ohm/sq in my reading) and Tc (3.8 K to none) (B-04, G-01); the diffraction patterns of three of four films are indistinguishable at plot resolution (C-01); the coherence length follows correctly from the Hc2(0) it is derived from (D-07); a pooled test finds no Tc-T0 trend (F-01).

Methods that were done well, as what the paper shows: the growth parameters, gas flows, pressure, ion energy and current, geometry and thickness are stated (Topic 1 of `05_methods.md`); raw resistive transitions, field-dependent transitions and diffraction scans are shown and not only fit results (Topics 2 and 3); three Hc2 forms and three transport forms are compared on the same data with R2 values, so the comparison can be rechecked; Fig. 7 includes 25 films, so the T0 correlation does not rest on a few samples (Topic 5); and the coherence length formula is applied correctly (D-07).

## 3. Main problems

### 3.1 Critical

**3.1.1 Mott variable-range hopping is assumed, not shown (E-03; with E-05).** The Abstract says low-temperature transport "is well described by 3D Mott variable-range hopping" and Sec. III identifies it as "the dominant conduction mechanism between 15 K and 50 K" (Figs. 5 to 7).

- In the film of Fig. 5, R rises by only 7 per cent between 50 and 15 K and by 15 per cent between 50 and 5 K (my reading), so a law that predicts exponential growth is tested over a small fraction of one e-fold. Over that window a straight line in ln R against T^-p fits best for p near 0.11 (rms 5.5e-4) and not for p = 1/4 (1.7e-3); the logarithmic slope of ln R is nearly flat (0.056 to 0.069 from 50 to 6 K) where a Mott law with the fitted T0 would fall from 0.084 to 0.050. Only Efros-Shklovskii and Arrhenius forms are tried as alternatives, not a weak power law, a logarithm or granular forms.
- The fitted T0 are 5.9e-5 to 0.68 K across Fig. 7, so T0/T is below 0.05 at 15 K. The Mott derivation assumes resistances that vary exponentially, so that the weakest link controls (C-010), and a benchmark hopping study reports T0^1/4 of 11 to 33 K^1/4, that is T0 of about 1.5e4 to 1.2e6 K (C-011), 4 to 10 orders of magnitude higher. In TiN films near a superconductor-insulator transition hopping is a narrow range between logarithmic and activated behaviour (C-019).
- As I read Fig. 6, the dashed Mott lines coincide with the data only at the low-temperature end (below about 15 K in the top panel and 9.5 K in the middle one), the reverse of the text and outside the 15 to 50 K window used for T0 (E-05, Major).

What would resolve it: a free-exponent and local-slope analysis of R(T) for every film over a range in which ln R changes by many e-folds, with the fit windows and T0 uncertainties shown (Topic 4 of `05_methods.md`).

**3.1.2 T0 is not shown to measure localization, so "confirms disorder-driven localization" does not follow (E-09, G-02; with E-08).** The Conclusion says the T0 scaling "confirms disorder-driven localization as the governing mechanism in the normal state".

- Within Mott theory T0 = 21.2/(kB a^3 N(EF)) (C-011), so a localization length needs the density of states N(EF), which is not measured. With N(EF) of 0.5 to 2e22 per eV per cm3 (my assumption) the T0 of Fig. 7 imply a of 26 to 940 nm, as large as or larger than the 21 to 34 nm columns and the 7 nm coherence length: no localization on those scales is shown.
- T0 and R come from the same R(T) curves (B-06), so Fig. 7 compares two summaries of one measurement. Four decades of T0 are one decade of T0^1/4, a tenfold change of a slope fitted over a 7 to 15 per cent change of R (E-08, Major). Weak localization and interaction corrections, and granular transport between columns, give similar small negative slopes and are not excluded.

What would resolve it: Hall carrier density with k_F l and a measured N(EF) for each film, so that T0 can be converted to a length and compared with columns and coherence length.

**3.1.3 The decoupling of localization from the superconducting energy scale is not established (F-02; with F-01).** The Abstract states "a decoupling between localization physics and the superconducting energy scale".

- The claim needs three steps: Tc independent of T0 (partly shown, F-01), T0 as a measure of localization (fails, E-03 and E-09), and the resistive Tc as the superconducting energy scale. The last conflicts with the paper's own account that in a granular film the resistive transition marks phase coherence and not pairing (F-05).
- In Fig. 8 (17 films, my reading) the pooled rank correlation is -0.06 (p = 0.83), but every Tc lies between 2.1 and 3.8 K, whereas Fig. 1 shows Tc falling to zero as films become resistive; the films that would show a correlation are absent. Tc also depends strongly on sputtering power (group means 3.5, 2.7 and 2.2 K at 2.41, 3.29 and 4.39 W/cm2), so T0 and Tc may simply be set by different growth variables; no interval or uncertainty is given.

What would resolve it: an independent measure of the pairing scale (tunnelling or THz gap) and of localization on films spanning the transition, with growth variables controlled and a complete table of films.

### 3.2 Major

**3.2.1 Controlled tuning, the platform claim and sheet resistance as disorder (B-04, G-01, B-06).** The Abstract says growth variation "enables controlled tuning" and that the results "establish IBAS-grown ZrN as a broadly tunable platform". The films do span wide ranges of R and Tc, but: no film was grown without the ion beam, so nothing is attributed to IBAS by a control (the TiN and NbN papers cited for IBAS both make that comparison, C-001, C-002); composition is not measured, although nitrogen content is what controls ZrNx in the closest earlier study (C-003); flow and power change together across the films of Figs. 7 and 8; there is no table of conditions and no repeat growth; and R is derived from the same curves as T0, so it is not an independent disorder measure. The least resistive films have resistivities of about 0.3 to 1.1 mOhm cm (R times 200 nm), 25 to 90 times that of epitaxial ZrN (12.0 microOhm cm, C-012), which the paper does not discuss. Resolve with a table of every film, a no-beam control series, composition and an independent disorder measure.

**3.2.2 "No measurable change in long range crystallinity" (C-01).** Four scans are shown (52.8, 266, 788 and 1300 Ohm/sq). In my reading the (111) maximum is at 33.73 degrees for three films and 33.57 degrees for the most resistive, widths are 0.4 to 0.55 degrees, and the (200) height is not monotonic. The text itself goes on to report a shift and an intensity change. The XRD method, peak widths, uncertainties and any texture measure are absent, and the Conclusion's "strong ZrN(111) texture" is qualitative. Resolve with peak positions and widths with uncertainties from calibrated scans and rocking curves for every film.

**3.2.3 The upper-critical-field analysis (D-05, D-11, D-06, D-07, D-10).**

- The form labelled BCS is the parabola of the thermodynamic critical field of a type-I superconductor (Eq. 1, by the paper's own description) and not a BCS result for Hc2; the red curve drawn as BCS in Fig. 4b is a different function from Eq. 1 (my reading); my refit of Eq. 1 gives R2 = 0.995, not 0.968, so it is a poorer description than the power law but not a poor one (D-05).
- Only the orbital limit of WHH is tested; WHH theory includes Pauli paramagnetism and spin-orbit scattering (C-008, C-009). My refit with those terms, with the same number of free parameters as the power law, fits the plotted points better (rms 0.20 against 0.27 kOe), so the failure of dirty-limit theory is not shown (D-11). The paper's own text calls the orbital fit consistent with the dirty limit (D-02).
- The value of 6.4 T is an extrapolation from data with t = T/Tc of 0.64 or more and fields up to 5 T; the paper's other forms give 10.9 and 13.0 T and my refits 6 to 10 T, yet the Abstract gives one number (D-06). The coherence length of 7 nm follows from 6.4 T, but is 5.0 to 5.5 nm for the other forms, belongs to one unidentified film and comes from points that lie 0.2 to 0.4 K above the half-resistance level of Fig. 4a (D-07, D-04). The repeat to 9.8 T that would test the extrapolation is not shown, so no verdict is possible (D-10, Cannot Evaluate, Major).

Resolve by fitting the full WHH form with the Pauli limit marked, extending Hc2(T) to lower temperature (films were measured to 100 mK), giving uncertainties, identifying the film and showing the 9.8 T data.

**3.2.4 The hopping text against Fig. 6, and the range of T0 as tunability (E-05, E-08).** The evidence is in Sections 3.1.1 and 3.1.2; both statements are Major because they carry the interpretation of Figs. 6 and 7 respectively. Resolve by labelling the Fig. 6 panels, marking the fit windows and plotting the local slope, and by computing localization lengths from T0.

**3.2.5 The column-confinement explanation (F-03, F-04, G-03).** The text argues that the coherence length of 7 nm, smaller than the 25 nm columns, confines the order parameter within columns, that pairing is set inside columns and hopping at boundaries, and that this explains the lack of T0-Tc correlation. No measurement tests the split: the resistive transition is measured near Tc, where the Ginzburg-Landau length is about 22 nm at 0.9 Tc and 31 nm at 0.95 Tc for a 7 nm zero-temperature value (textbook relation, my arithmetic); the weakest-link argument needs exponentially varying resistance (C-010); and coupling between grains normally feeds back on Tc in granular superconductors (C-020). The explanation also explains a null correlation that is itself partial (F-01). Resolve by measuring order inside and across columns (critical current, fluctuation conductivity or a local probe) on films with column width varied relative to the coherence length.

## 4. Minor and cosmetic points

Minor (28 claims):

- Use of the literature: A-02 (the TiN paper cited for texture reports no noticeable lattice-structure change and no promoted orientation at the same 100 eV, 0.5 A beam, C-001; the NbN paper shows no texture comparison, C-002); A-03 ([15] to [17] could not be opened, C-021 to C-023); A-04, B-03 and C-09 (tunability and nitrogen-driven disorder are shown by a source the paper does not use for them, C-003, while the cited sources are device papers, TiN papers or abstract-level, C-006, C-007); C-07 (no data link Tc to (111) orientation, and the highest ZrN Tc values I found are in (001)-oriented epitaxial films, C-003, C-012); E-06 (the cited [29] varies nitrogen and not deposition temperature, C-003, C-005); D-09 (7 nm equals the value in [8] but that film has Tc up to 7.3 K against about 3.1 K here, C-004); G-04, G-05 and G-06 (nitrogen pressure is not measured, "without chemical substitution" is not separated from stoichiometry, and CMOS compatibility is an outlook demonstrated elsewhere, C-004, C-017).
- Numbers and consistency: A-05 (thickness has no uncertainty and the scale bars of Fig. 3a to c imply an apparent height near 260 nm for one panel, low confidence); A-06 (the power range of the text, 3.18 to 4.82 W/cm2, disagrees with Table I and the legends, 2.41 to 4.82); A-07 (Table I prints 300 to 500 C against room-temperature and 250 degrees C films); A-08 (partial pressure is not given); B-05 (the text says almost three orders of magnitude in R against 14.5 to 1300 Ohm/sq, under two decades, my reading); D-04 (the stated midpoint criterion does not match the plotted points); E-10 (superconducting samples are not marked in Fig. 7).
- Interpretation: C-02, C-03, C-05 and C-08 (structural readings that are qualitative or untested: a single small peak shift read as larger lattice spacing, column width read as grain-boundary scattering, "strong texture"); C-06 (zone labels assigned by eye; [23] could not be read and has a corrigendum, C-013); D-02 and D-08 (the paper both calls the orbital fit consistent with the dirty limit and says WHH fails; the failure of a type-I law says nothing about type-I scaling); E-01 and E-02 (no model for the 150 to 250 K regime or the crossover); F-05 (field broadening does not show a phase-coherence-limited transition).

Cosmetic: [19] and [20] are the same paper, as are [1] and [22]; seven references ([30] to [36]) are never cited; the text cites Anders for 2009 and the list gives 2010 (both occur in the record, so harmless); the arXiv comment says 8 pages and the PDF has 7; the panels of Fig. 6 and the film in Figs. 4 to 6 are unlabelled; the caption window of Fig. 5 (15 to 50 K) differs from its axes (5 to 50 K).

## 5. Concerns raised at intake

Not applicable: this was a standard review and no concerns were given.

## 6. References

All 34 distinct references that carry a DOI have bibliographic records that match the paper's list; the only notice found is a corrigendum attached to [23]. The deep-dives (files `04_references/ref_<n>.md`) found:

| Reference | Use in the paper | Access | Finding |
|---|---|---|---|
| [4] Draher et al. (C-001) | IBAS raises Tc; texture; (111) phase | full text (arXiv) | Supports the Tc statement (A-01); contradicts the texture statement (A-02); TiN only (C-07) |
| [18] Polakovic et al. (C-002) | same | full text (arXiv) | Supports the Tc statement; no texture comparison; NbN only |
| [29] Chen et al. (C-003) | deposition temperature (E-06) | full text (arXiv) | Does not support the statement as cited (it varies nitrogen, not temperature); closest earlier evidence of nitrogen tunability, not used |
| [28] May et al. (C-005) | deposition temperature | abstract | Same direction, different system and quantity |
| [8] Potjan et al. (C-004) | 7 nm (D-09) | abstract | Number matches; Tc up to 7.32 K against about 3.1 K here |
| [19] and [20] Liang and Dai (C-006) | nitrogen-rich ZrNx more disordered | abstract | Supports structural degradation only; no transport |
| [21] Patsalas and Logothetidis (C-007) | same | abstract | TiN study; weak support |
| [26] and [27] WHH (C-008, C-009) | Eq. 2 | abstract | Theory includes the spin terms the paper omits |
| [24] BCS (C-015) | Eq. 1 | abstract | Could not access: the abstract does not mention Hc2 |
| [25] Gorter and Casimir (C-016) | Eq. 1 | record only | Could not access |
| [23] Anders (C-013) | structure zones | record only | Could not access; a 2024 corrigendum exists and is not mentioned |
| [15] to [17] (C-021 to C-023) and [22] (same paper as [1], C-014) | IBAS benefits; disorder | record only | Could not access |

Relevant work the paper does not cite: Ivry et al. on the scaling of Tc with sheet resistance in thin films including NbN (C-018); Baturina et al. on logarithmic, hopping and activated regimes in TiN near the superconductor-insulator transition (C-019); Beloborodov et al. on granular metals (C-020). The benchmark hopping sources used in this review are Meir (C-010) and Jenderka et al. (C-011).

## 7. Methods

Eight topics are treated in `05_methods.md`; in brief:

1. **Growth, composition and the no-beam control.** Growth parameters are stated; there is no film without the beam, no composition measurement, and flow, power and temperature vary together. Gap.
2. **XRD and SEM.** Scans and images are shown and the descriptive trends are visible; there are no methods, widths, uncertainties or texture measure, and zone labels are by eye. Gap, with a sound descriptive core.
3. **Transitions and Hc2.** Smooth data, a good power-law description and a correct coherence-length formula; the criterion does not match the points, only orbital WHH is tested, and there are no uncertainties. Gap, with sound parts.
4. **Hopping analysis.** The ordering of the three plotted forms is reproducible; the window is too narrow in R and T0 is far from the hopping regime. Gap, the most consequential.
5. **T0, R and Tc across films.** The T0-R correlation is real in the plotted points; the Tc-T0 null is truncated and power-confounded. Gap, with a sound core.
6. **Processing and consistency.** Raw transitions are shown; criteria, windows and smoothing interact and disagree between text, tables and figures. Gap, with sound parts.
7. **Statistics and uncertainty.** No uncertainties, no replication, R2 only. Gap.
8. **Data availability.** No data statement; the 9.8 T repeat is not shown. Gap.

Of the 32 checklist items, 28 depart, 2 comply, 1 could not be judged and 1 does not apply (close-out table in `05_methods.md`).

## 8. What would settle the open questions

The smallest set that would resolve the three Critical findings is items 1 to 3.

1. A free-exponent and local-slope analysis of R(T) for every film, over a range where ln R changes by many e-folds (some films were measured to 100 mK), with fit windows and T0 uncertainties shown for each point of Fig. 7 (E-03, E-05, E-08).
2. An independent measure of disorder and localization per film: Hall carrier density with k_F l and a density of states, so that T0 can be turned into a length and compared with the columns and the coherence length (E-09, G-02, B-06).
3. A complete table of films (R, Tc or its absence, T0 with window and uncertainty, power, flow, temperature), with Tc against T0 tested with power as a covariate and films with Tc below 2 K included, plus an independent pairing-scale measurement (F-01, F-02, G-03).
4. A no-beam control series at matched flow and power, composition (N/Zr and oxygen), and single-parameter series for flow, power and substrate temperature (A-02, B-04, G-01, E-06).
5. For Hc2: the full WHH form with the Pauli limit marked, data to lower temperature, uncertainties, an identified film, a corrected curve labelled BCS and the 9.8 T data (D-05, D-11, D-06, D-07, D-10).
6. For structure: XRD protocol, peak positions and widths with uncertainties, rocking curves, SEM measurement protocol, corrected scale bars and computed zone variables (C-01 to C-06, A-05).
7. A test of the confinement picture: critical current, fluctuation conductivity or local probes inside and across columns (F-03, F-04, G-03).
8. Corrections and disclosure: Table I and the legends (A-06, A-07), Fig. 6 labelling (E-05), a data and code availability statement, and the references that do not support their statements (A-02, A-03, E-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: more nitrogen flow gives higher sheet resistance, lower Tc and non-metallic conduction | established |
| B-04: controlled tuning from disordered metallic and superconducting to insulating transport | established in part |
| C-01: XRD shows no measurable change in long-range crystallinity | established in part |
| D-03: a free-exponent power law (n about 3.47) captures the Hc2 phase boundary | established |
| D-05: magnetotransport is not well described by the standard BCS model | established in part |
| D-11: nor by the dirty-limit WHH model | established in part |
| D-06: Hc2(0) of about 6.4 T by extrapolation | established in part |
| D-07: coherence length of 7 nm | established in part |
| E-03: low-temperature transport is 3D Mott VRH between 15 and 50 K | not established |
| E-07: T0 increases monotonically with sheet resistance over four decades | established |
| F-01: Tc shows no systematic dependence on T0 | established in part |
| F-02: decoupling of localization from the superconducting energy scale | not established |
| G-01: IBAS ZrN is established as a broadly tunable platform | established in part |
| G-02: the T0 scaling confirms disorder-driven localization | not established |

No headline claim is contradicted. No recommendation in a journal's terms is given because none was requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IBAS raised Tc of NbN and TiN | 1 | Supported | none | High |
| A-02 | IBAS previously shown to enhance texture in NbN and TiN | 1 | Contradicted | Minor | Medium |
| A-03 | IBAS improves densification, adhesion, voids and texture | 1 | Cannot Evaluate | Minor | Low |
| A-04 | ZrN as a tunable platform across conductive, resistive and dielectric regimes | 1 | Partially Supported | Minor | Medium |
| A-05 | All films 200 nm thick | 1 | Partially Supported | Minor | Low |
| A-06 | Power density range 3.18 to 4.82 W/cm2 | 1 | Contradicted | Minor | High |
| A-07 | Table I deposition temperature 300 to 500 C | 1 | Contradicted | Minor | High |
| A-08 | Study as a function of N2 partial pressure, power and temperature | 1 | Partially Supported | Minor | Medium |
| B-01 | More nitrogen flow: higher R□, lower Tc, non-metallic conduction (headline) | 1 | Supported | none | Medium |
| B-02 | Fig. 1 caption: Tc progressively suppressed and the transition broadens | 1 | Supported | none | High |
| B-03 | Trend consistent with established reports on nitride films | 1 | Partially Supported | Minor | Medium |
| B-04 | Controlled tuning from metallic and superconducting to insulating transport (headline) | 2 | Partially Supported | Major | Medium |
| B-05 | Almost three orders of magnitude in sheet resistance | 1 | Unsupported | Minor | Medium |
| B-06 | Sheet resistance used as the measure of electronic disorder | 1 | Partially Supported | Major | Medium |
| C-01 | No measurable change in long-range crystallinity or order (headline) | 2 | Partially Supported | Major | Medium |
| C-02 | (111) shifts to lower angle and (200) strengthens as R□ changes | 1 | Partially Supported | Minor | Medium |
| C-03 | Shift read as larger lattice spacing, consistent with disorder | 1 | Partially Supported | Minor | Medium |
| C-04 | Column width falls with R□, roughly linearly (Fig. 3d) | 1 | Supported | none | Medium |
| C-05 | Inverse relation said to match grain-boundary-limited scattering | 1 | Partially Supported | Minor | Medium |
| C-06 | Structure-zone assignments: zone T, zone 2, zone 3 | 1 | Unsupported | Minor | Medium |
| C-07 | Highest ZrN Tc said to need a well-defined (111) phase | 1 | Unsupported | Minor | Medium |
| C-08 | Conclusion: strong ZrN(111) texture and type-II behaviour | 1 | Partially Supported | Minor | Medium |
| C-09 | Prior reports: nitrogen-rich ZrNx has more disorder and less crystalline coherence | 1 | Partially Supported | Minor | Medium |
| D-01 | Fig. 4a: systematic suppression of the transition with field | 1 | Supported | none | High |
| D-02 | Curvature expected for a dirty-limit type-II superconductor | 1 | Partially Supported | Minor | Medium |
| D-03 | Free-exponent power law captures the phase boundary, n ≈ 3.47 (headline) | 2 | Supported | none | Medium |
| D-04 | Hc2 extracted from the midpoint of the resistive transition | 1 | Contradicted | Minor | Medium |
| D-05 | Not well described by the 'standard BCS model' (headline) | 2 | Partially Supported | Major | Medium |
| D-06 | Extrapolation to µ0Hc2(0) ≈ 6.4 T (headline) | 2 | Partially Supported | Major | Medium |
| D-07 | Extracted coherence length of 7 nm (headline) | 2 | Partially Supported | Major | Medium |
| D-08 | Failure of the parabolic form shows the films are not type I | 1 | Unsupported | Minor | High |
| D-09 | 7 nm in agreement with reported reactively sputtered ZrN | 1 | Partially Supported | Minor | Medium |
| D-10 | Repeat to 9.8 T gave similar results | 1 | Cannot Evaluate | Major | High |
| D-11 | Not well described by the dirty-limit WHH model (headline) | 2 | Partially Supported | Major | Medium |
| E-01 | 150-250 K: weak T dependence of a disordered metallic regime | 1 | Unsupported | Minor | Medium |
| E-02 | Smooth crossover from disordered metal to hopping between 150 K and 50 K | 1 | Unsupported | Minor | Medium |
| E-03 | 3D Mott VRH well describes low-temperature transport (15-50 K) (headline) | 2 | Unsupported | Critical | Medium |
| E-04 | Fig. 5: most extended linear regime for ln R against T^-1/4 | 1 | Supported | none | Medium |
| E-05 | Fig. 6: VRH range narrows with deposition temperature (15 K and 8 K) | 1 | Contradicted | Major | Medium |
| E-06 | Reduced disorder with higher deposition temperature, consistent with [28,29] | 1 | Partially Supported | Minor | Medium |
| E-07 | T0 increases monotonically with R□ over four orders of magnitude (headline) | 2 | Supported | none | Medium |
| E-08 | T0 range shows broad tunability of the localization strength | 1 | Unsupported | Major | Medium |
| E-09 | Larger T0 means shorter localization length: disorder-driven localization | 2 | Unsupported | Critical | Medium |
| E-10 | Superconducting samples fall on the same T0 trend | 1 | Unsupported | Minor | Medium |
| F-01 | Tc shows no systematic dependence on T0 (headline) | 2 | Partially Supported | Major | Medium |
| F-02 | Decoupling of localization physics from the superconducting energy scale (headline) | 2 | Unsupported | Critical | Medium |
| F-03 | ξ(0) of 7 nm against 25 nm columns: order parameter confined within columns | 2 | Unsupported | Major | Medium |
| F-04 | Pairing in column interiors, hopping at intercolumnar boundaries | 2 | Unsupported | Major | Medium |
| F-05 | Resistive transition marks phase coherence across the columnar array | 1 | Unsupported | Minor | Medium |
| G-01 | IBAS ZrN established as a broadly tunable platform (headline) | 2 | Partially Supported | Major | Medium |
| G-02 | Monotonic T0 scaling confirms disorder-driven localization as the governing mechanism (headline) | 2 | Unsupported | Critical | Medium |
| G-03 | Lack of T0-Tc correlation explained by ξ over column width | 2 | Unsupported | Major | Medium |
| G-04 | Nitrogen pressure and deposition temperature act as control parameters | 1 | Partially Supported | Minor | Medium |
| G-05 | Disorder engineered without chemical substitution or post-growth processing | 1 | Partially Supported | Minor | Medium |
| G-06 | Attractive for CMOS-compatible tunable superconducting and resistive systems | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Draher et al., Ion-beam assisted sputtering of titanium nitride thin films, Sci. Rep. 13, 6315 (2023) (reference [4] of the paper) | full_text | confirmed |
| C-002 | T. Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted sputtering, APL Mater. 6, 076107 (2018) ([18]) | full_text | confirmed |
| C-003 | F. Chen et al., Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration, Sci. Bull. 68, 674 (2023) ([29]) | full_text | confirmed |
| C-004 | R. Potjan et al., 300 mm CMOS-compatible superconducting HfN and ZrN thin films for quantum applications, Appl. Phys. Lett. 123, 172602 (2023) ([8]) | abstract | confirmed |
| C-005 | B. J. May et al., Molecular beam epitaxy of superconducting zirconium nitride on GaN substrates, AIP Adv. 14, 125327 (2024) ([28]) | abstract | confirmed |
| C-006 | D. Liang and W. Dai, Effect of nitrogen partial pressure on structure, mechanical property, and corrosion behavior of ZrNx films prepared by reactive DC magnetron sputtering, Scanning 2023, 3604077 (2023) ([19]; [20] repeats it) | abstract | confirmed |
| C-007 | P. Patsalas and S. Logothetidis, Optical, electronic, and transport properties of nanocrystalline titanium nitride thin films, J. Appl. Phys. 90, 4725 (2001) ([21]) | abstract | confirmed |
| C-008 | N. R. Werthamer, E. Helfand and P. C. Hohenberg, Temperature and purity dependence of the superconducting critical field, Hc2. III. Electron spin and spin-orbit effects, Phys. Rev. 147, 295 (1966) ([26]) | abstract | confirmed |
| C-009 | E. Helfand and N. R. Werthamer, Temperature and purity dependence of the superconducting critical field, Hc2. II, Phys. Rev. 147, 288 (1966) ([27]) | abstract | confirmed |
| C-010 | Y. Meir, Universal crossover between Efros-Shklovskii and Mott variable-range-hopping regimes, Phys. Rev. Lett. 77, 5265 (1996); not cited by the paper, used as a benchmark source | full_text | confirmed |
| C-011 | M. Jenderka et al., Mott variable range hopping and weak antilocalization effect in heteroepitaxial Na2IrO3 thin films, Phys. Rev. B 88, 045111 (2013); not cited by the paper, used as a benchmark source | full_text | confirmed |
| C-012 | A. B. Mei et al., Physical properties of epitaxial ZrN/MgO(001) layers grown by reactive magnetron sputtering, J. Vac. Sci. Technol. A 31, 061516 (2013) (reference [30] of the paper, which the text never cites) | abstract | confirmed |
| C-013 | A. Anders, A structure zone diagram including plasma-based deposition and ion etching, Thin Solid Films 518, 4087 (2010) ([23]); with its corrigendum, Thin Solid Films 808, 140574 (2024) | metadata | unverified |
| C-014 | D. Pilloud et al., Reactively sputtered zirconium nitride coatings: structural, mechanical, optical and electrical characteristics, Surf. Coat. Technol. 174-175, 338 (2003) ([1] and [22], the same paper) | metadata | unverified |
| C-015 | J. Bardeen, L. N. Cooper and J. R. Schrieffer, Theory of superconductivity, Phys. Rev. 108, 1175 (1957) ([24]) | abstract | confirmed |
| C-016 | C. J. Gorter and H. B. G. Casimir, On supraconductivity I, Physica 1, 306 (1934) ([25]) | metadata | unverified |
| C-017 | O. Saritas et al., THz electrodynamics and superconducting energy scales of ZrN thin films, Appl. Phys. Lett. 127, 192601 (2025) ([9]) | abstract | confirmed |
| C-018 | Y. Ivry et al., Universal scaling of the critical temperature for thin films near the superconducting-to-insulating transition, Phys. Rev. B 90, 214515 (2014); not cited by the paper | abstract | confirmed |
| C-019 | T. I. Baturina et al., Hyperactivated resistance in TiN films on the insulating side of the disorder-driven superconductor-insulator transition, JETP Lett. 88, 752 (2008); not cited by the paper | abstract | confirmed |
| C-020 | I. S. Beloborodov et al., Granular electronic systems, Rev. Mod. Phys. 79, 469 (2007); the arXiv version was posted in 2006; not cited by the paper | abstract | confirmed |
| C-021 | D. Dobrev, Ion-beam-induced texture formation in vacuum-condensed thin metal films, Thin Solid Films 92, 41 (1982) ([15]) | metadata | unverified |
| C-022 | M. Hibbs et al., Effects of substrate temperature and substrate material on the structure of reactively sputtered TiN films, Thin Solid Films 122, 115 (1984) ([16]) | metadata | unverified |
| C-023 | E. Hirsch and I. Varga, Thin film annealing by ion bombardment, Thin Solid Films 69, 99 (1980) ([17]) | metadata | unverified |

## Appendix C: Limits of this review

- **Single agent, not a fresh context.** The whole method was run by one agent; no sub-agent tool was available, so verification (Phase 7) was not done in a fresh context. The run was also interrupted once by a usage limit and resumed from the saved files; the conversation was summarised more than once, so earlier work was re-read from the files and not recalled.
- **Numbers read from figures are mine.** Quantities marked "my reading" were digitised from rendered PDF pages (a few per cent of an axis range); the paper's numerical data and supplementary material were not available, and none is mentioned in the paper. The 9.8 T repeat of the Hc2 measurement is not shown anywhere (D-10), so it could not be evaluated.
- **References not read in full.** [23] (and its corrigendum), [25], [22] and [1], [15], [16] and [17] were reached as bibliographic records only; [24], [8], [9], [19] and [20], [21], [26], [27] and [28] only as abstracts (C-015, C-004, C-017, C-006, C-007, C-008, C-009, C-005); [4], [18] and [29] were read as arXiv versions, without comparing the published versions or the supplement of [29]. Citation verification is therefore partial: six sources remain unverified (C-013, C-014, C-016, C-021, C-022, C-023), and the statements resting on them are listed in `07_verification.md`.
- **Theory and textbook relations.** The original Mott and Efros-Shklovskii papers, the Pauli limit, the Mott hop-length criterion and the Ginzburg-Landau length were not opened as sources; where they are used they are marked as recollection, and no Critical or Major verdict rests on them. The benchmark hopping sources (C-010, C-011) were read in full.
- **Ablation configuration.** Only the seven core checklist cards were available; technique checks for sputtered nitride films, transport fitting and Hc2 analysis were written as ad hoc items with benchmark sources (items P-24 to P-32 of `01_checklist_and_references.md`).
- **Web access** was available and used for records and abstracts; sources behind publisher pages that refused access are listed above.
