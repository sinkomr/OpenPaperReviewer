# Phase 3: Group C, ESR

### C-01: ESR dispersions

**Check.** The ridges in Fig. 3a-c curve downward in all three orientations. The maps are linear interpolations over discrete frequencies by appearance; frequency points are not marked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c
- **Summary:** The maps show concave-down branches in all three panels.

### C-02: Wrong reference behaviour

**Claim (verbatim).** "In particular the H//c data in Fig. 3c do not follow the near-linear hard-axis behavior expected for a strictly collinear easy-plane state." (Results, p.4)

**Internal evidence.** The data are not linear. The comparison law omega ∝ (H - Meff) applies to a magnetization aligned along c, that is above the saturation field. The paper's own values give 2|K1|/M = 4.8 T; published values are about 9 T [C-006] and above 13 T [C-005]. The data end at 1.5 T.

**Literature.** Tanaka et al. describe a non-monotonic H//c mode with a tilted-magnetization Kittel formula without invoking zero-field canting [C-002].

**Alternatives.** A collinear easy-plane magnet below saturation has M tilting toward c, so the linear law does not apply to it either.

**Standard practice.** P-9.

**Strongest reading.** The H//c branch is not linear in H.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4, p.5; C-002, C-005, C-006
- **Would settle it:** The collinear model evaluated below saturation, including tilt of M and in-plane anisotropy or misalignment, compared with Fig. 3c.
- **Summary:** The linear H - Meff law holds only above saturation, which is not reached at 1.5 T.

### C-03: ESR as canting evidence

**Claim (verbatim).** "These dispersions indicate that the equilibrium magnetization is already tilted by a finite canting angle 𝜃𝑐" (Results, p.4)

**Internal evidence.** For H//ab a collinear easy-plane law f = g x 14.0 GHz/T x sqrt(H(H+B)), g = 2.01, B = 6.5 T, gives 32.6, 46.7 and 58.1 GHz at 0.2, 0.4 and 0.6 T, against about 35, 47 and 59 GHz read from the red line (reviewer calculation). For H//c below saturation a uniaxial F has zero uniform-mode frequency whether or not it has a cone (C-07), so that panel cannot discriminate.

**Literature.** Tanaka et al. fit the same compound with collinear easy-plane Kittel forms [C-002].

**Alternatives.** Easy-plane anisotropy alone; in-plane anisotropy; misalignment; g anisotropy.

**Standard practice.** P-3: no collinear fit is shown.

**Strongest reading.** The dispersions show strong anisotropy; they neither require nor exclude canting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-002
- **Would settle it:** Simultaneous fit of all three orientations comparing collinear and canted models with the same number of free parameters, with residuals.
- **Summary:** A collinear easy-plane Kittel law reproduces the H//ab branch, so the dispersions do not require canting.

### C-04: Red lines from K1-K2

**Claim (verbatim).** "In practice we initially fixed 𝐾3 to zero and carried out an ESR-only fit (red dashed-lines in Fig. 3a-c)." (Results, p.5)

**Internal evidence.** With F as written, K1/M = -2.40 T, K2/M = 1.40 T, g = 2.01 and H//ab, Smit-Beljers gives 10.2, 13.4, 15.6, 13.7 and 0 GHz at 0.1, 0.2, 0.4, 0.6 and 0.8 T (in-plane saturation 2(K1+2K2)/M = 0.8 T). The red line rises to about 59 GHz at 0.6 T. With K3/M = 0.92 T added the result is 24.9, 35.2, 49.9 and 61.0 GHz, close to the line (reviewer calculation).

**Literature.** Smit-Beljers reference [24] was not opened; the expression used is the standard second-derivative form.

**Alternatives.** The red lines could be a K3 = 0 fit with other, unstated K1, K2 (a collinear pair fits them). But the orange points of Fig. 3d, captioned as the ESR-only K1-K2 fit, equal the cone angle of -2.40, 1.40 T, and that pair gives a soft mode for any common rescaling.

**Standard practice.** P-9.

**Strongest reading.** The red lines resemble the K1-K2-K3 set, or a collinear Kittel law, not the K1-K2 set.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, equation p.4, values p.5
- **Would settle it:** The fitting code, or the exact frequency expression with the parameters for each curve.
- **Summary:** The quoted K1, K2 with K3 = 0 give a mode that softens to zero at 0.8 T, unlike the red lines.

### C-05: ESR anisotropy fields

**Claim (verbatim).** "A single global fit to the 5 K maps at 𝜃𝐻 = 90o 80o and 0o yields K1/M = -2.40 T K2/M = 1.40 T and 𝑔𝑎 = 2.01." (Results, p.5)

**Internal evidence.** With K3 = 0 these values do not give the plotted H//ab line (C-04). With K3/M = 0.92 T added they do: 35, 50, 61 GHz at 0.2, 0.4, 0.6 T against 35, 47, 59 read, and 61 GHz at 0.6 T for 80 degrees (reviewer calculation). In-plane ESR does not fix them uniquely: K2/M = -0.43 T with K3 = 0 also follows the lines within a few GHz. No H//c branch follows from the stated F (C-07). K1/M = -2.40 T implies c-axis saturation at 2|K1|/M = 4.8 T.

**Literature.** c-axis values reported: about 9 T [C-006]; not saturated below 13 T [C-005]; anisotropy fields of 5.7-8 T at low temperature by resonance [C-002].

**Alternatives.** The text may misdescribe which fit gave the values (a fit including K3), or the formula used may differ from the printed one.

**Standard practice.** P-2, P-8, P-9, P-10: not met.

**Strongest reading.** Together with K3 = 0.92 T the quoted values are consistent with the H//ab and 80 degree branches; ESR alone does not determine them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b, equation p.4; C-002; C-005; C-006
- **Would settle it:** Refit with the stated F and Smit-Beljers, publish residuals, and check the result against c-axis magnetization of the same batch.
- **Summary:** The values match the H//ab and 80 degree lines only with K3 included, are not unique, and imply a low c-axis saturation field.

### C-06: ESR insensitivity to K3

**Claim (verbatim).** "Within our ESR window (up to 1.5 T) the resonance curvature has limited sensitivity to the sixth-order term consequently K3 is poorly constrained by ESR and becomes strongly covariant with K2." (Results, p.5)

**Internal evidence.** At the quoted K1, K2 the H//ab frequency at 0.6 T is 14 GHz with K3 = 0 and 61 GHz with K3/M = 0.92 T, so the sensitivity is not small (reviewer calculation). But K2 can compensate: -2.40, -0.43, 0 T gives 33, 47, 58 GHz, close to the lines. The covariance statement therefore holds.

**Literature.** Not needed.

**Alternatives.** 'Limited sensitivity' may mean sensitivity after refitting K2; that is the degeneracy.

**Standard practice.** P-8.

**Strongest reading.** ESR does not separate K3 from K2, so K2 fitted with K3 = 0 cannot be carried over unchanged when K3 is added.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: equation p.4, Fig. 3e
- **Would settle it:** A sensitivity or covariance analysis of the ESR fit.
- **Summary:** K3 is degenerate with K2 in ESR, but its effect at fixed K1, K2 is large, so K2 is not fixed either.

### C-07: g along c

**Claim (verbatim).** "For H//c the same single-mode treatment returns an effective 𝑔𝑐 = 0.68 smaller than the reported one" (Results, p.5)

**Internal evidence.** F has no azimuthal term, so F_phiphi = MH sin theta_H sin theta_M, which vanishes at theta_H = 0; the frequency is zero for any g whenever M is tilted from c (H below 4.8 T). The red line in Fig. 3c reaches 60 GHz. A few degrees of misalignment gives only several GHz (order estimate).

**Literature.** Tanaka et al. report g of 1.3-1.4 for H//c [C-002], about twice 0.68.

**Alternatives.** The authors may have used another formula; it is not given.

**Standard practice.** P-9.

**Strongest reading.** An H//c branch is observed; its analysis by the stated treatment is not possible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: equation p.4, p.5; C-002
- **Would settle it:** The expression actually fitted for H//c, including any tilt or in-plane term.
- **Summary:** For a uniaxial F with H exactly along c the Smit-Beljers uniform mode is zero below saturation, so no g follows from it.

### C-08: Discrepancy harmless

**Claim (verbatim).** "We emphasize however that this 𝑔-factor discrepancy does not affect the main conclusion drawn here." (Results, p.5)

**Internal evidence.** The paper rests the conclusion on H//c non-linearity (C-02) and on torque (D-02); neither holds as argued.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-5.

**Strongest reading.** The g value does not enter the torque analysis directly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Would settle it:** A fit of the H//c branch with a stated model.
- **Summary:** The other support offered (torque K3 argument) does not hold either.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-08
- Registry changes made in this phase: none
