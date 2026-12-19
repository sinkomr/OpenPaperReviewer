# Group B: Resistivity

Re-read for this group: pp. 4-6, Fig. 3 (rendered and viewed), Fig. S7, Table S1.

Values read from Fig. 3(d) (ρ300K) and Table S1 (ρ0) and used below. Sheet resistance Rs = ρ/t, computed with the film thickness as the paper does for ρ:

| t (nm) | ρ300K (10⁻⁴ Ω cm) | Rs(300 K) (Ω) | ρ0 (µΩ cm, Table S1) | Rs(2 K) (Ω) |
|---|---|---|---|---|
| 8.3 | ≈2.65 | ≈319 | 0.0681 | 0.082 |
| 11.4 | ≈1.05 | ≈92 | 0.0353 | 0.031 |
| 22.3 | ≈1.4 | ≈63 | 0.0898 | 0.040 |
| 32.5 | ≈2.05 | ≈63 | 0.0898 | 0.028 |
| 41.2 / 44.6 | ≈3.6 (41.2) | ≈87 | 0.185 (44.6) | 0.041 |
| 56.8 | ≈3.7 | ≈65 | 0.138 | 0.024 |

Calculation, 11.4 nm: Rs(300 K) = 1.05×10⁻⁶ Ω m / 1.14×10⁻⁸ m = 92 Ω; Rs(2 K) = 3.53×10⁻¹⁰ Ω m / 1.14×10⁻⁸ m = 0.031 Ω. Between 11.4 and 56.8 nm the thickness changes five-fold while Rs stays within 63-92 Ω at 300 K and 0.024-0.041 Ω at 2 K. A film of thickness-independent resistivity would give Rs falling five-fold. (Fig. 3 uses a 41.2-nm film where Table S1 lists 44.6 nm.)

### B-01: Five orders of magnitude with pO2

**Claim (verbatim).** "reducing pO2 drives a massive five-order-of-magnitude reduction in overall resistivity" (p. 4)

**Internal evidence.** Fig. 3(a): at 2 K ≈3.5×10⁻³ vs ≈7×10⁻⁸ Ω cm (4.7 orders); at 300 K ≈8×10⁻² vs ≈3×10⁻⁴ Ω cm (2.4 orders). The Fig. 3 caption says "four-order-of-magnitude". The 3×10⁻³ Torr film is not shown in Fig. 3.

**Literature.** Not needed.

**Alternatives.** Not applicable to the size of the change.

**Standard practice.** P-3.

**Strongest reading.** ~4.7 orders at 2 K, ~2.4 at 300 K, between the 3×10⁻⁴ and 3×10⁻⁵ Torr films.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(a) and caption
- **Would settle it:** stating the temperature at which the ratio is quoted and making text and caption agree.

### B-02: All films metallic to 2 K, no upturns

**Claim (verbatim).** "Across all synthesized STA films, resistivity decreases monotonically with decreasing temperature down to 2 K, confirming metallic behavior (∂ρ/∂T > 0)." (p. 4)

**Internal evidence.** The optimal and thickness-series curves (Fig. 3(a-c)) fall monotonically. The 3×10⁻⁴ Torr curve in Fig. 3(a) flattens near 10 K and rises slightly toward 2 K (≈2.8×10⁻³ to ≈3.5×10⁻³ Ω cm), as read from the log plot. No ρ(T) is shown for the 3×10⁻³ Torr film, although XPS (Fig. 2(a)) uses one.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-5.

**Strongest reading.** Films grown at 3×10⁻⁵ Torr are metallic to 2 K; the 3×10⁻⁴ Torr film shows a weak low-temperature upturn; the 3×10⁻³ Torr film is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** ρ(T) for every pO2, plotted on a linear scale below 20 K.

### B-03: Lowest resistivity and RRR ≈ 3897 at the optimum

**Check.** Fig. 3(a,b): ρ(300 K) ≈ 3×10⁻⁴ and ρ(2 K) ≈ 7×10⁻⁸ Ω cm give a ratio ≈4×10³, consistent with 3897 within plot reading. The same curve and RRR appear in Fig. 3(a) and 3(b), presumably the same film (P-6); this is not stated. As a measured ratio of nominal resistivities the claim stands; its meaning is B-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: RRR as a metric of the film's defect concentration

**Claim (verbatim).** "The residual resistivity ratio (RRR = ρ300 K /ρ2 K ), which serves as a metric for crystalline defect concentration, increases by two orders of magnitude—from 31 to 3897—as pO2 is lowered." (p. 4)

**Internal evidence.** RRR measures a film's defect scattering only if the film alone carries the current. The paper itself concludes (p. 5, B-08) that it does not. The table above shows Rs at 2 K independent of film thickness (0.024-0.041 Ω for 11.4-56.8 nm), so the 2 K resistance, the denominator of the RRR, is set by a channel that does not scale with the film.

**Literature.** [37] grew identical STA films on insulating GdScO3 and found an RRR "similar to that of SrVO3" (~1-4) and a nearly temperature-independent ρ ≈ 1×10⁻⁴ Ω cm, concluding that "the single-slab-interpretation is not valid" [C-002]. [30] reports STA films on insulating LSAT with weak-localization upturns at low temperature [C-001]. Growth of oxides on STO at low pO2 produces substrate conduction with Rsheet(300 K)/Rsheet(5 K) ~10³ [C-004].

**Alternatives.** Oxygen-vacancy doping of the STO substrate during growth at low pO2 (C-004) gives the same rise of RRR with falling pO2. Nothing in the paper excludes it: no bare-substrate or insulating-substrate control is shown (P-7, P-35).

**Standard practice.** P-24 (thickness of the conducting layer), P-35 (substrate contribution excluded by a bare-substrate control).

**Strongest reading.** The RRR of the whole film-substrate stack rises from 31 to 3897 as pO2 falls; it is not a measure of the STA film's defect concentration.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(d), Table S1, p. 5; C-002; C-004
- **Would settle it:** the same growth on an insulating substrate, and a bare STO substrate taken through the identical deposition cycle.

### B-05: RRR comparable to high-quality STA films [37]

**Claim (verbatim).** "comparable to values previously reported for high-quality STA thin films [37]." (p. 4)

**Internal evidence.** Citation only.

**Literature.** [37] reports RRR "around 10,000" for STA/STO but states that "growing identical SrTaO3 films on highly insulating GdScO3 reveals a RRR similar to that of SrVO3", i.e. that the RRR is not a film-quality figure [C-002].

**Alternatives.** Not applicable.

**Standard practice.** P-60.

**Strongest reading.** The value is comparable to [37]'s STA/STO stacks; [37] does not describe these as high-quality STA films.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** rewording the comparison to STA/STO heterostructures.

### B-06: Nominal 2 K resistivity ~10⁻⁸ Ω cm, matching [37]

**Check.** Fig. 3(a-c) show 3×10⁻⁸ to 1×10⁻⁷ Ω cm at 2 K; [37] reports "a nominal low temperature resistivity 4 orders of magnitude smaller at around 8×10-9 Ωcm" [C-002]. The paper calls the value nominal, which is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Resistivity falls as thickness falls

**Check.** Fig. 3(d): ρ300K falls from 3.7 to 1.05 (×10⁻⁴ Ω cm) between 56.8 and 11.4 nm, but the 8.3-nm film (≈2.65) is higher than the 11.4-nm film; RRR is non-monotonic as stated. The trend holds except at the thinnest film.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** stating the exception at 8.3 nm.

### B-08: Parallel channels must be included

**Check.** Supported by the paper's own thickness dependence and strengthened by the sheet-resistance table above (thickness-independent Rs at both 300 K and 2 K) and by [37], which reaches the same conclusion with an insulating-substrate control [C-002]. The paper does not separate the interface from the substrate; the claim says only that both must be considered.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: Dominant T² dependence

**Claim (verbatim).** "Because the electron-phonon coefficient B is found to be orders of magnitude smaller than the electron-electron coefficient A, the resistivity follows a dominant T 2 dependence." (p. 6)

**Internal evidence.** A (µΩ cm K⁻²) and B (µΩ cm K⁻³) have different units and cannot be compared directly; the relevant comparison is AT² vs BT³, which cross at T* = A/B. Table S1 rows that reproduce Fig. S7: 11.4 nm, T* = 0.71×10⁻⁴/4.01×10⁻⁶ ≈ 18 K; 22.3 nm ≈ 19 K; 32.5 nm ≈ 17 K. Above ~18 K the T³ term dominates; at 250 K it is ~93 % of ρ for 11.4 nm (62.7 of 67.1 µΩ cm). Three rows (8.3, 44.6, 56.8 nm) give ρ(250 K) of 8.9, 9.3 and 15.5 µΩ cm against plotted values of ≈170, ≈225 and ≈235 µΩ cm, so those rows do not describe the fits shown. With the main-text values (A = 5.54×10⁻⁶, B = 5.54×10⁻⁸), T* = 100 K.

**Literature.** Not needed.

**Alternatives.** Below ~18 K, AT² (≤0.02 µΩ cm) is comparable to ρ0; any parallel channel with its own T-dependence (B-08) contributes there.

**Standard practice.** P-3, P-48, P-51.

**Strongest reading.** The T² term is a fit component; the fits shown are dominated by the T³ term above ~18 K.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; paper: Fig. S7; paper: p. 6
- **Would settle it:** a corrected Table S1 with uncertainties, and ρ − ρ0 against T² below 20 K.

### B-10: Low-temperature transport governed by e-e interactions

**Claim (verbatim).** "This confirms that low-temperature transport is primarily governed by electron-electron interactions, mirroring the established behavior of strongly correlated systems such as SrMoO3 , SrVO3 , and SrNbO3 [42]." (p. 6)

**Internal evidence.** Rests on B-09 and on attributing ρ(T) to STA; the low-temperature resistance is dominated by a thickness-independent channel (B-08, table above), so its T² coefficient is not the STA film's.

**Literature.** [42] not read; not needed for this verdict.

**Alternatives.** Temperature dependence of reduced-STO or interface conduction, which dominates the 2 K conductance (C-004).

**Standard practice.** P-8, P-35.

**Strongest reading.** The stack's ρ(T) can be fitted with ρ0 + AT² + BT³.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-09
- **Basis:** paper: Table S1, Fig. 3(d)
- **Would settle it:** ρ(T) of an STA film on an insulating substrate.

### B-11: Quoted ρ0, A and B

**Claim (verbatim).** "The extracted values for residual resistivity ρ0 (0.102 µΩ · cm) and the coefficients A (5.54 × 10−6 µΩ · cm · K−2 ) and B (5.54×10−8 µΩ · cm · K−3 ) are consistent with prior findings for related correlated oxides such as SrNbO3 [41]." (p. 6)

**Internal evidence.** None of the six Table S1 rows matches: ρ0 ranges 0.035-0.185, A 0.71-2.11×10⁻⁴, B 0.11-7.7×10⁻⁶. The main-text A is 13-38 times smaller than every tabulated A. A and B share the mantissa 5.54. The film these values belong to is not stated.

**Literature.** [41] not read; the internal inconsistency decides the verdict.

**Alternatives.** A transcription error; the paper does not say.

**Standard practice.** P-3, P-20.

**Strongest reading.** The paper's fits give ρ0 of 0.035-0.185 µΩ cm and A of ~10⁻⁴ µΩ cm K⁻² (Table S1).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; paper: Table S1
- **Would settle it:** one consistent set of fitted values with uncertainties and the film they belong to.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08 (parallel channels; used in C-06, C-15, D-04, D-10), sheet-resistance table (used in C and D)
- Registry changes made in this phase: none
