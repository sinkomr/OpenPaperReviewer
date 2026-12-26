# Phase 5: Methods deep-dive

## Topic 1: ARPES on two terminations

**What the paper does.** DH data from BL-9A (12 K, slit parallel to the plane of incidence, s and p), KL data from Bloch (18 K, slit perpendicular, p in the main text) (pp. 2, 5).

**What standard practice requires.** A comparison between surfaces is cleanest at matched geometry, photon energy and polarization, since matrix elements depend on all three [C-011].

**Assessment.** Sound for bulk-band identification and for the many sharp dispersions resolved. Gap: the DH/KL comparison in the main figures changes beamline, slit orientation, polarization (Fig. 3 against Fig. 4) and sample together. The calculations carry the termination contrast; Fig. 6(d) against Fig. 4(b) gives a partial same-polarization check.

**Claims affected.** C-08, C-14, E-01, E-03

**What would close it.** Show both faces in one geometry at the same hν and polarization.

## Topic 2: Samples and termination assignment

**What the paper does.** Self-flux crystals, Kapton cleave; same face on re-cleaving (p. 2). No count of crystals or cleaves and no statement of how a face was assigned DH or KL.

**What standard practice requires.** Termination should be fixed by something other than the comparison being made (core-level line shapes, STM) or the assignment rule should be stated; this is the review's judgement, not a cited standard.

**Assessment.** Gap: the assignment rule is unstated. The clear presence or absence of feature (5) is the evident discriminator (as in [C-002]), which means the DH/KL contrast at Γ is partly the definition of the labels.

**Claims affected.** A-06, C-08

**What would close it.** State the assignment criterion and number of cleaves per face.

## Topic 3: Data processing

**What the paper does.** Image centering, FFT filtering against the channel-plate mesh, common-EF alignment, k conversion, momentum-axis rescaling to the lattice constants (p. 2).

**What standard practice requires.** Filter and rescaling parameters stated, and features shown to survive without filtering.

**Assessment.** Gap: no parameters, no raw images, no intensity normalization for cross-panel comparisons. Sharp, dispersing features reproduced across several photon energies are unlikely to be filter artefacts; weak intensity dips (B-08) are the claim most exposed.

**Claims affected.** A-07, B-08, D-04

**What would close it.** Give the FFT mask and rescaling factors; show one raw cut; state the normalization.

## Topic 4: Photon energy to kz

**What the paper does.** Assigns 56 eV to Γ and 18 eV to A without an inner potential (pp. 3–4).

**What standard practice requires.** State V0 and the conversion, k⊥ = sqrt(2m(Ekin cos²θ + V0))/ħ [C-011].

**Assessment.** The assignments hold with the literature V0 = 10.5 eV [C-001]: 56 eV gives kz = 0.04, 26 eV 0.16, 22 eV 0.34, 18 eV 0.46 (2π/c, folded; work function 4.5 eV assumed). Gap: not stated in the paper.

**Claims affected.** B-03, B-05, B-12

**What would close it.** Quote V0 and show the kx–kz map with the BZ boundaries.

## Topic 5: Calculations

**What the paper does.** GGA, relativistic, FPLO; Wannier model; semi-infinite slab spectral weight and orbital projections (p. 2).

**What standard practice requires.** State broadening, depth of the surface projection and Wannier window.

**Assessment.** Sound in construction and consistent with independent work on the DH/KL contrast [C-006] and with the group's earlier paper [C-007]. Gap: settings unstated; no photoemission matrix elements are computed, so polarization arguments are qualitative.

**Claims affected.** A-08, D-12

**What would close it.** State the settings; a one-step calculation would test the polarization arguments.

## Topic 6: Quantitative comparison and uncertainty

**What the paper does.** Agreement is judged by eye; no fitted dispersions, overlays or uncertainties on E or k.

**What standard practice requires.** Fitted MDC/EDC positions with uncertainties overlaid on calculation.

**Assessment.** Gap: the figures allow reading to about ±0.03 eV; the 0.2 eV offset of (5) is well outside that and is stated. Smaller shifts cannot be judged precisely.

**Claims affected.** B-03, B-11, C-06, E-02

**What would close it.** Overlay fitted peak positions on the calculated spectral functions.

## Topic 7: Availability

**What the paper does.** Figs. S1–S6 are cited but the Supplemental Material link is a placeholder; no data or code statement.

**What standard practice requires.** Supplement available with the preprint; data in a repository.

**Assessment.** Gap: the hν and polarization series that several statements rest on cannot be checked.

**Claims affected.** B-04, C-05, C-13, D-05, D-14

**What would close it.** Post the supplement as arXiv ancillary files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 7 |
| P-2 | supplement supplied | departs | Topic 7; B-04, C-13, D-05 |
| P-3 | uncertainties and calibration | departs | Topics 3, 6 |
| P-4 | matched-condition comparison | departs | Topic 1 |
| P-5 | alternatives tested by measurement | departs | claims B-09, D-09 |
| P-6 | processing parameters stated | departs | Topic 3 |
| P-7 | conclusions match results | departs | claims E-01, E-02 |
| P-8 | text, figures, captions agree | departs | claims D-04, D-14; Fig. 6 caption |
| P-9 | number of crystals and cleaves | departs | Topic 2 |
| P-10 | inner potential given | departs | Topic 4 |
| P-11 | states shown hν-independent | departs | claims C-10, E-01 |
| P-12 | selection rules validly applied | complies | claim D-08; limits in D-09, D-10 |
| P-13 | termination identified independently | not enough detail to tell | Topic 2 |
| P-14 | slab settings stated | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
