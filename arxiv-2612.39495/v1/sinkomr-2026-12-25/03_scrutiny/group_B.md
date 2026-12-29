# Phase 3: Group B, RF performance and mechanics

### B-01: 800 °C comparison of Q0 and quench field

**Check.** Visible in Fig. 3, though the gap is only a few percent at low field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Visible in Fig. 3, though the gap is only a few percent at low field.

### B-02: Rres reduced and RBCS kept

**Claim (verbatim).** "we find that 1200 °C annealing our low RRR cavity enables full expulsion alongside a decrease in residual resistance, while maintaining its low BCS resistance" (Abstract; Figs. 4, 5)

**Internal evidence.** Sec. II says TE1AES028 was annealed at 800 °C for RF measurements and TE1AES027 was annealed at 1200 °C for flux expulsion and RF. Figs. 3–5 therefore compare two cavities with different histories (027 had been N-doped and repeatedly annealed). No RF data for 027 before 1200 °C are shown. The values add up (Rres + RBCS reproduces Rs from Q0 at 5 MV/m).

**Literature.** None needed.

**Alternatives.** Cavity-to-cavity differences in forming, welds, EP and history could shift Rres by the few nΩ seen; nothing shown excludes this. Lower trapped flux would matter only if the RF cooldowns had residual field, which the paper says was compensated.

**Standard practice.** A before-and-after comparison on one cavity is the normal control (P-5).

**Strongest reading.** A low RRR cavity from this sheet, after 1200 °C, has Rres comparable to the high RRR reference and RBCS like that of its 800 °C sister cavity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 2; Figs. 4, 5
- **Would settle it:** RF data on TE1AES027 before the 1200 °C anneal, or on TE1AES028 after it.
- **Summary:** The 800 and 1200 °C RF curves come from two different cavities.

### B-03: Rres equal to high RRR after 1200 °C

**Check.** The 1200 °C curve overlaps or lies below the high RRR curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The 1200 °C curve overlaps or lies below the high RRR curve.

### B-04: Impurities set the low RBCS

**Claim (verbatim).** "As defects are removed, the low RBCS proliferates, suggesting impurities dominate the RBCS ." (Sec. II.B, p. 4)

**Internal evidence.** RBCS at low and medium field is similar for the two low RRR cavities and below the high RRR one.

**Literature.** Ref. [34] could not be opened.

**Alternatives.** Different cavities, surface oxygen or contamination after 1200 °C, and reference-cavity differences are not separated.

**Standard practice.** A mean-free-path fit of the frequency shift or Rs(T) would normally accompany this.

**Strongest reading.** Low RBCS persists in the 1200 °C cavity; its cause is suggested, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; App. A
- **Would settle it:** Mean free path from Rs(T) or frequency shift on the same cavity at both treatments.
- **Summary:** Consistent with a short mean free path, but mean free path was not measured.

### B-05: Weak Q-slope from hydrogen capture

**Claim (verbatim).** "The low RRR cavity does not exhibit a strong high-field Q-slope, suggesting intrinsic impurities may capture the free hydrogen thought to exacerbate the Q-slope" (Sec. II.B, p. 3; Fig. 3)

**Internal evidence.** In Fig. 3 the low RRR 800 °C Q0 falls from about 2.1 to 1.0 × 10^10, with Rres and RBCS both rising at high field. The slope is weaker in onset than a classic Q-drop but not absent.

**Literature.** Ref. [31] concerns hydride precipitation; it was not opened.

**Alternatives.** Quench-limited field range, mean free path effects and hydrogen content differences are alternatives. Fig. 16 shows less hydrogen in the low RRR samples, not captured hydrogen.

**Standard practice.** A baking or hydrogen test would be needed.

**Strongest reading.** The low RRR curves differ in shape from the high RRR curve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3–5
- **Would settle it:** A test that changes hydrogen content at fixed impurity level.
- **Summary:** No measurement tests hydrogen capture, and Q0 still falls about twofold.

### B-06: Critical field need not change

**Check.** Sample critical fields also show no trend, which supports the hedged statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Table I
- **Summary:** Sample critical fields also show no trend, which supports the hedged statement.

### B-07: Detuning doubles, application adequacy

**Claim (verbatim).** "After 1200 °C annealing, the low RRR cavity detuning doubles, now similar to the high RRR cavity with 800 °C annealing. This similarity suggests that the 1200 °C annealed low RRR material could be adequate for accelerator application" (Sec. II.B, p. 4; Fig. 6)

**Internal evidence.** Slopes in Fig. 6 are 2.0, 4.0 and 3.5, as stated.

**Literature.** C-007 describes detuning as set by stiffening and wall thickness [C-007].

**Alternatives.** Wall thickness after EP, fixture stiffness and cavity-to-cavity differences can change K without any change of material.

**Standard practice.** K for one cavity in one fixture before and after would isolate the anneal.

**Strongest reading.** The 1200 °C cavity's K is close to that of the high RRR cavity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-007
- **Would settle it:** K on one cavity before and after, with wall thickness and fixture stated.
- **Summary:** The numbers hold, but the doubling is between two cavities and adequacy is not tested.

### B-08: Mechanical strength not compromised

**Claim (verbatim).** "without compromising its mechanical strength." (Abstract; Sec. IV; Figs. 6, 8)

**Internal evidence.** Coupon hardness is 87 (as received), 68 (800 °C), 60 (1000 °C) and 59 HV (1200 °C). It is flat from 1000 to 1200 °C but about 13% below the 800 °C value. The other evidence offered, detuning, doubled (B-07). The authors' best reply is that 59 HV is in the range reported for annealed higher-RRR niobium (Sec. III.B) and that K after 1200 °C is close to the high RRR cavity's; this shows the material is not unusually soft, not that yield strength is kept.

**Literature.** Lorentz detuning is an elastic response governed by geometry and stiffness [C-007], so it does not test yield strength. C-004 notes high-temperature treatments harm mechanical resistance [C-004].

**Alternatives.** Softening may be hidden by hardness scatter or differ between coupon and formed cavity.

**Standard practice.** A tensile or yield test is the usual demonstration.

**Strongest reading.** Coupon hardness does not fall further between 1000 and 1200 °C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Figs. 6, 8; C-007; C-004
- **Would settle it:** Tensile (yield) tests on coupons annealed with the cavity.
- **Summary:** Hardness fell from 68 to 59 HV between 800 and 1200 °C, and yield strength was not measured.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
