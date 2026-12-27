# Group A: Context, motivation and novelty

Outside sources: C-001 (Prigozhin et al., opened in full); C-002 to C-014 are sources the paper cites whose full text could not be opened (the hosts that serve them were refused by the network proxy). In Phase 7 the abstracts of C-003 to C-005, C-007 to C-011 and C-014 were read (via the OpenAlex record, see citations.json); none of those abstracts settles a statement a verdict here rests on, so no verdict below changed, and the sources not confirmed by their abstract remain unverified.

### A-01: The EB model is energy-consistent and vectorial

**Check.** The statement is a standard description of the dry-friction energy-based model. The abstract of the source I opened says the model "has a consistent energy interpretation, is intrinsically vectorial" [C-001], which agrees. [7], [8], [9] were not opened. Whether the paper's own play-model variant keeps this property in the anisotropic case is a separate matter (B-02, B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The energy-based dry-friction model is described as energy-consistent and vectorial in the source I opened.

### A-02: Well-posed, efficient FE formulations

**Check.** The statement is attributed to [10] (Domenig et al., 2024), whose record matches; I could read only its abstract [C-005], which describes a quasi-Newton scheme for a 3D energy-based model in a reduced scalar potential formulation and the non-uniqueness of the Jacobian at reversal points, and says nothing on well-posedness or efficiency. Nothing in the paper checks the statement. No evidence for or against is available to me.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 1; C-005
- **Would settle it:** Reading [10] for its well-posedness result and timings.
- **Summary:** The cited FE paper could not be opened, so the statement is unchecked.

### A-03: Anisotropic EB models exist only for electrical steel

**Check.** The record of [11] and [12] matches [C-006, C-007]; neither could be opened (the abstract of [12] says that it applies an anisotropic extension of the energy-based and Jiles–Atherton models to unidirectional and rotational excitation and compares with measurements, without naming the material; [11] has no abstract in the record). The opened source [C-001] describes an anisotropic energy-based formulation tested on non-oriented steel, which is consistent with the claim but is not one of the two cited works. The claim that nothing beyond steel has been "developed and validated" cannot be judged from the records.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 1; C-006; C-007
- **Would settle it:** Reading [11] and [12] to see the materials they treat.
- **Summary:** Neither cited source on anisotropic EB models could be opened.

### A-04: No anisotropic EB model has been reported for hard magnetic materials

**Internal evidence.** A hedged statement ("to the best of the authors' knowledge") with no search described and no citation.

**Literature.** A title search of OpenAlex on 2026-12-19 with the terms energy-based, vector hysteresis, permanent magnet, NdFeB and anisotropic returned this paper, a Jiles–Atherton study of bonded NdFeB and a thesis on NdFeB coercivity; none is an anisotropic energy-based model. This is one short search of titles, not a literature review, and absence of a hit is weak evidence. The sources the paper cites on the topic are about steel (A-03). The ellipsoidal dissipation region itself is not new: [C-001] defines the anisotropic dissipation set K = {u : |k⁻¹u| ≤ 1} for the energy-based model, and the paper cites [14] for the ellipsoid (the abstract of [14], the only part I read, describes an electrical-steel model built on an effective field from the magnetocrystalline energy and does not mention an ellipsoidal pinning region, so that attribution is not confirmed); what is new would be the application to a hard magnet.

**Alternatives.** The claim may be true because the topic is narrow, or false because the search space (conference papers, theses, other languages) is large; nothing in the paper separates these.

**Standard practice.** A novelty claim is normally backed by a stated search (P-12).

**Strongest reading.** In the works the paper cites and in a short title search I found no anisotropic energy-based model for permanent magnets; absence is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 1; C-001
- **Would settle it:** A documented database search (title, abstract and citing works of [11], [12], [14], [16]) for energy-based or vector-play models of NdFeB, SmCo, ferrite or AlNiCo.
- **Summary:** No counterexample found in a short search, but the paper shows no search and absence is not established.

### A-05: Most nonlinear PM models are scalar along the easy axis

**Check.** A general statement about "most" published models, with [1], [2] cited just before it. Both records match [C-008, C-009]; neither was opened (their abstracts, which I read, do not address the question: [1] compares simple demagnetization models for NdFeB, [2] reviews PM models and mentions the inclination angle).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 1; C-008; C-009
- **Would settle it:** Reading the model survey [2] for how many models treat the transverse direction.
- **Summary:** The cited surveys could not be opened.

### A-06: Anisotropic AlNiCo models are two-dimensional

**Check.** Attributed to [3] and [4]. The record of [4] matches (title "Anisotropic model of nonlinear permanent magnets in finite element method software") and the paper itself says 2D in the next sentence about [4]; neither source was opened beyond its abstract [C-010, C-004]. The abstract of [3] says it presents modelling of nonlinear, anisotropic Alnico magnets with recoil lines "in 2D finite element analysis (FEA) software"; the abstract of [4] describes an anisotropic Alnico 8 model in COMSOL and does not state the dimension, and "most comprehensive" cannot be judged from either. The record lookup for [3] failed with HTTP 429 in Phase 1 and succeeded in Phase 7.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 1; C-004; C-010
- **Would settle it:** Reading [3] and [4].
- **Summary:** The two cited AlNiCo models could not be opened.

### A-07: Preisach and Jiles–Atherton PM models are scalar or empirical

**Check.** Attributed to the review [5], whose record matches [C-011] but whose full text was not opened; its abstract says that most hysteresis models are made for scalar alternating fields, with some vector generalizations, and does not mention permanent magnets or the word "empirical".

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 1; C-011
- **Would settle it:** Reading [5].
- **Summary:** The cited review could not be opened.

### A-08: Preisach and JA approaches are often computationally expensive

**Check.** Asserted with no timing, scaling or reference. It is too vague to test as written (expensive relative to what, for what problem size).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Introduction, p. 1 (no evidence offered)
- **Would settle it:** Timings of the cited models and of the proposed model on one reference problem.
- **Summary:** The statement is untestable as written and no evidence is given.

### A-09: A 3D description is needed

**Check.** The argument (fields in end regions, skewed and axial-flux machines, Halbach arrays and magnetizing fixtures have components in all directions) is sound as motivation: a device whose field has three components needs a constitutive law that responds to three components. It does not need a citation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Introduction, p. 1
- **Summary:** A device-level argument that is reasonable as stated.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 5 Cannot Evaluate
- Claims that other groups depend on: A-03 (for A-04)
- Registry changes made in this phase: none
