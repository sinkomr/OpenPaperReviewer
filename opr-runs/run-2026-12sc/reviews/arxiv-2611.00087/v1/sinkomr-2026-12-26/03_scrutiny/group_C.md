# Phase 3: Group C, Loss model and simulation

### C-01: Geometric limit of hybrid Q

**Check.** With Table II: (1/237+1/327+1/1355)/(1/237+1/1355) = 1.62. Eq. 9 as printed omits the tabs and gives 1.72.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** Recomputed 1.62 from Table II with tabs included.

### C-02: Copper and aluminium anomalous resistance

**Check.** Eq. 11 with the stated vF and n, and R = µ0 ω δ/2, gives 3.37 mΩ (Cu) and 4.11 mΩ (Al, 2.5% above the print).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 11-13
- **Summary:** Recomputed 3.37 and 4.11 mΩ from Eq. 11 and the stated parameters.

### C-03: Extrapolated 6061 resistance

**Claim (verbatim).** "the resistance of the 6061 aluminum can be extrapolated to be R6061Al (5.2 GHz) = 16.8 ± 0.3 mΩ" (Sec. IV A, p. 7)

**Internal evidence.** The text says it follows "the same frequency relation as Equation 10", R = sqrt(µω/2σ). 10.3 × sqrt(5.2/2.5) = 14.85 mΩ. 10.3 × (5.2/2.5)^(2/3) = 16.78 mΩ, the printed number. 10.3 mΩ at 2.5 GHz corresponds to ρ = R²/(πνµ0) = 1.1e-8 Ω·m, a short-mean-free-path alloy in which the classical law should apply (estimate, mean free path about 40 nm against a 1 µm skin depth, from a recalled ρl for Al). Propagated into the paper’s own method (D-07), 14.85 mΩ gives Rrod = 5.4 mΩ instead of 2.68 mΩ.

**Literature.** The published ref. 61 [C-001] tabulates 12.2 µΩ (G = 342 Ω). It prints no 10.3 mΩ in its main text, but its Fig. 3b shows 1/Q ≈ 3e-5 above Tc, about 10 mΩ, so the input value holds (read from the figure).

**Alternatives.** Reply from p. 7: Eq. 10 also reads R = µωδ/2, which with the anomalous δ of Eq. 13 gives ν^2/3. That needs an anomalous-regime alloy, but 10.3 mΩ is about four times pure Al’s anomalous value at 2.5 GHz (2.5 mΩ), and the Al transition independently gives about 11 mΩ at 5.27 GHz with the tabulated G (16.8 needs G 1.5 times higher).

**Standard practice.** P-7, P-11.

**Strongest reading.** At most about 14.9 mΩ (classical scaling); the paper’s own data give about 11 mΩ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table V, Table II, Eq. 10 and p. 7; C-001
- **Would settle it:** An in-situ 6061 value at 5.2 GHz (see D-07), or the scaling recomputed.
- **Summary:** The paper’s aluminium transition implies about 11 mΩ; 16.8 uses anomalous-regime ν^2/3 scaling on an alloy that should scale classically, and it sets the headline rod resistance.

### C-04: Niobium normal-state resistance

**Claim (verbatim).** "which would correspond to a surface resistance of RNb, Norm (5.2 GHz) ≈ 81 mΩ." (Sec. IV A, p. 7)

**Internal evidence.** R = sqrt(πνµ0ρ) = sqrt(π × 5.2e9 × 4πe-7 × 1.6e-7) = 57.3 mΩ. 81 mΩ is sqrt(µωρ), missing the factor 1/2 under the root.

**Literature.** Ref. 64 was not opened; the resistivity is taken as printed.

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** 57 mΩ for that resistivity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 10
- **Would settle it:** Correct the value and the "24 times copper" figure (F-04).
- **Summary:** Eq. 10 with ρ = 1.6e-7 Ω·m gives 57 mΩ; 81 is √2 too high.

### C-05: Nb3Sn normal-state resistance

**Claim (verbatim).** "giving a surface resistance RNb3 Sn, Norm (5.2 GHz) = 46.7 mΩ, which is nearly 14 times that of copper" (Sec. IV A, p. 7)

**Internal evidence.** 94.6 × sqrt(5.2/15) = 55.7 mΩ; 94.6 × (5.2/15)^(2/3) = 46.7 mΩ.

**Literature.** Alimenti et al. [C-002] give Rn = 94.6 mΩ at 15 GHz and derive ρn = 14.8 µΩ·cm from the normal (classical) skin effect.

**Alternatives.** Eq. 10 with an anomalous δ would give ν^2/3, but the source derives its value in the normal (classical) regime.

**Standard practice.** P-6.

**Strongest reading.** About 56 mΩ for that sample.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 10; C-002
- **Would settle it:** Recompute Table III with the classical scaling.
- **Summary:** Classical scaling, which the source’s data obey, takes 94.6 mΩ at 15 GHz to 55.7 mΩ, not 46.7 (the ν^2/3 law).

### C-06: BCS resistance expression

**Claim (verbatim).** "RBCS ∝ λ 3 lω 2 e−1.76Tc /T" (Sec. IV B, Eq. 15, p. 8)

**Internal evidence.** Eq. 15 is not used in any number.

**Literature.** The preprint of ref. 61 [C-001] writes the BCS term as exp(-Δ/kBT)/T.

**Alternatives.** An intentional leading-exponential form.

**Standard practice.** None.

**Strongest reading.** The exponential dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Add the 1/T factor.
- **Summary:** The usual 1/T prefactor is missing; the cited empty-cavity paper uses exp(-Δ/kT)/T.

### C-07: Nb3Sn depinning frequency

**Claim (verbatim).** "For Nb3 Sn, Bc2 ≈ 30 T, and the de-pinning frequency ω p ≈ 6.5 GHz66" (Sec. IV B, p. 8)

**Internal evidence.** Used qualitatively.

**Literature.** Keckert et al. [C-003] is a critical-field study and states no depinning frequency. Alimenti et al. [C-002] report νp saturating near 6.5 GHz at low field in a bulk polycrystal.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** νp ≈ 6.5 GHz for bulk Nb3Sn (ref. 65); a film may differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Cite ref. 65 for the depinning frequency.
- **Summary:** 6.5 GHz appears in Alimenti et al. (ref. 65), not in the cited Keckert et al. (ref. 66).

### C-08: Niobium Bc2 and depinning frequency

**Claim (verbatim).** "For pure niobium, Bc2 ≈ 0.3 T, and ν p ≈ 673 MHz67–69" (Sec. IV B, p. 8)

**Internal evidence.** Table VI and p. 15 use Bc2 = 0.4 T.

**Literature.** Aull and Knobloch [C-007] find 673 MHz for RRR 110 niobium and scale it as 1/RRR. Refs. 68-69 were not opened.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** Niobium depinning is far below 5 GHz for typical purity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007; paper: Table VI, Sec. VI
- **Would settle it:** State the RRR assumed and one Bc2.
- **Summary:** 673 MHz is for RRR 110 niobium only, and Bc2 is 0.3 T here but 0.4 T in Table VI and the conclusion.

### C-09: Geometric-factor uncertainties

**Claim (verbatim).** "The error in the geometric factor was estimated by performing a parametric sweep over the possible variations in the tuning rod and cavity dimensions according to the machine tolerances" (Sec. IV C, p. 8, Table II)

**Internal evidence.** G (Eq. 8) is invariant under uniform scaling of the whole structure. Scaling rod and cavity separately by 0.1% moves the gap by about 25 to 50 µm (radii 25.4 and 46 mm, Fig. 2), against a gap of millimetres at 140 degrees; G should move by of order 1% or less (estimate). Table II quotes 237±42 (18%), 327±58 (18%), 1355±339 (25%).

**Literature.** Braine et al. [C-006], ref. 27, varied cavity dimensions by the same ±0.005 in tolerance and report geometric-factor errors of at most 5%.

**Alternatives.** Mesh or mode-identification noise between runs; rod position error (not part of the stated sweep).

**Standard practice.** P-10: convergence test and the swept values.

**Strongest reading.** G values with an uncertainty of unknown origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 8, Table II, Fig. 2; C-006
- **Would settle it:** The nine-or-more simulated G values per mode, with a mesh-convergence test.
- **Summary:** A ±0.1% rescaling cannot move G by the quoted 18-27%, so Table II and III errors do not follow from the stated procedure.

### C-10: Tab-dominated superconducting Q

**Check.** 3.38e-3/1355 = 2.49e-6 against a total 2.55e-6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables II, III
- **Summary:** Recomputed: the tab term is 98% of 1/Q in the all-superconducting estimate.

### C-11: Tolerance to coating resistance

**Claim (verbatim).** "even if the coating had a resistance 10 times that of the superconducting aluminum, this would only reduce the Q by 55%" (Sec. IV C, p. 9)

**Internal evidence.** Base: 12.2e-6/237 + 3.38e-3/1355 = 2.546e-6 (Q = 3.93e5). Add 122e-6/327 = 3.73e-7: Q = 3.43e5, 13% lower. A 55% drop needs roughly 80 times the aluminium value.

**Literature.** Not needed.

**Alternatives.** A different "10 times" (for example of copper) gives a far larger drop, not 55%.

**Standard practice.** P-6.

**Strongest reading.** The estimate is insensitive to coating resistance at this level.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables II, III; p. 7
- **Would settle it:** Recompute.
- **Summary:** The paper's own numbers give a 13% reduction, not 55%.

### C-12: Doubled copper resistance

**Check.** 12.2e-6/237 + 6.76e-3/1355 gives Q = 1.98e5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables II, III
- **Summary:** Recomputed about 1.98e5.

### C-13: Rod-only state predicted below all-copper

**Check.** The ordering holds. Table III’s all-copper entry (39,000) does not follow from Table II and 3.38 mΩ, which give 36,900; the other entries reproduce.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables II, III
- **Summary:** 13,600 against about 37,000; the tabulated all-copper 39,000 recomputes to 36,900.

### C-14: No multi-mode decomposition

**Claim (verbatim).** "it was realized no combination of modes met this condition, and therefore a multi-mode decomposition was not possible" (Sec. IV C, p. 9)

**Internal evidence.** All ten three-mode determinants from Table II are non-zero; column-normalised condition numbers run from 43 to 219. With the quoted 18% G errors, inversion is useless in practice.

**Literature.** Braine et al. [C-006] state the criterion as a non-zero determinant compared with its error.

**Alternatives.** None.

**Standard practice.** P-10. A state-difference analysis (D-07) avoids the inversion.

**Strongest reading.** Decomposition with these modes would have errors too large to use.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; C-006
- **Would settle it:** Propagate the G errors through the inversion and report the resulting resistance errors.
- **Summary:** The three-surface matrices are ill-conditioned (condition numbers about 40 to 220), not singular; decomposition is imprecise, not undefined.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-09
- Registry changes made in this phase: none
