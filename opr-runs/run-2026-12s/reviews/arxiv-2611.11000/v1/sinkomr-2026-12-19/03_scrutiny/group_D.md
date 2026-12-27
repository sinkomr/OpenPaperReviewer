# Group D: Model inputs and the quantitative prediction

### D-01: Quantum yields ΦD = 0.94 and ΦA = 0.70

**Check.** Recomputed from the printed slopes and factors: TDBC (1.29/1.32) × (1.333/1.329)² × (0.0307/0.0297) × 0.93 = 0.945; ATTO 590-APTES (4.93/6.94) × (1.406/1.361)² × (0.0292/0.0290) × 0.91 = 0.695. Both agree with the printed 94% and 70%. Three caveats, none changing the numbers: no uncertainty is given (P-3); the R6G absorptances run 0.02-0.06 while the donor points run 0.003-0.018 (Fig. S7f), outside the usual window for the two series to overlap and with reabsorption possible in the reference at the upper end [C-007, benchmark text not opened]; the sheets are micrometre-scale scatterers, and whether "absorptance" excludes scattering is not stated, which would bias the donor QY low, not high. The reference values 0.93 and 0.91 are taken from refs. 47, 48, which were not opened. ΦA was measured in 50:50 DMSO/water, not on silica in water (see C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both QYs reproduce from the printed slopes; no uncertainty and some departures from standard practice.

### D-02: Spectral overlap J = 3.57 × 10^15 M^-1 cm^-1 nm^4

**Check.** Fig. S6 shows the narrow donor line at about 586 nm against the broad ATTO 590 absorption; the overlap is real. The number needs the absolute extinction coefficient of ATTO 590-APTES, which the SI does not give (Eq. 12 says only "absolute molar extinction coefficient"). An order-of-magnitude check (speculative in the extinction value, which I took from recall of the dye's manufacturer figure of about 1.2 × 10^5 M^-1 cm^-1 at the band peak, not opened in this run): with the donor line (integral 1) near 586 nm, J ≈ ε(586 nm) × λ^4 ≈ (0.75 × 1.2 × 10^5) × (586)^4 = 9 × 10^4 × 1.18 × 10^11 ≈ 1.1 × 10^16, about three times the printed value. If that recall is right, J is underestimated three-fold and the model's E_theory would rise to 97% (see D-06); if the extinction used was lower (for example a value for the conjugate in DMSO/water), the printed J is right. The reader cannot tell which. The paper does not give the extinction value or its source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SI Fig. S6, Eq. 12
- **Would settle it:** the extinction spectrum of ATTO 590-APTES used (value, solvent, source) and the integration limits.
- **Summary:** Strong overlap is evident; the printed J cannot be reproduced without the unstated extinction coefficient.

### D-03: Shell thickness about 3.1 nm per side

**Check.** (8.9 - 2.7)/2 = 3.1 nm: arithmetic correct. It mixes an AFM thickness of dried sheets in air with a bare-sheet thickness (2.7 nm) measured elsewhere (ref. 23, not opened) on a different preparation, assumes symmetric growth, and gives no uncertainty; the Fig. 2e reading gives 8.6 ± 0.4 nm, which changes the shell by 0.15 nm. The paper says "estimated", which is accurate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 2e
- **Would settle it:** AFM of bare and encapsulated sheets from the same batch, many sheets, and a cross-section by TEM.
- **Summary:** Arithmetic is right; the 3.1 nm is an estimate resting on a thickness from another sample and an assumption of symmetric growth.

### D-04: Effective donor-acceptor separation 3.9 nm

**Claim (verbatim).** "The effective donor-acceptor separation was consequently treated as the combined contribution from the silica layer and the organic linker, which is 3.9 nm." (p. 6)

**Internal evidence.** 3.1 + 0.767 = 3.87 nm. The model needs the distance from the plane of the donor transition dipoles to the centre of the acceptor's transition dipole. The estimate counts the silica shell outside the sheet's surface and a Si-to-aromatic-carbon distance. It does not include (i) half the bare sheet thickness (2.7/2 = 1.35 nm) if the donor dipoles lie at the sheet's mid-plane, giving about 5.2 nm; (ii) the distance from the linker's aromatic carbon to the xanthene core where the transition dipole sits (not estimated; speculation: a few tenths of a nanometre); (iii) any burial of the dye in the shell ("into the outer silica network", pp. 5-6), which can reduce z; (iv) a distribution of positions. Because k_ET ∝ z^-4, the prediction is sensitive to this (see D-06): z = 5.2 nm gives E = 76%, z = 5.7 nm gives 68%, z = 3.0 nm gives 97%. Fitting the measured efficiencies with all other inputs fixed gives z = 5.0 nm for E = 78% and z = 6.6 nm for E = 55%.

**Literature.** Ref. 23 for the sheet thickness (not opened).

**Alternatives.** The 3.9 nm value may be right if the donor dipole sits near the sheet surface; the paper does not say where it sits.

**Standard practice.** State the plane and point to which z refers and give a range (P-4, P-28). Not done.

**Strongest reading.** z is of the order of 4-6 nm; 3.9 nm is a lower estimate within that range, with no stated uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 2e, 2f; own sensitivity calculation
- **Would settle it:** a controlled series of shell thickness; or a structural determination of dye position relative to the donor plane.
- **Summary:** z is estimated without the sheet half-thickness or chromophore offset and without uncertainty, while the model scales as z^-4.

### D-05: Acceptor areal density 0.038 nm^-2

**Check.** ρ_TDBC = 1/(2.0 × 0.7 nm²) = 0.714 nm^-2; ρ_A = 0.714/19 = 0.0376 nm^-2 as printed. Three things are unclear: (i) D = 0.7 nm is called "the experimentally inferred lower bound", so ρ_TDBC and ρ_A are upper bounds on one layer; whether the 2.7 nm thick sheet is a single molecular layer is not stated; (ii) the SI says the loading is the "combined" loading on both faces, then applies the whole ρ_A to a single plane at z; if the dye is shared equally over the two faces, the near-face density is half, and the far face (at about 12.8 nm, contributing (3.9/12.8)^4 = 0.9% as much per dye) adds almost nothing, giving E = 83% instead of 91%; (iii) the loading ratio has an uncertainty of tens of percent (A-08). A 25% lower ρ_A changes E from 91 to 88%; a halved ρ_A changes it to 83%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 46
- **Would settle it:** a stated number of molecular layers and face distribution, with uncertainty.
- **Summary:** Arithmetic is right; the density may be overcounted by up to a factor of two and carries unreported uncertainty.

### D-06: Predicted k_ET = 4.77 × 10^10 s^-1 and E about 91%

**Claim (verbatim).** "gives kET = 4.77 × 1010 s-1, approximately 10 times faster than the intrinsic donor decay rate (kD = 4.83 × 109 s-1), corresponding to a theoretical energy-transfer efficiency of approximately 91% for the 19:1 TDBC/ATTO 590 construct" (p. 12; abstract)

**Internal evidence.** Recomputed: Eq. 14 with ρ_A = 0.038 nm^-2, ΦD/τD = 0.94/207 ps = 4.54 × 10^9 s^-1, J = 3.57 × 10^15, n = 1.4 (n^4 = 3.84), z = 3.9 nm (z^4 = 231 nm^4) gives 4.77 × 10^10 s^-1; k_D = 1/207 ps = 4.83 × 10^9 s^-1; k_ET/k_D = 9.9; E = 0.908. The constant 8.77 × 10^-11 is the standard Förster constant (0.211^6 = 8.8 × 10^-5 Å^6, i.e. 8.8 × 10^-11 nm^6, with κ² = 1; the orientation factor is carried by π/4). So the arithmetic is right. What the number means is limited:
1. Regime. The formula is regime (2) (z > r_coh). The paper never states or estimates r_coh, and says the calculation "does not explicitly account for" the coherence reduction when z is comparable to or below r_coh (p. 12). If z is below r_coh, regimes (3)-(4) apply and the quantity has no calculated value.
2. Sensitivity (all other inputs fixed): z = 3.0, 3.9, 5.2, 5.7, 7.0, 10 nm gives E = 97, 91, 76, 68, 49, 19%; ρ_A halved gives 83%; z = 5.2 nm with ρ_A halved gives 61%; J three times larger (D-02) gives 97%, one third gives 77%; n from 1.33 to 1.45 changes k_ET by +23% and -13%. Plausible inputs span E of about 50-97%.
3. Comparison with the measurements. The rates implied by the data are 0.6 × 10^10 s^-1 (lifetime), 1.5-1.8 × 10^10 (quenching) and 2.1 × 10^10 (sensitization): the predicted rate exceeds them by 8, 3 and 2.3 times. The efficiency (91% against 55-81%) hides this because E saturates.

**Literature.** The z^-4 form is established [C-001]; Förster constant standard.

**Alternatives.** Not applicable; this is a calculation.

**Standard practice.** Give the prediction with the uncertainty of its inputs and compare rates (P-4, P-17, P-27, P-28). Done only as a point value.

**Strongest reading.** With the stated inputs, the idealized dipole-plane formula gives k_ET = 4.8 × 10^10 s^-1 and E = 91%. With the inputs' plausible ranges the estimate spans about 50-97%, and the formula's regime of validity for these sheets is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI p. 46, p. 12; own recomputation
- **Would settle it:** r_coh from a measurement (for example the temperature dependence of the J-band width or superradiance) with an uncertainty-propagated prediction; a series with different z.
- **Summary:** Arithmetic reproduces; the headline number is a point value with a sensitivity of about 50-97%, an unestablished regime, and a rate 2-8 times above the measured rates.

### D-07: "Upper theoretical estimate"

**Claim (verbatim).** "This value represents an upper theoretical estimate because the quantitative calculation uses the idealized dipole-plane coupling expression" (p. 12; the sentence continues "and does not explicitly account for the coherence-dependent reduction in the coupling coefficient")

**Internal evidence.** The direction for the coherence effect is supported by SI 7.2 (coupling goes to zero for infinite coherence), but the size is not calculated and regimes (3) and (4) are not derived (E-04). The other inputs are not shown to push one way: if z (D-04) and ρ_A (D-05) are mis-estimated as argued there, the printed k_ET is too high; the extinction coefficient behind J is not given (D-02) and a speculative check suggests J, and so the printed k_ET, could be too low. A net "upper bound" is therefore not shown, though the z and ρ_A arguments point towards an overestimate, and a statement that the idealized value is an upper limit on the efficiency makes the model non-falsifiable against any measured efficiency below 91%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12, SI 7.2
- **Summary:** The direction of the coherence correction is supported; an overall upper bound is not shown given opposing input uncertainties.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06
- Registry changes made in this phase: none
