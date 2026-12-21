# Phase 5: Methods deep-dive

Sources used here: C-001, C-007, C-008, C-012, C-013, C-014, C-015 (unverified), C-019.

## Topic 1: Film growth and ion assist

**What the paper does.** Reactive DC sputtering of a 3 in Zr target in Ar (30 sccm) plus N2 introduced through an end-Hall ion source (100 eV, 0.5 A), at 3 mTorr, on high-resistivity Si, with power density, N2 flow and substrate temperature varied; 200 nm films (Sec. II, Table I). Pre-cleaning, pre-sputtering and target nitridation are described.

**What standard practice requires.** A growth series states, for each film, every varied parameter, and includes a comparison growth without the ion source if an effect is attributed to ion assist. The film-to-film parameter table is the minimum for reproducing the series.

**Assessment.** Gap. The description of the system, geometry and cleaning is detailed and sound. But growth parameters are inconsistent between text, Table I and figure legends (B-02, B-03), no table links films to conditions, the ion beam footprint is not given so the quoted ion power density cannot be checked (B-04), and no film without the ion source is shown (G-01, G-03).

**Claims affected.** B-02, B-03, B-04, B-08, G-01, G-03.

**What would close it.** A per-film table of N2 flow, power, substrate temperature, R, Tc; the beam footprint; a control series without the ion source.

## Topic 2: Composition and phase

**What the paper does.** Nitrogen flow is the main control parameter; composition (N/Zr, oxygen) and phase purity are not measured. XRD is theta-2theta only for four films (Fig. 2).

**What standard practice requires.** Studies of nitride films across a nitrogen series report composition (RBS, XPS or similar), including oxygen, because oxynitride and nitrogen-rich phases form and change transport [C-007], [C-008].

**Assessment.** Gap, and it is the largest in the paper: without composition the paper cannot separate disorder from stoichiometry, and its claims of "disorder-driven" transport and of tuning "without chemical substitution" lean on that separation.

**Claims affected.** B-05, B-08, C-02, D-12, G-01, G-02.

**What would close it.** Composition and phase analysis for each film, with oxygen; texture by rocking curve.

## Topic 3: Sheet resistance, thickness and contacts

**What the paper does.** Four-probe measurement in a PPMS with aluminium contact pads; thickness 200 nm by profilometer; sheet resistance R□ is the organising variable. The temperature at which R□ is quoted, the contact geometry and the uncertainty are not stated.

**What standard practice requires.** A stated temperature and geometry for the sheet resistance, and thickness uncertainty; Hall data to separate carrier density from mobility [C-007 shows composition can change the phase].

**Assessment.** Sound for the basic measurement; gap for the use of R□ as a disorder measure (B-05).

**Claims affected.** B-01, B-05, D-08, D-09.

**What would close it.** R□ at a stated temperature with uncertainty; Hall measurements.

## Topic 4: Normal-state R(T) and hopping analysis

**What the paper does.** Linearises ln R against T^-1/4, T^-1/2 and 1/T for one film (Fig. 5); declares 3D Mott VRH over 15-50 K; extracts T0 per film (Fig. 7) and compares with Tc (Fig. 8); examines three substrate temperatures (Fig. 6), one dataset smoothed.

**What standard practice requires.** A VRH claim shows a resistance change over many decades, a local activation-energy analysis, a self-consistent localization length and hopping length, and competing mechanisms (weak localization, electron-electron interaction, Efros-Shklovskii) [C-015 (unverified), C-019]. Smoothing procedures are described.

**Assessment.** Gap. The fitted T0 values (1e-5 to 0.7 K) are far below the 5-50 K window; the resistance of the Fig. 5 film changes by only about 16 %, and the hopping length calculated from the paper's own T0 is below the localization length (D-03). The fit window differs between text, captions and axes (D-07). The ranking of linearisations is by eye (D-05). No theory source is cited.

**Claims affected.** D-03, D-04, D-05, D-06, D-07, D-09, D-10, D-12, F-01, F-02.

**What would close it.** The analysis described under D-03 on all films with stated windows and uncertainties.

## Topic 5: Upper critical field and coherence length

**What the paper does.** Hc2(T) from the midpoint of the resistive transition at fields 0.25-5 T (data from about 2.0 to 3.05 K), compared to three forms (Fig. 4b); extrapolations 6.4, 10.9 and 13.0 T; xi(0) from the Ginzburg-Landau formula.

**What standard practice requires.** Hc2(T) is measured to a small fraction of Tc, or reported with the model range as its uncertainty; WHH is tested with the Maki and spin-orbit terms, which are part of the cited theory [C-012], [C-013]; the paramagnetic limit is considered [C-014]; the field orientation and criterion are stated.

**Assessment.** Mixed. Sound: the paper states plainly that its fits are not anchored near T = 0 and gives all three extrapolations; the xi formula is applied correctly (E-10). Gap: no uncertainties; the plotted "BCS" curve does not match Eq. 1 as printed (E-03); the spin terms and Pauli limit are absent; the abstract and the text disagree about WHH (E-02, E-05); the 9.8 T runs are not shown (E-08).

**Claims affected.** E-02 to E-10, F-05.

**What would close it.** Hc2 data to lower temperatures (dilution-refrigerator data are said to exist for some films), a Maki-WHH fit, uncertainties.

## Topic 6: Structure characterisation (XRD, SEM)

**What the paper does.** Theta-2theta XRD of four films (Fig. 2); cross-section SEM of three films (Fig. 3a-c) and column widths for about ten films (Fig. 3d); structure-zone labels.

**What standard practice requires.** Instrument, radiation and scan parameters; peak positions, widths and intensity ratios with uncertainties; a description of how grain width was measured and how many columns.

**Assessment.** Gap. The XRD measurement is not described in the Methods; the abstract's "no measurable change" conflicts with the text and Fig. 2 (C-01); texture is supported qualitatively (C-05). The SEM trend of width against R□ is a real correlation (C-03) but has no uncertainties.

**Claims affected.** C-01 to C-06, F-04, F-05.

**What would close it.** A table of XRD peak parameters and an SEM statistics description.

## Topic 7: Statistics, uncertainty and sample selection

**What the paper does.** Reports R2 values only; no uncertainties on T0, n, Hc2(0), xi, Tc or widths; the film sets in Figs. 1, 3d, 7, 8 are of different, unstated size and partly inconsistent (n = 5, 5, 15 in Fig. 7; 3, 11, 3 in Fig. 8).

**What standard practice requires.** Stated numbers of independent films, uncertainties on quoted quantities, disclosure of which films are plotted and why (checklist items P-3, P-20, P-22).

**Assessment.** Gap. The Tc-T0 plot is limited to superconductors with Tc above about 2.1 K, which bears on the decoupling claim (F-01).

**Claims affected.** D-09, E-03, E-06, E-07, F-01, F-02.

**What would close it.** All films tabulated with uncertainties.

## Topic 8: Consistency of figures and tables, and data availability

**What the paper does.** No data or code statement. Values are inconsistent across sections (B-02, B-03, D-07, D-08), figure sets differ (Fig. 7 against Fig. 8), two traces in Fig. 1 coincide above 1.3 K, a caption describes a transition not visible (B-07), and the reference list duplicates two entries and carries seven uncited entries.

**What standard practice requires.** One value per quantity; independent panels showing independent data (or a stated repeat); a data availability statement.

**Assessment.** Gap. Each point is small, but together they limit a reader's ability to check which film underlies which figure.

**Claims affected.** B-02, B-03, B-06, B-07, D-07, D-08, F-01.

**What would close it.** A single film table; the raw R(T) data; clarification of Fig. 1's 4 and 6 sccm traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8; no statement in paper |
| P-2 | Analysis repeatable | departs | D-07; Topics 4, 5 |
| P-3 | Uncertainties on quantities | departs | E-06, E-07, E-10; Topic 7 |
| P-4 | Uncertainty carried through | departs | E-10, F-05; Topic 5 |
| P-5 | Calibration described | not enough detail to tell | B-01, B-05; Topic 3 (no thermometry or field calibration, thickness uncertainty absent) |
| P-6 | Control for ion assist | departs | G-01, G-03; Topic 1 |
| P-7 | Protection against expectation | not enough detail to tell | E-03, E-06; fit forms and windows not shown to be fixed in advance |
| P-8 | Alternatives tested | departs | D-03, D-12, E-05, F-04; Topics 2, 4 |
| P-9 | Processing steps described | departs | C-01, D-06, D-07 (smoothing in Fig. 6; midpoint criterion; fits) |
| P-10 | Unprocessed data available | departs | D-01, D-02, E-08 |
| P-11 | Robustness to processing choices | departs | D-03, E-03, E-05 (fit window and form dependence) |
| P-12 | Evidence matches tier-3 claims | departs | F-02, F-04 |
| P-13 | Independent lines of evidence | departs | D-12, F-04, B-08 (single measurement type) |
| P-14 | Conclusions matched to results | departs | E-02, E-05, D-12, G-01 |
| P-15 | Values beyond limits | not enough detail to tell | E-07 (6.4 T against the paramagnetic limit for a 3 K Tc; weak-coupling coefficient recalled) |
| P-16 | Same quantity, same value | departs | B-02, B-03, D-07, D-08 |
| P-17 | Recomputable numbers | complies in part | E-10, F-05 recomputed; B-04 not recomputable; D-03 recomputed from figure |
| P-18 | Figures show what text says | departs | B-07, D-01, D-02, F-03, E-03 |
| P-19 | Separate measurements, separate data | not enough detail to tell | B-06 (Fig. 1 4 and 6 sccm traces coincide above 1.3 K); D-09 (Figs. 7 and 8) |
| P-20 | Sample size and replication | departs | B-06, B-08, D-09, F-01 |
| P-21 | Effect sizes, not only thresholds | departs | E-03, F-01 |
| P-22 | Analysis choices disclosed | departs | F-01 (selection by Tc above 2 K), D-06 (smoothing) |
| P-23 | Scatter fits measurement | not enough detail to tell | C-03 (Fig. 3d scatter about 2 nm), B-06 |
| P-24 | Hc2 extrapolation anchored; spin terms tried | departs | E-05 to E-07 |
| P-25 | xi uncertainty carried; film identified | departs | E-10, F-05 |
| P-26 | VRH self-consistency; competitors | departs | D-03 to D-05 |
| P-27 | Composition versus disorder | departs | B-05, B-08, G-02; Topic 2 |
| P-28 | XRD texture quantified | complies in part | C-05 (qualitative strong (111)); C-01, C-02 |

## Effect on verdicts

No verdict changed. The Phase 4 reading of refs. 12, 14, 11 (A-04), ref. 5 (A-07) and refs. 26 and 27 (E-05, E-06) confirmed the Phase 3 verdicts as written.
