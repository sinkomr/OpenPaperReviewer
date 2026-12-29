# Group A: Alignment statistics and its comparison

### A-01: Zero-twist locking

**Claim (verbatim).** "Here we show that Pb(111) nanoislands on graphene instead lock to zero twist." (Abstract)

**Internal evidence.** Fig. 1d and the deposited table agree: 239 retained readings, 188 exactly 0°, configuration means within 1° (recomputed from C-002). Fig. 2d gives an independent test on 20 crossings.

**Literature.** The paper cites Ref. [25] for island morphology. Only its abstract was reached [C-008]; it does not mention orientation.

**Alternatives.** Growth history: excluded by realignment after transfer to a new domain. Tip-imposed angle: excluded by pushes within one domain that leave the angle unchanged. Scanner distortion: island and lattice are imaged with one calibration, so it cannot mimic a common zero.

**Standard practice.** Two tests that fail differently (as-grown statistics, transfer) satisfy P-8. No calibration uncertainty is given (P-3), which does not matter for a 21° contrast.

**Strongest reading.** Clean, isolated islands align with the local zigzag direction to about 1°.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d, Fig. 2d; C-002
- **Summary:** 239 readings on 59 island–domain configurations cluster at zero, and 20 boundary crossings follow the local lattice.

### A-02: All islands within 1°

**Claim (verbatim).** "we find that all islands lie within 1◦ of the local graphene zigzag direction." (Abstract; Sec. II.A)

**Internal evidence.** Headline is set to no: the conclusion rests on A-01, not on the word "all". The 59 retained configurations lie within 1°. The 45 exclusions are listed with reasons (Methods; SI S5). In the deposited table (C-002) they include readings of −3.5° to +2° (island 26, adsorbate), −4° (island 45, adsorbate), +2° to +4° (island 33, domain orientation called ambiguous), +2° (two islands in contact), +3° (pinned island) and −7° (boundary). SI S5 gives the effect on the mean only for the four boundary readings.

**Literature.** No outside source bears on this.

**Alternatives.** Adsorbates, contact or pinning could hold an island off zigzag, which is a physical reason to exclude. The paper does not say whether the rules were fixed before the angles were read.

**Standard practice.** P-5: reasons and counts are disclosed; the excluded angles and the timing of the rules are not stated.

**Strongest reading.** All retained (clean, isolated, unambiguous-domain) island–domain configurations lie within 1°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S5; C-002
- **Would settle it:** Plot the excluded angles beside Fig. 1d and state when the exclusion rules were fixed.
- **Summary:** True of the retained set only; several excluded islands sit 2° to 4° from zigzag, which the abstract does not say.

### A-03: Mean and repeatability

**Check.** Recomputed from C-002 for the retained rows: 239 readings, 42 islands, 38 domains, 9 samples, 59 configurations; mean −0.005°, s.d. 0.31°, s.e.m. 0.040°, pooled within-configuration s.d. 0.39°. All agree with the text. Readings are integers or half degrees, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the deposited table: mean −0.005°, s.e.m. 0.04°, pooled repeatability 0.39°.

### A-04: No size or thickness dependence

**Check.** Spearman coefficients recomputed from C-002 are −0.291 and −0.234, as printed. The size p-value of 0.06 is borderline and the Pearson thickness value 0.047 is disclosed (SI S5); either trend is below the 1° reading step, so the statement stands as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Rank correlations reproduce (−0.29, −0.23); the size trend is borderline but spans under 1°.

### A-05: Novaco–McTague prediction

**Claim (verbatim).** "applied to this interface, the construction gives 21◦ with Pb as the compliant partner and 12◦ with graphene, never zero twist" (Sec. I; SI S7)

**Internal evidence.** Recomputed Eq. S1: z = 1.2174, η = 3.83 gives 9.0° from armchair (21.0° from zigzag); z = 1.423, η = 1.56 gives 12.3°. SI S7 pairs the graphene vector with the second Pb star (nearest |q|). SI S16 then uses the first star and states that the second-star coupling is about 6% of it. With the first star (z = 2.073/2.949 = 0.703, η = 3.83) Eq. S1 gives cos θ = 0.972, θ ≈ 13.5°. In-plane energy minimisation in SI S7 gives about 20° for Pb and 8–13° for graphene.

**Literature.** Ref. [11] record matches [C-009]; the formula was checked here by arithmetic, not against the source.

**Alternatives.** Not applicable: this is a calculation.

**Standard practice.** A harmonic choice that sets the predicted angle should be tied to its coupling strength (P-9).

**Strongest reading.** In-plane theory predicts a non-zero angle for either partner; the particular value 21° depends on the harmonic chosen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI S7, SI S16; C-009
- **Would settle it:** State the NM angle for each Pb star together with its Fourier coupling.
- **Summary:** Arithmetic reproduces, but the 21° relies on the second Pb star, which the paper's own model says couples weakly; the first star gives about 13.5°.

### A-06: Persistence at 77 K

**Claim (verbatim).** "The alignment also persists at 77 K" (Sec. II.A; SI S6, Fig. S7)

**Internal evidence.** Fig. S7c shows one irregular island in two domains, aligned by eye with the drawn lines. SI S6 speaks of "the islands" but gives no count or angle values, and the deposited angle table has temperatures of 4.1–4.5 K only (C-002).

**Literature.** No outside source bears on this.

**Alternatives.** Alignment retained from 4.5 K cooling history is excluded by the realignment across a boundary shown in Fig. S7c.

**Standard practice.** P-10: the number of independent islands is missing.

**Strongest reading.** At least one island stays aligned, and realigns after transfer, at 77 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7c
- **Would settle it:** Report the number of islands and their angles at 77 K.
- **Summary:** Two images of one island are shown; no number of islands or angles is given for 77 K.

### A-07: How the lattice direction was measured

**Claim (verbatim).** "The graphene lattice orientation was measured on unfiltered images whenever the atomic lattice was resolved, and otherwise after a Fourier filter that keeps only the lattice peaks." (Methods, p. 9; SI S5)

**Internal evidence.** In measurements.csv (C-002) the column zigzag_method reads "from graphene-graphene moire" for 29 retained readings (domains D-030, D-033, D-034, D-035) and for excluded readings on D-031, whose exclusion reason is an ambiguous orientation and whose angles are 2° to 4°.

**Literature.** The deposited data are the only source.

**Alternatives.** The moiré images might also resolve atoms; the table's label says otherwise and the paper gives no conversion from moiré direction to lattice direction.

**Standard practice.** P-11: deriving a lattice direction from a moiré needs a stated geometry and twist sense. About 210 readings remain by the described route and still cluster at zero, so no conclusion changes.

**Strongest reading.** Most directions were measured on the lattice; 29 came from the moiré.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: SI S5
- **Would settle it:** Describe the moiré route and its angular uncertainty, or re-measure those domains on the atomic lattice.
- **Summary:** The deposited table marks 29 of the 239 retained readings as taken from the graphene–graphene moiré, a route the paper does not describe.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
