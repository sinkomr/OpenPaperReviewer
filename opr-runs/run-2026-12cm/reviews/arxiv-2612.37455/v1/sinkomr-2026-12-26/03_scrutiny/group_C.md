# Phase 3: Group C, 4 BL device and topological surface states

### C-01: Same fundamental field

**Claim (verbatim).** "The fundamental field of the Shubnikov-de Haas oscillations is the same in both the 100 BL and the 4 BL devices, 41.2±0.4 T" (Abstract, p. 1)

**Internal evidence.** 100 BL: 1/B fit of even-indexed minima gives F = 83 ± 2 T (Bf = F/2 = 41.5 ± 1). 4 BL maxima at 27.8, 20.7, 16.7, 13.3, 10.3 T, indexed 3, 4, 5, 6, 8, give F = 80 ± 2 T (40 ± 1). 4 BL minima give F = 81 ± 6 T (the four above 14 T; adding the 11.3 T feature as index 6 gives 70 ± 6 T, but that feature lies between the ν = 6 and ν = 8 maxima and is not a reliable index). Table I quotes ±0.6 and ±1.3 T; the abstract ±0.4 T has no stated combination. A Fourier transform is mentioned but not shown.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None needed for similarity; equality at the 1% level is not established.

**Standard practice.** Show the FFT and a free fit with uncertainty (P-10). (Items: P-2, P-7, P-10.)

**Strongest reading.** Both films have Bf of about 40–41 T and agree within the ±1.3 T that Table I gives for the 4 BL film.

**Strongest reply from the paper.** Sec. III A (p. 9) says the two are identical "within the ±1.3 T error bar". That is what the data support; the abstract and Sec. V quote ±0.4 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d, Table I; C-017
- **Would settle it:** FFT spectra of both devices and free fan fits.
- **Summary:** The two films agree within about ±1.3 T (a few per cent), not to the ±0.4 T quoted in the abstract.

### C-02: Least-squares fit of 4 BL

**Claim (verbatim).** "A least square fit to the gradient and intercept gives the fundamental field as 41.2 T in good agreement with a Fourier transform of the oscillations" (Sec. III A, p. 9)

**Internal evidence.** Points read from Fig. 2d, (1/B, n) = (0.0320,2), (0.0411,3), (0.0539,4), (0.0684,5), (0.0849,6): free slope 74 ± 5 T (Bf = 37), intercept −0.17 ± 0.27. Raw-data minima (31.22, 24.34, 18.57, 14.62, 11.34 T) give 70 ± 6 T and 0.02 ± 0.35. The fifth point lies between the maxima at 13.3 T (ν = 6) and 10.3 T (ν = 8), so it is not a half-integer position of index 6. The four others give slope 81 ± 6 T (Bf = 40.6 ± 3) and intercept −0.47 ± 0.30 (1 s.e.). The drawn line has its slope near 82.4 T.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None that changes the verdict beyond what is described above.

**Standard practice.** Report the fitted points, slope and intercept with uncertainty, and any constraint. (Items: P-5, P-10.)

**Strongest reading.** A fit to the four minima above 14 T gives Bf ≈ 41 T and intercept −0.5, with about ±3 T and ±0.3 uncertainty.

**Strongest reply from the paper.** Sec. III A (p. 9) says the filling-factor-6 feature is obscured by parallel hole conduction. That justifies leaving out the fifth point, after which the stated values are recovered; Fig. 2d nevertheless plots it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; C-017
- **Would settle it:** Report the points used, the free fit and its uncertainty.
- **Summary:** The stated 41.2 T and −0.5 follow only if the fifth plotted point is left out, and carry no uncertainty.

### C-03: π Berry phase

**Claim (verbatim).** "This nontrivial TSS has a measured geometric Berry phase of π." (Abstract, p. 1)

**Internal evidence.** F from the 4 BL maxima (indices 3, 4, 5, 6, 8) is 80 ± 2 T with intercept 0.12 ± 0.14; the four minima above 14 T give 81 ± 6 T and −0.47 ± 0.30. So ρxx has maxima near integer and minima near half-integer F/B, opposite to the 100 BL film. Turning that into a Berry phase needs the minima to mark gaps in σxx. σxx formed from the Fig. 3 data does have its minima at the ρxx minima, but that tensor comes from contacts whose ρxx and ρxy are not consistent on field reversal (A-03), at one angle. The fit uses only three or four oscillations near the lowest levels, and Fig. 2d plots a fifth point that does not fit (C-02).

**Literature.** Ando: index σxx minima; fan analysis on resistivity is unsafe unless |σxy| is well separated from σxx [C-001].

**Alternatives.** (i) Contact mixing or inhomogeneous current altering the ρxx contrast; field reversal changes the size of ρxx but not the minima positions seen. (ii) Zeeman shifts of levels near the quantum limit; at EZ/ħωc ≈ 1.6 the first-harmonic spin factor does not change sign, so this is not by itself an explanation. (iii) A conventional 2DEG with an unreliable tensor. (iii) is not excluded.

**Standard practice.** σxx from a reliable tensor, free fit over a wide index range, a second device (P-10, P-11). (Items: P-3, P-4, P-6, P-10, P-11, P-13.)

**Strongest reading.** 4 BL ρxx oscillations (F ≈ 80 T) are shifted by half a period from those of the 100 BL film, as a π phase would give. That this is the geometric Berry phase of a topological surface state is not shown.

**Strongest reply from the paper.** Figs. 2c, 2d and 3 show maxima at integer and minima near half-integer filling, and the minima stay sharp after symmetrization. This answers the objection that no phase shift is seen, so the narrower statement stands; it does not identify the carriers (C-05).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c,d, 3; C-001; C-017
- **Would settle it:** Antisymmetrized ρxy and symmetrized ρxx on a 4 BL sample with reciprocal contacts, converted to σxx, with a free fan fit.
- **Summary:** A half-period phase shift in 4 BL ρxx is shown; reading it as a measured Berry phase of a topological surface state is not.

### C-04: Semimetal-to-TSS transition

**Claim (verbatim).** "The 4 BL device correspondingly shows a semimetal-to-TSS transition in applied perpendicular magnetic field, at the same transition magnetic field as the 100 BL device" (Abstract, p. 1)

**Internal evidence.** Oscillation amplitude grows from tens of Ω below 12 T to hundreds above 15 T; minima continue through 15 T down to 7–11 T on the log scale of Fig. 6. No 0° Hall trace of the 4 BL device is shown. The raw 0° 4 BL Hall signal stays of order 2–5 kΩ above 15 T with no step. The identification rests on the Berry phase (C-03).

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Ordinary growth of SdH amplitude with field (Dingle and thermal factors) in the same carriers; the integer-F/B maxima continue below 15 T.

**Standard practice.** A change in the Hall tensor or carrier count at the transition field. (Items: P-3, P-4, P-6, P-13.)

**Strongest reading.** ρxx oscillations of the 4 BL device become large above about 13–15 T.

**Strongest reply from the paper.** Sec. IV A (p. 11) defines the 4 BL transition by the appearance of the π phase. But the maxima at 13.3 and 10.3 T, below 15 T, also sit at integer F/B, so the deposited data show no change of phase at 15 T. The objection stands.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3, 6; C-017
- **Would settle it:** Reliable 4 BL Hall data at 0° analysed with a two-band model through 15 T.
- **Summary:** Only the growth of ρxx oscillations marks a change near 15 T; nothing identifies the state above it as a topological surface state.

### C-05: One surface band at Γ

**Claim (verbatim).** "leaving one band of surface states at Γ the center of the surface projected Brillouin zone." (Abstract, p. 1)

**Internal evidence.** The paper uses gs = 2 in Eq. (2) and draws pairs of spin-split levels n↑, n↓ (Fig. 5) for both films. A single helical Dirac cone has no spin partner: its levels are one n = 0 level and one level per |n| on each side [C-001, spin degeneracy 1 versus 2]. The 4 BL tilted-field behaviour is reported as the same as in the 100 BL quantum well. With two surfaces, Sec. IV allows gv = 2, which would double the density (C-10).

**Literature.** Ref. 14 ARPES shows both S1 and S2 crossing the Fermi level along Γ–M in 4 BL films (three crossings) [C-002].

**Alternatives.** A quantum-well or interface 2DEG; two surfaces in parallel.

**Standard practice.** Gate or thickness dependence separating surface from confined states. (Items: P-4, P-13.)

**Strongest reading.** The 4 BL device has an oscillating carrier population of about 2e12 cm^-2 if spin-resolved, of unidentified origin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV A, Table I, Fig. 5; C-001; C-002
- **Would settle it:** Gated devices or ARPES-matched densities for the same wafer.
- **Summary:** Transport does not resolve momentum, and the observed spin-pair level structure is what a spin-degenerate 2D gas shows.

### C-06: Quenched Hall effect

**Claim (verbatim).** "the Hall effect is quenched with ρxy = 288±4 Ω at ν = 5 and 215±15 Ω at ν = 4 showing quasi-minima, not quantum Hall related features." (Sec. III A, p. 10)

**Internal evidence.** The half-difference of +B and −B reproduces Fig. 3b. Each direction alone reads about +3 kΩ between 21 and 26 T (e.g. +3.3 and +2.9 kΩ at 22.7 T); antisymmetric part 0.2 kΩ. The quoted ±4 Ω cannot reflect this.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Contact mixing or inhomogeneous current flow.

**Standard practice.** Reciprocity check (P-11). (Items: P-5, P-11.)

**Strongest reading.** The antisymmetrized signal of this contact set is small there.

**Strongest reply from the paper.** Sec. II B (p. 7) says Hall mixing was removed by taking the difference of the two field senses, the standard remedy. It does not show that the remainder is intrinsic when ρxx itself differs between field senses (A-03) and the odd part is about a tenth of the raw signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-017
- **Would settle it:** A second 4 BL device or contact set with ±B data.
- **Summary:** The small value is the difference of two large signals of the same sign, so it is not shown to be a property of the sample.

### C-07: No quantum Hall plateau in 4 BL

**Check.** No plateau appears in the trace shown; A-03 limits what that says about the sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** No plateau appears in the trace shown; A-03 limits what that says about the sample.

### C-08: 4 BL semimetallic Hall density

**Claim (verbatim).** "Below BT the semimetallic Hall constant is 198±17 Ω/T corresponding to N−P = 3.18±0.28×1012 cm-2 from Eq. (1)." (Sec. III A, p. 10)

**Internal evidence.** 1/(e·198) = 3.15e16 m^-2. 26Nov10, 0°, 1–10 T slope: 182 Ω/T. Fig. 3b slope 1.3–10 T: 137 Ω/T per total field, 154 per perpendicular field (27°), although the sentence sits in the Fig. 3 paragraph.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None that changes the verdict beyond what is described above.

**Standard practice.** Checklist items P-2, P-7. (Items: P-2, P-7.)

**Strongest reading.** RH between about 150 and 215 Ω/T across contact sets and sweeps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3b; C-017
- **Would settle it:** State the sweeps and contacts averaged.
- **Summary:** Raw 0° data give about 180 Ω/T and Fig. 3b about 135–155 Ω/T, so the density depends on which contacts and sweep are used.

### C-09: Integer maxima in 4 BL

**Check.** Maxima at 27.8, 20.7 and 16.7 T match F/B = 3, 4, 5 with F ≈ 82 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Maxima at 27.8, 20.7 and 16.7 T match F/B = 3, 4, 5 with F ≈ 82 T.

### C-10: Two surfaces explain factor of two

**Claim (verbatim).** "The two TSSs with the similar carrier density on each Bi0.85Sb0.15 surface … can explain the factor of two difference in carrier density from the Hall effect and the Shubnikov-de Haas effect." (Sec. IV A, p. 13)

**Internal evidence.** 3.93 versus 1.98e12 cm^-2 uses P borrowed from the 100 BL film. Two parallel surfaces would above 15 T still contribute 2 × 1.98e12 unless one stops conducting. "Eq. (2) behaves as if gv = 2" would give N = 4.0e12 from Bf = 41.2 T, against Table I (N = 1.98e12).

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Extra bulk, interface or substrate carriers; mixing in RH.

**Standard practice.** Gate dependence or single-surface control. (Items: P-4, P-7.)

**Strongest reading.** The 4 BL low-field RH implies more net electrons than the high-field oscillation density.

**Strongest reply from the paper.** Sec. IV A (pp. 12–13) offers this as one of four possibilities ("could be") and says it relies on P being equal in both wafers. No conclusion of the paper rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A
- **Would settle it:** Top-gated device.
- **Summary:** No measurement separates two surfaces, and the hybridized variant (gv = 2) contradicts the gv = 1 density used elsewhere.

### C-11: S1 pockets seen by ARPES

**Claim (verbatim).** "The presence of these states in thin layer Bi0.85Sb0.15/InSb(111) has already been identified in ARPES measurements [14]." (Sec. IV A, p. 12)

**Internal evidence.** Ref. 14 reports that the Fermi-level S1 pockets toward M are absent in thin films and reappear only between 10 and 30 BL.

**Literature.** Corbae et al. (arXiv:2409.11705v1), Fig. 2 caption: "The reemergence of S1 at the Fermi level happens between 10 and 30 BL"; abstract: pockets from the surface states disappear as the bulk gap increases [C-002]. Preprint version read; it is the version the paper cites.

**Alternatives.** None that changes the verdict beyond what is described above.

**Standard practice.** Checklist items P-4. (Items: P-4.)

**Strongest reading.** Ref. 14 shows S1 and S2 in thin films, not S1 electron pockets near M at 4 BL.

**Strongest reply from the paper.** Sec. IV A (p. 12) lists this as one of four possible sources of the extra carriers, and p. 13 concludes that the states towards M are depopulated at high field. The conclusions stand once the attribution to Ref. 14 is corrected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** ARPES of the 4 BL transport wafer at the Fermi level near M.
- **Summary:** Ref. 14 reports that the Fermi-level S1 pockets toward M are absent in thin films and reappear only between 10 and 30 BL.

### C-12: No valley degeneracy in S1

**Check.** No six-fold splitting is visible, and Ref. 14 also finds no S1 pockets near M at 4 BL.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-002
- **Summary:** No six-fold splitting is visible, and Ref. 14 also finds no S1 pockets near M at 4 BL.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05
- Registry changes made in this phase: none
