# Group E: Memory effects and temperature cycling

### E-01: FC memory

**Check.** Fig. 7: M_stop FCC (field switched off for 1.5 h at 10, 18, 28 K during FC cooling) drops sharply at each halt, and the warming memory curve shows steps at those temperatures (M_mem FCW(3 K) = 0.31 ± 0.01 against 0.38 emu/g for the reference). The memory effect in FC is observed as stated. The paper notes, correctly, that FC memory is shown by spin glasses and superparamagnets alike (p. 7; C-001, C-004, C-008), so it is evidence of memory, not of the kind of system.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Fig. 7 shows FC memory steps at all three halts; the paper itself notes it is not specific.

### E-02: ZFC memory dips

**Check.** Fig. 8, read (± 0.001 emu/g): ΔM(3 K) ≈ −0.0015; the 10 K dip reaches about −0.003 (about 0.0015 below the local baseline; M(10 K) ≈ 0.11 emu/g, so 1.4%); the 25 K dip reaches about −0.014 (M(25 K) ≈ 0.31 emu/g, about 4%); ΔM ≈ 0 above about 30 K. The dips are visible and sit at the halt temperatures. No noise level is given; the reference curve's cooling rate is not stated and the memory run used "rapidly cooled" (rate not given), so part of the baseline offset (ΔM(3 K) ≠ 0) may come from the different rates; and the 10 K dip is only about as large as that offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** Dips of about 1.4% (10 K) and 4% (25 K) are visible at the halts; noise and reference cooling rate not stated.

### E-03: Negative cycle returns to the earlier value

**Check.** Fig. 9(a) (ZFC, 20 K → 10 K → 20 K): M rises 0.28 → 0.340 in t1, is 0.333 at 10 K, and returns to 0.334 and continues to 0.348. Fig. 9(b) (FC then field off): 0.265 → 0.202 → 0.190 at 10 K → 0.200 → 0.195. The insets show t1 and t3 on one curve. As stated; Fig. 10 repeats it with field changes during t2. One temperature (20 K, T/Tf = 0.44) and one step (−10 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 9, 10
- **Summary:** After a −10 K step the magnetization returns to its earlier value and the curve continues.

### E-04: Memory is robust below Tf

**Claim (verbatim).** "the memory effect in this material is quite robust below the freezing temperature" (Sec. III.D.4, p. 9)

**Internal evidence.** Figs. 9 and 10 at one temperature (20 K) and one temperature step (−10 K), with the field changed during t2 in Fig. 10. "Below the freezing temperature" generalises from one point (T/Tf = 0.44). The robustness to field switching is shown.

**Literature.** Not needed.

**Alternatives.** Any system with a broad barrier distribution returns to its earlier value after a cooling step (C-001).

**Standard practice.** Several temperatures and step sizes (P-13).

**Strongest reading.** The memory after a −10 K step at 20 K survives field switching.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** E-03
- **Basis:** paper: Figs. 9, 10
- **Would settle it:** The same protocol at two or three more temperatures and step sizes.
- **Summary:** Robustness to field switching is shown at one temperature and one step only.

### E-05: Positive cycle shows no memory

**Check.** Fig. 11 read (± 0.005 emu/g): ZFC: 0.345 at the end of t1, 0.55 → 0.567 at 30 K, 0.537 → 0.535 on return to 20 K (not back at 0.345); FC (field off): 0.226 at the end of t1, 0.027 → 0.008 at 30 K, 0.038 on return. So the t3 level does not equal the end-of-t1 level in either run, as stated. One temperature and one step (+10 K, T/Tf = 0.44 → 0.66).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Summary:** After a +10 K step the magnetization at 20 K does not return to its earlier value.

### E-06: Heating "rejuvenates" the relaxation

**Claim (verbatim).** "the intermediate heating rejuvenates the magnetic relaxation" (Sec. III.D.4, p. 9; Fig. 11)

**Internal evidence.** Rejuvenation means that aging at 20 K starts afresh after the heating, which would show as a renewed relaxation of M(t) in t3 like that in t1. Fig. 11 shows the opposite: in t3 the ZFC magnetization changes by about −0.002 emu/g (0.4%), against +0.065 (23%) in t1; the FC (TRM) value changes by under 0.001 against −0.054 in t1. The curves in t3 are flat. What Fig. 11 shows is that the magnetization state reached at 30 K does not revert on cooling and that the relaxation accessible at 20 K has been used up by the stay at 30 K; this is the expected result when heating lets additional barriers relax (C-001 reproduces the positive-cycle result in a non-interacting superparamagnet). The paper gives no analysis of t3 (no fit, no S(t) comparison).

**Literature.** C-001; C-005 reports rejuvenation in a canonical spin glass by T-shifts of 0.01 Tg or less and by different measures.

**Alternatives.** Irreversible loss of TRM and extra relaxation at 30 K, with no restart at 20 K.

**Standard practice.** Compare the relaxation rate in t3 with that of a fresh quench at the same T (P-28). Not done.

**Strongest reading.** Loss of memory after a +10 K step (E-05); a restart of aging is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-05
- **Basis:** paper: Fig. 11 (t3 curves flat); C-001
- **Would settle it:** The relaxation rate in t3 compared with the relaxation rate after a fresh quench to 20 K, over a series of ΔT.
- **Summary:** t3 curves in Fig. 11 are flat; memory is lost but no restart of relaxation is shown.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-05, E-06
- Registry changes made in this phase: none
