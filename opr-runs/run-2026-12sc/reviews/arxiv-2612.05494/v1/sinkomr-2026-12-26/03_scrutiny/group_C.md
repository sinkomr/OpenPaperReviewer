# Group C: Upper critical field and length scales

### C-01: Hc2(0) values

**Claim (verbatim).** "Using Eq. (1), we obtain Hc2(0) = 18.1 ± 0.7 and 19.7 ± 1.7 T for Samples A and B, respectively" (p. 4)

**Internal evidence.** The arithmetic agrees: 0.693 × 11.9 K × 2.2 T/K = 18.1 T. But Eq. (1) needs the slope at Tc, and the data lie at T/Tc = 0.67-0.84. A line through the Fig. 3c points reaches zero near 10.8 K (A) and 11.4 K (B), not 11.9 and 12.7 K. The WHH curve implied by the paper's Tc and Hc2(0) gives 4.1 T at 10 K for A (data 1.7 ± 1.2) and 8.1 T at 8 K (data 6.2 ± 1.2); for B, 4.8 T at 10.5 K (data 1.75 ± 1.2) [WHH form as in C-004]. Even with every point at the top of its error bar, straight-line fits reach zero near 11.3 K (A) and 11.9 K (B), below 11.9 and 12.7 K. The paper's model does not describe its data.

**Literature.** Zhang et al. fit their data between 0 and 1 T, next to Tc [C-001].

**Alternatives.** Upward curvature near Tc (distribution of Tc in a nonuniform film, two bands), or a temperature offset between R(T) and R(H) (C-03). Either changes the extrapolation; nothing excludes them.

**Standard practice.** Hc2(T) points near Tc including zero field, or a full WHH fit (P-11); error bars that include the fit and model, not only the assumed resistivity (P-2). Field orientation is not stated.

**Strongest reading.** Hc2 of about 6 T at 8 K (A) and 5.5 T at 9 K (B); Hc2(0) of order 10-20 T by extrapolation. The stated values and ± 0.7 T are not established. Using the line's own intercept gives 16.8 T (A), and paramagnetic effects would lower it further (C-02).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Eq. 1, p. 4; C-004
- **Would settle it:** Hc2 measured from Tc down to low temperature in higher field, with field orientation stated.
- **Summary:** The fitted line misses the stated Tc by about 1 K, and the implied WHH curve misses the data.

### C-02: Pauli limit and orbital breaking

**Claim (verbatim).** "These values lie below the corresponding Pauli limits of 21.9 ± 0.7 and 23.4 ± 0.6 T [8, 31, 32], supporting the use of Eq. (1) and suggesting predominantly orbital pair breaking." (p. 4)

**Internal evidence.** 1.84 Tc reproduces 21.9 and 23.4 T. The ratio Hc2/HP is 0.83-0.84, so the Maki parameter α = √2 Horb/HP is 1.17-1.19.

**Literature.** For negligible spin-orbit scattering Hc2(0) = Horb/√(1+α²) [C-004], which gives 11.8 and 12.7 T. Orlando et al., on V3Si itself, state that electron-phonon corrections bear on the paramagnetic limiting and are needed to fit the data (abstract) [C-003]; such corrections are expected to weaken the limiting, which favours the authors in part.

**Alternatives.** Strong spin-orbit scattering or strong coupling would reduce the suppression; the paper argues neither and measures nothing near low temperature. A Pauli field 1.4 times higher (an illustrative factor) would give α ≈ 0.85 and about 14-15 T, still below 18-20 T.

**Standard practice.** Quote α and either fit λso or give Eq. (1) as an orbital upper estimate (P-11).

**Strongest reading.** The orbital estimate is below the simple Pauli field. That does not show paramagnetic effects are small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-004; C-003
- **Would settle it:** Hc2 at low temperature compared with WHH including α and λso.
- **Summary:** With α ≈ 1.2, being below the Pauli field does not justify neglecting paramagnetic pair breaking.

### C-03: R(H) measurement of Hc2(T)

**Claim (verbatim).** "We measured the magnetoresistance below Tc [Figs. 3(a) and 3(b)] to determine Hc2(T)." (p. 3)

**Internal evidence.** At zero field Fig. 3a shows about 1.1 Ω at 10 K (A) and Fig. 3b about 0.75 Ω at 10.5 K (B). Fig. 2b shows zero resistance for both samples at those temperatures (A up to about 10.3 K, B up to about 12 K). For B the offset is 1.5 K or more. Fig. 4 agrees with Fig. 2b: A is at zero voltage up to about 14 mA at 10 K, and B up to about 80 mA at 10 K. The same two films are named in all these figures.

**Alternatives.** Different cryostats or thermometers (two are named, p. 3), a larger measuring current, remanent field, or sample change between runs. The paper says nothing on any of them (P-3, P-7).

**Standard practice.** R(H = 0) at each temperature agrees with R(T), or the difference is explained.

**Strongest reading.** Field-induced transitions were recorded; the temperature (or sample state) to assign to them is uncertain by about 1 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, b against Fig. 2b
- **Would settle it:** R(T) and R(H) taken in one cooldown with the same current and thermometer.
- **Summary:** Zero-field resistance in Fig. 3 contradicts the zero-resistance state in Fig. 2b at the same temperatures.

### C-04: Retention of high Hc2

**Claim (verbatim).** "Our extracted Hc2(0) values are close to the ∼ 20 T reported for a ∼ 50-nm-thick V3Si layer on SOI [18], indicating that high Hc2 is retained in the reduced-thickness regime." (p. 4)

**Internal evidence.** Rests on C-01. The reference does report 20 T, by the same formula fitted near Tc [C-001]; the present fit is far from Tc, so the two are not like for like. In the authors' favour, 20 T with Tc of about 13 K implies a slope near 2.2 T/K, the same as the slopes fitted here.

**Strongest reading.** Field slopes similar to the thicker film's over the range measured; Hc2 of several tesla at 8-9 K, probably of order 10 T or more at zero temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** the same definition and temperature range for both films, or direct low-temperature data.
- **Summary:** The comparison depends on an extrapolation that is not established.

### C-05: Coherence length

**Check.** Recomputed: 4.26 and 4.09 nm. The quoted ± 0.1-0.2 nm inherits C-01's narrow error; a range of Hc2(0) of 12-20 T gives 4.1-5.2 nm. Field orientation is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** as C-01.
- **Summary:** Right order of magnitude, uncertainty understated.

### C-06: Three-dimensionality

**Check.** The thickness used is an upper bound on V3Si, which is the wrong direction for showing d much larger than ξ. Crystallites of about 7 nm (A-06) exceed ξ ≈ 4-5 nm, so the conclusion is plausible; no angle-dependent or temperature-dependent test is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** angle dependence of Hc2.
- **Summary:** Plausible, but an upper bound on thickness cannot show it.

### C-07: Dirty limit

**Check.** ξ0 recomputed as 23.2 and 21.8 nm with vF = 2 × 10^5 m/s; ξGL about five times smaller. vF comes from Ref. 8, whose full text was not reachable [C-003]. The inference holds even if vF were half as large.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Summary:** ξGL far below ξ0 indicates strong scattering.

### C-08: Type-II regime

**Check.** λ(0) ∼ 100 nm is asserted from Refs. 8 and 36; the abstract of Ref. 36 gives a method, not a V3Si value [C-012]. κ ≈ 24 follows, and κ stays far above 0.71 even if λ were wrong by a factor of several. The number is a rough estimate; the classification stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Summary:** Type-II is robust to the assumed penetration depth.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
