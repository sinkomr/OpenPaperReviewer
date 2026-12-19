# Group E: Theory

### E-01: Coupling vanishes for infinite coherence

**Check.** Eq. 5 recomputed: 3(2π/3z)² - 2(2π/3z)(2π/z) + (1/3)(2π/z)² = (4π²/z²)(1/3 - 2/3 + 1/3) = 0. The three plane integrals (∫dS/R³ = 2π/z, ∫dS x²/R⁵ = 2π/(3z)) are standard. The result is also what symmetry gives: a uniform, in-phase sheet of parallel in-plane dipoles produces no field outside the sheet in the near field, apart from edge effects. The paper notes the same for the 1D wire (ref. 32, not opened).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra is right and the result follows from symmetry.

### E-02: z^-4 dependence from the dipole-plane integral

**Check.** Eq. 7 recomputed: ∫dS/R^6 = π/(2z^4); ∫dS x²/R^8 = π/(12z^4); sum π/(12z^4) + (1/3)π/(2z^4) = π/(4z^4), as printed. The same orientation algebra, ⟨κ²⟩ = (1 + 3cos²θ)/3 averaged to 2/3 over angle, is the standard result. The dimensionality ladder (point-point d^-6, point-line d^-5, point-plane d^-4, point-bulk d^-3) is described by Gaudreau et al., whose full text I opened, as a "well established" scaling of Förster-like transfer with dimensionality, giving d^-4 for a two-dimensional array of dipoles [C-001]; and the SI itself says the result "is essentially the classical energy transfer rate law between two parallel planes". The derivation is correct and the result known.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI Eq. 7; C-001
- **Summary:** Recomputed integrals give π/4z^4, matching the standard point-dipole to 2D layer law.

### E-03: A generalized Förster model predicting z^-4

**Claim (verbatim).** "We develop a generalized Förster resonance energy-transfer model for an extended planar donor coupled to localized molecular acceptors, predicting an inverse fourth-power dependence of the transfer rate on donor-acceptor separation." (Abstract, p. 1)

**Internal evidence.** The SI derives the z^-4 law (E-02) for a point-dipole cluster over a plane of acceptors, and the vanishing infinite-coherence limit (E-01). The "generalization" for coherence is the replacement of the cluster by a scaled point dipole μ_coh (SI 7.3, with "μ_coh = μ n_coh"), after which the rate is fixed by the measured k_rad = ΦD/τD; the coherence size never enters a number. The main text frames the 1/z^4 result as a prediction "in contrast to the inverse sixth-power dependence of conventional point-to-point energy transfer" (p. 3); the point-to-plane law is a known case of the same Förster theory and was not presented as such in the paper. Whether "μ_coh = μ n_coh" (a collective dipole proportional to n) is the right normalisation, as against √n for a normalised exciton state, is not discussed; using k_rad from measurement removes the issue for the number.

**Literature.** C-001 (known law); C-002 (Cao 2022: far-field coherent scaling, treats cavity vibrations, not 2D sheets).

**Alternatives.** Not applicable.

**Standard practice.** A statement that the law is the known point-to-plane law (P-27).

**Strongest reading.** The claim as written: a model is developed and predicts z^-4. The model's novelty against the known point-to-plane law is overstated in the framing, and the finite-coherence part is covered by E-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI 7.1-7.4; C-001, C-002
- **Summary:** The SI derives the z^-4 law for an extended acceptor layer correctly; it is the established point-to-plane law, and the coherence generalization is computed only in two limits (E-04).

### E-04: Distance regimes and a turnover with coherence size

**Claim (verbatim).** "The prediction holds strictly for the in-plane ordered dipole array and reveals a complex distance dependence with a possible turnover" (p. 11; the sentence continues "in between near-field and far-field energy transfer")

**Internal evidence.** Regimes (1)-(4) on p. 11 and Fig. 5 are a substantive result: they determine when the 91% applies. The SI derives two limits only: infinite coherence (Eq. 5, zero) and finite coherence as a point-dipole cluster (Eq. 7, z^-4). Regime (1) (z^-6, far field) follows from the point-dipole limit. Regimes (3) and (4), the "reduced numerator" with "1/z^4 N_coh", and the non-monotonic dependence on N_coh with a "turnover" (p. 12) are stated in a paragraph with no equation or calculation in the SI. The 1D analog of this scaling is in ref. 32 (not opened), but the 2D case is not shown. The reduced-charge argument ("residual charge on the order of 1/√N_coh", SI 7.2) is a heuristic from the 1D case. Further, the rule that the cluster-as-point-dipole step (R = R′) holds only when z is much larger than the cluster size is the condition that regime (2) requires, but the numerical calculation does not check it.

**Literature.** C-002 (opened): its coherence scaling, k = N_A,coh N_D,coh k_inc, is derived "for far-field transfer", where "the donor-acceptor coupling can be taken independent of the molecular index"; it does not treat near-field coupling to a plane. Ref. 49 and 32 not opened [C-005, C-004].

**Alternatives.** Different near-field behaviour (e.g. non-dipolar terms, disorder-limited coherence) is not excluded.

**Standard practice.** Show the derivation or a numerical summation of the near-field couplings for a finite coherent domain (P-27).

**Strongest reading.** Two limits are derived. The intermediate regimes and the turnover are conjectures.

**Severity re-rated in Phase 7 (Major to Minor).** The authors' reply is that the claim is hedged in the paper itself ("a possible turnover", p. 11; "can exhibit a turnover", p. 12), that regime (4) is argued from the reduced terminal charge (p. 11, SI 7.2, Eq. 5, recomputed in E-01), and that the quantitative result (regime 2) is stated to ignore the coherence reduction and to be an upper estimate (p. 12). That reply is sound for the severity: no experimental conclusion and no number in the paper uses regimes (3) and (4), and the z^-4 law and the 91% rest on regime (2) (E-02, D-06). What it leaves open, whether regime (2) applies at z = 3.9 nm, is carried by D-06 (Major, headline). What remains here is a derivation the paper does not show for a hedged result, which is a caveat; every conclusion stands as written. The verdict stays Partially Supported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11-12, SI 7.2-7.3; C-002
- **Would settle it:** a numerical lattice summation of the dipole couplings of an in-plane dipole sheet, with finite-coherence domains, giving the rate against z for several N_coh.
- **Summary:** Two limits are derived; the hedged intermediate regimes and the turnover are asserted, not derived.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04
- Registry changes made in this phase: none
- Phase 7: E-04 severity lowered from Major to Minor (see its block).
