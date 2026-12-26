# Group C: field resilience

### C-01: 0.8 T out of plane

**Claim (verbatim).** "persisting up to ≈0.8 T out of plane" (Abstract)

**Internal evidence.** The paper defines Ic as the current where dV/dI reaches 50 % of RN (p.6). The text reports a superconducting dip to 500 mT (10A, 10C) and 700 mT (10B) (p.7). JJ-10A, Fig. 2d: zero-bias dV/dI about 0.19 kΩ at 300 mT and 0.52 kΩ at 500 mT against RN ≈ 0.75-0.8 kΩ, so by that definition Ic is zero at 500 mT. ED Fig. 4a: JJ-10B about 0.25 of 0.5 kΩ at 700 mT, right at the threshold. ED Fig. 4b: JJ-10C about 0.21 of 0.35 kΩ at 500 mT, above it. ED Fig. 4d sweeps JJ-10A to 800 mT and shows at most a faint residual dip beyond about 500 mT. No map or curve shows a supercurrent at 0.8 T.

**Literature.** Not needed.

**Alternatives.** A resistance dip without phase coherence (residual proximity effect, Andreev reflection) is not a supercurrent.

**Standard practice.** One stated criterion applied to all field values (P-8).

**Strongest reading.** Ic by the paper's criterion survives to roughly 0.4-0.5 T in JJ-10A and 10C and about 0.7 T in JJ-10B; weak resistance dips extend to 0.7 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6, Fig. 2d, ED Fig. 4a,b,d
- **Would settle it:** a curve at 0.8 T meeting the 50 % criterion.
- **Summary:** The paper's own data and Ic criterion give no supercurrent at 0.8 T.

### C-02: 6 T in plane

**Check.** ED Fig. 5d (JJ-10A, field Bx only) shows a zero-resistance region shrinking to nothing near 6 T. One device, one in-plane direction; interference at finite in-plane field is shown only to By = 1 T, so edge confinement at 6 T is not tested.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly for JJ-10A along Bx.

### C-03: out-of-plane resilience as evidence for 1D channels

**Claim (verbatim).** "This exceptional magnetic-field resilience provides strong evidence for robust 1D Cooper-pair transport channels along the edges of the d = 10 SnTe(111) film" (p.7)

**Internal evidence.** Oscillations of about 1 mT period that persist to several hundred mT imply interfering paths narrower than the 2 µm separation by a factor of order 100 or more, that is tens of nm at most, provided the streaks in Fig. 2e are supercurrent oscillations. This does not give a width (B-04), a mode number or a location. The envelope also follows the Nb contacts and induced gap.

**Literature.** The cited work [37] shows 1D supercurrent with a non-oscillatory, field-independent Ic over several tesla [C-010], a different behaviour from the decay seen here.

**Alternatives.** Narrow multimode edge strips; narrow filaments.

**Standard practice.** A quantitative width from the envelope (P-4).

**Strongest reading.** The interfering paths are narrow compared with the junction width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01
- **Basis:** paper: p.7, Fig. 2e, ED Fig. 4c; C-010
- **Would settle it:** a modelled envelope that separates path width from contact suppression.
- **Summary:** Resilience indicates narrow interfering paths, not strictly one-dimensional channels.

### C-04: in-plane resilience as evidence for 1D

**Claim (verbatim).** "The 1D nature of the supercurrent in JJ-10A is further supported by its robustness against in-plane magnetic fields" (p.8)

**Internal evidence.** The film is about 3.6 nm thick and L = 50 nm. One flux quantum through L × t needs Φ0/(50e-9 × 3.6e-9) ≈ 11.5 T. A uniform 2D film current would therefore also survive several tesla of in-plane field with little orbital suppression.

**Literature.** Not needed: flux geometry.

**Alternatives.** Any current in a thin film, 1D or 2D.

**Standard practice.** A comparison with a thicker or bulk-dominated junction at the same Bx (P-3).

**Strongest reading.** The induced superconductivity in this thin film tolerates large in-plane fields.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 5, p.4-6
- **Would settle it:** a control showing that the 2D channel would be suppressed by the same field.
- **Summary:** Thin-film geometry predicts in-plane resilience for 2D current as well.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
