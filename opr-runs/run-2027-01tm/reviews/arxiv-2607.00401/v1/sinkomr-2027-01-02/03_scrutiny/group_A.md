# Group A: Samples and measured transport coefficients

### A-01: Curie temperatures agree with earlier work

**Check.** SI Fig. S2 gives T_C = 175, 170, 167, 161, 156 K from dρ_xx/dT; Shen et al. report 175 K to 150 K from magnetization [C-006]. The SI states that the values are slightly higher because the method differs, which covers the ≤ 6 K gap. The x = 0.20 value comes from a broad feature, not a peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Transition temperatures follow the earlier series within a stated method difference.

### A-02: Negative Seebeck coefficient means electrons dominate

**Claim (verbatim).** See registry (p. 4).

**Internal evidence.** S_xx < 0 at all temperatures (Fig. 1d).

**Literature.** Co3Sn2S2 is a compensated semimetal. Liu et al. note that its Seebeck sign "depends on the competing contributions by occupied and unoccupied states" and read the negative value as a longer electron-like mean free path, not as a majority of electrons; their Fe-doped samples have more holes than electrons from Hall fits [C-004].

**Alternatives.** Unequal mobilities or energy-dependent scattering give S_xx < 0 with equal or hole-majority densities. Nothing in the paper separates these.

**Strongest reading.** Electron-like states dominate the Seebeck response. That is not the same as electrons being the majority carriers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-004
- **Would settle it:** a two-band fit of the ordinary Hall conductivity on these crystals.
- **Summary:** The sign shows which carriers dominate thermopower, not which are more numerous.

### A-03: Seebeck coefficient enhanced near room temperature with Fe

**Claim (verbatim).** See registry (p. 4).

**Internal evidence.** Read from Fig. 1d at 300 K: −58, −45, −47, −68, −76 µV/K for x = 0, 0.05, 0.10, 0.15, 0.20. |S_xx| first falls, then exceeds the x = 0 value only at x = 0.15 and 0.20.

**Standard practice.** The sentence goes on to suggest a good longitudinal thermoelectric; no thermal conductivity or zT is given.

**Strongest reading.** At 300 K |S_xx| is about 17 % and 31 % larger than undoped for x = 0.15 and 0.20.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** the plotted values at 300 K in a table.
- **Summary:** The rise is not monotonic: light doping lowers the magnitude.

### A-04: Large anomalous Hall response

**Check.** ρ_yx^A reaches 40–78 µΩ cm (Fig. 1e, SI Fig. S3). Recomputing σ = ρ_yx/(ρ_xx² + ρ_yx²) at 2 K gives ≈ 1030, 1460, 2050, 1410, 840 Ω⁻¹ cm⁻¹, matching Fig. 3a. This agrees with earlier reports of large values in this family [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hall data are shown and consistent between Figs. 1, 3a and S3.

### A-05: Nernst signal changes sign with Fe content

**Claim (verbatim).** See registry (p. 4).

**Internal evidence.** SI Fig. S4 shows hysteretic S(H) loops whose polarity reverses between x = 0.05 and 0.10, while the Hall loops (Fig. S3) keep one polarity. The loops are raw enough to see the jump directly.

**Literature.** Liu et al. find that Fe doping does not change the sign of the Nernst signal in self-flux crystals up to y = 0.28, and that Ni doping does [C-004]. So the reversal is a property shown for these crystals; the paper says as much when it reports the disagreement (A-08).

**Alternatives.** Contact geometry or wiring reversal between samples would flip the overall sign; the sign change with temperature within x = 0.05 and 0.20 (A-06) and the smooth trend across five crystals argue against it.

**Strongest reading.** As written, for these crystals. The figure labels the quantity S_xy while text and captions call it S_yx; the two differ by a sign, so the convention needs stating.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hysteresis loops show the reversal directly in these crystals.

### A-06: Sign change with temperature at x = 0.05 and 0.20

**Check.** Fig. 1f and SI Fig. S4b,e show crossings near 125–130 K for both compositions, with the loops reversing polarity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the field loops.

### A-07: Undoped result consistent with Ref. [8]

**Claim (verbatim).** See registry (p. 5).

**Internal evidence.** In Fig. 2a the Ref. [8] curve and the x = 0 curve both go from negative at low T to positive near 150 K. They differ in size: at 50 K about −0.55 against −1.5 A m⁻¹ K⁻¹; zero crossing near 75 K against 103 K; at 100 K about +0.75 against −0.17.

**Literature.** Ding et al. show five crystals; the plotted curve matches their lowest-mobility one. Their five span minima of about −0.6 to −1.1 and crossings from about 70 to 100 K [C-001], so the x = 0 crystal here lies at or beyond the edge of their range, below about 100 K.

**Alternatives.** Different impurity content (Ding's explanation for their spread) or error in one of the four coefficients; the difference of two large terms amplifies small errors.

**Strongest reading.** Same shape and sign change, with differences up to about 1.1 A m⁻¹ K⁻¹.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-001
- **Would settle it:** a second x = 0 crystal, or error bars on both curves.
- **Summary:** Qualitative agreement; the values differ by up to about 1 A/(m K).

### A-08: Disagreement with Liu et al. on Fe doping

**Check.** Liu et al. grew Fe-doped crystals by self-flux, report that the Nernst signal keeps its sign with Fe doping, and attribute differences from Shen et al.'s Sn/Pb-flux crystals to growth method [C-004]. The paper reports this accurately, with "may".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The disagreement exists and is reported as such.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
