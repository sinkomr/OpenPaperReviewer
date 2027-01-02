# Scrutiny, group B: Transport and photothermoelectric response

### B-01: Resistance peaks

**Check.** Fig. 2b has clear peaks at nu = 0, +1, +/-2 and +3. At -3 there is only a weak shoulder of about 1.5 kOhm near -3.1 at 0.3 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Temperature dependence of R near nu = -3.
- **Summary:** Peaks at +1, +/-2, +3 are shown; -3 is a weak shoulder, not an insulating peak.

### B-02: Photovoltage features

**Check.** Fig. 2d shows a step at nu = 0, features at +1, +2, +3 whose form depends on beam position, and a symmetric dip at -2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Visible in Fig. 2d.

### B-03: Merino sign-preserving sawtooth

**Check.** The Merino preprint (C-005) reports sign-preserving, filling-dependent Seebeck oscillations at non-zero integer fillings at low temperature in gate-defined p-n junctions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** The preprint supports the statement.

### B-04: Sharpening at lower T

**Check.** Fig. 2d shows the position-dependent offset, but only at 0.3 K; no photovoltage at another temperature appears in the paper (P-10).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Vph(nu) at 0.3, 4.2 and 10 K.
- **Summary:** Position dependence is shown; sharpening on cooling is not.

### B-05: Fermi-liquid trend

**Claim (verbatim).** "as we lower the temperature towards base temperature, the sawtooth-like response of the PTE response gets sharper and exhibiting a weaker bias, which we interpret as moving towards a Fermi liquid behavior" (Sec. IV, p. 6)

**Internal evidence.** The only photovoltage data (Fig. 2d) are at 0.3 K. No temperature series supports sharper features or a smaller bias on cooling. The bias also changes sign with beam position, which Sec. III ascribes to contacts or drawn current, whereas Sec. IV reads it as non-Fermi-liquid behaviour.

**Literature.** No source is cited.

**Alternatives.** Contact thermopower, position-dependent temperature gradients and current loading all change the offset.

**Standard practice.** A Fermi-liquid crossover claim needs a temperature series of the same quantity (P-9).

**Strongest reading.** At 0.3 K the photovoltage has position-dependent offsets at integer fillings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Sec. IV
- **Would settle it:** Photovoltage against temperature at fixed beam positions.
- **Summary:** No temperature dependence of the photovoltage is shown.

### B-06: Origin of sign bias

**Claim (verbatim).** "Since the sign bias is small and not fixed in sign, it can be naturally explained by contact effects or the small contribution a finite current drawn as described above." (Sec. III, p. 3)

**Internal evidence.** S2.a bounds the drawn-current correction at 10 uV. In Fig. 2d the red and blue traces differ by tens of microvolts over much of the range and by more than 150 uV near nu = +3, so the bias is neither small on that scale nor explicable by the bounded current term. Contact effects remain possible but untested.

**Literature.** None cited.

**Alternatives.** Position-dependent local Seebeck coefficient and temperature gradient (disorder, twist variation) would produce the same offsets.

**Standard practice.** No contact or current-open control is shown (P-6); an open-circuit photovoltage would remove the current term directly.

**Strongest reading.** Part of the offset may come from contacts; the current term can supply at most 10 uV by the paper's estimate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; SM S2.a
- **Would settle it:** Open-circuit photovoltage at the three positions.
- **Summary:** The offsets far exceed the paper's own bound on the current term.

### B-07: 10 % bound on Seebeck error

**Claim (verbatim).** "the thermoelectric photocurrent may introduce at most a 10% error in the calculated Seebeck coefficient." (SM S2.a, p. 12)

**Internal evidence.** S2.a gives up to 10 uV correction at the resistance peaks, which include nu = -2, and concludes at most 10 % error. At nu = -2 the measured Vph in Fig. 2d is about -6 to -22 uV (reading +/- 3 uV): 10 uV is 45 % to 170 % of it. The 10 % figure holds only against the largest features (about 100 uV). No Seebeck coefficient in V/K is actually reported, since the temperature rise is not given.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** The bound should be evaluated filling by filling from the measured I and R (P-10).

**Strongest reading.** The correction is small (about 1 uV) in metallic regions, as S2.a says.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM S2.a, Eq. (S.4); Fig. 2d
- **Would settle it:** Plot the computed correction against filling next to Vph.
- **Summary:** At nu = -2 the paper's 10 uV bound is comparable to the signal.

### B-08: Mott relation agreement

**Claim (verbatim).** "Where sign change is roughly symmetric around zero, the photovoltage shows remarkable agreement with the Mott’s semiclassical relation" (Sec. III, p. 3)

**Internal evidence.** At charge neutrality both -d(ln R)/d nu and Vph change sign sharply, and near +1 the shapes are similar. At +/-2 the derivative is antisymmetric (about -12 and +9 around -2) while Vph is a symmetric dip; elsewhere offsets differ. No scale factor or quantitative comparison is given.

**Literature.** Mott's relation is standard (ref. [7], record not checked).

**Alternatives.** Sign-changing behaviour at neutrality is expected for almost any thermopower model.

**Standard practice.** An overlay with one fitted scale factor would test the relation (P-3).

**Strongest reading.** Qualitative agreement at charge neutrality and partly near +1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Would settle it:** Overlay of S from Eq. (1) on Vph with residuals.
- **Summary:** Agreement holds at neutrality, not broadly.

### B-09: Edge heating

**Check.** The measured map (Fig. 3a) has two lobes of opposite sign near the source and drain arms and the Shockley-Ramo simulation (Fig. 3b) reproduces that pattern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Map and simulation agree in form.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
