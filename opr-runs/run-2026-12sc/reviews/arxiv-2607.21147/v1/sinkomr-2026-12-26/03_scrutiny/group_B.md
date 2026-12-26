# Group B: resonator characterization

### B-01: Nb reference near design frequency

**Check.** Fig. S1 gives 5.05 GHz against a 5 GHz design. The LC values quoted in the supplement give 4.95 GHz, a 2 % difference that does not matter here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measured Nb frequency is close to design.

### B-02: Shift due to ferromagnetic proximity

**Claim (verbatim).** "This deviation is attributed to the enhanced kinetic inductance of the thin multilayer structure due to the ferromagnetic proximity effect." (p. 3)

**Internal evidence.** The comparison is a 100 nm Nb film against a stack with 36 nm of Nb, so thickness and film disorder differ too.

**Literature.** Thin, disordered Nb has a larger kinetic inductance than thick Nb without any ferromagnet (established).

**Alternatives.** Thickness and resistivity alone; no nonmagnetic thin control excludes them.

**Standard practice.** A Nb film of matched Nb thickness (P-5).

**Strongest reading.** The multilayer has a larger kinetic inductance than 100 nm Nb; proximity is one contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 2-3
- **Would settle it:** a resonator from a nonmagnetic film of matched thickness.
- **Summary:** The control does not separate proximity from thickness.

### B-03: Lk about 1 nH of 8 nH

**Check.** (5.05/4.69)^2 - 1 = 0.159, so LK/L ≈ 0.137 and LK ≈ 1.1 nH of 8 nH.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the two frequencies.

### B-04: Q an order of magnitude lower

**Check.** 8751 (Fig. S1a) / 164 (Fig. 2a) ≈ 53, between one and two orders. The text points to "Suppl.Mat Fig.S2d", which is the 6.5 GHz multilayer; the Nb data are in Fig. S1d.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 2a, S1a
- **Would settle it:** correct the factor and figure pointer.
- **Summary:** The factor is about 50 and the figure pointer is wrong.

### B-05: Tc about 5.55 K

**Claim (verbatim).** "The signal completely vanishes at a temperature of approximately 5.55 K, marking the superconducting transition at Tc ≈ 5.55 K." (p. 3)

**Internal evidence.** Fig. 2b shows the dip fading into the background; extracted fres stops at 4.15 K. A resonance can become undetectable below Tc.

**Alternatives.** Loss of visibility as Qi falls.

**Standard practice.** A resistive or susceptibility Tc.

**Strongest reading.** Tc is at least about the temperature where the dip is last seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** R(T) of a co-deposited film.
- **Summary:** Disappearance of the dip bounds Tc but does not measure it.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
