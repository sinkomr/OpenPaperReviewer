# Group D: Canting and the magnetic structure

### D-01: In-plane component from (0,0,2±1/3)

**Check.** Neutrons scatter from the moment component perpendicular to Q [C-002]; Q ∥ layer normal for (0,0,L), so intensity there requires in-plane moment components. Fig. 2b shows it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct consequence of the selection rule and Fig. 2b.

### D-02: Both components from the two satellite families

**Claim (verbatim).** "Because we also observe satellites at (2, 0, ± 1/3), which has a scattering vector predominately in the plane, we know the moments in the modulated phase have both in-plane and out-of-plane components." (p. 4)

**Internal evidence.** The inference does not follow. An in-plane Q does not remove all in-plane moment components: it removes only the one parallel to Q. With |a*| = 4π/(√3 × 7.83 Å) = 0.927 Å⁻¹ and c* = 2π/11.94 Å = 0.526 Å⁻¹, Q(2,0,1/3) makes atan(0.175/1.854) = 5.4° with the plane. An in-plane moment perpendicular to Q then contributes with weight 1.00, the same order as an out-of-plane moment (1 − sin² 5.4° = 0.99). A spiral lying entirely in the layers (the textbook proper helix along the normal) would give intensity at both (0,0,2±1/3) and (2,0,±1/3).

**Literature.** The selection rule is standard [C-002].

**Alternatives.** A purely in-plane modulation, which satisfies both observations.

**Standard practice.** Compare measured intensity ratios with in-plane-only and canted models (P-14).

**Strongest reading.** The two observations show in-plane components. The out-of-plane component rests on the refinement: in model 1 the Cr5 plane angle Δ was free (Δ = 90° would be in-plane) and refined to 22.2(16)°, and symmetry-1 models also place the Cr5 plane near the normal. The conclusion "canted" therefore survives, on other evidence than the one given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; Table S6; C-002
- **Would settle it:** fit of a basal-plane-only modulation to the 72 reflections, reported beside model 1.
- **Summary:** Both satellite families are also produced by a purely in-plane spiral.

### D-03: Refined spiral geometry

**Claim (verbatim).** "The Cr5 sites exhibit a spin spiral structure ... lying in a plane that is tilted approximately 20 degrees from the modulation vector (the c-axis). The Cr6 moment spirals in a plane containing the modulation vector and a vector perpendicular to it." (p. 4)

**Internal evidence.** Table S6 and Fig. S8 (about 45 plotted points, F 7–15) support model 1 (GoF 2.05, Δ = 22.2(16)°). Against it: (i) symmetry-1 model 6 fits better, GoF 1.86, with Δ = 6.6(31)° and Cr6 modulated along b only; it is rejected because its moments, 3.32(4) and 4.5(17) µB, are too large. Cr5 above the 3 µB spin-only value is a real objection (about 3.3σ even with a 2.7% scale error added), but it depends on the absolute scale (see D-04); the Cr6 value is within about 1.1σ of the FM value 2.7 µB. (ii) Table S6 rows 2 and 4 are interchanged relative to the text's models 2 and 4. (iii) No R-factors, reflection list or magnetic CIF are given. (iv) In symmetry-2 the Cr6 spiral plane is fixed by symmetry to contain the normal, so its orientation is an assumption, not a result.

**Literature.** Ref. [10] had argued against a helical state because of the strong perpendicular anisotropy [C-001]; the preprint does not discuss this.

**Alternatives.** Symmetry-1 non-collinear model (model 6); a collinear or fan-like tripled structure such as up-up-down is not among the reported models, although a sinusoidal Cr5 component could mimic it and model 4 (elliptical, symmetry-2) was rejected.

**Standard practice.** Agreement factors, all tested models with parameters, and a deposited mCIF (P-13, P-15).

**Strongest reading.** A non-collinear, modulation on the molecular-layer Cr with a period of three unit cells (six CrTe2 layers), with moments away from both the normal and the plane, is favoured; the plane angle of about 20° and the Cr6 plane are specific to the chosen symmetry and constraints.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S6, SI p. 6–7, Fig. S8
- **Would settle it:** polarized neutron analysis of a few satellites, or a refinement with R-factors that discriminates models 1 and 6 on intensities alone.
- **Summary:** A non-collinear modulation is supported; the specific geometry is model-dependent.

### D-04: Moment 1.80(3) µB

**Claim (verbatim).** "Both Cr5 and Cr6 exhibit an ordered moment of 1.80(3) µB" (p. 4)

**Internal evidence.** Equality is a constraint of model 1 (model 3, unconstrained: 1.9(3) and 1.7(3)). The scale factor 7300 ± 400 (5.5%) gives σ(m)/m = 2.7%, or ±0.05 µB, not evidently in the quoted 0.03; combined, about ±0.06 µB. The SI's factor at 200 K is 35000 (Fig. S4), 4.8 times the 170 K value (and 12000 at 6 K); since m ∝ √scale, an unexplained factor of that size would move moments by 2.2. Different counting or normalization may explain it, but the SI does not say.

**Literature.** Reduced relative to the FM 2.7 µB, plausible near a transition.

**Alternatives.** Scale error; partial ordered volume.

**Standard practice.** Propagate calibration and state why scale factors differ (P-2, P-3).

**Strongest reading.** An ordered moment of roughly 1.8 µB, conditional on model and scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S6, SI p. 5, Fig. S4
- **Would settle it:** counting/normalization details of the three scale factors and an error budget.
- **Summary:** The quoted uncertainty omits the scale factor, whose temperature variation is unexplained.

### D-05: No moment on intercalated Cr in the modulated phase

**Claim (verbatim).** "The MCAFM structure has magnetic moments only on the Cr sites in the molecular layers, with no contribution from the intercalated Cr layers" (p. 4)

**Internal evidence.** Model 1 imposes zero Cr4 moment. Freed, it is 0.039 ± 0.8 µB (symmetry-2) and 0.83 ± 4.6 µB (symmetry-1).

**Literature.** Consistent with ref. [17] for a related compound [C-002].

**Alternatives.** A Cr4 moment up to about 1.6 µB (2σ) is not excluded.

**Standard practice.** Quote the upper limit (P-13).

**Strongest reading.** No statistically significant Cr4 moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S6
- **Would settle it:** a tighter bound from reflections with large Cr4 structure factor.
- **Summary:** Data do not require a Cr4 moment but bound it only loosely.

### D-06: Robustness across lower symmetries

**Claim (verbatim).** "The lower-symmetry refinements therefore confirm several robust features of the magnetic structure identified in model 1." (SI)

**Internal evidence.** Described in words only; parameters are deferred to a thesis (SI ref. [11]).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Table of models with fit statistics (P-13).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI, lower-symmetry refinements
- **Would settle it:** the lower-symmetry refinement table.
- **Summary:** The supporting refinements are not included.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
