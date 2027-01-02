# Phase 5: Methods deep-dive

## Topic 1: Core-level photoemission and peak positions

**What the paper does.** Compares Yb 3d5/2 spectra [29] at 10 and 75 K with IAM calculations (Fig. 2(a)) and plots peak positions against temperature (Fig. 2(b)).

**What standard practice requires.** A stated peak-fitting model, background, energy reference and uncertainty on shifts of order 0.1 eV. Unverified judgement; no outside benchmark opened.

**Assessment.** Gap: none of these is stated. The Yb3+ points scatter by 0.05 eV at low temperature, comparable with half the effect. Sound: the Yb2+ change is several times larger than the change in Yb3+, and the low-temperature step is visible by eye.

**Claims affected.** B-03, B-05.

**What would close it.** Fitted positions with errors, referencing procedure, and a check of the individual positions against the Cu and In core levels [C-003]; a rigid energy shift cancels in δXPS.

## Topic 2: Impurity-model fit and uniqueness

**What the paper does.** IAM with |f14⟩ and |f13C⟩, full multiplets, fits ∆′ and Vcf with W, N and Ufc fixed (p. 3).

**What standard practice requires.** A stated fit criterion and the correlation between correlated parameters (unverified judgement).

**Assessment.** Gap. No criterion or errors; band position and the normalisation of Vcf are not stated; the paper says Vcf alone can reproduce the XPS change.

**Calculation made in this review.** A model without multiplets: one |f14⟩ state coupled to 20 |f13 εk⟩ states, εk uniform over a 2 eV band, coupling Vcf·sqrt(Nf/20); final state with the f14 energy lowered by 10.2 eV and coupling scaled by 0.8. Valence = 2 + (1 − weight of f14). Band states at the midpoints of 20 equal intervals. Splitting = intensity-weighted mean energy of the remaining final states (overlap with the initial ground state squared) minus the lowest final state.

| Case (Nf = 14, band −1 to 1 eV) | (∆′, Vcf) eV | Valence | Change in splitting from LT (eV) |
|---|---|---|---|
| LT | (0.6, 0.275) | 2.848 | 0 |
| HT | (0.7, 0.24) | 2.920 | −0.212 |
| ∆′ only | (0.7, 0.275) | 2.868 | −0.117 |
| Vcf only | (0.6, 0.24) | 2.905 | −0.099 |

Over Nf = 8 or 14 and band 0 to 2 or −1 to 1 eV, the Vcf-only share of the splitting change is about 25–45%. These changes are larger than the measured δXPS change (about 0.13 eV). Taking instead the maxima of the two peaks after the XPS broadening (Gaussian and Lorentzian 0.3 eV HWHM) gives an LT to HT change of 0.13 to 0.17 eV and a Vcf-only share of about 20–35%. An unweighted mean of the final-state energies would give a smaller share (about 10–15%), but it counts states with little intensity and is not how δXPS is measured. The model is indicative only: no multiplets, and the paper's band convention is unknown. Over the same choices the model valences range from 2.54 to 2.98. It assumes ∆′ is the f14 minus f13 energy, the sign convention that gives a higher valence for larger ∆′.

**Claims affected.** B-05, D-01, D-02, D-03.

**What would close it.** A χ² surface in (∆′, Vcf) for each phase.

## Topic 3: HERFD-XAS and Ufd

**What the paper does.** IAM-type calculation on the DFT 5d DOS, convolved with Gaussian 0.3 and Lorentzian 0.5 eV HWHM; resolution 0.68 eV FWHM (Fig. 3).

**What standard practice requires.** All final-state Coulomb terms (Ufc, Udc, Ufd) stated [C-007], and the fitted value shown against data.

**Assessment.** Gap: 2p core-hole terms absent; Fig. 3(c) has no data; no continuum; no experimental description and the cited source [44] concerns another compound by its abstract. Sound: the Gaussian width used (0.6 eV FWHM) is close to the stated resolution, and the Ufd scan itself is informative about sensitivity.

**Claims affected.** C-01 to C-04, D-06.

**What would close it.** Parameter table, residuals against Ufd, measurement methods.

## Topic 4: DFT density of states

**What the paper does.** WIEN2k Yb 5d partial DOS for both structures [C-009].

**What standard practice requires.** Functional, k-mesh, 4f treatment and lattice parameters (unverified judgement).

**Assessment.** Gap in reporting. The result, nearly identical DOS, is shown openly, including its failure to give the Fermi-level shift.

**Claims affected.** C-05, D-05.

**What would close it.** Inputs, and the integrated occupied 5d weight in each phase.

## Topic 5: Availability, uncertainty and consistency

**What the paper does.** No data or code statement; no uncertainties anywhere.

**What standard practice requires.** Data and inputs sufficient to repeat the fits.

**Assessment.** Gap. Numbers disagree in places: 0.15 eV against the figure's 0.10 eV Yb2+ step; dashed TV near 46 K against 42 K; valences against [29].

**Claims affected.** B-02, B-03, D-02, D-03.

**What would close it.** Deposit of spectra and model inputs; error bars.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, methods available | departs | Topic 5; C-01 |
| P-2 | Uncertainties and energy calibration | departs | Topics 1–3 |
| P-3 | Control separating ∆′ from others | departs | B-05, D-05 |
| P-4 | Processing stated and equal | not enough detail to tell | Topics 1, 3 |
| P-5 | Evidence in proportion | departs | A-04, E-02, E-03 |
| P-6 | Text, figures, sources agree | departs | B-02, B-03 |
| P-7 | Temperatures carrying conclusions | departs | B-04 |
| P-8 | Uniqueness of IAM parameters | departs | Topic 2 |
| P-9 | All final-state terms stated | departs | C-04 |
| P-10 | Ufd fixed against shown data | departs | C-03 |
| P-11 | Valences against published | departs | B-02 |
| P-12 | Chemical-potential shift considered | departs | B-03, B-05 |

## Effect on verdicts

No verdict changed.
