# Phase 3: Group C, Statistics and random-matrix description

### C-01: Ensemble by field

**Check.** Established in [11] [C-001]. The deposited Fig. 2 data have 21 field rows of 98 gate points; adjacent rows correlate at r ≈ 0.6 and adjacent gate points at r ≈ 0.8, so the independent sample is far smaller than 2058 [C-010]. The paper gives neither number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; C-001
- **Summary:** Field sweeps sample different patterns; the effective number is not stated.

### C-02: Log-linear histograms

**Claim (verbatim).** "we find that the distributions of Peh appear linear on a logarithmic scale, both on the electron and the hole sides. This observation holds for several ranges of magnetic field" (p. 4; Fig. 3a)

**Internal evidence.** A stretched-exponential fit to the deposited ν = 2 data beyond |Peh| = 0.003 gives exponents between 0.90 and 1.09 (1 is a pure exponential) for both sides and all five field ranges [C-010].

**Literature.** A two-sided exponential conductance distribution was derived for a lossy ν = 1 critical system in [41] [C-002].

**Alternatives.** A Gaussian or uniform distribution would give a very different exponent.

**Standard practice.** Fit windows and uncertainties are not stated (P-5); the authors' script fits counts above 7% of the peak, about one decade. (P-5, P-10)

**Strongest reading.** Exponential tails over about one to two decades.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-010
- **Summary:** Tails are close to exponential on both sides in all five field ranges.

### C-03: Exponential probabilities

**Claim (verbatim).** "We demonstrate that the distribution of the reflection probabilities is exponential" (Abstract)

**Internal evidence.** Only the difference Peh = Pe − Ph is measured, not Pe and Ph. Its tails are exponential (C-02). Under Eq. (4) three estimates of αh/αe should agree (tail slopes, ratio of side means, ratio of counts); they agree only roughly (C-08).

**Literature.** The same functional form was predicted for strong vortex absorption in [41], Eq. (23) [C-002], which the paper cites for another point. [11] described spin-unresolved histograms as roughly triangular [C-001].

**Alternatives.** Exponential Pe and Ph are one way to produce a two-sided exponential difference; the data do not determine Pe and Ph separately.

**Standard practice.** Comparison with other shapes and the earlier report (P-10). (P-10)

**Strongest reading.** The measured Peh distribution has exponential tails, consistent with exponential Pe and Ph.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-010; C-002
- **Summary:** The difference Peh has exponential tails, which is what the individual-probability model predicts.

### C-04: RMT element law

**Check.** For a Haar-random unitary matrix |Sij|² is Beta(1, N−1), which tends to an exponential of mean 1/N (textbook result, checked here by derivation; [35]–[37] not opened).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (2)
- **Summary:** For a complex element of a large random unitary matrix the squared modulus is exponential.

### C-05: Element distribution in supplement

**Check.** Eq. (S10), P(|S|) = (2/√(πα)) exp(−|S|²/α) with α = 2/N, is the half-normal law of a real element (variance 1/N). Changing variable to y = |S|² gives P(y) ∝ y^(−1/2) exp(−y/α), not Eq. (2). For complex unitary elements P(|S|) = 2N|S| exp(−N|S|²), which does give Eq. (2) with α = 1/N. The main-text result stands for complex elements. A real-element law would suit a class D ensemble written in a Majorana basis, which the text discusses just before, but the sentence names CUE.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (S10); paper: Eq. (2)
- **Would settle it:** Replace Eq. (S10) with the complex-element law and state which basis the class D elements are complex in.
- **Summary:** Eq. (S10) is the law of a real Gaussian element and does not give the exponential of Eq. (2).

### C-06: Convolution

**Check.** Recomputed: for x > 0, ∫ (1/αe αh) e^(−(x+h)/αe) e^(−h/αh) dh = e^(−x/αe)/(αe+αh); the negative side follows by symmetry. Total weight is 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (3)-(4)
- **Summary:** The convolution of two independent exponentials gives Eq. (4), normalized.

### C-07: Hole side

**Check.** Within Eq. (4) αh = ⟨Ph⟩, and the hole tail is steeper in every field range. "Rare" means about half the electron scale here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Eq. (4)
- **Summary:** Within the model the narrower hole side means a smaller mean hole probability.

### C-08: Ratio αh/αe

**Claim (verbatim).** "This ratio remains close to 0.5 and is nearly independent of magnetic field." (p. 5; Fig. 3a inset)

**Internal evidence.** The authors' fit reproduces 0.46, 0.45, 0.49, 0.48, 0.44, each with a 95% interval of about ±0.08 to ±0.1 (resampling field rows) [C-010]. Changing the fit threshold gives 0.37–0.56. Under Eq. (4) the ratio of side means and the ratio of negative to positive counts estimate the same quantity: they give 0.42, 0.50, 0.60, 0.52, 0.37 and 0.31, 0.46, 0.53, 0.42, 0.40.

**Literature.** No cited work fixes this ratio.

**Alternatives.** Noise and small offsets move weight across zero and change the count ratio more than the tail slopes.

**Standard practice.** Uncertainties and fit windows (P-2, P-5). (P-2, P-5)

**Strongest reading.** The ratio is roughly 0.3–0.6, with no monotonic field trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a inset; C-010
- **Would settle it:** Report the ratio with intervals from more than one estimator.
- **Summary:** The fit gives 0.44–0.49, but other estimators give 0.31–0.60 and vary with field.

### C-09: Caption direction

**Check.** The text says "the distribution becomes narrower at higher field" (p. 4), and in Eqs. (3)–(4) α is the scale (mean), not a rate. Fitted αe is 0.0202, 0.0155, 0.0165, 0.0135, 0.0117 and αh 0.0093 → 0.0051 [C-010]. The caption would be right for 1/α.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: p. 4; C-010
- **Would settle it:** Correct "grow" to "decrease".
- **Summary:** Both scales shrink with field: αe falls from 0.020 to 0.012.

### C-10: Origin of spin flips

**Claim (verbatim).** "This observation suggests that the spin-flips are determined by local material properties, likely the spin-orbit coupling associated with the heavy metals forming the superconductor." (p. 5)

**Internal evidence.** The only evidence is the weak field dependence of αh/αe (C-08). No second superconductor, interface treatment or device is compared.

**Literature.** Spin–orbit coupling in NbN was invoked for the same effect in [8] [C-003], by a similar plausibility argument.

**Alternatives.** Interfacial spin–orbit coupling, magnetic disorder, vortex-core states or filter leakage could all give a field-insensitive ratio.

**Standard practice.** A control with a light-element superconductor (P-3). (P-3)

**Strongest reading.** Spin–orbit coupling in MoRe is a plausible hypothesis, worded as one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Compare with a superconductor of much weaker spin–orbit coupling on the same kind of device.
- **Summary:** A roughly constant ratio over 1.5–2.5 T does not identify the source of the spin flips.

### C-11: Interface alternative

**Claim (verbatim).** "if this were the case, the ratio αh /αe would decrease as the electron wavefunction is pushed closer to the interface at higher magnetic field, which is not the case experimentally." (p. 5)

**Internal evidence.** The expected trend is asserted. More weight near the interface would ordinarily increase, not decrease, the effect of an interfacial coupling, and the text gives no reason for the opposite. From 1.5 to 2.5 T the magnetic length changes only by √(2.5/1.5) = 1.29, from 21 to 16 nm.

**Literature.** No source cited.

**Alternatives.** The stated alternative itself.

**Standard practice.** A model estimate of the ratio versus field. (P-4)

**Strongest reading.** Interfacial spin–orbit coupling is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** A simulation with spin–orbit coupling only at the interface, swept in field.
- **Summary:** No calculation or source gives the sign or size of the expected field dependence.

### C-12: RMT account

**Check.** With strong loss, distinct elements of a large random matrix are nearly independent and exponential. The unequal scales for spin-conserving and spin-flip elements are an added assumption fitted to data (Supplement 0.7), and the correlation is small but not zero (D-11). The account is consistent with, not a unique explanation of, the data; see also [41] [C-002].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2)-(4); C-010
- **Summary:** A large random S-matrix gives independent, exponentially distributed elements, as observed to good approximation.

## Group C summary

- Verdicts: 7 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: C-02, C-03, C-04, C-08
- Registry changes made in this phase: none
