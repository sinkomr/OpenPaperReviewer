# Group D: Disorder and superconductor–metal transition

### D-01: Dirty limit

**Check.** τ of order 1 fs means a mean free path below 1 nm, far shorter than ξab (about 15 nm for S1 from Bc2⊥(0) ≈ 1.45 T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3k
- **Summary:** τ of order 1 fs means a mean free path below 1 nm, far shorter than ξab (about 15 nm for S1 from Bc2⊥(0) ≈ 1.45 T).

### D-02: Spin–orbit scattering time

**Claim (verbatim).** "in the 1-UC flake S2, the SOS time τso obtained from KLB fitting is about 29.7 fs" (Sec. 2.2)

**Internal evidence.** The S2 fit, its parameters and uncertainty are not shown; only S1's curve appears (Fig. 2c), over T/Tc ≥ 0.83. The text cites ref. 1 for the KLB fit; the theory is ref. 27.

**Literature.** KLB theory [C-004].

**Alternatives.** Ising coupling can give the same curve with a different fitted τso.

**Standard practice.** Fit parameters with uncertainties for every thickness (P-6).

**Strongest reading.** Not judgeable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2
- **Would settle it:** Fit and parameters for all flakes.
- **Summary:** The fit behind the value is not shown.

### D-03: Field-driven transition to a weakly localized metal

**Claim (verbatim).** "Multiple crossing points in the curves indicates a transition from superconductivity to a weakly localized metallic state" (Sec. 2.3; Fig. 3a–h)

**Internal evidence.** Crossings are visible; S1 and S3 show resistance rising on cooling at high field. No logarithmic temperature dependence or magnetoresistance analysis is shown to identify weak localization; S4 and S6 are nearly flat.

**Literature.** —

**Alternatives.** Electron–electron interaction corrections; inhomogeneity.

**Standard practice.** ln T test.

**Strongest reading.** A field-driven loss of superconductivity with crossing isotherms, with weakly insulating behaviour in the thinnest flakes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–h
- **Would settle it:** ρ(ln T) at high field.
- **Summary:** Weak localization is named, not tested.

### D-04: Griffiths singularity

**Claim (verbatim).** "zv follows an activated scaling behavior, zv ∝ |Bc∗ − B|−0.6, suggesting the presence of a Griffiths singularity in flakes thinner than 2 UC." (Sec. 2.3; Fig. 3i)

**Internal evidence.** Fig. 3(i) has one device, 1-UC S1, with zν from about 0.35 to 0.9 and a fit with two free numbers (prefactor, Bc*) to a fixed exponent form. zν never passes 1 and the data stop near 1.73 T below the fitted Bc* = 1.748 T. The temperatures behind each point are not shown. S1 is also the anomalous device: Rs ≈ 4800 Ω at 5.7 nm (ρ ≈ 2.8 mΩ cm) against 84–160 µΩ cm for the 2–3 UC flakes and 135 µΩ cm for bulk.

**Literature.** The reference study identifies the singularity by divergence of the dynamical exponent approaching the zero-temperature critical point [C-005].

**Alternatives.** Inhomogeneous, partly degraded film giving drifting crossing points.

**Standard practice.** Scaling collapses at low T with zν clearly above 1 (P-13).

**Strongest reading.** zν of one device rises with field in a manner compatible with an activated form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i; C-005
- **Would settle it:** Crossings and scaling to lower temperature on a second thin device, with zν exceeding 1 and growing.
- **Summary:** One anomalous device; zν stays below 1.

### D-05: 3- and 5-UC transitions

**Check.** High-field Rs–T curves of S4 and S6 are flat, without the upturn of S1 and S3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g,h
- **Summary:** High-field Rs–T curves of S4 and S6 are flat, without the upturn of S1 and S3.

### D-06: Disorder grows in thinner flakes

**Check.** τ rises from below 1 fs (1 UC) to about 5 fs (5 UC) and ΔTc narrows with thickness apart from the 7-UC point. My Drude estimate, m/(n e² Rs), gives 1.6 fs for S3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3k
- **Summary:** τ rises from below 1 fs (1 UC) to about 5 fs (5 UC) and ΔTc narrows with thickness apart from the 7-UC point. My Drude estimate, m/(n e² Rs), gives 1.6 fs for S3.

### D-07: Spin–orbit scattering grows with disorder

**Claim (verbatim).** "The enhanced SOS effect should contribute to the larger Bc2∥, considering the same interlayer coupling strength in these films" (Sec. 2.3)

**Internal evidence.** τso is quoted for one flake only. No τso against thickness is shown, so the growth of SOS is assumed from τ. Equal interlayer coupling is also assumed.

**Literature.** KLB: SOS raises Hc2∥ [C-004].

**Alternatives.** τso need not track τ.

**Standard practice.** Fit τso for every thickness (P-11).

**Strongest reading.** SOS may grow in thinner flakes; not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Would settle it:** τso(thickness).
- **Summary:** Assumed, not measured.

### D-08: Ising coupling rather than spin–orbit scattering

**Claim (verbatim).** "This disparity suggests that the exceptionally large Bc2∥/Bp - especially in flakes below 5 UC - is primarily driven by 3D Ising SOC rather than by SOS." (Sec. 2.3; conclusion (iii))

**Internal evidence.** The argument: τ and ΔTc change strongly with thickness while the ratio does not. But the ratio scatters between 3 and 5 at fixed T/Tc (C-03), so a moderate dependence on τ would be hidden; SOS is governed by τso, which is not shown against thickness (D-07); and the ratios are near-Tc values. The thinnest, most disordered flakes include the largest ratio (5.0). The paper adds that quantifying the two contributions "remains an open challenge", but still states which one dominates, and conclusion (iii) says the thickness behaviour deviates from spin–orbit scattering, so that caveat does not reduce the finding.

**Literature.** KLB: large Hc2∥ from SOS, most pronounced in the dirty limit, which the paper says applies [C-004].

**Alternatives.** SOS with τso roughly independent of thickness gives the same flat ratio.

**Standard practice.** A quantitative SOS model against τ and thickness; low-temperature Bc2 whose shape separates KLB from Ising forms; in-plane angle or tunnelling tests (P-11).

**Strongest reading.** The ratio shows no resolvable increase with the growth in disorder below 5 UC. Together with the DFT splitting this makes an Ising contribution plausible; it does not show Ising coupling dominates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3j,k; C-004
- **Would settle it:** τso from fits at every thickness with low-temperature Bc2∥, or a spin-texture-sensitive measurement.
- **Summary:** Flat-within-scatter ratio cannot exclude SOS as the main cause.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06, D-07, D-08
- Registry changes made in this phase: none
