# Group F: Simulations

### F-01: Model reproduces pump effect

**Check.** Fig. 4B shows enhancement below and suppression above about order 11. The spectra are noisy continua, as the SI explains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A,B
- **Summary:** The simulated spectra show this crossover near the gap.

### F-02: Channel confirmation by spectrogram and carriers

**Check.** The spectrogram chirp matches recombination. SI Sec. 13 F states intraband motion "cannot be directly resolved" by carrier number, so that half is inference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S22, S23
- **Would settle it:** A current decomposition into hopping and pair-creation terms.
- **Summary:** Recombination assignment is shown; hopping is inferred, as the SI says it cannot be resolved directly.

### F-03: Threshold in the model

**Claim (verbatim).** "this threshold A0c coincides with a sharp kink in the pump-injected energy (Fig. 4C), signaling a nonthermal departure from the linear response regime" (Sec. V; Fig. 4C-E)

**Internal evidence.** Delta E rises then flattens near 16-17 th: the pump stops depositing energy. Divided by the 3.1 eV photon that is 16.5*0.35/3.1 = 1.9 photons on 12 sites, 0.16 per site, about 4.6 times the experimental 0.033 per Cu at F* (which is a surface value).

**Literature.** No support for a finite-size-independent threshold was opened.

**Alternatives.** Resonant absorption saturation of a discrete small-cluster spectrum. Size tests (S19) have no pump.

**Standard practice.** L = 14, 16 for the pumped quantities (P-14).

**Strongest reading.** In this cluster, yields and injected energy change character at A0c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4C-E, S19
- **Would settle it:** Repeat Fig. 4C-E at L = 14 and 16 and report A0c as a doublon density.
- **Summary:** The kink is real in the calculation but is a saturation of absorbed energy in a 12-site cluster, untested for size dependence.

### F-04: Parabolic upper band

**Check.** Fig. S25B shows a progressive change between A0 = 0.09 and 0.13 to a band with minimum at k = 0. It is a result for this cluster at high doping; the size dependence is not shown (F-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4H, S25
- **Summary:** The calculated spectral function changes as described.

### F-05: Finite-size convergence

**Check.** Fig. S19 (A = 2, 0.45 th, no pump) supports convergence of the drive-only current. Pumped yields, injected energy and spectral functions are not compared.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S19
- **Would settle it:** Size comparison of the pumped observables.
- **Summary:** Only unpumped current and spectra at one drive are compared.

### F-06: Trend agreement with experiment

**Claim (verbatim).** "While the exact functional form of the fluence dependence in our one-dimensional model differs slightly from the two-dimensional lattice of La2 CuO4 due to differing band dispersions and dimensions (Supplemental Material Sec. 13 A [18]), the qualitative trend remains consistent." (Sec. V)

**Internal evidence.** Model HH3 gains 50-150 and then falls by one to two decades; experiment gains 1.7-4 and falls at most about 30 percent. HH7 in the model drops below 1 at low A0.

**Literature.** Not applicable.

**Alternatives.** Dephasing is absent from the model and present in the material.

**Standard practice.** Compare at matched density (P-14).

**Strongest reading.** Non-monotonic fluence dependence can arise in a small Hubbard cluster.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3B, 4D, 4E
- **Would settle it:** Plot model and data against doublon density with dephasing included.
- **Summary:** Both rise then turn over, but magnitudes differ by orders and no fluence or density mapping is given.

### F-07: 1D to 2D transfer

**Claim (verbatim).** "neither of which is specific to dimensionality or to the precise microscopic dressing of the equilibrium Hubbard manifolds (the holon–spinon kinematic continuum in 1D, the AFM spin polaron in 2D), so the picture carries over from 1D to 2D unchanged." (SI Sec. 13 I)

**Internal evidence.** A counting argument for neighbour hopping.

**Literature.** The passage cites no two-dimensional calculation. It argues that the 2D crossover is broader and reads Fig. 3B as consistent with that.

**Alternatives.** Long-range antiferromagnetic order and spin polarons in 2D can change the outcome.

**Standard practice.** A 2D cluster or nonequilibrium DMFT calculation (P-6).

**Strongest reading.** A plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 13 I
- **Would settle it:** A pumped 2D calculation showing the same reorganization.
- **Summary:** No two-dimensional calculation or measurement tests the transfer.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03, F-04, F-07
- Registry changes made in this phase: none
