# Group A: Samples, structure and epitaxy

### A-01: Annealed film is insulating

**Check.** Fig. S1b gives R = 41.6 ± 0.9 GΩ from an I-V line, so no continuous metallic Pt path exists over the measured gap. The electrode geometry and gap are not stated, so the number is a lower bound on the insulating character of the full 1 nm Pt layer only over that gap (Q-21). The claim as written (film insulating) holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One I-V measurement gives 41.6 GΩ; geometry not stated, but no conducting Pt network is indicated.

### A-02: Pt dewets into nanoparticles

**Check.** Fig. 1b (as-deposited, continuous Pt line) against Fig. 1c (annealed, isolated bright patches in the spacer) shows the change in the one lamella imaged. Pt dewetting at high temperature is standard [26], [27] (records match; contents not opened; C-014, C-015, unverified). Particle size, density and area coverage are not quantified; "embedded nanoparticles within the GGG matrix" is a loose description (in Fig. 1c the particles reach the T-YIG above them, and the "GGG" label sits in a gap between particles).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b, c; C-014; C-015
- **Summary:** Fig. 1b vs 1c shows continuous Pt becoming isolated particles.

### A-03: Pt nanoparticles do not disrupt epitaxy

**Claim (verbatim).** "demonstrating that the presence of Pt nanoparticles does not disrupt the epitaxial relationship among B-YIG, GGG, and T-YIG." (p. 5)

**Internal evidence.** Fig. 1d (2 nm bar) and 1e (5 nm bar) show lattice fringes continuing from GGG into T-YIG and from B-YIG into the GGG spacer; Fig. S2a shows B-YIG on the GGG substrate. These are single zoomed windows of one lamella, tens of nm wide. No diffraction pattern or FFT is shown, and the Pt-particle/T-YIG interface itself is not the region zoomed (Fig. 1d shows the GGG side).

**Literature.** Aldosary et al. [24], whose Crossref abstract I opened, report that YIG grown over a 5 nm Pt layer on GGG(110) became single crystal after annealing "as if it were epitaxially grown" [C-009]. This is a similar observation and agrees in kind, with the difference that the Pt there is a continuous 5 nm film and not dewetted nanoparticles, and that the YIG was deposited by pulsed laser deposition on top of it and annealed, whereas here the Pt lies between two sputtered YIG layers.

**Alternatives.** Local epitaxy in the imaged window does not exclude polycrystalline or misoriented patches elsewhere. Nothing in the paper rules this out beyond the FMR of a similar film (not of the stack).

**Standard practice.** Lattice-resolved TEM plus XRD or rocking curves on the whole film (P-18, P-20). Only TEM is given.

**Strongest reading.** In the imaged lamella the T-YIG, GGG spacer and B-YIG are crystalline with continuous lattice fringes across the interfaces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, e, Fig. S2a; C-009
- **Summary:** Lattice fringes continue across the imaged interfaces; local evidence, consistent with prior work.

### A-04: Interdiffusion described

**Claim (verbatim).** "revealing partial diffusion of Y and Fe into the intermediate GGG layer, whereas no noticeable diffusion of Gd or Ga into either the B-YIG or T-YIG layers is detected." (p. 5)

**Internal evidence.** Fig. S2b caption states "noticeable elemental interdiffusion between the GGG spacer and the T-YIG layer", while the main text says Y and Fe diffuse into the GGG layer and Gd and Ga do not diffuse into the YIG layers. Both could be true only if the intermixing is one-way (YIG constituents into GGG). The EELS maps are one line scan or map of one lamella; a concentration profile and the width of the mixed zone are not quantified. The mixed zone is therefore not characterised, and its thickness relative to the 5 nm spacer is unknown (Q-3).

**Alternatives.** The measurement cannot separate genuine diffusion from lateral averaging over a rough interface in a lamella of finite thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Quantitative EELS/EDS profiles across the spacer for the 5, 6, 7 nm stacks, with the width of the Y/Fe-containing zone.
- **Basis:** paper: p. 5; Fig. S2 caption
- **Summary:** Y/Fe transport into the GGG is reported but not quantified, and the caption and text describe the intermixing differently.

### A-05: GGG decouples the YIG layers

**Claim (verbatim).** "we proposed that paramagnetic GGG can serve as an ideal spacer in magnon junctions, decoupling the magnetic interaction between adjacent YIG layers while maintaining the overall epitaxial relationship." (p. 4)

**Internal evidence.** Fig. S3 (t_GGG = 8-16 nm, no Pt) shows single-step loops with Hc ≈ 30-50 µT, i.e. the two layers switch together even at 16 nm; this is the opposite of decoupling, not shown by the paper to be due to something else. Fig. 5 and the paper's own interpretation (p. 13) say the coupling between the layers becomes strong on cooling through the 5 nm and 6 nm spacers. EELS shows Y and Fe diffusing into the spacer (A-04), so the spacer is not pure paramagnetic GGG. No measurement of coupling strength (minor loops, exchange bias, FMR mode splitting) is given.

**Literature.** GGG is paramagnetic with a Curie-Weiss susceptibility growing on cooling; the paper does not discuss it as a coupling channel. Zhu et al. [25] report that spin transport in GGG at room temperature is mediated by paramagnons over up to 7 nm [C-003] (abstract, opened).

**Alternatives.** Two layers separated by GGG may remain dipolar-coupled and exchange-coupled through Fe-containing paths in the interdiffused spacer or pinholes between Pt particles. Fig. S3's identical switching without Pt suggests the layers are coupled, or simply that both have very low Hc. Nothing separates the two.

**Standard practice.** An independent coupling measurement (P-13).

**Strongest reading.** With Pt nanoparticles present, the two layers can be switched at different fields at room temperature (Fig. 2b), so they are not rigidly locked in one direction; their coupling strength is not measured and increases on cooling according to the paper's own reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, Fig. 2b, Fig. 5; p. 13
- **Would settle it:** Minor-loop or FMR mode-splitting measurement of the interlayer coupling field versus temperature, and a Pt-free control spaced 5-7 nm with an independently different T-YIG coercivity.
- **Summary:** The layers switch separately with Pt present, but "decoupling" is asserted, not measured, and the paper's own coupling claim implies strong coupling at low temperature.

### A-06: Epitaxial magnon junction with a spacer that keeps epitaxy and allows an AP state

**Claim (verbatim).** "an epitaxial magnon junction is demonstrated incorporating a hybrid Gd3Ga5O12 (GGG)/Pt-nanoparticles spacer that maintains coherent epitaxy while enabling an antiparallel magnetic configuration." (Abstract; Conclusion: "fully epitaxial")

**Internal evidence.** Epitaxy: lattice-resolved HAADF across both YIG/spacer interfaces in one lamella (A-03). AP state: two-step loops at t_Pt = 1 nm for t_GGG = 5, 6, 7 nm (Fig. 2b), and SSE loops with changing voltage as the layers reverse (Fig. 4, D-01). "Fully" in the conclusion goes beyond what a few tens of nm of lamella show, but "maintains coherent epitaxy" is as supported as a cross-sectional TEM allows. The AP state is identified indirectly: no plateau of M exists in Fig. 2b for the 7 nm sample, and the nature of the intermediate state is inferred (B-04, Q-9).

**Literature.** Precedent [24] shows YIG recrystallising epitaxially over Pt on GGG after annealing; consistent.

**Alternatives.** The spacer may be locally non-epitaxial elsewhere. FMR on a similar single film (Fig. 3) shows α = 2.4e-3 and a large ΔH0 = 5.8 mT (C-06), consistent with a film of limited uniformity but still crystalline.

**Standard practice.** XRD with rocking curves or reciprocal-space maps on the full stack; one lamella. Missing, but the claim is a local structural one.

**Strongest reading.** In the imaged cross-section the stack is epitaxial through the Pt-nanoparticle spacer, and a field-accessible AP-like state exists for 5-7 nm GGG.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, e; Fig. 2b; C-009
- **Summary:** Local lattice-resolved TEM and two-step loops support the abstract's structural claim; "fully" epitaxial is not shown over the whole film.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04, A-06
- Registry changes made in this phase: none
