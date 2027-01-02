# Group C: Weak antilocalization

### C-01: Positive MR

**Check.** Fig. 2b,c show a positive, low-field-peaked MR that weakens with temperature. 'Consistent with' WAL is what the data allow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Positive cusp-like MR at 2-10 K is shown.

### C-02: Surface channel from WAL

**Claim (verbatim).** "Low-temperature magnetoresistance measurements are conducted to establish the existence of a surface conducting channel in the deposited topological insulator layer. / The extracted value of the pre-factor, 𝛼 ≈ −0.76, indicates the presence of at least one coherent surface conduction channel" (Abstract; p.8)

**Internal evidence.** One 50 nm Hall bar, not the 2-16 nm films used for spin pumping. Fit curves are drawn but l_φ, errors and fit range are not given.

**Literature.** Gautam et al. (C-008) read 0.5 < α < 1 as two channels partly coupled through the bulk. He et al. (C-004) needed tilted fields to assign WAL to surface carriers.

**Alternatives.** A spin-orbit-coupled bulk or a single coupled bulk-plus-surface channel also gives α ≈ −0.5 WAL. Nothing here excludes it. Order of magnitude: Δσ ≈ −7 µS at 20 kOe is compatible with α ≈ 0.76 and l_φ of a few tens of nm.

**Standard practice.** P-16 departs. Temperature-dependent l_φ and angle dependence are the usual tests.

**Strongest reading.** The 50 nm film shows WAL with an effective channel number between one half and one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.7-8, Fig. 2; C-008
- **Would settle it:** Tilted-field MR on the films used, showing dependence on the normal field only, with the fit and l_φ.
- **Summary:** WAL shows coherent 2D-like channels with strong spin-orbit coupling, not that they are surface states.

### C-03: WAL equations

**Claim (verbatim).** "The corresponding variation of the magnetoconductance as a function of magnetic field is calculated using the following equation: / Δ𝜎(𝐻) =" (p.7, Eq. 1 and 2)

**Internal evidence.** Eq. 1: Δσ = L/[W(R(H) − R(0))].

**Literature.** Standard HLN (C-008) uses the difference ψ(1/2 + Bφ/B) − ln(Bφ/B).

**Alternatives.** Eq. 1 must read (L/W)[1/R(H) − 1/R(0)]; as printed it diverges at zero field, but Fig. 2c goes to zero, so the plot used something else. Eq. 2 adds Ψ to ln instead of subtracting, so it does not vanish at low field.

**Standard practice.** P-11 departs.

**Strongest reading.** The plotted data are consistent with the correct expressions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Eq. 2, Fig. 2c
- **Would settle it:** State the formulas actually used.
- **Summary:** Eq. 1 as printed diverges at H = 0 while the plotted data vanish there; Eq. 2 has a sign error.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
