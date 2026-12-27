# Phase 5: Methods

## Topic 1: Discretization and stability

**What the paper does.** 1×1×5 nm cells, energy minimization from two seeds (Secs. II B, C). **Standard.** Refine the mesh where singularities occur [C-006]; test stability. **Assessment.** Sound in plane (ℓex = 7.4 nm). Gap for type 2: no z refinement, perturbation or stopping criterion. **Claims affected.** B-01, B-06. **Would close it.** dz series and perturbed restarts.

## Topic 2: Reduced against full model

**What the paper does.** One 50 nm cell for the sweep (Sec. II B). **Standard.** Cross-check where both exist. **Assessment.** Gap: at Keff = 57 kJ/m^3, D = 0, R is 38 against 64.5 nm. **Claims affected.** E-01, E-02, F-02. **Would close it.** A table of R, w, γ from both meshes.

## Topic 3: Profile fitting

**What the paper does.** Three-parameter ansatz fitted per layer (Sec. II D). **Assessment.** Sound for R and main wall position; mx tails missed; no fit uncertainties. The plotted layer label disagrees with the sign of mx. **Claims affected.** C-04, C-05, C-06. **Would close it.** Residuals, uncertainties, layer index.

## Topic 4: Classification

**What the paper does.** Autoencoder on mx, Gaussian mixture, BIC over 2-5 (Sec. II F); the strategy follows [53], which used a different clustering algorithm [C-010]. **Assessment.** Gap: best count at the range edge; labels not checked against γ. **Claims affected.** E-03, E-04. **Would close it.** Wider BIC range; γ overlay.

## Topic 5: Comparison with experiment

**What the paper does.** Compares R only (Sec. III F). **Assessment.** Gap: w, field, resolution and parameter estimates of [26] are not used [C-001]. **Claims affected.** F-02. **Would close it.** Convolve simulated profiles with the beam and fit like the data.

## Topic 6: Virtual imaging

**What the paper does.** mag2exp with stated settings (Sec. II G). **Assessment.** Sound and well specified; the same states are used for every technique. Gap: no noise, one orientation, blur narrower than the 65 nm of [26]. **Claims affected.** G-03, G-06. **Would close it.** Noise, rotations, 65 nm blur.

## Topic 7: Availability

**What the paper does.** Data and code promised with the final publication (p. 11). **Assessment.** Gap for now: scripts, inputs and relaxed states cannot be checked. **Claims affected.** none specifically. **Would close it.** A repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties on fits | departs | Topic 3 |
| P-3 | Nulls and alternatives | not enough detail to tell | B-01, G-01 |
| P-4 | Processing described and robust | departs | Topics 3, 4 |
| P-5 | Conclusions match results | departs | F-02 |
| P-6 | Values consistent | departs | C-04, C-06, E-01 |
| P-7 | Figures match text | departs | C-04, D-02 |
| P-8 | Ranges shown disclosed | departs | D-02 |
| P-9 | Mesh refinement | departs | Topic 1 |
| P-10 | Stability test | departs | B-06 |
| P-11 | Reduced model validated | departs | Topic 2 |
| P-12 | Imaging matches experiment | departs | Topic 6 |
| P-13 | Other orientations | departs | G-02, G-03 |
| P-14 | Cluster range and labels | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
