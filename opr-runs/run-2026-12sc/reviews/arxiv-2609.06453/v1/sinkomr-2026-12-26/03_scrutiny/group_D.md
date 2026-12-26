# Group D: linewidth analysis and intertwining

### D-01: width trends

**Check.** Fig. 2(e) shows w2G and w3G rising on cooling while w2L stays near 40 kHz; w3L drifts from about 47 to 56 kHz, small beside the G rise. The values are those of the two-component fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within the fitted model, G widths rise strongly and L widths change little.

### D-02: identical magnetic broadening of all three lines

**Claim (verbatim).** "Theoretically, w1q : w2q : w3q = 1 : 2 : 3, whereas wm has an identical effect on each of the three transition peaks." (Sec. III A, Eq. (3))

**Internal evidence.** Asserted; the direction of the internal field at La(2) is never stated.

**Literature.** Identical shifts and widths hold for a field along the EFG axis (near c). For a field in the ab plane, the ±5/2↔±7/2 line is barely affected while the lower lines move and broaden; this is stated by the cited NQR works [C-001, C-004], and Dou et al. conclude that the La(2) field in La4Ni3O10 is perpendicular to c [C-001]; their conclusion is for the ordered state below T_DW, not the 139 to 150 K range analysed here. Ref. [46] applies quadrature widths to its own field geometry [C-006].

**Calculation.** Exact diagonalization (νQ = 5.18 MHz, η = 0.096, 2 mT static field): field along z gives root-mean-square widths of 12.0, 12.4, 12.1 kHz for the three lines; field along x gives 18.1, 5.7, 0.13 kHz (x, y, z are the EFG principal axes; a field along y gives 28.9, 5.5, 0.12 kHz). The statement is therefore true only for one field direction.

**Strongest reading.** If the La(2) hyperfine field is along c, the statement holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (3), with the diagonalization above; C-001; C-004
- **Would settle it:** the field direction at La(2) (NMR with field along and across c, or a fit of all three lines below T_DW).
- **Summary:** Equal magnetic broadening holds only for a field along c; the closest prior NQR study finds it perpendicular below T_DW.

### D-03: magnetic-to-quadrupolar crossover

**Claim (verbatim).** "This ratio is about 1.1 near T∗, indicating that magnetic broadening is dominant in this regime. It increases gradually upon cooling and attains ∼ 1.5 near TDW, revealing a continuous growth of the quadrupolar contribution" (Sec. III A)

**Internal evidence.** The ratio runs from 1.09 to about 1.48 (Fig. 2e inset). Reading it as a mixing fraction uses Eq. (3) with D-02. The total G widths both rise.

**Alternatives.** With an in-plane field, w3G is almost purely quadrupolar at every temperature and the ratio instead tracks how much the second line is magnetically broadened.

**Strongest reading.** w3G grows faster than w2G on cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 2(e); C-001
- **Would settle it:** fixing the La(2) field direction and refitting all lines together.
- **Summary:** The ratio trend is in the fits; its meaning depends on an unestablished field direction.

### D-04: short-range CDW seen at La(2)

**Claim (verbatim).** "we claim here that the La(2) site is also capable of sensing the short-range CDW order that was proposed to appear first in the inner Ni-O layer [42]." (Sec. III A)

**Internal evidence.** The basis is the growth of the derived quadrupolar width below 150 K (13 to 38 kHz, Fig. 2d). It exists only below the temperature where the G component is introduced, so "begins to increase near 150 K" has no point above 150 K to compare with.

**Literature.** The cited work reports symmetric La(2) NMR satellites, smooth La(2) NQR EFG parameters across 150 K and no significant La(2) EFG change above about 133 K (its own T_DW), and places the short-range charge order signature at La(1) [C-002].

**Alternatives.** Static disorder, fit covariance between two overlapping peaks, or the Eq. (3) assumption.

**Strongest reading.** The fitted broad component is wider than the narrow one, partly quadrupolar if Eq. (3) applies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 2(d); C-002
- **Would settle it:** La(1) spectra, or a charge-sensitive probe on the same crystal across 133 to 160 K.
- **Summary:** The quadrupolar width rests on the decomposition, and the cited study reports no La(2) EFG change there.

### D-05: negative covariance

**Claim (verbatim).** "one arrives at the conclusion that Cov(δνq, δνm) < 0." (Sec. III A)

**Internal evidence.** w^m and w^q in Fig. 2(d) were obtained from Eq. (3), which assumes zero covariance. The fall of that w^m is then used to argue the covariance is nonzero. As a reductio this is legitimate, but it rejects the two-term model as a whole and cannot say which assumption failed: zero covariance, the equal magnetic width of D-02, the premise that every contribution must rise, or the fitted widths. With a covariance term, two widths cannot fix three unknowns, and the plotted w^m and w^q no longer apply. The argument's premise, that all contributions must rise, is asserted. The measured total widths simply rise.

**Calculation.** From Eq. (3), w^m/w2 = sqrt((9 − 4r²)/5) with r = w3G/w2G: 0.48 at r = 1.40, 0.22 at 1.48, 0 at 1.50. Near T_DW, where r ≈ 1.45 to 1.48, a few percent in r moves w^m by tens of percent.

**Literature.** Ref. [47] is a review of lineshapes; its full text contains no covariance term [C-005].

**Alternatives.** In-plane internal field (D-02), or fit error in r.

**Strongest reading.** The simple two-term model gives a falling magnetic width, which may signal that the model is wrong.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Eqs. (3), (4), Fig. 2(d); C-005
- **Would settle it:** a lineshape simulation with explicit spatially modulated EFG and hyperfine field, fitted to all three lines.
- **Summary:** The implausible result of the two-term model does not single out a covariance; the equal-width assumption or fit error would also explain it.

### D-06: intertwined spin and charge orders

**Claim (verbatim).** "Spin and charge DW orders are found to be intertwined in this material" (Abstract)

**Internal evidence.** The paper's own argument is the negative covariance (D-05) and the contrast with La3Ni2O7 (D-07). Neither holds as evidence. Above T_DW the spin fluctuations (1/T1T) and line broadening coexist, which does not separate charge from spin.

**Literature.** Intertwined long-range charge and spin order in La4Ni3O10 is established by diffraction [C-007], NQR [C-001], NMR/NQR [C-002] and µSR with resistivity [C-003].

**Alternatives.** For the present data, broadening from either order alone.

**Standard practice.** A separate charge-sensitive and spin-sensitive observable (P-9, P-17).

**Strongest reading.** The long-range orders are intertwined, as earlier work established; the present NQR analysis does not add independent proof, and does not show it for the short-range regime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 2(d,e), Eq. (4); C-001; C-002; C-003; C-007
- **Would settle it:** separated charge and spin order parameters versus temperature on one crystal.
- **Summary:** Long-range intertwining is established by earlier work, not by this paper's linewidth argument.

### D-07: contrast with La3Ni2O7

**Claim (verbatim).** "which is in stark contrast to those in La3 Ni2 O7" (Abstract)

**Internal evidence.** No La3Ni2O7 data; the comparison is with the literature.

**Literature.** The cited La3Ni2O7 NQR study concludes that charge and spin orders form simultaneously at about 153 K [C-004], which is the same kind of statement claimed here. µSR finds a single ambient-pressure transition in La3Ni2O7 that splits under pressure [C-012], and NMR finds the spin transition enhanced by pressure [C-011]. In La4Ni3O10 the transitions stay together under pressure [C-003]. La3Ni2O7 lines split while La4Ni3O10 lines only broaden [C-001, C-004].

**The authors' best reply.** Sec. I bases the contrast on two La3Ni2O7 transitions, near 150 and 130 K, that evolve differently under pressure [24, 26, 27]. The same passage calls the nature of the second one unclear, so this does not show that spin and charge are decoupled there at ambient pressure; the pressure-response difference stands.

**Alternatives.** The difference may be in commensurability and pressure response, not in whether spin and charge are coupled.

**Strongest reading.** The two compounds differ in lineshape and, from other groups' data, in how the transitions respond to pressure; at ambient pressure a "stark contrast" in intertwining is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-003; C-004; C-011; C-012
- **Would settle it:** the same analysis applied to La3Ni2O7 and La4Ni3O10, ambient and under pressure.
- **Summary:** The cited La3Ni2O7 NQR work also reports simultaneous charge and spin order.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
