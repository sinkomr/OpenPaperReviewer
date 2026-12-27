# Methods deep-dive

## Topic 1: Samples and diffraction
**What the paper does.** Solid-state synthesis, two anneal temperatures, XRD (Sec. II, III A, Fig. 1).
**What standard practice requires.** Stated composition including the Sr excess, complete indexing, refinement.
**Assessment.** Gap: the Sr excess is not quantified (formulae are written stoichiometric), weak maxima at 1500 °C are unexplained, and CoNb2O6 (the divalent reference) is also the Nb and Co source, so unreacted residue is not bounded. Sound: the paper reports that 1100 °C samples are multiphase and uses the 1500 °C one for EXAFS.
**Claims affected.** A-01, B-04.
**What would close it.** Rietveld refinement with phase limits.

## Topic 2: XANES valence analysis
**What the paper does.** Visual comparison of edge positions with CoNb2O6 and LaCoO3 (Fig. 2).
**What standard practice requires.** Edge definition, energy calibration, references of like coordination and a quantitative fraction (judgement; P-4).
**Assessment.** Gap for the number "+2"; sound for the direction of change. Both references are octahedral Co, which is a good choice. No self-absorption correction is applied; at 3% Co the effect is expected to be small but is not quantified.
**Claims affected.** B-04.
**What would close it.** Linear-combination or edge-energy analysis with uncertainty; calibration foil measured with each scan.

## Topic 3: EXAFS fitting
**What the paper does.** IFEFFIT shell fits, 0.8–4.1 Å (Fig. 3, Table II).
**What standard practice requires.** k range, weighting, constraints, coordination numbers, independent points, R factor, correlated errors (judgement; P-1).
**Assessment.** Gap: none of these is given. The fits follow the data closely in the fitted window, and the first-shell change between samples is resolved. S0² for the Nb sample carries a 40% error, and outer-shell changes are unresolved.
**Claims affected.** D-01 to D-06, E-01.
**What would close it.** A fit table with all settings and reduced χ² for competing models.

## Topic 4: First-principles models
**What the paper does.** LDA+U, 80-atom cells, several compensators, one U and J (Table I).
**What standard practice requires.** Stated numerical settings, sensitivity to U and size, energies for competing states.
**Assessment.** Sound: a broad set of compensation models is compared, and distances are scaled to the experimental lattice. Gap: k mesh, cutoff and U sensitivity are absent; Nb near Co is not modelled; mechanism statements have no control calculation; no strain series.
**Claims affected.** C-02, D-06, F-03, F-06, G-02, G-04.
**What would close it.** U scan, near-neighbour Nb cells, strain series.

## Topic 5: Consistency between techniques and uncertainties
**What the paper does.** Combines XRD, XANES, EXAFS and calculation.
**What standard practice requires.** Differences stated with errors against one baseline.
**Assessment.** Gap: text says outer shells decrease while Table II does not show it; calculated and measured lattice changes use different baselines; text gives 2.025 Å and the table 2.026 Å (cosmetic).
**Claims affected.** D-05, F-01, F-02.
**What would close it.** A single table of differences with uncertainties.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Deposited spectra, fit inputs and relaxed structures.
**Assessment.** Gap.
**Claims affected.** none directly.
**What would close it.** Deposit χ(k), Artemis projects and structure files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | EXAFS fit details | departs | Topic 3 |
| P-2 | Minor sites bounded | departs | D-02, D-03 |
| P-3 | Differences exceed errors | departs | D-05, F-01 |
| P-4 | Quantified valence | departs | B-04 |
| P-5 | Vacancies measured | departs | E-04 |
| P-6 | Mechanism isolated | departs | F-03, F-06 |
| P-7 | U and size sensitivity | departs | C-02, Topic 4 |
| P-8 | Conclusions match results | departs | G-04 |
| P-9 | XRD phase analysis | departs | A-01 |
| P-10 | Same values throughout | departs | D-05, Topic 5 |
| P-11 | Data availability | departs | Topic 6 |
| P-12 | Processing stated | not enough detail to tell | Topics 2, 3 |
| P-13 | Independent sample count | not enough detail to tell | Sec. II gives repeat spectra only |
| P-14 | Values beyond limits | complies | Tables I, II |

## Effect on verdicts

No verdict changed.
