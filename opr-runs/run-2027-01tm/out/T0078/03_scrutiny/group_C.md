# Group C: Damping-like torque magnitudes

### C-01: 12 mT at 15 K

**Claim (verbatim).** "Samples incorporating Bi2 Se3 exhibit torques reaching values of approximately ∼ 12 mT/1012 Am−2 at 15 K" (Abstract)

**Internal evidence.** Fig. 4d: the thin-Ta stack reads 12.2 +/- 4.6 at 15 K; the thick-Ta stack is about 5 at 15 K. The 15 K current-density fits are not shown in Fig. 4a-c, and p. 12 describes measurements 'from 25 K to 290 K'. The meaning of the error bar is not stated.

**Literature.** Not needed.

**Alternatives.** The value is a slope with a free intercept (B-03) and depends on the prefactor convention (B-01).

**Standard practice.** State uncertainty and device count (P-3, P-13).

**Strongest reading.** The thin-Ta Bi2Se3 stack has a slope of about 8-9 mT per 1e12 A/m^2 from 25 to 290 K, and 12 +/- 5 at 15 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** The 15 K B_DL-vs-J data and fit, repeated on a second device.
- **Summary:** One point, 12 +/- 5, on one of the two Bi2Se3 stacks; the other stays near 5.

### C-02: five times the reference

**Claim (verbatim).** "around 5 times larger than those in a multilayer without the topological layer." (Abstract)

**Internal evidence.** 12/2.5 = 4.8. No reference stack has data at 15 K. At matched temperatures the thin-Ta stack over Ta/MML/Pt is 8.7/2.3 = 3.8 (25 K), 8.2/3.5 = 2.3 (100 K), 7.7/3.9 = 2.0 (290 K); over Ta(2)/MML 5.4 (100 K) and 2.9 (290 K); over MML 2.8 (25 K, reference error +/- 5) and about 11 (290 K, 0.7 +/- 3, not meaningful). The reference errors are comparable to their values.

**Alternatives.** The thick-Ta Bi2Se3 stack exceeds references by about 1.5-2 only.

**Standard practice.** Compare at equal temperature and propagate errors (P-4).

**Strongest reading.** The thin-Ta Bi2Se3 stack gives a damping-like slope several times that of the non-TI stacks, roughly 2 to 5 where the reference value is resolved. The closest twin reaches about 5 at 100 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Reference stacks measured at 5-35 K with the same current protocol.
- **Summary:** The factor compares a 15 K point with references not measured at 15 K; at matched temperatures resolved ratios are about 2-5.

### C-03: thin Ta strongest

**Claim (verbatim).** "The structure with a thin 2-nm Ta buffer for the multilayer shows the strongest enhancement" (Abstract)

**Internal evidence.** 7.4-12 against 4.5-5.7 mT per 1e12 A/m^2 for the thick-Ta stack and below 4 for references, beyond the error bars at most temperatures. The factor-2 question (B-01) and the intercepts (B-03) act on all stacks; with B_DL/J at fixed J the order is kept (about 4.6 against 2.9 at 25 K, J = 3e10).

**Alternatives.** Total-current normalization differs between stacks; per current in Bi2Se3 the order is unchanged.

**Literature.** Not needed.

**Standard practice.** One device per stack, as far as stated (P-13).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** The thin-Ta Bi2Se3 stack is highest at every temperature plotted.

### C-04: low-temperature increase

**Claim (verbatim).** "and a pronounced increase at low temperatures" (Abstract)

**Internal evidence.** 5 K 10.6 +/- 4.8, 15 K 12.2 +/- 4.6, 25 K 8.7 +/- 1.4, 35 K 8.8 +/- 3.7, 100 K 8.2 +/- 0.4. Difference 15 K minus 25 K: 3.5 +/- 4.8 (0.7 sigma, errors added in quadrature); minus 100 K: 4.0 +/- 4.6 (0.9 sigma). The 5 K value is lower than the 15 K one. The line drawn through the points is a guide that follows the 15 K point.

**Literature.** A low-temperature rise of Bi2Se3 torque has been reported for Bi2Se3/CoFeB [C-005], so the effect is plausible; that does not show it here.

**Alternatives.** Noise; heating at the currents used; the intercept problem (B-03).

**Standard practice.** Low-temperature points with errors small against the claimed step, repeated (P-14).

**Strongest reading.** The data allow anything from no change to about a doubling below 25 K. No narrower increase is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** B_DL/J below 25 K to about +/- 1 mT per 1e12 A/m^2, on more than one device.
- **Summary:** The rise is within one standard error bar of the higher-temperature values.

### C-05: shunting cannot explain rise

**Claim (verbatim).** "the shunting increases continuously across the temperature range, whereas the DLT enhancement becomes pronounced only below ∼20 K." (Discussion, p. 15)

**Check.** The argument needs a resolved step below 20 K (C-04 finds none) and shunting fractions there, but Fig. 2b ends at 25 K. Between 290 and 25 K the fraction rises from 28 to 35 % while B_DL/J stays flat within errors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 2b, Fig. 4d
- **Would settle it:** Resistance-model fractions and resolved torque values below 25 K.
- **Summary:** The onset below 20 K is not resolved, and the shunting fractions stop at 25 K.

### C-06: thick Ta weaker

**Claim (verbatim).** "the sample with a 10 nm-thick Ta spacer exhibits reduced torque efficiency" (Abstract)

**Internal evidence.** Lower at all temperatures, beyond errors at 50, 100 and 200 K. 'Efficiency' here is per total current density, not per current in the Bi2Se3 and without M_s.

**Alternatives.** Part of the drop comes from the current split: current density in Bi2Se3 over device average is f t_total/20 nm = 0.28 x 33.9/20 = 0.47 (thin) and 0.19 x 41.9/20 = 0.40 (thick) at 290 K.

**Literature.** Not needed.

**Standard practice.** The cross-sections used for J are not stated: both stacks show nearly the same current-to-J factor although their thickness differs by 8 nm (Q-10). If the thick stack's J used too small a thickness, its value would be too low by up to about 20 %, which would not reverse the order.

**Strongest reading.** As written, per total current.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** About 5 against 8 mT per 1e12 A/m^2 from 25 to 290 K.

### C-07: Ta/Pt stack about 2.5

**Claim (verbatim).** "Systems lacking Bi2 Se3 but containing two heavy metals (Ta and Pt) yield significantly smaller torques, around ∼ 2.5 mT/1012 Am−2" (Abstract)

**Internal evidence.** One such system was measured (Ta(5)/MML/Pt(4)). Fig. 4d: 2.3, 3.3, 3.5, 2.7 at 25-200 K, 3.9 +/- 4 at 290 K; the Fig. 4c slope at 25 K is 2.4.

**Alternatives.** The small value is expected in part from geometry and cancellation, see D-01.

**Literature.** Not needed.

**Standard practice.** P-3.

**Strongest reading.** As written for the one stack, with 'around 2.5-3.5'.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Values of 2.3-3.5 from 25 to 200 K are consistent with 'around 2.5' and below the Bi2Se3 thin-Ta stack.

### C-08: reference samples near 3

**Claim (verbatim).** "The two reference samples Ta(2 nm)/MML and MML also exhibits a little BDL of nearly 3 mT/1012 Am−2" (Fig. 4 caption)

**Check.** Caption says nearly 3 mT, Discussion 'approximately 1-2'. Two temperatures per sample; dashed lines join them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d, p. 13
- **Would settle it:** Reference-sample B_DL-vs-J data with signs and fits.
- **Summary:** The points run 0.7-3.1 with errors of 3-5, consistent with zero; the text says 1-2.

### C-09: flat elsewhere

**Claim (verbatim).** "for all other samples, the DLT values remain nearly constant throughout the temperature range" (Discussion, p. 15)

**Check.** All other series are flat within their error bars; for the two bare references the errors are so large that this says little.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** No temperature trend beyond the errors.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-06
- Registry changes made in this phase: none
