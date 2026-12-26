# Group B: Transport and thermoelectric quantities

### B-01: Resistivity anomaly at x = 0.05

**Claim (verbatim).** "The temperature-dependent resistivity and Seebeck coefficient exhibit anomalous behavior for x = 0.05" (Abstract, p. 1; Fig. 2(a). This entry is the resistivity half of the sentence)

**Internal evidence.** Read from Fig. 2(a) (±0.002 µΩ m at 300 K): ρ(300 K) = 0.132, 0.048, 0.170 µΩ m, i.e. 13, 4.8 and 17 µΩ cm for x = 0.01, 0.05, 0.08; at 100 K 4.4, 1.8 and 9.8 µΩ cm. The x = 0.05 crystal is thus a factor 2.7 below x = 0.01 and 3.5 below x = 0.08. No crystal dimensions, contact spacing, uncertainty or second crystal is given. A geometry factor rescales a curve but not its shape: ρ(300 K)/ρ(100 K) is 3.0, 2.7 and 1.7, unremarkable for x = 0.05, so the anomaly is in the magnitude alone.

**Literature.** Sales et al. measured c-axis resistivity of CoSn crystals at about 7 µΩ cm at 300 K (about 2 µΩ cm at 100 K, read from their Fig. 10), and found that 2% Fe raises it to about 25 µΩ cm [C-001]. So the x = 0.05 value sits below the undoped compound at 300 K and about level with it at 100 K. The same figure shows a 7% Ni crystal near 5 µΩ cm at 300 K, so substitution can lower ρ; that crystal is not Mn-doped. The in-plane resistivity is far higher than the c-axis one [C-004], so a misoriented crystal would read high, not low. The Cu-in-Ag case the paper cites is a 15% drop in a pure metal [C-007], not a factor near 3.

**Alternatives.** A geometry-factor error (cross-section or voltage-contact spacing of a thin polished rod), current through a better-conducting path, or a real but unexplained low-scattering crystal. Sn inclusions are not an obvious route, since a parallel path would have to conduct better than CoSn itself. Nothing in the paper excludes a geometry error.

**Standard practice.** Several crystals per composition, stated dimensions and a parent-compound control (P-7, P-12). The paper gives none.

**Strongest reading.** Authors could reply that four-probe data on polished, flux-free crystals (§2) are standard and show the drop directly. The magnitude still depends on unreported geometry, so no narrower form of the composition-level anomaly is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); C-001
- **Would settle it:** ρ(T) on several x = 0.05 crystals and an x = 0 control, with contact geometry, down to 2 K.
- **Summary:** One crystal reads below pure CoSn at 300 K, with no geometry, uncertainty or repeat.

### B-02: Seebeck anomaly at x = 0.05

**Claim (verbatim).** "Seebeck coefficient exhibit anomalous behavior for x = 0.05" (Abstract, p. 1; Fig. 2(c). This entry is the Seebeck half of the sentence)

**Internal evidence.** Fig. 2(c): |S| for x = 0.05 rises from 6.7 to 18 µV/K between 100 and 300 K, crossing the x = 0.01 curve near 160 K, while x = 0.01 saturates near 13 and x = 0.08 near 8 µV/K. The stated maximum error is about 0.5 µV/K.

**Literature.** No outside source is needed for the curve.

**Alternatives.** Crystal-to-crystal variation: one crystal per composition. S does not depend on sample dimensions, so it is less exposed than ρ.

**Standard practice.** Repeat crystals would show reproducibility (P-7).

**Strongest reading.** The x = 0.05 crystal measured has a different S(T).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 1; Fig. 2(c). This entry is the Seebeck half of the sentence
- **Summary:** The x = 0.05 S(T) is plainly steeper than the other two.

### B-03: Power factor of 7 mW/mK2

**Claim (verbatim).** "yielding a large thermoelectric power factor of 7 mWm−1 K−2 at 300 K" (Abstract, p. 1; Fig. 2(d))

**Internal evidence.** Arithmetic: (18.3e-6 V/K)² × 2.05e7 S/m = 6.9e-3 W/m/K², so the number follows from S and σ. But σ is the reciprocal of the doubtful ρ (B-01), and p. 4 says the ρ and S samples "were prepared separately", so S²σ may join two different crystals. No uncertainty is given; a cross-section or contact-spacing error passes linearly into S²σ.

**Literature.** Ni3In1-xSnx reaches about 5 mW/m/K² at room temperature [C-015] and Co-substituted Ni3Sn 5.0 at 350 K [C-008]; the claimed value exceeds both. A σ of 2.05e7 S/m exceeds that of pure CoSn along c (about 1.4e7 S/m from 7 µΩ cm) [C-001].

**Alternatives.** Geometry error in σ; a different crystal for S.

**Standard practice.** Same-specimen or demonstrably equivalent measurements and a combined uncertainty (Borup et al. discuss these techniques [C-016]; P-13).

**Strongest reading.** S at 300 K is about -18 µV/K for the x = 0.05 crystal measured for S; the power factor is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 2(b)-(d), §2 p. 4; C-001
- **Would settle it:** S and σ on the same crystal(s), several crystals, with dimensions and an error budget.
- **Summary:** Rests on an unverified conductivity, combined from separately prepared samples, with no uncertainty.

### B-04: Power-factor ranges

**Claim (verbatim).** "in the temperature range from 100 K to 300 K for x = 0.01 is between ≈ 1.8 and 1.2 mWm−1 K −2" (§3, p. 7)

**Internal evidence.** From Fig. 2(c) and 2(a), x = 0.01: at 100 K (9.6e-6)² × 2.27e7 = 2.09 mW/m/K², at 150 K (11.15e-6)² × 1.53e7 = 1.90, at 300 K (12.9e-6)² × 7.6e6 = 1.27. Fig. 2(d) plots about 1.85, 1.72 and 1.2: 12%, 10% and 5% lower, more than the reading error of about 3%. For x = 0.05 the same check agrees (2.46 computed, 2.40 plotted), although the text says the range starts at about 2.2. x = 0.08 agrees at 0.4.

**Literature.** None needed.

**Alternatives.** Interpolation between different temperature grids, or different data used for panel (d).

**Standard practice.** Derived curves should reproduce from the inputs (P-4).

**Strongest reading.** Ranges are right to about 15%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)-(d)
- **Would settle it:** Tabulated S, ρ and S²σ at common temperatures.
- **Summary:** x = 0.01 curve sits up to 12% below S²σ from the paper’s own panels.

### B-05: Seebeck values

**Check.** The 100 K values and the 300 K values (-12.9, -18.3, -8.2 µV/K) match Fig. 2(c) within reading error. The stated maximum error (about 0.5 µV/K) makes three figures optimistic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values agree with Fig. 2(c).

### B-06: Hole-like carriers increase

**Claim (verbatim).** "indicates an increase in the hole-like carrier in this system." (§3, p. 7)

**Internal evidence.** At 100 K |S| falls with x, but at 300 K x = 0.05 is more negative than x = 0.01. For a multiband metal, S depends on the energy derivative of the conductivity of each band, not on a single carrier count.

**Literature.** Sales et al. note that Hall signals in these multiband alloys are hard to interpret [C-001].

**Alternatives.** Changes in scattering, or in the balance of electron and hole bands.

**Standard practice.** Hall or a transport calculation (P-6).

**Strongest reading.** S at 100 K becomes less negative with x.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** Hall coefficient against x and T.
- **Summary:** Trend reverses at 300 K for x = 0.05 and no Hall data exist.

### B-07: Analogy to Cu in Ag

**Claim (verbatim).** "A similar kind of decrease in ρ has been reported in Ag single crystal with Cu doping [27]" (§3, p. 6)

**Internal evidence.** The source does report a lower resistivity after Cu doping.

**Literature.** Kim et al.: 1.35 µΩ cm at room temperature after 3 mol% Cu in single-crystal Ag, against 1.59 for Ag, discussed in terms of several mechanisms including vacancy suppression [C-007].

**Alternatives.** Different material class and size of effect.

**Standard practice.** An analogy should match the regime.

**Strongest reading.** Doping can lower resistivity in special cases; this does not show it happened here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Nothing needed beyond rewording.
- **Summary:** Source reports a 15% drop in pure Ag; not comparable to a factor near 3.

### B-08: Anomaly due to lattice strain

**Claim (verbatim).** "the anomalous change in the value of ρ with increasing x is associated mainly with the lattice strain" (§3, p. 6)

**Internal evidence.** Fig. 1(d): x = 0.01 and 0.05 have c = 4.264 Å and a equal within 0.001 Å. Fig. 2(a): their ρ(300 K) differ by 0.132/0.048 = 2.7. Strain measured by lattice expansion therefore does not track that difference. No microstrain is extracted from the diffraction widths, so local strain is neither shown nor excluded.

**Literature.** No source cited.

**Alternatives.** See B-01.

**Standard practice.** A mechanism claim needs a measured strain (P-6).

**Strongest reading.** No mechanism is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 1(d), Fig. 2(a)
- **Would settle it:** Residual resistivity and a measured strain (e.g. peak widths) against x.
- **Summary:** x = 0.05 has almost the same lattice as x = 0.01 yet 2.7 times lower resistivity.

### B-09: Large σ means many carriers

**Claim (verbatim).** "indicates that there is a large density of conduction electrons in this system" (§3, p. 6)

**Internal evidence.** σ = neμ cannot separate carrier density from mobility, and the paper reports neither.

**Literature.** No source cited.

**Alternatives.** Higher mobility, fewer scattering centres, or a geometry error (B-01).

**Standard practice.** Hall data (P-6).

**Strongest reading.** Nothing about n is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Hall measurements.
- **Summary:** σ = neμ; n is never measured.

### B-10: ρ and S at 100 K rise with x

**Claim (verbatim).** "An increase in the resistivity and the S at 100 K with the increasing x is associated with the increased localization effect of the flat band states." (§1, p. 3)

**Internal evidence.** At 100 K Fig. 2(a) gives 0.044, 0.018, 0.098 µΩ m for x = 0.01, 0.05, 0.08. S does increase (becomes less negative). The localization explanation attached to the sentence is not tested.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Internal consistency (P-4).

**Strongest reading.** S at 100 K increases with x; ρ does not do so monotonically.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Correct the sentence.
- **Summary:** ρ at 100 K is not monotonic: 4.4, 1.8, 9.8 µΩ cm.

### B-11: Negative S from d-d hybridization

**Claim (verbatim).** "is associated with the d-d hybridization." (§3, p. 7)

**Internal evidence.** The argument counts unpaired electrons on isolated atoms and concludes that extra electrons give a negative S, although Mn substitution removes electrons (A-09).

**Literature.** None.

**Alternatives.** Sign of S in a multiband metal is set by the energy dependence of the conductivity.

**Standard practice.** A transport calculation (P-6).

**Strongest reading.** S is negative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 7-8
- **Would settle it:** Boltzmann transport calculation from the DFT bands.
- **Summary:** Qualitative electron-pairing picture; no calculation links it to S.

### B-12: DOS nearly flat at EF

**Claim (verbatim).** "indicate that there is nearly flat energy dependence on the DOS around the EF" (§3, p. 7 (final words of the transport section))

**Internal evidence.** A small S indicates weak energy dependence of the conductivity, including cancellation between bands. It does not give the DOS; the paper’s own Co 3d DOS (Fig. 10) varies steeply near EF.

**Literature.** None cited.

**Alternatives.** Band cancellation.

**Standard practice.** A transport calculation (P-6).

**Strongest reading.** S is small compared with the shandites quoted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10, Fig. 4
- **Would settle it:** Calculated σ(E).
- **Summary:** Mott relation links S to the slope of σ(E), not to a flat DOS.

### B-13: Comparison with other kagome metals

**Claim (verbatim).** "The power factor reported in other Co-based Kagome lattice materials like Co3 Sn1.6 In0.4 S2 and Co2.6 Fe0.4 Sn2 S2 is about 1.32 mWm−1 K −2 and 1 mWm−1 K −2" (§3, p. 7)

**Internal evidence.** The quoted S and σ reproduce the quoted shandite values: 79² µV²/K² × 2.115e5 S/m = 1.32 mW/m/K², and 70² × 2.046e5 = 1.00.

**Literature.** The sentence goes on to quote about 5 mW/m/K² at 350 K for Ni2.9Co0.1Sn [30], which the source confirms [C-008]. The abstract of [28] gives no power factor [C-013]; [29] was not readable.

**Alternatives.** None.

**Standard practice.** —

**Strongest reading.** The Ni-based value quoted in the same sentence is confirmed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-013
- **Would settle it:** Open the full text of [28] and [29].
- **Summary:** Shandite values from [28] and [29] could not be opened; the Ni-based value from [30] checks out.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 7 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
