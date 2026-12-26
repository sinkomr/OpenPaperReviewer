# Phase 3: Group A: Formulation and small-stretch analysis

### A-01: Peak force as crack onset

**Claim (verbatim).** "the critical stretch 𝜆! at the onset of crack propagation, defined by the peak in nominal stress in the notched sample response." (p. 3, after Eq. (3))

**Internal evidence.** The paper defines λc at the peak. It shows no video, crack-length record or other marker of onset. In Fig. 1 the Ecoflex peaks are broad (about 9.5 to 10.7 mm between traces and across the flat top), so onset could precede the peak.

**Literature.** The Rivlin-Thomas criterion concerns the energy at which tearing proceeds [C-006, abstract only].

**Alternatives.** Slow crack growth or notch blunting before the peak would give an onset stretch below λc.

**Standard practice.** Onset is usually confirmed by observing the notch (P-12).

**Strongest reading.** λc is a reproducible, peak-defined critical stretch. All five methods share it, so the comparisons between methods are unaffected; the absolute toughness is that at peak load.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Fig. 1
- **Would settle it:** Synchronised video of the notch tip against the force record.
- **Summary:** The force peak is a definition; no imaging shows it coincides with crack onset.

### A-02: Notched and pristine stress overlap

**Claim (verbatim).** "the notched and pristine stress responses closely overlap over most of the critical extension but depart near fracture." (Abstract)

**Internal evidence.** Figs. 1 and S1 show it for all three materials. Read at the peak, S'c/Sc is about 0.83 (Ecoflex, 101/121 kPa), 0.92 (Mold Star, 690/750) and 0.90 (PDMS, 224/250), each ±0.02.

**Literature.** No outside source is needed.

**Alternatives.** Plotting against the same displacement with the same H could hide nothing here: the overlap is between measured curves.

**Standard practice.** One curve per condition is shown, with no replicate spread (P-11).

**Strongest reading.** As written, for these three silicones, this geometry and rate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; paper: Fig. S1
- **Summary:** The plotted curves coincide at small extension and separate toward the peak.

### A-03: Stress-based toughness formula

**Check.** With x = λc^α: ψ/(Sλ) = (1/α)(x + 1/x - 2)/(x - 1/x) = (1/α)(x - 1)/(x + 1), which gives Eq. (12) and, with S'c for Sc, Eq. (13). The substitution S'c ≈ Sc is an assumption judged under C-02 and A-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (9)-(13)
- **Summary:** The elimination of μ between Eqs. (10) and (11) is correct.

### A-04: Order at which alpha enters the stress

**Check.** ψ = (2μ/α²)(2 cosh(αε) - 2) = 2με² + μα²ε⁴/6 + O(ε⁶), with ε = ln λ. S = (1/λ) dψ/dε = (4με + (2/3)μα²ε³)/λ. Both agree with Eqs. (16)-(17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (16)-(17)
- **Summary:** Re-deriving the series gives the same terms.

### A-05: Limited impact of alpha on toughness

**Claim (verbatim).** "since 𝛼 first affects the strain-energy density at fourth order in ln 𝜆, uncertainty in this parameter may have a comparatively limited impact on toughness estimation" (p. 6)

**Internal evidence.** The leading term of ψ is second order and that of S first order, so 'fourth' against 'third' order is not the relevant comparison. The relative corrections are α²ε²/12 for ψ and α²ε²/6 for S. For α = 2.5 and λ = 1.35 (ε = 0.300): 4.7 % and 9.4 %.

**Literature.** No outside source is needed.

**Alternatives.** None.

**Standard practice.** Not applicable (P-15).

**Strongest reading.** At fixed μ and small stretch the α term changes ψ by about half the fraction by which it changes S, a few per cent at λ = 1.35 for α near 2 to 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (16)-(17)
- **Would settle it:** A one-line statement of the relative correction α²(ln λc)²/12 in place of the order argument.
- **Summary:** Relative to the leading term, alpha enters both energy and stress at second order; energy is only half as sensitive.

### A-06: Alpha hard to identify at small stretch

**Check.** At λ = 1.175 (ε = 0.161) and α = 2.5 the relative α term in S is α²ε²/6 = 2.7 %, comparable with the visible mismatch between curves in Fig. S1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (17)
- **Summary:** At the PDMS fit limit the alpha term is only a few per cent of the stress.

### A-07: Log-log slope needs large stretch

**Check.** Eq. (14) drops λ^(-α-1) against λ^(α-1), a relative term λ^(-2α): about 0.25 at λ = 1.35, α = 2.3, and below 0.01 at λ = 3.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (10); paper: Eq. (14)
- **Summary:** The second Ogden term is negligible only when lambda to the alpha is large.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-05
- Registry changes made in this phase: none
