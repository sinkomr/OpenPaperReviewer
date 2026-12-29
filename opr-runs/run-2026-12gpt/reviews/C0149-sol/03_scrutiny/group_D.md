# Group D scrutiny

### D-01: Pocket avoidance

**Claim (verbatim).** "avoid these electron pockets." (p. 5, control and origin)

**Internal evidence.** At X and Y the factor takes −2 and +2. At radius q the correction is order q²/2. The nearest diagonal is π/√2 away, beyond either small ellipse in Fig.3b.

**Literature.** [C-038, C-039] consider related selenides. The first proposes a d state for its Fermi surface and the second finds a nodeless d channel leading. [C-033, C-034, C-036] are general context. [C-035] provides family context in its preprint abstract. [C-037] cautions about folding in 122. [C-040] gives a conditional FeSe realization.

**Alternatives.** Spin mixing can change the band gap. It cannot change these schematic intersections.

**Standard practice.** P-29 restricts this result to unfolded pockets.

**Strongest reading.** The drawn pockets avoid the d zeros.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, Fig.3b; C-035; C-033; C-034; C-036; C-038; C-039; C-037; C-040
- **Summary:** The drawn pockets avoid the d zeros.

### D-02: Band convention

**Claim (verbatim).** "We neglected spin–orbit coupling and used the unfolded one-Fe convention" (p. 15, Methods)

**Internal evidence.** p.15 h0 multiplies the spin identity. At X it is −4t2−μ. Curvatures as quadratic coefficients are 2t2±t1, allowing electron minima for 2t2 above |t1|.

**Literature.** [C-040, C-050] motivate FeSe modelling but contain more bands. The authors specify their simplification.

**Alternatives.** A folded treatment is a separate test.

**Standard practice.** P-2, P-29 confirm the stated approximation.

**Strongest reading.** The equations implement a spin-degenerate one-Fe band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 15, h0 p.15; C-040; C-050
- **Summary:** The equations implement a spin-degenerate one-Fe band.

### D-03: Continuum projection

**Claim (verbatim).** "The anomalous pair correlations of the superconducting state are projected into the vacuum through FeSe Wannier functions and coupled to the Nb tip" (p. 6, calculation and interference)

**Internal evidence.** p.16 uses a product of two weights for the anomalous propagator. For real localized functions this follows by inserting the field expansion twice. The singlet trace contracts equal spin structures.

**Literature.** [C-015] Eqs.6–7 closely match. [C-012, C-014] concern local Josephson probing.

**Alternatives.** A local lattice-only approximation would discard cross terms that are explicitly retained.

**Standard practice.** P-28 allows auditing the method apart from the actual input files.

**Strongest reading.** A coherent continuum projection is specified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, p.16 propagators; C-015; C-012; C-014
- **Summary:** A coherent continuum projection is specified.

### D-04: Applying the square law to a scan

**Claim (verbatim).** "the Josephson tunnelling, for which 𝑔0 ∝ 𝐼𝐽2 and 𝐼𝐽 ∝ 1/𝑅𝑁" (p. 11, Fig. 1d caption, spatial form p. 16)

**Internal evidence.** The resistance series in the Fig.1d caption is consistent with this law. The last paragraph on p.16 applies it across the field. At fixed diffusion width and impedance with negligible background, g0 follows the square of the pair amplitude. Varying the resistance at one point in Fig.1d also changes both plotted channels. No spatial fit determines the prefactor or background. If the width doubles at fixed critical current, the ideal zero-bias slope falls fourfold.

**Literature.** [C-013] separates width and amplitude, [C-043] §2 makes the circuit resistance and noise explicit.

**Alternatives.** A smooth background or a local change of phase dynamics can soften zeros.

**Standard practice.** P-4, P-24, P-28 require a spatial check for quantitative inversion.

**Strongest reading.** The square law holds in the fixed-environment limit and remains a plausible local approximation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11, Fig.1d caption and p.16 final Methods paragraph; C-013; C-043
- **Would settle it:** Fit peak widths and non-pair backgrounds pixel by pixel.
- **Summary:** The square law holds in the fixed-environment limit and remains a plausible local approximation.

### D-05: Ideal dark line

**Claim (verbatim).** "the calculated Josephson response remains zero" (p. 6, calculation and interference)

**Internal evidence.** In Fig.3d the line remains within ~0.02 normalized units of zero along the entire drawn path. The diagonal exchanges kx and ky in an even dispersion, reversing the gap.

**Literature.** [C-015] obtains symmetry zeros for a particular filter.

**Alternatives.** Numerical rounding could hide tiny values. The symmetric sum cancels analytically.

**Standard practice.** P-18, P-28 allow the ideal model check without tables.

**Strongest reading.** The plotted mirror trajectory has a symmetry zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, Fig.3c,d orange path; C-015
- **Summary:** The plotted mirror trajectory has a symmetry zero.

### D-06: Map agreement

**Claim (verbatim).** "It closely reproduces the principal features of the experimental map in Fig. 3a" (p. 6, calculation and interference)

**Internal evidence.** Fig.3a,c agree in bond locations and orientations. Fig.3d gives equal unit maxima separated by Δx≈0.50 ±0.02 in bond units. Distance along the diagonal is √2 times this projection. For a≈0.27 nm that gives ~0.19 nm, matching successive bright sites in Fig.2f. However p.16 prescribes a square. At half amplitude the displayed 0.5 becomes 0.25 in conductance, or ~18 nS instead of 35 nS for a 70 nS crest. Fig.2f gives alternate ~35 and ~70 ±5 nS crests, a ratio of ~0.5 against the model's 1 even after squaring. Page 6 defines the principal features by bond-centred maxima and Fe–Se suppression. Squaring preserves both and the periodic sequence. The authors explicitly discuss variable intensities on p.4. They claim no fit of the widths or heights.

**Literature.** [C-015] computes a signed amplitude. [C-013] Eq.2 concerns its conversion.

**Alternatives.** A different orbital filter could also yield this geometry. That limits its use for identifying the state (E-03). The locations in the displayed calculation can be checked directly.

**Standard practice.** For P-10, P-14 and P-28, first compare the positions preserved by the square law. Profile fitting requires conversion to the measured observable (D-04).

**Strongest reading.** The calculation reproduces the bond maxima and mirror minima specified on p.6. These locations survive the conversion to conductance.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, Fig.3a,c,d and Fig.2f, pp.4,16; C-015; C-013
- **Summary:** The calculation reproduces the bond maxima and mirror minima specified on p.6. These locations survive the conversion to conductance.

### D-07: NbSe2 fit

**Claim (verbatim).** "Its parameters were fitted to published data52,53." (p. 16, Methods)

**Internal evidence.** p.16 gives the basis and fit references but no target points or fitted constants. Tables are assigned to missing SI.

**Literature.** [C-051] gives a stack Hamiltonian, [C-052] ARPES contours and [C-053] SI Table S1 effective dispersions.

**Alternatives.** Several orbital Hamiltonians can yield the same contours.

**Standard practice.** P-1 and P-2 need a reproducible parameter transfer.

**Strongest reading.** The inputs are plausible. The stated fitting step cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 16, Methods and SI tables; C-051; C-052; C-053
- **Would settle it:** Supply the target bands, fitted constants and residuals.
- **Summary:** The inputs are plausible. The stated fitting step cannot be checked.

### D-08: Finite reference simulation

**Claim (verbatim).** "The calculated response exhibits only weak atomic-scale modulation and no symmetry-related nodal structure" (p. 6, calculation and interference)

**Internal evidence.** Fig.3f ranges ~0.92–1 ±0.02. Squaring gives ~0.85–1. The measured sections span roughly 35/47≈0.74 to 1. Both stay finite.

**Literature.** [C-051, C-052, C-053] constrain bands and leave weights free.

**Alternatives.** Broad filters can smooth the map as well. The claim describes calculated absence of lines.

**Standard practice.** P-17 and P-28 support qualitative comparison.

**Strongest reading.** The displayed reference response remains large across the cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, Fig.3e,f; C-051; C-052; C-053
- **Summary:** The displayed reference response remains large across the cell.

### D-09: Bond transform

**Claim (verbatim).** "nearestneighbour Fe–Fe bond pairing components with opposite phases" (p. 6, calculation and interference)

**Internal evidence.** 2Δcos kx=Δ(exp(ikx)+exp(−ikx)). The y term reverses both coefficients. The spin factor is common.

**Literature.** [C-040] uses a different band basis. The transform here is elementary.

**Alternatives.** A global phase flips both signs and leaves their relation invariant.

**Standard practice.** P-29 checks the actual written ansatz.

**Strongest reading.** The specified pair potential assigns opposite nearest-bond signs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, p.16 gap and Fig.4a; C-040
- **Summary:** The specified pair potential assigns opposite nearest-bond signs.

### D-10: Mirror selection rule

**Claim (verbatim).** "Along the Fe–Se lines, their tunnelling weights are therefore constrained to be equal" (p. 7, mirror analysis and conclusions)

**Internal evidence.** For an even tip and a mirror-covariant set of weights, change both site indices by reflection in the p.16 sum. The mirror-odd sample factor changes sign while the tip and position stay fixed. Thus J=−J on the line, as in Fig.4b,d.

**Literature.** [C-015] gives an analogous cuprate result.

**Alternatives.** An asymmetric apex breaks this constraint. Fig.4 explicitly idealizes it.

**Standard practice.** P-27, P-28 test the idealized construction.

**Strongest reading.** Equal mirror-related weights enforce a first-harmonic zero in the ideal geometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7, Fig.4 and p.6 ideal junction; C-015
- **Summary:** Equal mirror-related weights enforce a first-harmonic zero in the ideal geometry.

### D-11: Off-axis necessity

**Claim (verbatim).** "Away from these mirror lines, the two components are no longer sampled equally" (p. 7, mirror analysis and conclusions)

**Internal evidence.** Fig.4c illustrates a finite bond signal. A generic point has lost the constraint enforcing zero. Yet the difference can still vanish by equality at isolated positions.

**Literature.** [C-015] finds maxima for particular wavefunctions.

**Alternatives.** A flat filter or an accidental crossing can restore equality.

**Standard practice.** P-8, P-27 require actual weights to assert inequality everywhere.

**Strongest reading.** Off-axis coupling is allowed and usually finite in the shown calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Fig.4c; C-015
- **Would settle it:** Plot the signed difference over the off-mirror domain.
- **Summary:** Off-axis coupling is allowed and usually finite in the shown calculation.

### D-12: Trivial representations

**Claim (verbatim).** "those sign changes do not generate the same mirror-related cancellation." (p. 7, mirror analysis and conclusions)

**Internal evidence.** With invariant s basis functions exchange leaves each signed sector unchanged. Even if two gaps have different signs their projected sum need not be odd.

**Literature.** [C-046, C-047] address other electron-doped systems, [C-048] pnictides, [C-049] incipient bands and [C-032] FeSe. These references support examples to differing degrees. In particular, the existence of pairing on an incipient band alone does not specify its phase or imply an explicit bonding–antibonding model. The selection rule follows directly from assuming the trivial representation.

**Alternatives.** Accidental multichannel cancellation lacks the stated symmetry protection.

**Standard practice.** P-8 and P-30 distinguish enforced and possible zeros.

**Strongest reading.** The named trivial states lack this same odd-mirror constraint.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7, mirror argument p.7; C-046; C-047; C-048; C-049; C-032
- **Summary:** The named trivial states lack this same odd-mirror constraint.

### D-13: Alternative maps

**Claim (verbatim).** "produce intra-unit-cell modulations but no nodal lines along the experimentally observed Fe–Se directions." (p. 7, mirror analysis and conclusions)

**Internal evidence.** Fig.3e shows NbSe2 only. The FeSe comparisons are in unavailable Supplementary Fig.5.

**Literature.** [C-047, C-049] do not fix the Wannier projection for this sample.

**Alternatives.** Weight-dependent minima remain allowed even in an invariant representation.

**Standard practice.** P-2 and P-30 need the alternative panels to judge discrimination.

**Strongest reading.** The predicted absence of lines in the three explicit s calculations cannot be examined.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 7, Supplementary Fig.5; C-047; C-049
- **Would settle it:** Provide Supplementary Fig.5 with matched weights, parameters and scales.
- **Summary:** The predicted absence of lines in the three explicit s calculations cannot be examined.

## Group D summary

- Verdicts: 9 Supported, 2 Partially Supported, 2 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-10, D-13
- Registry changes made in this phase: none
