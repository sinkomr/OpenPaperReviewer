# Group E

### E-01: multiband, holes predominate

**Claim (verbatim).** "Electrical transport in TbAuPb exhibits a multiband character, with a predominance of hole-like carriers." (Abstract)

**Internal evidence.** Fig. 4(a,b): ρxy > 0 from 2 to 300 K and visibly non-linear in the paramagnetic state.

**Literature.** None needed.

**Alternatives.** Curvature from an anomalous Hall term proportional to M: M(B) at 50 K is nearly linear (Fig. 1b) while ρxy at 50 K is curved, and curvature persists at 300 K, so this does not account for it. Electrons of lower weight are not excluded.

**Standard practice.** A joint fit of σxx and σxy would test the multiband picture (P-12).

**Strongest reading.** More than one carrier population contributes and the net Hall sign is positive. The quantitative parameters are a separate matter (E-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Summary:** ρxy is positive at all temperatures and curved well above TN.

### E-02: two-band carrier parameters

**Claim (verbatim).** "the Hall conductivity, in TbAuPb was analyzed in terms of a two-band model… The results are displayed in Fig. 4(c) and summarized in Table 1." (Sec. III B)

**Internal evidence.** Only σxy is fitted. With Table I and σxx(0) = e(n1µ1 + n2µ2): at 100 K ρ = 1750 µΩ cm against 268 measured; at 200 K 3400 against 283. At 9 T, Eq. (1) gives 113 and 97 Ω⁻¹cm⁻¹ at 100 and 200 K, matching Fig. 4(c), but 795 at 300 K against 93; n1 = 6.5×10¹⁸ instead of 6.5×10¹⁹ would give 101, so a power of ten is probably misprinted, and then ρ(300 K) would be 2800 µΩ cm against 293. No uncertainties are given. Eq. (1) has no sign for carrier type.

**Literature.** The Drude sums are textbook.

**Alternatives.** A third, low-mobility, high-density band could carry most of σxx with little effect on the curvature of σxy. Then n1 and n2 are not the carrier densities of the material. The paper does not discuss this.

**Standard practice.** Fit σxx(B) and σxy(B) together, quote uncertainties, and check the zero-field resistivity (P-2, P-12).

**Strongest reading.** σxy(B) can be parametrised by two hole-like terms; the parameters account for under a fifth of the measured zero-field conductivity at 100 and 200 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 2a; paper: Fig. 4c; paper: Eq. 1
- **Would settle it:** A simultaneous fit of σxx and σxy with the parameters and their errors.
- **Summary:** The tabulated carriers give 6 to 12 times too high a resistivity at 100 and 200 K, and the 300 K row does not reproduce its own fit.

### E-03: slope change at Bc: AHE or Fermi surface

**Claim (verbatim).** "Below TN, a clear change in the slope of ρxy(B) occurs near Bc, which likely originates either from a modification of the anomalous Hall effect in the AFM state or from the reconstruction of the Fermi surface" (Sec. III B)

**Internal evidence.** Fig. 4(a): the 2 K curve steepens around 5 T. The 5 K curve is at or above TN although the caption puts it in the AFM state.

**Literature.** Kurumaji et al. explain Hall anomalies in ErGa2 by a band-dependent mobility change at a metamagnetic transition, explicitly not by an anomalous or topological Hall term [C-009]. Kusakabe et al. use a two-band model with field-dependent mobilities for DyAgSb2 [C-010].

**Alternatives.** A change of carrier mobilities at Bc (the MR also changes there) is a third ordinary route, which the cited works themselves advance.

**Standard practice.** Compare ρxy/M and tensor-inverted σxy across Bc (P-4).

**Strongest reading.** ρxy(B) changes slope near Bc; its origin is undetermined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-009; C-010
- **Would settle it:** Joint field-dependent analysis of σxx and σxy across Bc.
- **Summary:** A slope change is visible, but the two listed origins are not exhaustive and neither is tested.

### E-04: anomalous Hall effect present

**Claim (verbatim).** "The Hall resistivity indicates the presence of anomalous Hall effect in the AFM state" (Sec. V)

**Internal evidence.** Section III B says the anomalous Hall resistivity 'can not be reliably separated', and offers Fermi-surface reconstruction as an alternative for the slope change. No extraction is shown. The same section reports 'a pronounced bump near 1.5 T' in ρxy at TN, which is not attributed to an anomalous term or analysed. The Summary's last sentence says more work is needed to extract the effect, not to show that it exists. Registry note: marked not headline, since neither title nor abstract states it and no other result rests on it.

**Literature.** A large AHE is reported for GdAuPb [C-001], which is a different compound.

**Alternatives.** Multiband Hall response with field-dependent mobilities or band reconstruction [C-009].

**Standard practice.** Subtract an ordinary term, or show scaling with M and ρxx (P-4, P-6).

**Strongest reading.** An anomalous contribution is possible and not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III B; paper: Sec. V; C-009
- **Would settle it:** Hall data to saturation in higher field with σxx.
- **Summary:** The body says the anomalous term cannot be separated; the Summary asserts it is present.

### E-05: Hall conductivity curves

**Claim (verbatim).** "(c) The Hall conductivity at high temperatures T > 100 K." (Fig. 4c)

**Internal evidence.** σxy = ρxy/(ρxx² + ρxy²). At 9 T, with ρxy from Fig. 4(b) (6.33, 6.13, 5.43 µΩ cm at 100, 200, 300 K) and ρxx from ρ(T) in Fig. 2(a) times (1 + MR) from Fig. 2(b) (about 285, 310, 315 µΩ cm): σxy = 78, 64, 55 Ω⁻¹cm⁻¹. Fig. 4(c) shows 117, 98, 93. To get the plotted values ρxx would have to be near 230 to 250 µΩ cm. Reading errors are a few per cent. The paper does not say how σxy was computed or whether the Hall specimen is the resistivity specimen.

**Literature.** None.

**Alternatives.** A different Hall specimen with about 20 % lower resistivity, or different geometric factors; either would make the difference legitimate but is not stated. The methods speak of 'single-crystalline specimens' (Sec. II), so a second specimen cannot be excluded, and the figures are not shown to be inconsistent.

**Standard practice.** State the inversion formula and specimens (P-5, P-8, P-10).

**Strongest reading.** σxy curves have the shape expected from Fig. 4(b); their absolute scale cannot be reproduced from the paper, so it is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; paper: Fig. 2a,b; paper: Sec. II, specimens
- **Would settle it:** ρxx(B) and ρxy(B) of the specimen used for Fig. 4(c).
- **Summary:** Inverting the measured ρxy and ρ gives values 1.5 to 1.7 times below Fig. 4c.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: E-04 set to headline: no
