# Group B: Signals and gate dependence

### B-01: Large second- and third-order NLHE are observed

**Claim (verbatim).** "we report large second-order and third-order NLHEs in dual-gated BiSbTeSe2 devices" (Abstract)

**Internal evidence.** Transverse 2ω and 3ω voltages with roughly I² and I³ dependence, little frequency dependence (Fig. 1), strong gate dependence (Fig. 2), up to about 150 µV (2ω) and 60 µV (3ω) at 5 µA.

**Literature.** A threefold-symmetric second-order signal from the Bi2Se3 surface is established (C-001). Third order is symmetry-forbidden on an ideal C3v surface (C-003, C-006).

**Alternatives.** (a) Bias self-gating (hypothesis; a calculation with assumed inputs). The channel potential set by the bias modulates the effective gate voltage: V = I·R(Vg − u(t)), giving longitudinal V2ω ≈ I·U·R'/√2 and V3ω ≈ I·U²·R''/4 (U: rms local potential). With I = 5 µA, U ≈ 12 mV (half of Vxx ≈ 23 mV), R' ≈ 1.8 kΩ/V and R'' ≈ 3.8 kΩ/V² (Fig. 2d, both gates): V2ω ≈ 76 µV, V3ω ≈ 0.7 µV. The Hall probes see a fraction Vxy/Vxx of this (0.09 in Fig. 1a; unknown at other gates), so 7–76 µV for fractions 0.1–1. It would be odd about the resistance maximum, like Fig. 2e, and pass the swap and frequency tests. At the 0.09 fraction this is about 7 µV, a few per cent of the 150 µV peak in Fig. 2e, so it matters only if mixing at those gates is much larger. It is far too small for the 3ω signal (U would have to be many times larger). (b) Thermoelectric voltages. (c) Contact rectification. (d) Third-harmonic modulation of a linear transverse voltage (see D-04). None is excluded by a main-text measurement; S13–S16 were not available.

**Standard practice.** Symmetry or angle control and longitudinal harmonics (P-3, P-8).

**Strongest reading.** Gate-tunable transverse harmonic voltages of second and third order are measured. That they are intrinsic nonlinear Hall responses of the material is not yet shown from the material available.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2; C-001; C-006
- **Would settle it:** V2ω_xx, V3ω_xx and linear Vxy on the gate maps, plus balanced (floating) current drive.
- **Summary:** Transverse harmonics are measured; their assignment to intrinsic NLHE is not secured against self-gating, thermal or mixing effects.

### B-02: Both responses are gate-tunable

**Claim (verbatim).** "Both the second-order and third-order NLHE are highly gate-tunable." (Abstract)

**Internal evidence.** Fig. 2b,c maps and e,f line cuts show large changes and sign reversals of both voltages.

**Literature.** Not needed.

**Alternatives.** The origin of the signals is judged under B-01; the tunability of the measured voltages holds either way.

**Standard practice.** One device (D1) is shown (P-7); S3 adds other ranges.

**Strongest reading.** As written, for the measured voltages in D1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The maps and line cuts show large gate control and sign changes.

### B-03: V2ω changes sign across the resistance maximum

**Check.** Fig. 2e: about +150 µV, zero near 6.4 V, about −110 µV; this matches Fig. 2d's maximum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peak, sign change and valley are visible.

### B-04: V3ω sign reversals at 5.8 and 7.2 V

**Check.** Fig. 2f changes sign near 5.9 V and 7.3 V, within reading uncertainty of the quoted values. It also has minima of about −40 µV at 5.2 and 7.9 V that the text does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two sign changes are seen in the line cut.

### B-05: Signals approach zero far from the CNP

**Check.** At the ends of Fig. 2e,f the values are about +15 and −25 µV (2ω) and −10 µV (3ω), roughly 10–25 % of the peaks: reduced, not near zero. Fig. 1d, if taken at zero gate (not stated), has −55 µV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f; Fig. 1d
- **Would settle it:** a wider gate range and the gate settings of Fig. 1.
- **Summary:** Both signals are suppressed away from the maximum but remain finite over the range shown.

### B-06: Surface states play an important role

**Claim (verbatim).** "The pronounced second-order and third-order nonlinear Hall responses near the CNP, together with their suppression far from the CNP, suggest that the TSSs play an important role" (p. 7)

**Internal evidence.** Fig. 2 shows enhancement near the resistance maximum.

**Literature.** The cited work (C-003) is a theory of surface-state third-order response; it does not give a gate-dependence test.

**Alternatives.** At fixed current, any E³ or E² response grows where R is largest, because the fields are largest. Self-gating grows where R' and R'' are largest. Neither needs the surface states. No surface/bulk separation is made.

**Standard practice.** Gate dependence of the field- or geometry-normalized coefficient (P-5, P-10).

**Strongest reading.** The voltages are largest near the resistance maximum.

**Weight.** The sentence is hedged ("suggest"), and surface-state transport near the neutrality point is expected for this compound (p. 6; C-009), so whatever intrinsic response exists there would involve those states. The abstract and conclusions do not rest on the gate-suppression argument; a caveat is enough.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 6; C-003; C-009
- **Would settle it:** η(2) and η(3) versus gate, with thickness or surface-selective controls.
- **Summary:** The enhancement near the maximum is shown but does not isolate a surface-state role.

### B-07: Valley and peak under different gate sweeps

**Check.** Evidence is only in Fig. S3, not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Fig. S3.
- **Summary:** Rests entirely on an unavailable supplementary figure.

### B-08: Two-surface model explains V3ω

**Claim (verbatim).** "The core features of the third-order NLHE in Fig. 2 and Fig. S3 can then be explained." (p. 7)

**Internal evidence.** A qualitative argument from V_t(b) ∝ 1/|E_F,t(b)|. Near the maximum it compares a "first-order" numerator with a "second-order" denominator. That fixes neither the sign nor a peak: if |E_F,b| = |E_F,t| the expression is zero whatever the denominator. On the flanks "≈ 0" is offered as the reason for a sign reversal, which needs the numerator to change sign, not to be small. The minima at 5.2 and 7.9 V are not addressed.

**Literature.** Neither cited source gives the formula. Fu et al. treat bilinear magnetoresistance (linear in B and E) in HgTe, with a single-surface coefficient ∝ 1/|E_F|³ and a two-surface form (|E_t|−|E_b|)/(E_t²+E_b²) (C-002). Their two-surface form does tend to 1/|E| when one Fermi level is much farther from the Dirac point, after weighting by surface current shares; this is for that magnetoresistance, not a single-surface third-order law. Xiang et al. treat a third-order intrinsic anomalous Hall effect in time-reversal-broken systems, with |μ|⁻³ in their model (C-004).

**Alternatives.** Gate-dependent mixing of longitudinal signals into the Hall probes (B-01).

**Standard practice.** A model with E_F(Vtg, Vbg) from capacitances, compared quantitatively (P-5).

**Strongest reading.** Opposite-sign surface contributions could in principle give sign changes; no tested model is presented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; C-002; C-004
- **Would settle it:** a derived third-order expression for a TI surface and a fit to Fig. 2c.
- **Summary:** The cited works do not give the 1/|E_F| law and the limiting argument does not predict the features.

### B-09: Each surface reverses V2ω at the CNP

**Claim (verbatim).** "the second-order NLHE on each surface individually reverses sign at the CNP[20]. As a result, the overall second-order nonlinear Hall voltage still exhibits sign reversal" (pp. 7–8)

**Internal evidence.** The overall reversal is in Fig. 2e. The surfaces are not separated.

**Literature.** Ref. 20 is on BiTeBr, a Rashba system; its abstract reports electrical sign switching by tuning E_F (C-005), not a per-surface reversal in a TI. He et al. state that the two Bi2Se3 surfaces partly cancel (C-001).

**Alternatives.** Self-gating also changes sign where R' does.

**Standard practice.** Dual-gate separation of the two surfaces.

**Strongest reading.** The total V2ω reverses near the maximum; an odd-in-E_F surface response is a plausible reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-005; C-001
- **Would settle it:** independent tuning of each surface with the other fixed at large density.
- **Summary:** The overall reversal is shown; the per-surface statement rests on a different material system.

### B-10: Tenfold second-order enhancement over gate-free

**Check.** The comparison is to Fig. S4, not available. As a proxy, Fig. 1e (19 µV, gate settings unstated) versus Fig. 3a (155 µV) is about 8.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Fig. S4.
- **Summary:** The gate-free data are not available.

### B-11: Third order rises from nearly negligible

**Check.** Gate-free data are in Fig. S4. Fig. 1d,f show −55 to −60 µV; if these are at zero gate, the statement conflicts with them, but their gate settings are not stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 1d
- **Would settle it:** Fig. S4 and the gate voltages of Fig. 1.
- **Summary:** Evidence is unavailable and Fig. 1d may conflict.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
