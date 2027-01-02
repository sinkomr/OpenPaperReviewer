# Phase 3: Group B, Fermi surface and Lifshitz-Kosevich analysis

### B-01: Frequency near 24 T is unchanged

**Claim (verbatim).** "The ∼24 T oscillation frequency is largely unchanged by pressure." (Sec. III, p. 2, Fig. 2(b); conclusion)

**Internal evidence.** FFT peak positions run from 24.4 to 28.2 T. The error bars (±5 to ±11 T) look like peak widths and are not explained. Only about three periods are resolved; the extrema spacing of the first three points gives about 23.6 T at ambient and 25.6 T at 2.08 GPa, a rise of order 10 %. The conclusion's 'no change' is stronger than 'largely unchanged' and holds only to that level.

**Literature.** Refs. [5] and [3] report about 45 T in YPtBi [C-003, C-002]; the paper does not mention this.

**Alternatives.** A different chemical potential in this crystal explains the offset from 45 T; it does not affect the pressure comparison, which uses one crystal.

**Standard practice.** An uncertainty from extrema or LK fits would quantify 'unchanged' (P-2, P-11).

**Strongest reading.** F changes by no more than roughly 15 % between 0 and 2.08 GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); paper: Fig. 2(b)
- **Summary:** F is the same to about 10-15 %, the resolution that three periods allow.

### B-02: Density far below the value of Bay et al.

**Check.** Ref. [18] gives n = 2.2 × 10^19 cm^-3 [C-001]. The ratio to 6.8 × 10^17 cm^-3 is 32, or 1.5 orders of magnitude. The density itself follows from a single spherical, spin-degenerate pocket with F = 24 T, which the text does not state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Sec. III
- **Would settle it:** State the factor (about 30).
- **Summary:** The factor is about 30, not nearly 100.

### B-03: Carrier density changes little

**Check.** n ∝ F^(3/2) gives 6.8 to 8.5 × 10^17 cm^-3, a 25 % change of central values, within the stated uncertainties; the extrema spacing suggests about 13 %. A spherical pocket is assumed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** No change beyond the (large) resolution.

### B-04: Effective mass of 0.075 and 0.070 me

**Claim (verbatim).** "The results of the fits show a very small decrease in m∗ with increased pressure, from 0.075 me to 0.070 me at 0 and 2.08 GPa, respectively." (Sec. III, p. 2, Fig. 3(a))

**Internal evidence.** An FFT of the published Fig. 2(a) ΔR(1/B) with no taper over 2-14 T reproduces Fig. 2(b) to under 1 % of peak height; Hann or Hamming tapers miss by 8-20 %. That identifies the authors' transform. The fitted curves correspond to a single field B = 3.47 T in A_T (from m/B of the plotted points). That equals 2/(1/14 + 1/2) T, the average inverse field of a 2-14 T window, but no oscillation is visible below about 5 T (Fig. 2(a)). Forward check: multiplying that ΔR by A_T(T)/A_T(2 K) and transforming the same way reproduces the Fig. 3(a) points to about 1 % rms with m* = 0.21 me (0 GPa) and 0.22 me (2.08 GPa). With 0.075 me it predicts A(10 K)/A(2 K) = 0.80 against 0.29 measured (figures/mass_forward_model.png).

**Literature.** Ref. [3] reports 0.15 me [C-002] and ref. [5] about 0.11 me [C-003]. Using an average inverse field is usual where oscillations fill the window [C-007].

**Alternatives.** Transforms cut to lower fields give smaller masses (about 0.09-0.11 me if everything above 6 T is removed), but keep under a tenth of the amplitude plotted in Figs. 2(b) and 3(a). None gives 0.075 me. A temperature-dependent background or Dingle term cannot be checked, since the traces above 2 K are not shown.

**Standard practice.** State the window and the field used (P-5, P-10).

**Strongest reading.** With the paper's own transform, the data imply m* of about 0.21-0.22 me.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); paper: Fig. 3(a); C-002; C-003
- **Would settle it:** Refit A_T with the field window restricted to where oscillations are resolved, and quote the window.
- **Summary:** The plotted oscillations, transformed as in Fig. 2(b), give m* of about 0.21-0.22 me; 0.075 me matches using 3.5 T, where no oscillations are visible.

### B-05: Effective mass barely changes

**Claim (verbatim).** "We present pressure-dependent Shubnikov-de Haas (SdH) quantum oscillation measurements which show minimal changes in frequency and effective mass but a large increase in the scattering rate." (Introduction, p. 1)

**Internal evidence.** The forward check of B-04 gives m*(2.08)/m*(0) = 1.05-1.08; the paper's fits give 0.93. Both are 'minimal'. This verdict covers frequency (B-01) and mass; the scattering rate is B-08.

**Literature.** None needed.

**Alternatives.** A common error in the field used cancels in the ratio when both pressures use one window.

**Standard practice.** Only two pressures (P-9).

**Strongest reading.** The cyclotron mass changes by less than about 15 % between the two pressures.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Summary:** The mass ratio is near 1 whichever field window is used, although the absolute values are wrong.

### B-06: Ambient Dingle temperature of 25 K

**Claim (verbatim).** "At 0 GPa, TD = 25 ± 4 K, consistent with [5]." (Sec. III, p. 2, Fig. 3(b))

**Internal evidence.** Refitting the extrema of Fig. 2(a) with m = 0.075 me gives 25.0 ± 4.4 K, reproducing the number. But the Dingle slope fixes the product m*·TD; with m* = 0.21 me the same slope gives TD of about 8 K. The quoted ±4 K leaves out the mass.

**Literature.** Ref. [5] quotes no TD value in its main text. The slopes of its Fig. 3(c) with m* ≈ 0.11 me imply roughly 17-33 K, while its Fig. 3(d) values imply about 1-2 K [C-003].

**Alternatives.** None.

**Standard practice.** Quote the slope or the quantum mobility, which do not depend on m* (P-2).

**Strongest reading.** The Dingle slope at ambient pressure is about 27 T (quantum mobility π/27 T^-1, about 0.12 m²/Vs).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2(a); paper: Fig. 3; C-003
- **Would settle it:** Refit with the corrected m*.
- **Summary:** TD scales as 1/m*, and the mass used is contradicted by the data; the data give about 8 K.

### B-07: Dingle temperature of 42 K at 2.08 GPa

**Claim (verbatim).** "At 2.08 GPa, TD = 42 ± 3 K." (Sec. III, p. 2, Fig. 3(b))

**Internal evidence.** Reproduced as 43 ± 4 K with m = 0.070 me. With m* = 0.22 me it becomes about 13 K. The text gives ±3 K and Fig. 3(b) ±4 K.

**Literature.** None cited.

**Alternatives.** None.

**Standard practice.** As B-06.

**Strongest reading.** The Dingle slope at 2.08 GPa is about 44 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2(a); paper: Fig. 3(b)
- **Would settle it:** Refit with the corrected m*.
- **Summary:** Same mass dependence as B-06; the data give about 13 K.

### B-08: Dingle temperature rises significantly

**Claim (verbatim).** "Together with a decrease of the upper critical field and significant increase in the Dingle temperature, the pressure-induced changes point to a weakening of the band inversion" (Abstract (the observation; the inference is D-04))

**Internal evidence.** The Dingle slope rises from about 27 T to 44 T, and my refit of the Fig. 2(a) extrema gives 25 ± 4 and 43 ± 4 K at the paper's masses. At equal mass TD rises by a factor of about 1.6-1.7, about 3 standard errors. Intermediate pressures, not analysed in the paper, give 27-34 K (±6-8 K) at m = 0.075 me.

**Literature.** None needed.

**Alternatives.** The rise could come from added disorder or strain in the crystal (D-01); that concerns cause.

**Standard practice.** Two end points of one crystal (P-9).

**Strongest reading.** The damping field, and so 1/τ_q at constant mass, is about 1.7 times larger at 2.08 GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); paper: Fig. 3(b)
- **Summary:** The relative rise holds for any common mass; the absolute values do not (B-06, B-07).

### B-09: TD compared with other materials

**Check.** The cited values are as reported: 10 ± 1 K [C-008] and 11.2-26.1 K [C-007]; large TD in cuprates [C-009] is also as stated. But this work's 25 K rests on m* = 0.075 me; at 0.21 me it is about 8 K, below those values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04, B-06
- **Basis:** C-007; C-008
- **Would settle it:** Recompute TD with the corrected m*.
- **Summary:** The comparison depends on a TD that changes with the corrected mass.

### B-10: Condition for seeing oscillations

**Check.** The inequality is reversed: Landau levels are resolved when ωcτ is of order 1 or larger, and the paper's own Dingle factor damps as exp(−π/ωcτ). Eq. (3) is also printed with a positive exponent, opposite in sign to Eq. (4). The fits use the correct sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (4)
- **Would settle it:** Correct both.
- **Summary:** The inequality and the sign in Eq. (3) are misprinted; Eq. (4) and the fits are unaffected.

### B-11: Orientation change would need about 45°

**Check.** Fig. 4(c) of ref. [5] shows the normalized amplitude falling from about 0.7 at 15° to about 0.27 at 30° [C-003]: a factor near 0.4 needs only 15-35°, depending on the unstated starting angle. A large rotation is still unlikely, and a pure orientation change would not explain a steeper Dingle slope, since ref. [5] finds the slope depends only moderately on angle.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** State the field direction in the crystal and check it after unloading.
- **Summary:** Ref. [5] shows that a much smaller rotation than 45° could reduce the amplitude as observed.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-08, B-11
- Registry changes made in this phase: splits or merges, or none: none
