# Group D: Magnetometry and anisotropy

### D-01: Soft ferromagnetism

**Check.** Fig. 3d crosses zero within about ±0.01 T; magnetometry curves show no visible hysteresis to 400 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7, Figs. 3b-d
- **Summary:** M-H and Kerr loops show coercivity of order 0.01 T or less.

### D-02: In-plane isotropy

**Check.** Fig. S7 curves overlap. The ±6 T scale hides small low-field differences, which would not matter here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. S7
- **Summary:** x and y M-H curves coincide at 300 and 100 K.

### D-03: Spin reorientation and crossover

**Claim (verbatim).** "Systematic magnetization measurements reveal a spin reorientation transition at ~ 375 K, indicating a crossover from easy-plane to easy-axis magnetic anisotropy." (Abstract; pp. 7-8)

**Internal evidence.** Fig. S8 shows clear easy-plane behaviour from 50 to 300 K and a small reversal at 400 K. Between 300 and 400 K the paper has no M-H data; the zero crossing in Fig. 3f is interpolated, and the 375 K Hk point is a literature (open) symbol.

**Literature.** Albertini et al. report a plane-to-axis transition at 377 K (C-005, abstract); Drijver et al. a spin flip at 380 K (C-006, abstract).

**Alternatives.** Shape anisotropy could mimic a reversal at 400 K (see D-08); the literature and the stripe domains above 420 K (F-02) argue for a real one.

**Standard practice.** M-H at several temperatures around T_SR would locate it from this work's data alone.

**Strongest reading.** Fe3Ge crosses from easy-plane to easy-axis anisotropy near 375 K, as previously known.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S8; C-005; C-006
- **Summary:** Easy-plane behaviour below 300 K is clear; the transition temperature agrees with independent single-crystal and Mössbauer work (377-380 K).

### D-04: Downturn in M(T)

**Check.** Fig. 3a: the c-axis curve flattens near 345 K at about 112 emu/g (consistent with a demagnetization limit) and falls only slightly by 400 K; the in-plane curve rises near 390 K. A feature exists, but it does not fix 375 K to better than about ±25 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3a
- **Would settle it:** Show dM/dT and low-field curves for both directions across 300-450 K.
- **Summary:** The visible feature is a plateau from about 345 K and a drop of a few emu/g near 400 K, not a clear downturn at 375 K.

### D-05: Demonstration of the reorientation from M-H

**Check.** Figs. 3b-c and S8 contain a single temperature above 375 K. At 400 K the OOP curve does saturate first, so the statement holds for that temperature, not "consistently" for T > T_SR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Figs. 3e, S8
- **Would settle it:** M-H pairs at two or three further temperatures above T_SR.
- **Summary:** Only one temperature above T_SR (400 K) was measured, with a small IP-OOP difference.

### D-06: Sign convention of Keff

**Claim (verbatim).** "A positive (negative) Keff corresponds to EAMA (EPMA)." (p. 8, Keff equation)

**Internal evidence.** The equation is Keff = μ0 ∫0^Ms [Hc(M) - Hab(M)] dM, with Hc the out-of-plane and Hab the in-plane field. If c is easy, a smaller field reaches each M along c, Hc(M) < Hab(M), and the integral is negative.

**Literature.** The standard area method takes hard-axis minus easy-axis energy.

**Alternatives.** A swapped label would also explain it; the plotted signs agree with Figs. 3e and S8, so the data were evidently analysed with the opposite order.

**Standard practice.** Definition and convention must agree (P-7).

**Strongest reading.** The plotted Keff signs are correct; the written formula has the wrong order.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Keff equation
- **Would settle it:** Correct the equation to H_ab minus H_c.
- **Summary:** With the integrand written as H_c minus H_ab, an easy c axis gives a negative integral, the opposite of the stated convention.

### D-07: Keff at 2 K

**Check.** Figs. 3b-c, 3f and S8 start at 50 K, where Keff reads about -4.2e5 J/m3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f; SI Fig. S8
- **Would settle it:** Show the 2 K M-H curves, or correct the temperature to 50 K.
- **Summary:** No 2 K measurement is shown; the lowest point in Fig. 3f is 50 K, at about this value.

### D-08: Keff at 400 K

**Claim (verbatim).** "At T = 400 K, Keff ~ 0.36 × 105 J m−3, confirming the presence of EAMA" (p. 8, Fig. 3f)

**Internal evidence.** With H_int = H - N M, Keff = A_ab - A_c - (1/2)(Ny - Nz) μ0 Ms², where A are areas under the applied-field curves. At 400 K, Ms = 127 emu/g x 8108 kg/m3 = 1.03e6 A/m and μ0 Ms² = 1.33e6 J/m3, so the correction is 0.5 x 0.32 x 1.33e6 = 2.1e5 J/m3, against a result of 0.36e5. The stated factors give Nx + Ny + Nz = 0.94 if Nx = Ny (an assumption); Ny = 0.45 would lower Keff by 0.5 x 0.03 x 1.33e6 = 0.2e5. A change in Ny - Nz of +0.05 brings it to about 0.03e5. The 400 K point in Fig. 3f reads about 0.45e5, not 0.36e5.

**Literature.** The literature supports a positive (easy-axis) anisotropy above about 380 K (C-005).

**Alternatives.** Sample-shape error alone could move the value to near zero.

**Standard practice.** Uncertainty and demagnetization sensitivity are needed for a value this small.

**Strongest reading.** Keff at 400 K is small; its positive sign agrees with the literature, its magnitude is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7 demagnetization factors; Fig. 3f
- **Would settle it:** Measure dimensions, state how N was obtained and give Keff with an uncertainty; repeat with a differently shaped crystal or by torque.
- **Summary:** The value is a small residue of a demagnetization correction six times larger; a 0.03 change in Ny halves it, and the figure reads nearer 0.45.

### D-09: Panel order in the Fig. 3 caption

**Check.** The panel labels and the curve shapes (S8) show b = IP, c = OOP.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3b-c
- **Would settle it:** Swap the words in the caption.
- **Summary:** Panel b is labelled IP and panel c OOP, the reverse of the caption.

### D-10: Anisotropy tunability compared with other magnets

**Check.** "Tunability" here means change with temperature. The range comes mostly from the easy-plane side; the easy-axis side reaches only about 0.4e5 J/m3 at 400 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h; p. 3
- **Would settle it:** Correct the label and state the temperature range of each bar.
- **Summary:** The sign change with temperature is shown; one comparison bar is labelled Mn5Si3 although the text and reference are about Mn5Ge3, and the other bars were not checked.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
