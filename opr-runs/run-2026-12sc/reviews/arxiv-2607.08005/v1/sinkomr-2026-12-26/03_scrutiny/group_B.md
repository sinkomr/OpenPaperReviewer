# Group B: Thermal-conductivity measurements

### B-01: Plain Pb response

**Check.** Fig. 4a gives κ = 4.2 W/(K m) rising to 11.8 W/(K m) (±0.3), with the step between about 500 and 800 Oe. For comparison, Hc(2 K) = 803 × [1 − (2/7.2)²] = 741 Oe from the Hc(0) in [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values and field agree with Fig. 4a.

### B-02: Agreement with 3N-Pb

**Check.** [C-003] Fig. 2a shows 3N-Pb wire at 2.5 K going from about 6 to 13.4 W/(K m); 5N-Pb in [C-003] and [C-002] is in the hundreds or more. The paper's 4.2 and 11.8 at 2.0 K are consistent with that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the cited 3N-Pb data at a slightly different temperature.

### B-03: ARB shortens mean free path

**Check.** The reduction relative to 5N-Pb is large, but no 5N-Pb specimen before ARB was measured here, and the Methods do not say the plain Pb went through the 15 cycles. The paper hedges with "probably" (P-8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2, §4
- **Would settle it:** κ and residual resistivity of the 5N starting plate and of ARB-processed plain Pb.
- **Summary:** A plausible cause that was not isolated.

### B-04: No remanent difference in plain Pb

**Check.** Fig. 4a: κini 4.2, κfin 4.1 W/(K m); hysteresis only between about 400 and 700 Oe (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 4a.

### B-05: Nonvolatility with less than 1 vol% Fe

**Claim (verbatim).** "κ does not return to κini below Hc for decreasing H but sustains the higher value, which occurs even by the addition of Fe particles less than 1 vol%." (§2.2, p. 6, Fig. 4b)

**Internal evidence.** Fig. 4b: κini = 6.1 and κfin = 12.9 W/(K m) for 0.7 vol%, a ratio of 2.11 (nonvolatile MTSR 111%). Plain Pb (Fig. 4a) shows none, and all five Fe specimens show it (Fig. 4b–f).

**Literature.** Remanent high-κ states after a field cycle are reported for Sn–Pb composites [C-001].

**Alternatives.** Flux trapping by any inclusion or defect, with no role for ferromagnetism, would give the same observation; this bears on the mechanism (D-07), not on the observation. A drifting or unsettled κ at return could also give a difference; the smooth down-sweep and the null in plain Pb argue against it.

**Standard practice.** One specimen, one field cycle, one temperature; no time stability or repeat cycle is shown (P-16, P-22). These limit how general the observation is, but not that it was seen.

**Strongest reading.** A specimen with 0.7 vol% Fe retained about twice its initial κ after one 1500 Oe cycle at 2.0 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Summary:** The raw κ(H) data show it, against a plain-Pb null.

### B-06: κini falls with Fe content

**Claim (verbatim).** "As the Fe ratio increases, κini which mainly reflects κph decreases due to the enhanced phonon scattering by the dispersed Fe particles." (§2.2, p. 6)

**Internal evidence.** Read from Fig. 4 and Fig. 5a, κini (W/(K m)) is 4.2, 6.1, 4.5, 2.7, 3.2, 2.7 for 0, 0.7, 3.6, 6.2, 8.7, 12.3 vol%. It rises on adding the first 0.7 vol%, does not fall below plain Pb until 6.2 vol%, and is not monotonic above it. κ was not separated into phonon and electron parts, so "mainly reflects κph" is assumed.

**Literature.** No cited source covers Pb–Fe at these conditions.

**Alternatives.** Matrix differences between specimens (grain size, strain, impurity content) move κini by amounts comparable to the trend: the normal-state κ of these specimens varies by a factor of three (B-07).

**Standard practice.** One specimen per composition with no uncertainty cannot establish a trend of this size (P-16, P-18).

**Strongest reading.** The three specimens with 6.2–12.3 vol% Fe had κini about 25–35% below the single plain-Pb specimen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5a
- **Would settle it:** Several specimens per composition, with the Wiedemann–Franz electronic part subtracted using resistivity of the same specimens.
- **Summary:** The data are not monotonic and the phonon part was never isolated.

### B-07: Normal-state κ raised by the conductivity of Fe

**Claim (verbatim).** "κ above Hc tends to increase owing to the higher κ of pure Fe" (§2.2, p. 6)

**Internal evidence.** κ at 1500 Oe (W/(K m)) is 11.8, 22.6, 22.1, 16.8, 36.7, 24.3 for 0 to 12.3 vol%. For isolated spheres in a matrix, the Maxwell (Maxwell–Garnett) result, Eq. (13) of [C-005], gives κ_eff/κ_m = (1+2f)/(1−f) for infinitely conducting particles (calculation; a dilute result for well-separated particles, not a rigorous bound for clustered or percolating ones): 1.02 at f = 0.007 and 1.29 at f = 0.087, that is 12.1 and 15.2 W/(K m). Observed: 22.6 and 36.7, ratios 1.92 and 3.11. The 6.2 vol% specimen also has lower κ than the 3.6 vol% one. So the conductivity of the Fe cannot produce the increase in the particle geometry that Fig. 3 shows.

**Literature.** The quoted κ of pure Fe [35], [36] could not be read [C-006, C-007]; the bound does not depend on it. The paper quotes it for 5N Fe, while the powder is 3N and 3–5 µm.

**Alternatives.** Elongated particles aligned with the heat flow could exceed the spherical bound: roughly κ_eff/κ_m ≤ 1 + f/[(1−f)N] with depolarizing factor N, which needs N ≈ 0.045 at 8.7 vol% and ≈ 0.008 at 0.7 vol% (from 1 + f/[(1−f)N]) (calculation). Fig. 3 shows compact particles, and the 10 K moments in Fig. 6a give an effective N ≈ 0.17 at 8.7 vol% (field direction not stated). The ordinary explanation is a different Pb matrix in each specimen: κ_n = 11.8 W/(K m) at 2 K corresponds by Wiedemann–Franz to a residual resistivity of about 0.4 µΩ cm, far from 5N-Pb behaviour, so processing differences have ample room to change it. Geometry-factor error is another. Nothing in the paper excludes these.

**Standard practice.** Effective-medium comparison (P-23), repeat specimens (P-16) and resistivity on the same pieces are the normal checks.

**Strongest reading.** The hybrids as measured had higher normal-state κ than the one plain-Pb specimen, by factors of 1.4–3.1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4; C-005
- **Would settle it:** Residual resistivity of each κ specimen, and plain-Pb control specimens processed identically, to separate matrix from particle contributions.
- **Summary:** The increase is far above what isolated Fe particles can give, even with infinite conductivity.

### B-08: Nonvolatility grows with Fe content

**Claim (verbatim).** "the nonvolatility becomes pronounced as the Fe ratio increase, resulting in the higher κfin values at H = 0 Oe." (§2.2, p. 6)

**Internal evidence.** κfin (W/(K m)) is 12.9, 18.1, 13.8, 26.3, 18.2 for 0.7 to 12.3 vol%: higher on the whole but not ordered. The nonvolatility factor is 0.41, 0.77, 0.79, 0.69, 0.72: it rises up to 3.6 vol% and is then flat within specimen scatter.

**Literature.** No outside source applies.

**Alternatives.** Specimen-to-specimen matrix variation accounts for the non-monotonic κfin.

**Standard practice.** One specimen per composition (P-16).

**Strongest reading.** Nonvolatility is much stronger at 3.6 vol% and above than at 0.7 vol%; no further ordering is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5a, 6d
- **Would settle it:** Repeat specimens across the composition series.
- **Summary:** The trend saturates by 3.6 vol% and κfin is not monotonic.


## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06, B-07
- Registry changes made in this phase: none
