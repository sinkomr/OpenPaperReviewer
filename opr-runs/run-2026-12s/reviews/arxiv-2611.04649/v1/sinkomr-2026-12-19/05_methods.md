# Phase 5: Methods deep-dive

Eight topics. Benchmarks cited for standard practice (C-008, C-009, C-010) are textbook or review references named from recall; they are recorded as unverified judgement unless Phase 7 upgrades them.

## Topic 1: Preparation and characterisation of the crystals, and the hydrogen treatment

**What the paper does.** Flux-grown crystals "according to [18]"; HCl immersion for 46 h (FM, Mn0.93Sb2.07Te4) and 93 h (AFM, Mn0.77Sb2.25Te4); cleaving in situ at < 1 × 10^-10 mbar (Methods, p. 2). No composition method, thickness, HCl concentration, rinse, storage time or magnetic characterisation is given. Hydrogen is not measured.

**What standard practice requires.** A treatment that claims hydrogen as the agent needs a probe of hydrogen or a reversibility test, and a control that excludes other effects of the solution. The same group's earlier work does both: [26] (C-002) uses ToF-SIMS and shows that XPS finds no Cl and that annealing "restores the original state"; [18] (C-001) shows reversibility in transport and magnetisation.

**Assessment.** Gap. The treatment follows published protocols, which is a strength (A-01). The hydrogen probe, the control and the characterisation of these specific crystals are missing; doses differ by a factor 2 between the two crystals.

**Claims affected.** A-01, A-02, G-01, G-02, G-03, G-04, G-05, F-05.

**What would close it.** ToF-SIMS or nuclear reaction analysis on the same crystals; spectra after the release anneal; a non-hydrogen control immersion; the composition method; M(T).

## Topic 2: Valence-band ARPES and spectral-weight comparison

**What the paper does.** 25 eV ARPES on the as-grown FM crystal (Fig. 1c, d); 95 eV maps of the as-grown and hydrogenated FM crystals integrated over |k| < 1 Å^-1 and compared (Fig. 1g); static k-integrated spectra from the 6.2 eV setup for FM and AFM (Fig. 4a, b). The resolution is 30 meV (CASSIOPEE, Methods); for the 95 eV data it is not stated.

**What standard practice requires.** A claim of spectral-weight transfer needs a stated normalisation independent of the effect, repeated spectra from several cleaves and positions, and the spread shown (P-9, P-10, P-20, P-24; C-010, C-008 for general practice, unverified).

**Assessment.** Gap, with credit: the spectra are shown with their difference, the arrows mark the energies discussed, and Figs. 1g and 4a, b are in broad agreement on where the changes lie (valence band near −1 to −2 eV higher with hydrogen in both). But each condition is one spectrum, normalisation is unstated, and "A1 + A2 + A3 = 0" holds by construction if the curves were normalised to equal area (C-03).

**Claims affected.** C-02, C-03, C-04, C-06, E-01, G-01.

**What would close it.** Spectra from several cleaves and spots per condition with a stated normalisation; resonant photoemission on the hydrogenated crystal (C-06).

## Topic 3: Test for doping and the chemical potential

**What the paper does.** Looks for a rigid shift of the valence band in Fig. 1e, f and Fig. 4a, b; sees none by eye; argues for a pinned chemical potential (p. 2).

**What standard practice requires.** A shift or its absence is quantified from the Fermi wavevector or from an EDC edge, with an uncertainty, and compared with the shift expected for the carrier change reported elsewhere ([18], C-001: reduced hole density, "self-limiting", p-type throughout).

**Calculation (not from the paper).** For an isotropic parabolic band, E_F − E_VBM = ħ²(3π²p)^(2/3) / (2m*), and a fractional fall f of the hole density p moves E_F by ΔE = (E_F − E_VBM)·[1 − (1 − f)^(2/3)] and k_F by [1 − (1 − f)^(1/3)]·k_F. Assumptions: a single parabolic band with m* = 0.3 m_e, and densities spanning the range that Bi- and Sb-based tellurides show (assumed; neither value is from the paper). Results, computed here (log-spaced in p):

| p (cm^-3) | k_F (Å^-1) | E_F − E_VBM (meV) | ΔE for f = 0.1 (meV) | ΔE for f = 0.2 (meV) | ΔE for f = 0.5 (meV) |
|---|---|---|---|---|---|
| 1 × 10^19 | 0.067 | 56 | 3.8 | 7.8 | 21 |
| 3 × 10^19 | 0.096 | 117 | 8.0 | 16 | 43 |
| 1 × 10^20 | 0.144 | 262 | 18 | 36 | 97 |
| 3 × 10^20 | 0.207 | 545 | 37 | 75 | 202 |
| 1 × 10^21 | 0.309 | 1215 | 82 | 168 | 450 |

Sensitivity: the result scales as 1/m* and as p^(2/3); the table is valid only where a single parabolic band is a fair description (not for a strongly non-parabolic or multi-valley valence band, and not near the band edge). The result is that a fall of hole density of 10–20 % at 10^19–10^20 cm^-3 shifts E_F by 4–36 meV, below the visual resolution of a 95 eV band map, so "no evident shift" does not exclude a change of the size [18] describes.

**Assessment.** Gap. The shift is not measured, and the pinned-potential argument conflates a surface dipole with a bulk Fermi-level change (C-07, C-08).

**Claims affected.** C-07, C-08, G-02, G-03.

**What would close it.** k_F or EDC-edge values with uncertainties at 25 eV before and after; a Hall measurement on the same crystal.

## Topic 4: Time-resolved ARPES

**What the paper does.** 1.55 eV pump at 20 or 400 µJ/cm2, 6.2 eV probe, 130 K, 100 meV resolution, ≈ 100 fs cross-correlation (Methods). ΔI/I0 maps (Fig. 3), time traces integrated over 0.1 eV, exponential fits with uncertainties (Fig. 3c, d, g, h), EDCs at the delay of maximum signal (Fig. 4c, d). Gaps from the separation of two 0.1 eV windows.

**What standard practice requires.** Equal pump fluence between samples that are compared, or a fluence series; stated analysis windows; extraction of peak positions with uncertainty; recognition of surface photovoltage (P-25, P-26; C-008, unverified judgement).

**Assessment.** Mixed. Sound: the maps and traces are shown, the fits carry uncertainties, a ≈ 2.4 ps recombination time is reproduced for two crystals (D-04), and the paper notes the transient population below E_F as a surface effect. Gaps: the fluence of each dataset is not stated and the hydrogenated data used the lower of two (A-03); the gap values follow from window centres and are smaller than the resolution (D-01, D-06); the E1/E2 legends are swapped; the ratio factors depend on how they are extracted (E-02, E-03); ΔI/I0 is read as a density-of-states change (E-05); surface photovoltage is "not considered further".

**Claims affected.** A-03, D-01, D-02, D-03, D-05, D-06, D-07, D-08, E-02, E-03, E-04, E-05, G-05.

**What would close it.** The fluence of each dataset, equal-fluence comparison and a fluence series; fitted E1 and E2 with uncertainties; a statement on surface photovoltage.

## Topic 5: Core-level photoemission

**What the paper does.** XPS at 95 eV (4d, 3p) and 850 eV (2p, 3d) photon energy, Shirley background subtracted, as-grown versus hydrogenated FM crystals (Fig. 5). Assignments by inspection; no fits.

**What standard practice requires.** Calibrated binding-energy scale, fitted components with constrained line shapes, stated normalisation, and a survey for contaminants (Cl, O, C) (P-27; C-009, unverified judgement).

**Assessment.** Gap, with credit: the spectra are measured on the same beamline for both crystals, the raw spectra are shown without smoothing, and the strongest visible effect (the Sb 3d component 2/2′ weakening, the Mn 2p3/2 shift) is plain. But intensities of different lines change by factors 0.65 to 1.4 (Mn 2p, Te 3d, Sb 3d), unexplained; no Cl 2p or O 1s; the Te 3d two-site decomposition is not drawn; the caption lists the panels in a different order from the figure (Q-11); both modes sample the top one to three septuple layers (F-04).

**Claims affected.** F-01, F-02, F-03, F-04, F-05, G-04.

**What would close it.** Fitted components with uncertainties, Cl 2p and O 1s, and the same on an annealed crystal.

## Topic 6: Consistency between techniques and detection of the agent

**What the paper does.** Combines ARPES, resonant photoemission, trARPES and XPS and reads them as one picture of hydrogen at Mn and Te sites.

**What standard practice requires.** At least one technique that detects the agent (hydrogen) and one that locates it, with the electronic changes then compared with it (P-13, P-28). The cited protocol paper [26] (C-002) does this with ToF-SIMS.

**Assessment.** Gap, with credit: the techniques agree in pointing to changes at Mn-, Te- and Sb-related features, and the picture matches [18]. But all four techniques are spectra of the electronic states; none detects hydrogen, so agreement between them cannot separate hydrogen from other effects of the treatment.

**Claims affected.** G-01, G-02, G-03, G-04, F-05.

**What would close it.** Hydrogen detection on the same crystals, depth profile compared with the photoemission probing depth, and release-anneal spectra.

## Topic 7: Statistics, replication and uncertainty

**What the paper does.** Gives fit uncertainties for lifetimes (Fig. 3); gives none for gaps, shifts, ratios or spectral differences; does not state the number of crystals, cleaves or spots.

**What standard practice requires.** A stated number of independent samples per result and the spread between them (P-20, P-21, P-22, P-23; JCGM 100:2008 for uncertainty, via the C-UNCERTAINTY card, source not opened in this run).

**Assessment.** Gap. Every comparison is one as-grown and one hydrogenated spectrum or trace, and lifetime uncertainties cover fitting only. The effect sizes are large in some cases (AFM ΔI/I0 up by a factor 2–3) and small in others (gap changes of 20–30 meV).

**Claims affected.** C-02, D-01, D-05, D-06, E-01, E-02, E-03, E-04, F-01.

**What would close it.** Repeats on independent cleaves and crystals, with the spread shown.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data, code or supplementary material is stated or supplied; no supplementary material is referred to.

**What standard practice requires.** A data statement and enough detail to repeat the analysis (P-1, P-2).

**Assessment.** Gap (data availability not stated; normalisation and fitting not described). Nothing is missing from a referred supplement.

**Claims affected.** none directly; limits what can be rechecked.

**What would close it.** A data availability statement and analysis details.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 2, 4, 5, 8; C-02, D-01 |
| P-3 | Uncertainty on headline quantities | departs | D-01, D-06, F-01; Topic 7 |
| P-4 | Uncertainty carried to derived values | departs | D-05, D-06, E-02, E-03; Topic 7 |
| P-5 | Calibration described | departs | A-03; Topic 5 (no binding-energy reference) |
| P-6 | Control where effect absent | departs | A-01, F-05, G-01; Topic 1 |
| P-7 | Expectation protection | not enough detail to tell | whole paper (none reported) |
| P-8 | Alternatives tested | departs | C-08, D-07, E-05, G-02; Topics 1, 4 |
| P-9 | Processing described | departs | C-02, C-03, F-01; Topics 2, 5 |
| P-10 | Raw alongside processed | departs | C-02, E-01; Topic 2 |
| P-11 | Robust to processing choices | departs | E-02, E-03; Topic 4 |
| P-12 | Evidence proportional to claim | departs | G-02, G-06, E-04 |
| P-13 | Independent lines of evidence | complies in part | G-01, G-04; Topic 6 (four spectroscopies, no hydrogen detection) |
| P-14 | Conclusions match results | departs | G-03, G-04, G-06; abstract and conclusions |
| P-15 | Values beyond established limits | not applicable | no value outside known limits found (gap 0.46–0.55 eV; lifetimes of ps) |
| P-16 | Same values everywhere | departs | D-02 (100 vs 67 meV), D-05 ("1 ps" vs 0.7), E-02, E-03, A-03 |
| P-17 | Numbers recomputable | departs | D-02, D-05, E-02, E-03 |
| P-18 | Figures show what the text says | departs | C-05, C-06 ("Fig. 1c"), D-04 (legend swap), Fig. 5 caption (Q-11) |
| P-19 | Separate measurements, separate data | complies | E-04: the panels in Figs. 3 and 4 show different noise and detail; no duplicate found |
| P-20 | Sample count and unit of replication | departs | C-02, G-05; Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | C-02, C-07, E-01, F-01; Topic 7 |
| P-22 | Analysis choices disclosed | departs | E-04 (delay of maximum, windows); Topic 4 |
| P-23 | Scatter fits the measurement | not enough detail to tell | F-01 (Mn 2p noise ≈ 10 % of peak height, shifts of 0.5 eV quoted); Fig. 3 trace noise looks as expected for the small count rates |
| P-24 | Normalisation of spectral-weight comparisons | departs | C-02, C-03, E-01; Topic 2 |
| P-25 | trARPES fluence and population versus DOS | departs | A-03, D-05, E-05; Topic 4 |
| P-26 | Gap extraction with uncertainty versus resolution | departs | D-01, D-06; Topic 4 |
| P-27 | XPS fits, Cl/O checks, consistent normalisation | departs | F-01, F-02, F-03; Topic 5 |
| P-28 | Hydrogen detected, depth, reversibility | departs | G-01, B-05, F-05; Topics 1, 6 |

## Effect on verdicts

No verdict changed.
