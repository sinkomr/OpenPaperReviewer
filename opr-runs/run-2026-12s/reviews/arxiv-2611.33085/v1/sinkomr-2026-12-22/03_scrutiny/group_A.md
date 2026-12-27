# Group A: Samples, sensor and premises

### A-01: flake thicknesses

**Check.** AFM images and line profiles for all three flakes are in Figs. S1-S3 (8.4 nm step; about 95 and 150 nm), consistent with the text (P-16). One flake per thickness, which limits later thickness claims rather than this one. The flake-1 profile has a sloping lower terrace, so ±0.5 nm is a little tight; nothing depends on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** AFM profiles in the supplement show the three stated thicknesses.

### A-02: zero-field frequency in the filter function

**Check.** Eq. 4 is evaluated with ω_i at the zero-field value, but every measurement is at 9.59 to 27.86 mT and the Methods give ω = D ± γB (p. 9). With γ = 28.03 GHz/T the f− transition is 2.60 GHz at 9.59 mT and 2.09 GHz at 27.86 mT, not 2.87 GHz (P-16). No fitted value depends on Eq. 4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 9, Eq. 4 p. 10, Results p. 5
- **Would settle it:** Write ω_i as the field-split f± frequencies.
- **Summary:** Eq. 4 places the resonance at zero field while all data are taken in a field.

### A-03: T1(T) is set by the flake's noise spectrum

**Claim (verbatim).** See registry (p. 4).

**Internal evidence.** Argument only. The paper's own off-flake control shows T1 varying from 2.95 ms (266 K) to 13.1 ms (5 K) with no flake (Fig. S6), so the on-flake T1 has a temperature dependence that does not come from α-RuCl3. Eq. 3 itself includes an intrinsic term.

**Literature.** NV-ensemble T1 depends on temperature through phonon processes at high temperature and on sample-dependent, field-dependent cross relaxation at low temperature [C-010].

**Alternatives.** Diamond background, surface spins, charge or electric noise, and laser heating all change with temperature. Only the first two are addressed, by one off-flake spot at one field (P-6, P-24).

**Standard practice.** Quote the excess rate Γ_ex = 1/T1(on) − 1/T1(off) at the same temperature and field. Not done.

**Strongest reading.** The on-flake T1 contains the diamond background. For flake-1 at 9.59 mT the off-flake control (p. 4, Fig. 2a) rises on cooling while the on-flake T1 falls, so the decrease is not background; the premise needs this caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2a, S4, S6; C-010
- **Would settle it:** Excess-rate curves with off-flake references at each field and near each flake.
- **Summary:** The off-flake control shows a large temperature dependence of its own, so T1(T) is not the flake's spectrum alone.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
