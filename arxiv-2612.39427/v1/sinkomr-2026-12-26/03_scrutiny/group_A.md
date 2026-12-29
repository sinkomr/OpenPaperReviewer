# Group A: Method

### A-01: formulas are approximate and disagree near abrupt changes

**Check.** Established background: the formulas' amplitude-dependent errors are reported in [C-006] and ill-posed force laws in [C-002]; the paper's own Fig. 2 shows the disagreement at kinks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with the cited literature and the paper's synthetic tests.

### A-02: fixed point independent of the method

**Claim (verbatim).** "Its fixed point F* satisfies G(F*) = Δft whatever ℳ is; ℳ only sets the speed" (p. 2)

**Internal evidence.** At a fixed point M[G(F*)] = M[Δft]. This gives G(F*) = Δft only if M is injective, and F* is the same for every M only if G has one preimage. SI Note 4.2 states the first condition ("wherever ℳ is injective") and says components G does not see are inherited from F0 and M, so the three techniques "could in principle differ there". The main text omits both conditions.

**Literature.** Loss of information in the forward map for some force laws and amplitudes is the subject of [C-002].

**Alternatives.** Not applicable.

**Standard practice.** State the conditions with the statement (P-9).

**Strongest reading.** If the loop converges, M is injective and G determines F on the grid, the limit does not depend on M.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; SI Note 4.2
- **Would settle it:** state injectivity, uniqueness and convergence as conditions where the claim is made.
- **Summary:** Holds under conditions the SI states and the main text leaves out.

### A-03: cost against Gauss-Newton

**Claim (verbatim).** "on noise-free data the loop needs four oscillator runs, whereas a Gauss-Newton fit that learns the response of Δf to every force value needs 133 runs before its first step" (p. 6)

**Internal evidence.** SI Note 7: the baseline builds its Jacobian by forward differences on 132 nodes; its first step already reaches 5.4 mHz and 0.52 pN. The numbers are as stated.

**Literature.** Recursive fitting [C-011, not opened] is described in the paper and in [C-001] as needing a good initial guess and much computing.

**Alternatives.** A first-order Jacobian is available analytically (it is the matrix-method kernel, Eq. (SE8)) and needs no model runs; a Gauss-Newton fit using it was not compared.

**Standard practice.** Compare with the strongest cheap baseline.

**Strongest reading.** The loop is far cheaper than a Gauss-Newton fit with a finite-difference Jacobian.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Note 7
- **Would settle it:** the same comparison with a Gauss-Newton or Broyden baseline initialised from the first-order Jacobian.
- **Summary:** The 133-run figure belongs to a baseline that ignores an analytic Jacobian.

### A-04: product integration needed

**Claim (verbatim).** "ℳ is discretized by product integration, without which SJ stalls" (p. 2)

**Internal evidence.** SI Fig. 14: with the classic discretization and plain iteration the residual crawls to 7.6 mHz in 30 iterations; with product integration it reaches µHz. The classic form was not run with Anderson mixing, the loop's default.

**Literature.** No outside source is needed.

**Alternatives.** Anderson mixing might remove the stall; not shown.

**Standard practice.** Ablate one component at a time under the default settings (P-16).

**Strongest reading.** Without mixing, the classic discretization converges very slowly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Note 6, Fig. 14
- **Would settle it:** the classic discretization run with Anderson mixing.
- **Summary:** The stall is shown only with mixing switched off.

### A-05: correction on the piezo axis stalls

**Check.** Fig. 2b and SI Note 4.6 show the stall at 309 Hz for the soft cantilever against 0.63 Hz on d(z).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 2b.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
