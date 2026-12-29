# Phase 3: Group D, Model and parameters

### D-01: Disentangling by fitting

**Claim (verbatim).** "By fitting interface- and bulk-related processes, we disentangle the competing decay channels and pinpoint the time windows where each process dominates." (Abstract)

**Internal evidence.** D, d, Γ, τ_rad and the Poisson means are assumed; R_ee is adjusted; k_CT is not given; no χ^2, uncertainty or parameter correlation is reported. The reviewer's re-implementation with the main-text formulas reproduces the 10 ML trace closely (0.23, 0.10, 0.054 at 5, 20, 45 ps) but gives 0.09 and 0.042 at 20 and 45 ps for 6 ML with the stated mean height of 12, about 1.6 to 2 times the data; mean heights of 8-9 match. Unstated choices (surface boundary, normalization, weighting) may account for this. With the SI's A and B (one third of the formula) and Eq. 1 as printed, the 10 ML curve is not reproduced either (see D-04).

**Literature.** The model form follows Förster-theory treatments [C-010, C-011].

**Alternatives.** Other combinations of R_ee, n_e, D, heights and a relaxation channel could fit as well.

**Standard practice.** List of free parameters, fit criterion, uncertainties and a sensitivity study (P-23); code (P-1).

**Strongest reading.** A layer model with annihilation, diffusion and an interface sink can reproduce the 10 ML trace with parameters of which only some were adjusted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 5-7; Fig. 3a
- **Would settle it:** Release the code and a global fit of 3, 6 and 10 ML with stated free parameters and their covariance.
- **Summary:** The curves come from a model with mostly assumed inputs, no stated fit procedure or uncertainties, so the separation is one consistent scenario.

### D-02: Hopping time and D

**Claim (verbatim).** "we use an intermolecular hopping time τh of 1 ps, leading to a diffusion constant of D = τh−1 · d2 = 6 · 10−4 cm2 s−1" (p. 6)

**Internal evidence.** (3·10^-8 cm)^2 / 10^-12 s = 9·10^-4 cm^2/s. The value 6·10^-4 is the one printed in Figs. S8 and S9 and reproduces the Fig. S8 curves, so the hopping time, about 1.5 ps, is what is misstated.

**Literature.** Not needed.

**Alternatives.** A factor 2/3 as in the SI's layered-to-isotropic conversion would give 6·10^-4 from 9·10^-4, but p. 6 does not invoke it.

**Standard practice.** Recomputable numbers (P-15).

**Strongest reading.** D = 6·10^-4 cm^2/s was used, corresponding to τ_h ≈ 1.5 ps.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Correct τ_h or state the extra factor.
- **Summary:** d^2/τ_h with d = 3 Å and τ_h = 1 ps is 9·10^-4 cm^2/s.

### D-03: Diffusion constant

**Claim (verbatim).** "The slow picosecond dynamics are well described by diffusive exciton migration towards and recombination at the metal substrate, with diffusion constants in the typical range for organic semiconductors." (Conclusions)

**Internal evidence.** The SI says the value was assumed because no hopping probability is reported. The curves without annihilation need 12·10^-4 cm^2/s. The share of annihilation is judged under C-04.

**Literature.** √(D τ_rad) ≈ 6.5 nm, against 60 ± 5 nm from photoluminescence quenching in α-6T films [C-006, abstract], a different film type and method. The review by Mikhnenko et al. was read only as an abstract [C-009], so 'typical range' was not checked.

**Alternatives.** Anisotropy (the model's D is normal to the surface) and film quality could explain part of the difference.

**Standard practice.** Compare with measured values for the material.

**Strongest reading.** The assumed D is small enough to be physically ordinary; the data do not fix it independently of the annihilation parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; SI p. 13; C-006
- **Would settle it:** Fit D from low-fluence data.
- **Summary:** D is assumed rather than determined, and it implies a diffusion length far below one published value for α-6T films.

### D-04: Annihilation radius of 15 nm

**Claim (verbatim).** "our data are described fairly well for a Förster radius for exciton fusion of Ree ≈ 15 nm" (p. 7)

**Internal evidence.** With the main-text formula and R_ee = 15 nm the reviewer reproduces the 10 ML trace, so the number is consistent with the plotted fit. The crystallites are on average 12 and 15 layers of 3 Å (3.6-4.5 nm) including the two wetting layers (6 and 10 ML), against R_ee = 15 nm; the t^(-1/2) rate assumes partners in all directions out to R_ee (t/τ)^(1/6), 5 nm at 1 ps and 7.4 nm at 10 ps. A Monte Carlo average of the same kernel over a uniformly excited 3.9 nm slab (the 13 layers above the wetting layer at 10 ML) keeps 43, 30, 20 and 15 % of the bulk rate at 0.1, 1, 10 and 50 ps. No uncertainty is given; the rate depends on R_ee^3 n_e. The SI (p. 8) gives A ≈ 8 and B ≈ 158 (nm, ps) as used for modelling, one third of the formula values; with these and the 1/3 weights of Eq. 1 the reviewer's 10 ML curve lies about 1.7-2 times above the data at 5-45 ps. The SI also says only neighbouring layers contribute because of the r^-6 dependence, which does not sit with a 15 nm radius.

**Literature.** A Förster fit to annihilation in another conjugated-oligomer system returned 70 nm, which its authors judged unrealistic, citing the simple geometry of their model and also the limits of the point-dipole approximation [C-005].

**Alternatives.** An underestimated local density, lateral as well as normal transport, delocalized or coherent motion, or a non-annihilation fast channel would all change the fitted value.

**Standard practice.** Kernel matched to the slab geometry, fluence series and an uncertainty (P-19, P-20). The claim needs the first two.

**Strongest reading.** In the paper's bulk-form model, an effective R_ee near 15 nm reproduces the 10 ML decay.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; pp. 6-7; SI p. 14; C-005
- **Would settle it:** Refit with a slab (or layer-summed) kernel on a fluence series; compare with R_ee calculated from the emission and excited-state absorption overlap of α-6T.
- **Summary:** 15 nm is an adjusted model parameter from a three-dimensional formula applied to a film thinner than the radius; it is not a measured radius.

### D-05: Excitation density

**Claim (verbatim).** "when assuming an exciton density of ne = 5 · 1018 cm−3 according to our experimental conditions" (p. 7)

**Internal evidence.** The reviewer recomputes 4.7·10^13 photons/cm^2, 1.9·10^11 excitons/cm^2 per layer and 6.2·10^18 cm^-3. The figures use 5·10^18. The spot formula uses 100 and 109 µm without saying whether they are radii or widths, which changes the area by up to a factor of 4 depending on the convention. The pump energy is 2.47 eV and the absorption of 0.4 % per layer comes from a model with its own assumptions.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** One value with an uncertainty (P-4).

**Strongest reading.** The density is of order 5·10^18 cm^-3 under the SI's assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; SI p. 7
- **Would settle it:** State the spot-size convention and the adopted density with its uncertainty.
- **Summary:** The SI estimate from the experimental conditions is 6·10^18 cm^-3 and no uncertainty is given.

### D-06: Excited fraction

**Claim (verbatim).** "Hence, we are exciting excitons in ≈0.6 % of the molecules in each layer of our molecular film." (SI p. 7)

**Internal evidence.** 0.0019 nm^-2 / 0.56 nm^-2 = 0.0034. The smaller value only strengthens the low-density approximation for which it is used.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-15.

**Strongest reading.** About 0.3-0.4 % of molecules are excited.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 7
- **Would settle it:** Correct the number.
- **Summary:** 0.0019/0.56 is 0.34 %, not 0.6 %.

### D-07: Five or six molecules

**Check.** 15 nm over a molecular length of about 2.5 nm is 6; the Conclusions say 'about six molecules'. 'Migration' is also the wrong word for an annihilation radius.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 7; Conclusions
- **Would settle it:** Use one value.
- **Summary:** The text says five molecules and the conclusion says about six.

### D-08: Delocalization as ingredient

**Claim (verbatim).** "An important ingredient for transport and efficient exciton-exciton annihilation is delocalization, with a Förster radius spanning several molecules." (Abstract; p. 7; Conclusions)

**Internal evidence.** The only support is the size of R_ee. A Förster radius is the distance at which a dipole-dipole transfer rate equals the decay rate; it is set by spectral overlap, dipole strength, orientation and yield, and is not the spatial extent of a wavefunction. The paper's own transport term is nearest-layer hopping with a rate of about 0.67 ps^-1, which corresponds to a transfer radius near 0.8 nm and needs no delocalization. No calculation links R_ee to a coherence length.

**Literature.** Theilen et al. find delocalization over about three molecules in 6T on O/Cu(110) [C-001]; this shows delocalization can occur in α-6T films but not that it sets annihilation here. The tetracene and pentacene studies concern superradiant aggregates [C-007, C-008].

In defence, p. 7 ascribes the radius to crystallinity and wave-function overlap and cites Theilen's three molecules; three molecules along their short axes is well short of 15 nm, and no step links the two.

**Alternatives.** A large effective R_ee can come from the bulk-form kernel applied to a slab, from the density estimate, from a non-annihilation fast channel, or from failure of the point-dipole model [C-005].

**Standard practice.** An independent measure of coherence length, or a calculated R_ee with and without delocalization (P-10).

**Strongest reading.** Delocalization is a possible explanation for a large effective annihilation radius; the data do not show it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 7; Eq. 1; C-005
- **Would settle it:** Compute R_ee from measured spectra for localized excitons and compare with the fit, or measure the coherence length in these films.
- **Summary:** Nothing measured here probes delocalization; a large fitted Förster radius is not a measure of exciton extent.

### D-09: Depth weighting formula

**Claim (verbatim).** "the probability to probe an exciton in 2PPE decreases exponentially ∝ exp(−0.1/(n − i)) with its distance to the vacuum interface" (p. 6)

**Internal evidence.** For i = n the exponent diverges to minus infinity; for large n - i the weight tends to 1. The intended form is presumably exp(-0.1 (n - i)). In the reviewer's re-implementation the literal and intended forms differ by about 15 % at 50 ps, and the plotted curves may use the intended one.

**Literature.** Not needed.

**Alternatives.** Typographical error.

**Standard practice.** P-15.

**Strongest reading.** The signal was meant to be weighted toward the vacuum surface.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Correct the formula or confirm the code.
- **Summary:** As printed the weight is zero at the surface layer and rises with depth, the opposite of the sentence.

### D-10: Layer weights

**Check.** Fig. S9 curves for w±/w0 = 0, 0.5, 1 and 2 are nearly indistinguishable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The four weightings overlap in Fig. S9.

### D-11: 3 ML mismatch

**Check.** Read from Fig. 3a: about 0.03 (model) against 0.011 (data) at 0.5 ps, with the gap persisting to a few ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** State the size of the mismatch and the parameters used for 3 ML.
- **Summary:** The excess is a factor of about 3 at 0.5 ps, and the proposed cause is untested.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
