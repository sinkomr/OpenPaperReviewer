# Group D scrutiny

### D-01: Diagonal arrangement gives identical curves

**Claim (verbatim).** "a diagonal arrangement of regions A and B yields identical two-step superconducting transitions in the two measurement configurations (blue and red curves), reproducing the behavior observed in Figure 1b,e" (Fig. 3 caption, p. 13)

**Internal evidence.** A diagonal stripe is mirror symmetric with respect to the two configurations, so identical curves follow. A finite-difference solution of the drawn geometry (this review) gives identical curves. The drawn stripe gives a plateau of 0.23, not the plotted 0.12 (see D-04). Fig. 1b,e would then need steps near 45° to the edges, which is not checked.

**Literature.** Not applicable.

**Alternatives.** Isotropic two-phase disorder also gives identical curves.

**Standard practice.** Terrace orientation of the Fig. 1b,e films would test the assignment (P-22).

**Strongest reading.** The geometry can produce identical two-step curves; that it applies to Fig. 1b,e is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. 1b,e
- **Would settle it:** AFM azimuth for the films of Fig. 1b,e.
- **Summary:** Symmetry result holds; its application to the measured films is untested.

### D-02: Vertical stripe gives anisotropy

**Check.** With A superconducting, current along the stripe is shunted and current across it must cross B. The finite-difference check gives zero for one configuration and a finite plateau for the other.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: model
- **Summary:** Follows from the resistor geometry and was reproduced.

### D-03: Wide stripe reproduces extreme cases

**Claim (verbatim).** "the model in (d) reproduces the extreme anisotropic behavior shown in Figure 1d,g" (Fig. 3 caption, p. 13)

**Internal evidence.** Fig. 3d gives a red plateau of 0.91 and a blue zero. Fig. 1g red is about 0.8 at 35 K and falls gradually; Fig. 1d red rises on cooling (about 0.76 at 36 K to 0.86 at 23 K) before falling. Fig. 3d has neither the gradual fall (step-function inputs) nor the rise.

**Literature.** Not applicable.

**Alternatives.** A wider drawn stripe (ratio 4.53 w/L above 1, see D-04) would give a rise on cooling; the paper does not show or discuss this.

**Standard practice.** Plot the model against the data with a realistic ρ(T) (P-22).

**Strongest reading.** The model reproduces strong anisotropy with a large plateau; not the non-monotonic form of Fig. 1d.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; Fig. 1d,g
- **Would settle it:** Show a model curve with the upturn of Fig. 1d and state its parameters.
- **Summary:** Anisotropy is reproduced; the upturn in Fig. 1d is not.

### D-04: Plotted values follow from drawn geometry

**Claim (verbatim).** "Calculated normalized resistivity ρ(T)/ρ(60 K) obtained using two van der Pauw configurations for different spatial arrangements of regions A … and B … as illustrated in the schematics above" (Fig. 3 caption, p. 13)

**Internal evidence.** With the stated inputs (equal ρ above Tc, A superconducting between 15 and 40 K) a centred stripe of width w in a square of side L has plateau/normal = (ρs w/L)/(ρs ln2/π) = π w/(L ln2) = 4.53 w/L, exactly. Drawn widths are w/L = 0.12 (c) and 0.30 (d), giving 0.54 and 1.35; plotted values are 0.23 and 0.91. A finite-difference solution (this review) gives 0.55, 1.35 and, for the diagonal stripe (b), 0.23 against a plotted 0.12. The plots would need w/L of about 0.05 and 0.20, or a B resistivity not equal to A.

**Literature.** The normal-state term is the van der Pauw square-symmetry value.

**Alternatives.** The schematics may be illustrative and not to scale; the caption says 'as illustrated' and gives no dimensions.

**Standard practice.** Model dimensions and parameters should be stated (P-4, P-22).

**Strongest reading.** The qualitative behaviour (zero, one step or two steps by direction) is correct; the numbers do not correspond to the drawings.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-d
- **Would settle it:** State w/L and ρB/ρA used for each panel, or redraw to scale.
- **Summary:** Plateaus computed from the drawn geometry are about 1.5 to 2.4 times the plotted ones.

### D-05: Models reproduce essential features

**Claim (verbatim).** "Modeling the films as pristine (weak-link) regions with higher (lower) transition temperature reproduces essential features of the two-step transition using both a simple model and finite-element simulations." (Abstract, p. 1)

**Internal evidence.** Fig. 3 gives two-step and direction-dependent curves; Fig. 4b,d reproduce the ordering with angle and with electrode separation. Lower plateaus: about 0.10 simulated against 0.16 measured (red, 4a,b), about 0.35 against 0.40 (largest, 4c,d). Fig. 4d has curves crossing below about 18 K that 4c lacks. Parameters and equations are in unavailable Fig. S3 and text.

**Literature.** Resistor-network treatment of an inhomogeneous sheet is standard.

**Alternatives.** Any arrangement of lower-Tc strips along one direction would do the same; the models show sufficiency.

**Standard practice.** Parameter values, software and mesh are not in the main text (P-2, P-22); whether parameters were tuned to the data cannot be checked.

**Strongest reading.** Two-region models with stripes can reproduce the two-step shape and its direction dependence qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Summary:** 'Essential features' is met qualitatively.

### D-06: Agreement supports the interpretation

**Claim (verbatim).** "The close qualitative agreement between the experimental data (Figure 4a,c) and the simulations (Figure 4b,d) supports the validity of our weak-link–based interpretation." (p. 4)

**Internal evidence.** Agreement in ordering and shape is visible in Fig. 4 (see D-05). The local ρ(T) of regions A and B and the stripe geometry are inputs chosen by the authors.

**Literature.** Han et al. propose inhomogeneity of another origin [C-004]; a stripe model with such regions elongated along one axis would agree equally well.

**Alternatives.** The simulation cannot tell weak links from any lower-Tc strip.

**Standard practice.** A discriminating prediction (current or field dependence, or a predicted curve for an independently measured geometry) is absent (P-23).

**Strongest reading.** The simulations show that a striped two-region sheet is consistent with the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Fix parameters on one configuration and predict others quantitatively.
- **Summary:** A consistency check, not a test of the weak-link mechanism.

### D-07: Stronger weak-link case

**Check.** Fig. S4 was not obtained.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S4 with its parameters.
- **Summary:** Supplementary figure not available.

### D-08: Geometry modulates the lower step

**Check.** Fig. 4a,c: the lower plateau varies from near zero to about 0.40 across configurations on the same device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: observation
- **Summary:** Shown directly by the measured curves.

### D-09: Explains variation across the literature

**Claim (verbatim).** "providing a natural explanation for the wide variations observed in Figure 1 and reported across the literature" (p. 4)

**Internal evidence.** Figs. 1 and 4 show that geometry alone changes the lower step on an anisotropic film. None of the 14 literature data sets of Fig. 1a is related to a terrace width, step direction or contact orientation.

**Literature.** Liu et al. obtain sharp single transitions on SLAO by optimising growth and annealing [C-002]; Han et al. see the step weaken with ozone annealing and intergrowths [C-004].

**Alternatives.** Oxygen content, intergrowths and growth conditions vary between groups and change the step at fixed substrate type.

**Standard practice.** Would need terrace data for the literature films, or a controlled comparison (P-9, P-10).

**Strongest reading.** Measurement geometry on stepped films can contribute to the reported spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 4; C-002; C-004
- **Would settle it:** Compare two-step size against step density and azimuth at fixed oxygen annealing, across many films.
- **Summary:** Geometry is one demonstrated source of variation; others are documented and not excluded.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-08
- Registry changes made in this phase: none
