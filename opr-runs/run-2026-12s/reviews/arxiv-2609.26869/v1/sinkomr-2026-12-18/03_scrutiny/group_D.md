# Group D: Microscopic model

### D-01: Intra-dimer FM exchange is by far the strongest

**Claim (verbatim).** "by far the strongest, FM intra-dimer interaction between nearest neighbours along c" (Abstract)

**Internal evidence.** The text says the intra-dimer exchange J12(r = 0) is "stronger than any other RKKY exchange (more than an order of magnitude for some parameters)" (p. 7) and holds for 0.5 ≲ J1dρ ≲ 3 and 0.2 ≲ J2p/J2d ≲ 1 (pp. 9, 16). The only figure is Fig. 4c–e, which shows Fourier components: along the dimer direction the FM and AFM branches (J, J−) are flat in l, with J ≈ +1 × 10⁻² and J− ≈ −(0.1–0.5) × 10⁻² in the plotted units (symmetric-log axis, ±30 % reading), while J(Q) along h and k peaks at ≈ 1 × 10⁻². The real-space couplings J(r) are not tabulated, so the ratio of the intra-dimer to the largest inter-dimer exchange for the representative parameters of Fig. 4 cannot be read; "more than an order of magnitude" is said to hold only "for some parameters". The splitting between the branches is the intra-dimer strength (p. 7).

**Literature.** The tight-binding basis is Eaton et al. [C-006].

**Alternatives.** Not applicable; a calculated result at mean-field and RPA level.

**Standard practice.** A table of J(r) for the representative parameters would settle the hierarchy.

**Strongest reading.** In this mean-field RKKY calculation the FM intra-dimer exchange is the largest single coupling; "by far" is not demonstrated for the representative parameters shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c–e, p. 7, p. 9
- **Would settle it:** a table of the real-space exchange couplings J(r) for J1dρ = 2, J2p/J2d = 1/8.
- **Summary:** The FM dimer is the largest coupling in the calculation; "by far" is not shown for the parameters plotted.

### D-02: Exchange maxima close to Y and T, from 5p_y and 6d orbitals

**Claim (verbatim).** "maxima close to the Y and T points of the Brillouin zone, mediated by 5py and 6d3z2 −r2 orbitals respectively" (Abstract)

**Internal evidence.** Fig. 4a, b show χ_dd peaking near T and χ_pp near Y. The Fig. 4 caption puts the maximum of J(Q) at (0, 0.48, 0) and the nesting vector in Fig. 4i is Q = (0, 0.48, 0), not the measured Y point at k = 0.577: a difference of 0.10 r.l.u., 17 %, and on the other side of the zone-boundary point k = 0.5. The T-point maximum is shown for J1dρ = 1 "to capture the T-point resonance", while the Y-point curves use J1dρ = 2 (caption; the p. 8 text says Figs. 4a and 4b are both for J1dρ = 1); the text says the T-point maximum is "a lot more sensitive to the value of the Kondo coupling". The paper presents no INS data at T in the main text (Fig. 2a only marks the position); the Y-point peak at 0.577 is used as an input in Eq. 9 and the fits.

**Literature.** The nesting between two 5p_y sheets is a property of the Fermi surface model of Eaton et al. [C-006], who note the "near-nesting" of the cylindrical sheets.

**Alternatives.** A model peak at 0.48 against 0.577 may reflect the lack of the f1 band dispersion in the tight-binding input; not examined.

**Strongest reading.** The calculated exchange is peaked near Y and T in the sense of the zone edge, but at k ≈ 0.48; the T-point maximum needs a different coupling than the Y-point one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a–e, i and caption, p. 8; C-006
- **Would settle it:** the calculated peak position as a function of J1dρ and J2p/J2d compared with 0.577.
- **Summary:** Maxima appear near Y and T, but at k ≈ 0.48 not 0.577, and the T maximum needs another coupling.

### D-03: Magnetically decoupled ab-planes

**Check.** Fig. 4e shows both branches flat in l to within the plot resolution; the text says inter-plane exchange is "more than an order of magnitude" weaker than in-plane (p. 8) for the range of parameters tested. Fig. 2d (broad c-axis scattering) and the weak c-axis correlations of Knafo et al. [C-001] agree qualitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The calculation and the c-axis data agree qualitatively on weak inter-plane coupling.

### D-04: The model captures the experimental observations

**Claim (verbatim).** "We capture the experimental observations within a microscopic framework that encompasses the dual nature of uranium’s 5 f electrons." (Abstract)

**Internal evidence.** What is compared with data: (1) the Y- and T-region exchange maxima (D-02: k ≈ 0.48 against 0.577); (2) Fig. 2b, e, f, where the "theory" is Eq. 8 fitted, "independently for each wave vector" (caption), with free Γ(Q), ω_c(Q), λ(Q) and amplitude (Fig. 2 caption; p. 10): the dispersion and intensity are fit outputs; Fig. 2e is ≈ 40 % below the data at h ≈ 0.25–0.3 and the jump there is ascribed to "instrument background noise"; (3) the unpolarised form factor (C-05); (4) the polarised anisotropy, which is imposed (D_a = D_c "motivated by the INS results", p. 9) and not predicted (E-01). The Landau damping rate Γ(Q) is not computed from the microscopic model. What the model does produce unfitted is the qualitative hierarchy and the weak c-axis coupling (D-01, D-03). The hopping parameters are not independent of this model (D-07).

**Literature.** An alternative, model-free reading of the same line shapes is a hybridised Kondo-lattice interband response, which Butch et al. [C-007] show describes the Y-point χ″ without localised dimers.

**Alternatives.** Any overdamped response function with a few parameters fits Fig. 2f; the fit does not distinguish the localised-dimer picture from the interband picture.

**Standard practice.** Compare predictions, with the free parameters fixed once at one Q, against the dispersion and the intensity at other Q (P-28).

**Strongest reading.** A mean-field RKKY calculation locates the exchange maxima near the zone edge and gives weak inter-plane coupling and a dominant intra-dimer FM exchange; a phenomenological overdamped form (Eq. 8) describes the Y-region line shape with per-Q fitted parameters. The INS dispersion, intensity and anisotropy are not predicted by the model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption, Fig. 2e, p. 9, p. 10; C-007
- **Would settle it:** the Eq. 8 curves of Fig. 2b, e, f recomputed with Γ(Q), ω_c(Q) and λ(Q) taken from the microscopic calculation and a single overall scale.
- **Summary:** The model matches qualitative features; the dispersion and intensity "agreement" is by per-Q fitting and the anisotropy is an input.

### D-05: Gapped excitations plus Landau damping can produce the overdamped response

**Claim (verbatim).** "We find that anisotropy and strong dimerization of the moments can lead to gapped excitations. In combination with Landau damping, these can produce an overdamped response that is observed in the vicinity of the Y point." (Abstract)

**Internal evidence.** Eq. 7 gives a gapped magnon ω = √(Δ1² − 2Δ1J̃) for dimers with a singlet-like |0⟩ ground state; Eq. 8 (overdamped χ″ with relaxation Γ and curvature ω_c) fits the energy cut at Y (Fig. 2f, peak at ≈ 1 meV) well. The claim is an existence statement ("can lead", "can produce"), which the algebra and the fit support. Γ(Q) is not derived from the band structure and the gap Δ1 is not tested against any spectrum.

**Literature.** Butch et al. [C-007] reach the same line-shape description from a different mechanism; the paper does not discuss it.

**Alternatives.** Quasielastic Kondo-lattice response; the existing fits do not discriminate.

**Strongest reading.** A dimer model with Landau damping can give an overdamped peak near 1 meV at Y; it is not shown to be the cause.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 7–8, Fig. 2f
- **Summary:** An existence statement that the equations and Fig. 2f support; it is not a unique identification.

### D-06: Theory dispersion and intensity "in excellent agreement"

**Claim (verbatim).** "The theoretical dispersion ωmax (Q) is plotted in Fig. 2b and the corresponding maximum intensity in Fig. 2e, again showing excellent agreement with experimental data." (p. 10)

**Check.** The curves are Eq. 8 fitted to each wave vector ("The fits are performed independently for each wave vector", Fig. 2 caption), so ω_max(Q) and the peak intensity are outputs of the fit, not predictions. In Fig. 2e (400 dpi, ±0.003) the fitted curve is ≈ 0.088 against a measured ≈ 0.105 at h ≈ 0 (16 % deficit), and ≈ 0.03 against ≈ 0.05–0.06 at h = 0.25–0.3 (≈ 40–47 %): not "excellent"; the text ascribes the h ≈ 0.25 jump to background noise. Fig. 2b data and fit differ slightly, which the text explains by symmetrisation and the Ei = 12 meV scaling (p. 10).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, e and caption, p. 10
- **Would settle it:** the number of free parameters per wave vector and a goodness-of-fit.
- **Summary:** The curves are per-Q fits and deviate by ≈ 40–45 % at h ≥ 0.25; "excellent agreement" overstates.

### D-07: Two tunable parameters, hoppings fitted to quantum oscillations

**Claim (verbatim).** "Since the hopping parameters are independently set by fits to quantum oscillation measurements, our microscopic theory has only two tunable dimensionless parameters" (p. 7)

**Check.** Sec. 6.5 (p. 15): "We will keep the 5py and 6d3z2 −r2 orbitals only and use exactly the same parameters for the hopping between them as well as their chemical potentials" as Ref. 41. Eaton et al. [C-006] fitted dHvA frequencies of a quasi-2D Fermi surface of two cylindrical sheets; the present model adds the f1 hybridisation and f2 moments, so its Fermi surface (Fig. 4i) is not the fitted one, and no comparison with the dHvA frequencies is shown. Beyond J1dρ and J2p/J2d, the results of Figs. 2 and 4 use D^γ, Γ, ω_c, the overall amplitude and, for pairing, J^γ. The quoted count describes the shape of J(Q) only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, p. 15, Fig. 4i; C-006
- **Would settle it:** the Fermi-surface frequencies of the final model against the dHvA data of [C-006].
- **Summary:** The hoppings are taken from the Ref. 41 fit (the paper calls that model one with "fully itinerant f -electrons", p. 15; [C-006] as opened does not say so); "only two" counts J(Q)'s shape.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (E-01), D-05 (D-04)
- Registry changes made in this phase: none
