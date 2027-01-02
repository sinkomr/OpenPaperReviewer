# Phase 3: Group C, Mott analysis of the data

### C-01: The data appear to violate the Mott relation

**Claim (verbatim).** "we present transport measurements of the correlated topological metal UCoAl doped with Ru, which appear to violate the Mott relation." (Abstract, p.1)

**Internal evidence.** The comparison is between alpha_xy(x) and a finite difference of sigma_xy between different samples, mapped to energy with the density of states of undoped, UCoAl. The mapping as executed is faulty (C-02). With the factor removed, the predicted curve still differs from the data under either overall sign.

**Literature.** The Mott relation is an energy derivative at a fixed Hamiltonian, alpha = (π²k_B²T/3e) dsigma/dε [C-002]. A change of composition also changes magnetization, disorder and lattice, so a doping series does not test it. The paper says as much when it calls the violation apparent.

**Alternatives.** Doping-dependent magnetization (Fig. 2d), scattering (skew and side-jump contributions to sigma_xy), polycrystalline averaging and a non-rigid band structure all change sigma_xy(x) without touching the relation. None is measured.

**Standard practice.** Testing the relation itself needs sigma_xy and alpha_xy under a tuning that changes only the chemical potential, or a calculation at each composition (P-21). This is not needed for the weaker statement that a rigid-band reading fails.

**Strongest reading.** A rigid-band finite difference of the measured sigma_xy(x) does not reproduce the measured alpha_xy(x) at 3 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; supplement Fig. S6 and Eq. (1); C-002
- **Would settle it:** Recompute the comparison with the correct electron count and one stated sign convention, with uncertainties, and show it beside the data.
- **Summary:** The measured alpha_xy(x) does not follow a rigid-band doping derivative, but the derivative shown is 3 times too large, and its sign relative to the energy derivative is opposite to that of the model panels.

### C-02: The dashed Mott prediction

**Claim (verbatim).** "Dashed green line shows αxy expected from the Mott relation using computed density of states." (Fig. 2 caption, p.5)

**Internal evidence.** Supplement Eq. (1) is alpha = (π²k_B²T/3e)(Δsigma/Δn) g. With L0 = π²k_B²/3e² = 2.44e-8 V²/K² and T = 3 K, L0·T = 7.32e-8 V²/K. At x = 7.5 %: Δsigma = (455-80) Ω⁻¹cm⁻¹ = 3.75e4 S/m, Δx = 0.05, g = 19.65 eV⁻¹, so alpha = 7.32e-8 × 3.75e4/0.05 × 19.65 = 1.08 A/(K m), the plotted value. The same recipe gives 0.42, 0.85, -0.10, -0.29, -0.30, -0.49 at the other points, against 0.41, 0.85, -0.10, -0.30, -0.30, -0.48 read. So Δn = Δx was used. But g is for the 9-atom cell (three formula units): integrating Fig. S6 from each marked E_F to zero gives about 3x electrons (about 1.2 at x = 40 %). Hence Δn = 3Δx per cell. Ru has one electron fewer than Co, and Fig. S6 puts E_F lower as x rises, so Δn = -3Δx. With the relation written as alpha = +(...) dsigma/dε, which is how the model panels (Fig. 4c-e) relate alpha_xy to the derivative, the estimate is the plotted one times -1/3: about -0.14, -0.36, -0.28, +0.03, +0.10, +0.10, +0.16. With the opposite sign of the relation it is the plotted one times +1/3. The paper's experimental curve and model curves therefore use opposite signs.

**Literature.** The sign is written both ways: Xiao et al. give alpha = +(π²k_B²T/3e) dsigma/dε_F [C-002]; Ding et al. give alpha/T = -(π²k_B²/3|e|) dsigma/dμ [C-012].

**Alternatives.** The plotted sign is right if e in the relation is the negative electron charge and the measured Nernst sign follows the matching convention; the paper states neither. The factor of 3 does not depend on convention.

**Standard practice.** A Mott estimate states the electron count per cell of the DOS and the sign of the carriers added (P-21).

**Strongest reading.** The shape of the curve follows Δsigma/Δx times g(E). Its size is 3 times smaller than plotted; its overall sign depends on a convention the paper does not fix.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; supplement p.1, Fig. S6, Eq. (1); C-002
- **Would settle it:** Replot with Δn = -3Δx per cell and state one sign convention for data, estimate and model.
- **Summary:** The plotted points reproduce L0·T·(Δsigma/Δx)·g exactly, which is 3 times too large for a DOS per three formula units; its sign convention also differs from that of the model panels.

### C-03: Where the derivative and the data disagree

**Claim (verbatim).** "The peak ANC occurs at a higher doping and above 25% Ru doping the numerical derivative becomes negative, whereas the measured ANC remains positive until x ∼ 50%." (Sec. II, p.5)

**Internal evidence.** The statement describes the dashed curve correctly. Because Ru removes electrons (C-02), the curve has this sign only if alpha is proportional to minus dsigma/dε; with the plus sign used for the model panels it would be negative at 3.75-15 % and positive from 25 % to 66 %.

**Literature.** Both signs appear in the literature [C-002, C-012].

**Alternatives.** With either sign the sigma_xy(x) slope changes sign near 20-25 % and alpha_xy(x) near 50 %, so a mismatch remains.

**Standard practice.** P-21.

**Strongest reading.** A rigid-band derivative and the data change sign at different compositions; the direction of the disagreement depends on the sign convention.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; supplement Fig. S6, Eq. (1); C-002; C-012
- **Would settle it:** State the Nernst sign convention and use the same relation for data and model.
- **Summary:** The plotted curve behaves as described; which sign it should have depends on a convention the paper applies differently in its model.

### C-04: DOS error cannot remove the discrepancy

**Check.** The DOS enters point by point (7.5 to 27 st./eV across Fig. S6), so a wrong DOS changes relative heights and the apparent maximum, not only the vertical scale. Because g > 0 the sign of each point is indeed unaffected. Would settle it: the curve for the DOS of doped or spin-polarized cells.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: supplement Fig. S6 table
- **Summary:** A positive DOS cannot flip the sign of any point, but an error in its energy dependence rescales points unequally, not as one vertical scale.

### C-05: Rigid band approximation fails

**Claim (verbatim).** "This means that this apparent violation of the Mott relationship is robust, in the sense that it cannot be explained within the framework of the rigid band approximation." (Sec. II, p.6)

**Internal evidence.** The curve divided by 3 (C-02) differs from the data with either sign. Fig. 2d shows that magnetization changes with x, so the bands are not rigid in the ferromagnet.

**Literature.** Ni and Fe doping studies of Co3Sn2S2 attribute doping changes of sigma_xy to disorder and extrinsic scattering [C-006, C-007], showing such contributions need to be separated.

**Alternatives.** Skew scattering or side jump varying with x, polycrystalline texture and one-sample scatter. sigma_xx is not reported, so no scaling analysis is possible.

**Standard practice.** P-22: separate intrinsic and extrinsic parts before comparing with a band-derivative.

**Strongest reading.** The data are not described by a rigid-band intrinsic Mott estimate; the cause is not isolated. That mismatch, which the claim asserts, survives the corrected curve, and Fig. 2d shows changing magnetization (p.5), so the missing extrinsic separation is a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Would settle it:** sigma_xx for each sample and an AHE scaling analysis.
- **Summary:** A mismatch survives correction of the curve, but it is not shown to be due to non-rigid bands rather than scattering or sample effects.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
