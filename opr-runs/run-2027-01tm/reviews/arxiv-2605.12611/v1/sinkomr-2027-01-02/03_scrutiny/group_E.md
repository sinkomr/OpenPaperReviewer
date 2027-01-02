# Phase 3: Group E, Figures of merit and comparison

### E-01: Quality factor

**Claim (verbatim).** "is characterized by a competitive quality factor (Qmax ≈ 2.8)" (Abstract)

**Internal evidence.** Reviewer: Q = 2.81 at 0.780 eV from Table 1. Q depends only on εab and falls monotonically with energy across the near-infrared (3.8 at 0.5 eV), so 'Qmax' is wherever Re εc crosses zero. With the lower edge at 0.95 eV (95 % band, D-01), Q from Table 1 is about 1.7. 'Competitive' compares with literature values of very different provenance; in Fig. 4C WSe2 is near 23.

**Literature.** Fig. 4 data sources were not re-extracted.

**Alternatives.** Edge shift with another εc solution.

**Standard practice.** Uncertainty on Q and the edge (P-3, P-4).

**Strongest reading.** εab gives Q near 2.8 at 0.78 eV, and 1.5–2 near 0.95–1.0 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Table 1, Fig. 3A, Eq. (3)
- **Would settle it:** Q(E) with uncertainty over a window whose edges are fixed by data.
- **Summary:** Reproduces, but it is the value at the window edge set by a weakly determined εc zero, with no uncertainty.

### E-02: Anisotropy parameter

**Claim (verbatim).** "and a very large anisotropy parameter (|R| ≈ 231) at 0.78 eV." (Abstract; Fig. 4D)

**Internal evidence.** 0.78 eV is where Table 1 has Re εc = 0. From Table 1: |R| = 97 at 0.770 eV, 1.6×10³ at 0.780, 158 at 0.785, 41 at 0.800 eV. The 95 % band of Re εc at 0.78 eV runs from about −3 to +1, which includes zero (|R| unbounded) and gives |R| ≈ 8 at the lower end.

**Literature.** None needed.

**Alternatives.** Any material with a component crossing zero gives an arbitrarily large R.

**Standard practice.** Uncertainty propagation (P-4, P-13).

**Strongest reading.** εab is about −25 and εc is near zero at 0.78 eV in the fit.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Table 1, Eq. for R (p. 6), Fig. 3A
- **Would settle it:** Replace by a measure that stays finite at the crossing, with uncertainty, such as the tensor components themselves.
- **Summary:** |R| divides by Re εc at its zero crossing, so it takes any large value and is not a material property.

### E-03: DFT quality factor

**Check.** Reading Fig. 2D,E near 0.94 eV: Re εab ≈ −5.5, Im εab ≈ 15, Q ≈ 0.37 ± 0.05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the plotted DFT curves.

### E-04: Competitive Q at visible energies

**Claim (verbatim).** "the experimentally extracted response of PbTaSe2 maintains competitive Qmax values at visible energies" (Results, p. 6)

**Internal evidence.** From Table 1, Q = 0.09 at 1.95 eV and 0.35 at 2.6 eV; Q = 2.8 only at 0.78 eV, in the near-infrared.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-12, P-15.

**Strongest reading.** Q of 2.8 at 0.78 eV in the near-infrared.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Eq. (3), Fig. 3A
- **Would settle it:** Correct the energy range.
- **Summary:** The Qmax of 2.8 is at 0.78 eV (near 1590 nm); in the visible window Q is at most 0.35.

### E-05: Moderate Q with strong anisotropy

**Claim (verbatim).** "PbTaSe2 combines moderate Qmax with strong optical anisotropy, a balance that is particularly notable among electronic hyperbolic systems" (Results, p. 6)

**Internal evidence.** See E-02. Fig. 4D evaluates each material at its own Qmax, so R depends on how close that energy is to a zero crossing.

**Literature.** Literature values not re-extracted.

**Alternatives.** Artefact of the evaluation energy.

**Standard practice.** P-13.

**Strongest reading.** A moderate Q near 0.8 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 4D, Table 1
- **Would settle it:** Compare on a finite measure with uncertainties.
- **Summary:** The anisotropy ranking rests on |R|, which is not a meaningful measure here.

### E-06: Other materials limited

**Claim (verbatim).** "most materials exhibit hyperbolicity either in narrow phonon-driven mid-IR bands (e.g., hBN [33]) or at higher energies where losses are significant" (Results, p. 5)

**Internal evidence.** Fig. 4A shows experimental or DFT windows between 0.3 and 3 eV for TaS2, TaSe2, Bi2Se3, Bi2Te3, ZrSiSe, ZrSiS and many others.

**Literature.** Ref. [31] calculates predominantly Type-II dispersion in many layered TMDs, including 2H-TaS2 from 0.4 to 1.3 eV [C-010].

**Alternatives.** The 0.3–3 eV windows may be what the sentence means by higher, lossy energies: Fig. 4B puts most Q near or below 1 there, though several exceed it.

**Standard practice.** P-12.

**Strongest reading.** Losses limit most materials above the mid-infrared; PbTaSe2 is one of several near-infrared cases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A, 4B; C-010
- **Would settle it:** Reword.
- **Summary:** Losses are often large at higher energies, but Fig. 4A shows many broad near-infrared windows, so PbTaSe2 is not an exception.

### E-07: Platform significance

**Claim (verbatim).** "these results highlight nodal-line semimetals as a promising platform for hyperbolic nanophotonics and plasmonic light manipulation" (Introduction, p. 2)

**Internal evidence.** Follows only as far as D-01 holds.

**Literature.** Hyperbolic polaritons have been imaged in the nodal metal ZrSiSe [C-005].

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** Nodal-line metals are candidates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** None beyond D-09.
- **Summary:** A reasonable outlook for the near-infrared; ZrSiSe data support it more directly than this work.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
