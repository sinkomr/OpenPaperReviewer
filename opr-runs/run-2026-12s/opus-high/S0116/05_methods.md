# Phase 5: Methods deep-dive

## Topic 1: Sample design and replication

**What the paper does.** Two compositions, each as one as-grown and one hydrogenated sample (Sec. II, p. 2): FM Mn0.93Sb2.07Te4 hydrogenated for 46 h and AFM Mn0.77Sb2.25Te4 for 93 h. Every comparison in Figs. 1, 3, 4 and 5 is one spectrum or one dataset per condition. XPS and resPES were done on the FM samples only. Whether "as-grown" and "hydrogenated" are pieces of one crystal, or the same crystal recleaved after treatment, is not stated; neither are the number of cleaves or spots, nor how the compositions were measured.

**What standard practice requires.** For a comparison between treated and untreated samples, independent units per condition and a statement of what one unit is [checklist C-STATISTICS 1]; the treatment as the only variable between the compared samples [C-CONTROLS 1].

**Assessment.** Gap. With n = 1 per condition, sample-to-sample and spot-to-spot variation cannot be separated from the hydrogen effect, and in a crystal with tens of percent antisite disorder probed by a 5 µm beam that variation is the first thing to rule out. The two compositions also differ in dose by a factor of two, so composition and dose are confounded in every FM-versus-AFM statement.

**Claims affected.** B-04, B-10, E-01, E-03, E-05, D-11, F-01, G-08, G-11.

**What would close it.** Several spots and cleaves per condition, ideally on one crystal measured before hydrogenation, after it and after hydrogen release by annealing; both compositions dosed for the same time.

## Topic 2: Hydrogenation and its verification

**What the paper does.** Immersion in aqueous HCl following [18], [26] (p. 2); no measurement on these samples shows that hydrogen was taken up, how much, or that the magnetic state changed, and no control sample (exposed to the solution, or dehydrogenated) is shown.

**What standard practice requires.** Hydrogen in solids is usually identified by a hydrogen-specific probe or by reversible effects on a property (Myers et al., the paper's ref. [20]; unverified benchmark, C-013); [18] used transport and magnetization [C-001] and [26] used XPS of a Te–H component and annealing reversal [C-002].

**Assessment.** Gap. Every result attributes changes to hydrogen on the strength of the treatment history alone. The doses (46 h, 93 h) are far longer than the "minutes to hours" in [18], and [18] reports that the hydrogenated FM crystal becomes AFM, so the label "hydrogenated FM" probably names a crystal that was no longer FM; that matters little at 130 K but is not mentioned.

**Claims affected.** All of groups B–G that attribute changes to hydrogen; most directly G-07 to G-10, F-01.

**What would close it.** Hall or magnetization on the measured crystals before and after treatment, and a reversal by annealing measured spectroscopically.

## Topic 3: Static ARPES spectral-weight comparison

**What the paper does.** k-integrated EDCs over ≈±1 Å⁻¹ at hν = 95 eV with a 5 µm beam at 75–77 K (Fig. 1g) and k-integrated spectra of unstated origin (Fig. 4a, b); differences of ≈10–25 %; normalization not stated, and the two panels of Fig. 4 appear normalized at different energies.

**What standard practice requires.** Intensity is the spectral function times matrix elements plus a secondary background, and the resolution [C-008]; comparisons between samples need the same geometry, photon energy and flux normalization, and a stated normalization (P-24).

**Assessment.** Gap. The polarization analysis of Fig. 1c, d is sound and standard. The spectral-weight comparison, which carries the abstract's "reshaping the valence band spectral weight", rests on single spectra with unstated normalization, no uncertainty and no robustness check, and the "conservation of spectral weight" (B-05) may follow from the normalization.

**Claims affected.** B-04, B-05, B-06, B-08, B-10, G-05, G-07.

**What would close it.** State the normalization; show the difference under two normalizations; add spot-to-spot spread as an error band.

## Topic 4: trARPES comparisons

**What the paper does.** 1.55 eV pump at 20 and 400 µJ/cm², 6.2 eV probe, 130 K, 100 meV and ≈100 fs resolution (p. 2). Hydrogenated samples at 20 µJ/cm²; the as-grown fluence is not stated. ΔI maps are made by subtracting the negative-delay EDC (Fig. 3 caption); ΔI/I0 is plotted, with I0 not defined above EF. Decay times from single-exponential fits with stated uncertainties (Fig. 3). A finite signal below EF is attributed to "transient electrostatic effects" and set aside (p. 4).

**What standard practice requires.** Matched absorbed fluence (or a fluence series) for every pair of samples compared, a defined normalization, and quantified surface photovoltage, which shifts band positions rigidly in time [C-009] (P-25).

**Assessment.** Gap, with sound parts. The fits carry uncertainties, which is good practice, and the traces' scatter in Fig. 3 is consistent with them. But the as-grown fluence is undisclosed, so the hydrogen comparisons of amplitude (E-01, E-02), decay time (D-09) and E2 − E1 (D-12) may be comparisons across a 20-fold fluence difference. The photovoltage acknowledged on p. 4 can move E1 and E2 by tens of meV, the size of the reported gap change. The "band gap" E2 − E1, with E1 at EF in a p-type sample, includes the VBM–EF offset (D-05). The Fig. 3 legend swaps E1 and E2.

**Claims affected.** D-05, D-09, D-12, D-13, E-01, E-02, E-03, E-04, G-11.

**What would close it.** State the fluence of every dataset; remeasure all four samples at one fluence; define I0; report the SPV shift at negative delay; give the static VBM position.

## Topic 5: XPS energy scale and line-shape analysis

**What the paper does.** µ-XPS at 850 eV (3d, 2p) and 95 eV (4d) after Shirley background subtraction (Fig. 5); peak assignments to two Mn components, two Te sites and two Sb components; no fits shown, no energy reference, no normalization between spectra; Mn 2p data with ≈10 % point scatter.

**What standard practice requires.** Binding energies referenced to the Fermi edge of a metal in contact and charging excluded before chemical shifts are interpreted (Greczynski and Hultman 2020, C-010, unverified); fitted components with stated constraints and the Shirley background (C-011, unverified) (P-26, P-27).

**Assessment.** Gap. The raw line shapes are shown, which lets a reader see the changes, and the Shirley subtraction is stated. But the interpretations depend on decompositions that are not shown, and the most striking change, a ≈1.1–1.2 eV high-BE component present in both Te 3d and Sb 3d of the as-grown sample and largely gone after hydrogenation, is not discussed as a common feature. A common shift of the same size on two elements is the signature of an electrostatic or phase effect as readily as of site chemistry. The 3d-versus-4d depth argument is weak (F-10). The Te 3d change is opposite in sign to the Te–H signature of [26] (F-07).

**Claims affected.** F-01 to F-10, G-07, G-10.

**What would close it.** Fermi-edge referencing, constrained fits, several spots, and a depth series; a test of the common-shift hypothesis (e.g. flood-gun or photon-flux dependence).

## Topic 6: Consistency between sections and techniques

**What the paper does.** Static ARPES finds no band shift (C-01) while trARPES finds E2 − E1 smaller by 20–30 meV (D-12); the text gives "100 meV" for a 67 meV difference (D-07); the text calls the Mn 3d band broadened (p. 2) and unaffected (p. 3) (B-09); "8.5 eV" in the text against −8.8 ± 0.2 eV on the arrow; Fig. 1 caption 77 K against 75 K in the methods; Fig. 3 caption Δk = 0.3 Å⁻¹ against ±0.17 Å⁻¹ in the text; Fig. 5 caption panel letters against the figure (F-11); Fig. 3 legend E1/E2 swapped; "Coming back to Fig. 1c" where Fig. 1g is meant.

**What standard practice requires.** One value per quantity throughout and figures labelled as described (C-CONSISTENCY 1, 3).

**Assessment.** Gap, mostly of presentation, but two items matter: the no-shift/gap-reduction pair, which may be one chemical-potential shift seen by one technique and not the other, and the swapped legend, which a reader must resolve to read the dynamics.

**Claims affected.** B-09, C-01, D-07, D-12, F-11, D-04.

**What would close it.** Corrections, and a joint analysis of static band positions and trARPES E1, E2 positions.

## Topic 7: Availability of data and analysis

**What the paper does.** No data or code statement; no supplementary material.

**What standard practice requires.** Data for the main results in a repository or a stated reason (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Normalizations, integration windows and fits cannot be checked or redone.

**Claims affected.** B-04, B-05, B-10, E-01, E-02, F-01 to F-06.

**What would close it.** Deposit the spectra and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis described or shared | departs | Topics 3, 5, 7 |
| P-3 | Uncertainties on reported quantities | departs | D-05, D-12, C-01, F-02; decay times comply (Topic 4) |
| P-4 | Uncertainty carried into differences | departs | D-09 (recomputed here), D-12 |
| P-5 | Energy-scale calibration and reference | not enough detail to tell | Topic 5; C-01; Au Fermi edge stated for trARPES only |
| P-6 | Control without hydrogen effect | departs | Topic 2; B-04, F-01 |
| P-7 | Same conditions for compared samples | departs | Topic 4; D-09, E-01, E-03 |
| P-8 | Alternatives tested by measurement | departs | B-04, C-03, F-01, G-08 |
| P-9 | Protection against expectation bias | not enough detail to tell | Topic 3 |
| P-10 | Every processing step stated | departs | Topics 3, 4, 5 |
| P-11 | Unprocessed data shown | complies | Figs. 1g, 4, 5 show the spectra themselves, not only differences |
| P-12 | Robustness to processing choices | departs | B-04, B-05, B-10 |
| P-13 | Evidence proportionate, independent lines | departs | G-07, G-08, G-10 |
| P-14 | Conclusions matched to results | departs | G-08, G-09, G-10, G-13 |
| P-15 | Values beyond established limits | complies | no value found beyond known ranges; D-06 not checkable |
| P-16 | Same samples and values throughout | departs | Topic 6 |
| P-17 | Derived numbers recomputable | departs | D-07, D-09 |
| P-18 | Figures show what text says | departs | B-08, D-04, F-11, Topic 6 |
| P-19 | Separate panels show different data | complies | Figs. 3, 4: noise differs between all panels compared |
| P-20 | Number of independent samples stated | departs | Topic 1 |
| P-21 | Effect sizes with uncertainties | departs | D-09, D-13, E-01, E-02 |
| P-22 | Selection of shown data disclosed | not enough detail to tell | Topic 1 |
| P-23 | Scatter consistent with uncertainties | complies | Fig. 3 fits; Mn 2p noise noted (F-02, F-04) |
| P-24 | ARPES intensity comparisons controlled | departs | Topic 3 |
| P-25 | trARPES fluence matched, SPV quantified | departs | Topic 4 |
| P-26 | XPS referencing and charging | not enough detail to tell | Topic 5 |
| P-27 | XPS fits shown with constraints | departs | Topic 5; F-03 to F-06 |
| P-28 | Surface/bulk depth argument | departs | F-10 |
| P-29 | Hydrogen uptake and location verified | departs | Topic 2 |

## Effect on verdicts

No verdict changed.
