# Phase 3: Group D, X-ray scattering

### D-01: Pristine scattering

**Claim (verbatim).** "The pristine elastomer exhibits a transition from q−independent Guinier like plateau at low-q to a power-law decay following I(q) ∼ q−α, with α ≈ 1.6 ± 0.1 characteristic of open, chain-like mass fractal network correlations" (Results, p. 4; Fig. 4a,b)

**Internal evidence.** Pure PDMS I(q) is flat to about 0.5 nm^-1 and falls to about 1e2 m^-1 near 1 nm^-1; the fit range for α is not stated. The matrix is Sylgard 184.

**Literature.** Its base contains 30-60% silica-type filler [C-002].

**Alternatives.** Scattering from the matrix filler and residual background.

**Standard practice.** State fit range and subtraction; fit a model (P-6, P-12).

**Strongest reading.** Weak, flat-then-falling scattering with a local slope near 1.6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; C-002
- **Would settle it:** Fit range and residuals; compare with an unfilled PDMS network.
- **Summary:** A plateau and weaker fall-off are visible; the fractal reading rests on under a decade of noisy data.

### D-02: Composite exponents

**Check.** Fig. 4b shows 1.73, 2.33, 2.69, 2.72, 2.86 at rising φn. Fit windows are not stated (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted exponents rise from 1.73 to 2.86 in Fig. 4b.

### D-03: Fractal densification

**Claim (verbatim).** "This gradual evolution indicates a structural transition from open, polymer like fractals toward denser mass fractals." (Results, p. 4; Conclusions)

**Internal evidence.** The same paragraph attributes the weak network feature to low contrast "in comparison to the dominant scattering from the inorganic nanoparticles". The exponent of that dominant signal then describes particle arrangement and aggregates.

**Literature.** None needed.

**Alternatives.** Particle form factor, aggregation and a changing ratio of particle to matrix signal all change α; none is excluded.

**Standard practice.** Separate particle and matrix contributions before assigning fractal dimensions (P-12).

**Strongest reading.** The composite scattering becomes steeper with loading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Results, p. 4
- **Would settle it:** Contrast-matched scattering, or a fit with particle form and structure factors.
- **Summary:** By the paper’s own account composite scattering is dominated by the particles, not the network.

### D-04: Titania exponents

**Check.** No figure or supplement shows titania I(q) or α (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Show the titania profiles and fits.
- **Summary:** No titania scattering data are shown.

### D-05: Peak moves to higher q

**Claim (verbatim).** "This presentation reveals a distinct correlation peak whose position, q∗ (Fig. 4c), shifts systematically towards higher q with increase in φn." (Results, pp. 4-5; Fig. 4c)

**Internal evidence.** Dashed markers: about 0.37, 0.44 and 0.42 nm^-1 (±0.01) at 0, 2.04 and 6.54%. The features are broad and weak (about 10% above the flanks) and appear after multiplying by q^α with α fitted per sample.

**Literature.** None needed.

**Alternatives.** Peak position set by the choice of α; a particle form-factor or interparticle feature.

**Standard practice.** Show peak position against α and subtraction choices (P-6, P-12).

**Strongest reading.** q* is about 15-20% higher in the filled samples shown than in pure PDMS, with no further systematic rise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Fig. 4d
- **Would settle it:** Fit peaks with a model and report positions with uncertainty for all samples.
- **Summary:** q* rises from pure to filled, but falls from 2.04 to 6.54%.

### D-06: Length from peak

**Claim (verbatim).** "Converting the peak positions to the real-space correlation lengths ξ = 1/q∗, we compare the scales derived from scattering with the mesh sizes deduced from thermomechanical measurements in Fig. 4d." (Results, p. 5; Fig. 4c,d)

**Internal evidence.** 1/q* = 2.70, 2.26, 2.37 nm for q* = 0.370, 0.443, 0.422 nm^-1. Fig. 4d plots about 8.4, 7.15, 7.35 nm: ratios 3.11, 3.16, 3.10, that is π within reading error.

**Literature.** Not needed.

**Alternatives.** A 2π/q* convention would give 17, 14 and 15 nm; neither it nor 1/q* matches.

**Standard practice.** One stated convention, applied (P-13).

**Strongest reading.** Fig. 4d used π/q*; the text is wrong or the figure is. A constant factor leaves the trend stated in the Conclusions unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 4c, Fig. 4d
- **Would settle it:** State and justify the convention.
- **Summary:** Fig. 4d plots π/q*, not the stated 1/q*.

### D-07: Larger X-ray lengths explained

**Claim (verbatim).** "The absolute scales extracted from scattering experiments are slightly larger as scattering captures total static spatial heterogeneities, whereas the thermomechanical measurements probe only the elastically active load-bearing strands." (Results, p. 5; Fig. 4d)

**Internal evidence.** Plotted: 7.2-8.4 vs 5.0-6.7 nm. With the stated 1/q*, X-ray lengths (2.3-2.7 nm) are smaller than the mechanical ones; with π/q* and Eq. 7 as stated (3.8 nm pure) they are about twice as large.

**Literature.** None needed.

**Alternatives.** The difference is set by conventions, so no physical explanation of it is tested.

**Standard practice.** Absolute comparison needs a fitted scattering model (P-13).

**Strongest reading.** The two length scales are of the same order, a few nanometres. The sentence explains an offset; the trend claimed in the Conclusions (p. 7) does not depend on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 7, p. 5, Fig. 4d
- **Would settle it:** Consistent conventions and a model fit.
- **Summary:** The gap depends on an arbitrary conversion factor and on mesh values that do not follow from Eq. 7.

### D-08: X-ray confirmation

**Claim (verbatim).** "This agreement provides a direct, independent confirmation of the rapid reduction in network mesh size at low φn and the saturation to a plateau at higher loading." (Results, p. 5; Abstract; Conclusions)

**Internal evidence.** ξxray has four points: 0, 2.04, 4.22, 6.54%. The 0.2 and 0.8% samples of Fig. 4b, where ξe falls fastest, are absent, so a "rapid" fall is not observed. The curve is a guide. Above 2% three points are flat within ±0.5-0.7 nm. Absolute values: C-04, D-06.

**Literature.** Matrix filler [C-002] is a further possible source of the pure-sample feature.

**Alternatives.** Particle form factor or interparticle correlation in composites; matrix filler in pure PDMS; peak made by the q^α scaling.

**Standard practice.** Particle-only and matrix-only references, model fit, dense sampling where the change is claimed (P-12).

**Strongest reading.** A weak scattering feature shifts to a length about 15% shorter between pure PDMS and filled samples at 2% and above, qualitatively consistent with ξe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Fig. 4d; C-002
- **Would settle it:** ξxray at 0.2 and 0.8% and a contrast-matched or model-fitted analysis.
- **Summary:** No X-ray length exists between 0 and 2.04%, and the network origin of the feature is untested.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
