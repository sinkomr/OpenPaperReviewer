# Group B: Defects and walls

### B-01: phase singularity at the termination

**Check.** Fig. 2d and SI Note 3 show w = −1 on contours of 8–16 nm and, on raw frames, at a point 3.8 nm away. A terminating fringe must carry this winding, so the result is routine and sound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d; SI Note 3
- **Summary:** A single terminating fringe gives the expected winding of −1.

### B-02: range of the strain around the dislocation

**Claim (verbatim).** "Geometric phase analysis shows that the apparent strain around an isolated polar-vortex dislocation decays within one to two vortex periods" (Abstract)

**Internal evidence.** Laterally the lobes fall below 5% by about 10–20 nm (ED Fig. 3e, dashed curves). Along the tubes the compressive side reaches the 5.4% noise floor near 19 nm (two periods), but the tensile side is still at about 6% at 40 nm, above the floor, and its 6% contour does not close (ED Fig. 3a). The paper attributes this to "ambient background dilation gradients" (SI Note 3) without showing a background-subtracted profile. The resolution (PSF FWHM 21.3 nm, two periods) is as large as the range claimed.

**Literature.** None needed.

**Alternatives.** A background strain gradient, a second defect below the threshold, or a truly long-ranged tensile tail; the data do not separate them.

**Standard practice.** Several dislocations and a background model (P-9, P-12). One dislocation is analysed.

**Strongest reading.** At one dislocation, the lateral lobes and the compressive axial lobe are indistinguishable from background beyond about two periods; the tensile side is not shown to decay within that distance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 3a, e
- **Would settle it:** background-subtracted radial profiles for several isolated dislocations.
- **Summary:** True laterally, but the tensile lobe stays above the noise floor out to 40 nm, at one defect.

### B-03: more compact than a Volterra dislocation

**Claim (verbatim).** "more compactly than a Volterra dislocation processed at the same resolution" (Abstract)

**Internal evidence.** ED Fig. 3a and b share scale and contour levels. Full width × reach, measured at 600 dpi (±1 nm):

| contour | experiment | Volterra |
|---|---|---|
| compressive 10% | 14.0 × 10.7 nm | 14.8 × 9.5 nm |
| compressive 6% | 21 × 18 nm | 24 × 14 nm |
| tensile 10% | 17 × 17 nm | 14.8 × 9.5 nm |
| tensile 6% | open to beyond 40 nm | 24 × 14 nm |

The compressive lobe is 5–13% narrower and 13–29% longer than the model's. The tensile lobe at 10% is 15% wider and 79% longer, and at 6% is far larger. The aspect ratio (width over reach) that the paper uses is smaller than the model's mainly because the measured reach is longer, not because the lobes are smaller.

![Experimental and Volterra strain maps](../figures/ed3ab.png)

*Compare the dashed (6%) and solid (10%) contours in a (experiment) and b (Volterra model). From Extended Data Fig. 3 of Chen et al., arXiv:2612.31580v1; cropped to panels a and b and downscaled.*

**Literature.** None needed: the comparison is within the paper.

**Defence.** The paper's own reading of "compact" is lateral: p. 6 uses the width-to-reach ratio to ask whether the mismatch spreads sideways, and ED Fig. 3f and SI Note 3 show 1.0–1.3 against 1.46–1.58 for the model. That narrower statement about shape holds for this defect (B-04). It does not extend to size: even sideways, the tensile lobe at 10% is wider than the model's, and only the compressive lobe is narrower.

**Alternatives.** A background dilation gradient could inflate the tensile lobe (the paper's explanation). Removing it would still leave the compressive lobe no more than about 13% narrower and longer than the model's.

**Standard practice.** Compare a length that measures range (contour radius or area), with a fitted background (P-12).

**Strongest reading.** At one dislocation, the experimental lobes are less flared sideways than the isotropic ν = 0.30 Volterra model, in the sense of a smaller width-to-reach ratio. They are not shown to be smaller, or to decay over a shorter distance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 3a, b, e
- **Would settle it:** contour areas or radial decay lengths of data and model after a documented background subtraction.
- **Summary:** Only the shape claim holds: the lobes are less flared than the model's, but the paper's maps show them as large or larger.

### B-04: aspect ratios near unity

**Claim (verbatim).** "the polar-vortex strain lobes form laterally compact teardrops with near-unity aspect ratios (~1.0–1.3)" (p. 6)

**Internal evidence.** ED Fig. 3f: over 8–15% thresholds the tensile lobe gives 0.96–1.07 and the compressive 1.27–1.33, against 1.46–1.58 for Volterra. At 5–6% the error bars span about 0.7–1.9. The quoted errors are threshold-perturbation spreads on one image, not statistical errors. The ratio does not measure size (B-03).

**Literature.** None needed.

**Alternatives.** Noise, anisotropic elasticity or another Poisson ratio would change the model ratio; only ν = 0.30 is computed.

**Standard practice.** More than one dislocation, and a ν and anisotropy sweep (P-2, P-9).

**Strongest reading.** At one dislocation and thresholds of 8–15%, the ratios are 1.0–1.3, below the isotropic ν = 0.3 model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3f
- **Summary:** The measured ratios are as stated for this one defect over the upper thresholds.

### B-05: screened regime and penetration length

**Claim (verbatim).** "marking the crossover to a screened regime where lateral spreading is arrested within ~10–12 nm on either side of the core, one to two vortex-pair periods, consistent with a screened smectic-like penetration length33 of ~8–10 nm" (p. 6)

**Internal evidence.** SI Note 3 states that an isotropic harmonic phase vortex (A = 0.99–1.00), which has no screening length, fits the near-unity ratios as well, and calls the λ range a model-dependent bracket rather than a unique mechanism. The main text does not carry that caveat. The Volterra model in ED Fig. 3b has about the same lateral width as the data (B-03), so no lateral arrest relative to elasticity is seen.

**Literature.** Ref. 33 (linear smectic dislocation theory) was not opened.

**Alternatives.** Isotropic phase vortex; anisotropic elasticity; background strain; 21 nm filter blur, which is larger than λ.

**Standard practice.** A fit that discriminates between models with stated uncertainty (P-4).

**Defence.** The claim says "consistent with", and SI Note 3 calls λ ≈ 8–10 nm a model-dependent bracket that excludes the ν = 0.30 Volterra and λ ≪ b cases within the sweep. The lateral widths quoted are measured. So a narrower statement holds. The "crossover to a screened regime" does not follow, and the main text and conclusions state the confinement without the supplement's caveat.

**Strongest reading.** At one dislocation the lobes are about 10–12 nm wide on each side, and their ratios are consistent with a smectic model with λ near the period, as they are with a simple phase vortex.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Note 3; ED Fig. 3
- **Would settle it:** data with resolution well below λ on several dislocations, fitted against all three models.
- **Summary:** The ratios fit a smectic λ, but a model with no screening length fits equally, so no screened regime is shown.

### B-06: magnetic skyrmions and stiff internal modes

**Claim (verbatim).** "Rigid atomic planes and magnetic skyrmions, whose stiff internal modes preserve Volterra elasticity15, transmit core mismatch over many periods." (p. 6)

**Internal evidence.** Citation only.

**Literature.** Ref. 15, read as the arXiv preprint [C-002], finds that magnetic skyrmion dislocations keep Volterra long-range fields. It says that, unlike soft polar skyrmions, magnetic skyrmions do not relax strain by deforming except next to the core, and describes them as acting like rigid particles where deformation is small. That supports the sentence. "Stiff" is a simplification: near the core the same study finds elongation of up to 180%.

**Alternatives.** Not applicable.

**Standard practice.** Cite for what the source finds.

**Strongest reading.** As written, read as a statement about long-range behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-002
- **Summary:** The source reports Volterra behaviour and contrasts magnetic skyrmions with soft polar ones.

### B-07: deformability and screening as the cause

**Claim (verbatim).** "We attribute this spatial confinement to the electrostrictive internal deformability and electrostatic screening of polar textures14,15,35." (p. 6)

**Internal evidence.** No measurement varies deformability or screening, and no polar-vortex simulation of this dislocation is shown. The confinement being explained is itself not established beyond the lateral range (B-02, B-03).

**Literature.** Ref. 14 [C-003, abstract] reports breakdown of Volterra elasticity in simulated polar skyrmion lattices, not vortex stripes; ref. 15 [C-002] studies magnetic skyrmions and restates that result as a contrast. Ref. 35 was not opened.

**Alternatives.** Stripe (smectic) geometry alone changes the elastic response relative to an isotropic crystal, with no electrostatics; background strain; filter blur.

**Standard practice.** A simulation of this geometry, or a test that varies the spacer or period (P-4).

**Defence.** SI Note 3 offers these effects only as "plausible physical context", and the conclusions say "consistent with". The main text says "We attribute", and the conclusions still state that these features confine the mismatch.

**Strongest reading.** A plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-002; C-003
- **Would settle it:** phase-field simulation of this dislocation processed through the same GPA, or a spacer-thickness series.
- **Summary:** The mechanism is asserted from work on a different texture and not tested.

### B-08: sharp domain walls

**Claim (verbatim).** "domain walls are sharp to within the ~20-nm resolution" (Abstract)

**Internal evidence.** Fig. 2f: crossover width 20.5 ± 0.8 nm, equal within error to the filter scale, and the variants change visibly over about that distance in Fig. 2c. The claim is an upper bound and is worded as one. The ± 0.8 nm comes from parallel profiles closer together than the PSF and so is probably too small; the bound does not depend on it. One wall is analysed.

**Literature.** None needed.

**Alternatives.** Overlap of variants in different PTO layers could widen but not narrow the apparent wall.

**Standard practice.** A resolution test with a sharp edge; several walls (P-2, P-12).

**Strongest reading.** As written, for the wall shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, f
- **Summary:** The wall shown is no wider than about the filter resolution.

### B-09: cited non-Volterra elasticity

**Check.** Ref. 14 [C-003] reports it from phase-field simulations of polar skyrmion lattices, and ref. 15 [C-002] restates it as a contrast with magnetic ones. The sentence speaks of "the polar texture" in an introduction about vortex superlattices and does not say simulation or skyrmion in that place ("predicted" is attached to these two references only on p. 5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-002; C-003
- **Would settle it:** wording it as simulated for polar skyrmion lattices.
- **Summary:** The sources concern simulated skyrmion lattices, not vortex stripes.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
