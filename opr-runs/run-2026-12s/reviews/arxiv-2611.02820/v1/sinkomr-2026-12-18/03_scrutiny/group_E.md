# Group E: Vacancy-correlation model set-up

### E-01: A = 1 and logB = 0.25 for Co[Cr]$_{2/3}$, borrowed from Co[Co]$_{2/3}$

**Claim (verbatim).** "The A and logB values assigned to Co[Co]2/3 in Ref. 27 (1 and 0.25 respectively) were therefore assumed to reflect potential parameter values for Co[Cr]2/3 ." (Sec. 3.3.2, p. 7)

**Internal evidence.** The paper states that Co[Cr]$_{2/3}$ has no single-crystal diffuse-scattering data, argues that PBAs with a common P cation have similar A (0.75–1 for Mn-based ones) and states that logB "is more challenging to determine", since two Mn[Mn]$_{2/3}$ samples gave logB = 0.1 and 0.4. The choice is therefore an openly stated assumption: A has some support from the Mn series; logB has none specific to this compound. The (100) feature in the paper's own NPD data could have been used to constrain the correlation (A-05) but was not. The spread of logB quoted (0.1–0.4) is not scanned in the magnetic simulations (F-10).

**Literature.** Ref. 27's abstract supports the existence of a simple local-rule model and of different vacancy polymorphs [C-003]. In the arXiv preprint (v1, read in Phase 7) the Co[Co] marker lies at J′ ≈ 1.0, log T′ ≈ 0.25 in Fig. 3a (reading from a 130 dpi render, ± 0.05), consistent with the paper's A = 1 and logB = 0.25; the markers carrying log T′ ≈ 0.1 and ≈ 0.4 appear there to belong to two Mn[Co] samples rather than to two Mn[Mn] samples as the paper states (a reading of marker colours in a preprint version; the published version was not opened; no verdict rests on it).

**Alternatives.** Other (A, logB) combinations for this sample, including much stronger correlation.

**Standard practice.** Either constrain the parameters from the sample's diffuse scattering or span the plausible range (P-30).

**Strongest reading.** (1, 0.25) is a plausible but unconstrained choice; it is called "potential" by the authors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3.2 p. 7; C-003
- **Would settle it:** simulate the powder pattern near (100) for a grid of A and logB and compare it with Fig. 3c.
- **Summary:** An openly stated assumption with some support for A and none specific for logB.

### E-02: Equilibration after 360 × N$_P$ moves

**Claim (verbatim).** "The final configuration was recorded after a total of 360 × number of P sites moves, which was determined to be sufficient to reach equilibrium." (Sec. 2.5.1, p. 3)

**Check.** The paper gives no energy-versus-sweeps trace, no repeated chain from a different start and no comparison with the diffuse scattering of Ref. 27 that the authors say the parameters were chosen to allow (p. 3). A swap (Kawasaki) dynamics at fixed composition can equilibrate slowly at low effective temperature; 360 sweeps is a modest number for the strongest correlations in the A, B range studied, but the results (Figs. 6, 7) are near-random-like and I cannot say that equilibrium was not reached. The statement is asserted and not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5.1 p. 3 (no convergence data shown)
- **Would settle it:** energy and nearest-vacancy-pair fraction versus number of sweeps from random and from ordered starts, for the largest B.
- **Summary:** Equilibration is asserted without any convergence data.

### E-03: Second-neighbour couplings are neglected

**Check.** A standard simplification, supported by the through-bond distances (first-neighbour P–R separation a/2 = 5.25 Å; the next P–R separation is (√3/2)a = 9.09 Å, computed from a = 10.4922 Å), and by the framing of Ref. 41's Heisenberg treatment [C-011]. It limits the model's reach but the model is not used to estimate absolute quantities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Nearest-neighbour exchange is a standard approximation for PBAs.

### E-04: S = 3/2 for both Co$^{II}$ and Cr$^{III}$

**Check.** Co$^{II}$ (high-spin d$^7$, octahedral) and Cr$^{III}$ (d$^3$) both have S = 3/2, as the paper states; the refined moments (2.70 and 3.13 μ$_B$) are consistent with that magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both ions are S = 3/2; the refined moments agree.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-05, F-07, F-10)
- Registry changes made in this phase: none
