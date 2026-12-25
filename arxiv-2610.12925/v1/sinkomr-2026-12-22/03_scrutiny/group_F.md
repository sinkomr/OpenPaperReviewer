# Phase 3: Group F, Magnetotransport

### F-01: Metallic resistance

**Check.** Fig. 5a falls smoothly from 0.343 to 0.191 Ω and saturates at low T. Only one sweep is plotted, so hysteresis cannot be assessed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** R(T) is smooth and metallic.

### F-02: High RRR

**Claim (verbatim).** "The high residual resistivity ratio [RRR = R(300 K)/R(2 K) ≈ 2.0] reflects clean metallic conduction" (Sec. 3)

**Assessment.** From Fig. 5a, 0.343/0.191 = 1.8. A ratio near 2 means about 55 % of the 300 K resistance is residual; that is strong disorder scattering for a metal, not a high ratio. The sentence's second half, that defect scattering dominates at low T, is right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** Remove 'high' and 'clean'.
- **Summary:** A ratio of 1.8 means residual scattering is more than half the room-temperature value.

### F-03: Pronounced twofold AMR

**Claim (verbatim).** "Magnetotransport measurements reveal a pronounced twofold angular magnetoresistance" (Abstract; Sec. 3, Fig. 5)

**Assessment.** Fig. 5b-e show clean twofold curves. Fig. 6a gives MR 10 % at H∥I and 13 % at H⊥I at 9 T, a weak anisotropy of about 3 % of R. Fig. 5 shows a swing of 11.5 Ω and a near-zero value at H∥I (F-04). Established: a twofold angular variation. Not established: that it is pronounced.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 6a
- **Would settle it:** Raw R(θ) in Ω with R(0 T), on the same crystal as Fig. 6.
- **Summary:** A twofold angle dependence is shown, but its size contradicts the other transport panels; Fig. 6a gives 10 to 13 %.

### F-04: AMR amplitude

**Claim (verbatim).** "yielding a prominent resistance maximum (∼ 11.5 Ω at 9 T)" (Sec. 3, Fig. 5b,c)

**Assessment.** R(2 K) = 0.191 Ω (Fig. 5a). 13 % MR means an increase of 0.025 Ω, and the 10-13 % angular spread of Fig. 6a means about 0.006 Ω. A maximum of 11.5 Ω, even as a difference from the minimum, is 60 × R(0). If the axis is in per cent, it still disagrees with the 3-point spread of Fig. 6a. No sample, geometry or definition of 'AMR' is given to reconcile them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, 5c, 6a
- **Would settle it:** Define the plotted quantity and give the crystal, contacts and R(0 T) for Fig. 5b-e.
- **Summary:** 11.5 Ω is 60 times the 0.19 Ω zero-field resistance while the measured MR is 13 %.

### F-05: Open-orbit origin

**Claim (verbatim).** "consistent with anisotropic Fermi-surface geometry and open cyclotron orbits" (Abstract; Sec. 3; Conclusion)

**Assessment.** The abstract says 'consistent with'; the text says the anisotropy is 'a direct transport consequence' of open orbits and the conclusion that open orbits 'produce' it. Rotating H from parallel to perpendicular to the current gives a twofold signal in ordinary metals through the Lorentz force, which the text itself mentions. Open orbits are argued from no calculation of orbits, no field-direction dependence of saturation, and no rotation in a second plane. With MR of 13 % at 9 T the product μB is of order 0.4, so carriers do not complete orbits (estimate: sqrt(0.13)/9 T ≈ 400 cm2/Vs for a compensated metal).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 6a,b, Sec. 3
- **Would settle it:** Rotation with current along c and in plane, and a Boltzmann calculation from the DFT Fermi surface compared with the data.
- **Summary:** Twofold MR on rotating from parallel to perpendicular field is generic; no test singles out open orbits.

### F-06: Orbit breakdown above 150 K

**Claim (verbatim).** "Above 150 K, the rapid contraction of the dumbbell lobes signals that inelastic thermal phonon scattering overwhelms coherent cyclotron orbits." (Sec. 3, Fig. 5c,e)

**Assessment.** Fig. 5c shows a steady decrease, already to about 55 % at 100 K, with no change at 150 K. No coherent-orbit regime is demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** Kohler-rule analysis of MR against temperature.
- **Summary:** The amplitude falls smoothly from low temperature and coherent orbits are never shown.

### F-07: Transverse MR

**Check.** Fig. 6a,b show near-parabolic curves reaching about 13 % at 9 T, increasing with angle and decreasing with warming.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b
- **Summary:** Plotted curves show this.

### F-08: Hall sign reversal

**Claim (verbatim).** "tilting the magnetic field from θ = 0◦ (H ∥ I) to θ = 90◦ (H ∥ c ⊥ I) induces a sign reversal in the low-field slope (dρxy/dH) from negative to positive" (Sec. 3, Fig. 6c)

**Assessment.** In Fig. 6c the slope is negative at 0° (ρxy about -1.3 μΩ cm at 8.5 T) and negative at 90° (about -3.0). The positive curves are 45° and 60° only; 75° is negative again. Fig. 6d, H∥c, is also negative.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Would settle it:** Plot slope against angle from antisymmetrized data with the sign convention stated.
- **Summary:** The 0 and 90 degree curves are both negative; only 45 and 60 degrees are positive.

### F-09: Orientation-dependent Hall

**Claim (verbatim).** "contributing to the field-orientation-dependent Hall response" (Abstract)

**Assessment.** Fig. 6c shows the measured voltage changes with angle. A Hall signal driven by one field component would follow sin θ and vanish for H∥I; instead 0° gives -1.3, 45° about 0.15, 60° +0.9, 75° -2.0 and 90° -3.0 μΩ cm. No antisymmetrization, contact geometry or repeat is described (P-18), and misalignment or mixing with ρxx has not been excluded. Established: the recorded transverse signal depends on angle. Not established: that the Hall response does so as a property of the carriers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Would settle it:** Antisymmetrized ρxy(±H) on a Hall bar with fine angle steps, and a repeat crystal.
- **Summary:** The plotted signal varies with angle, but non-monotonically and with a large value for H parallel to I, so its meaning is unclear.

### F-10: Nonlinearity to 100 K

**Claim (verbatim).** "the nonlinear Hall curvature persists across temperatures [Fig. 6(d)], confirming the continuous participation of coexisting electron and hole pockets up to 100 K" (Sec. 3, Fig. 6d)

**Assessment.** Curvature is visible at 2 K; the higher-temperature traces in Fig. 6d look straight at the plotted scale and the 100 K trace is nearly zero. No fit residuals are given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d
- **Would settle it:** Plot the nonlinear part after subtracting a linear term at each temperature.
- **Summary:** At 50-100 K the traces are straight and near zero within the line width.

### F-11: Hole-dominated transport

**Claim (verbatim).** "Hall measurements indicate uncompensated, hole-dominated transport" (Abstract; Sec. 3, Fig. 6)

**Assessment.** For H∥c the measured ρxy is negative (about -3 μΩ cm at 9 T), the electron sign in Eq. (2)'s convention. Eq. (2) with the fitted 2 K values ne = 7.67e21, nh = 8.13e21 cm-3, μe = 2340, μh = 2440 cm2/Vs gives +0.07 μΩ cm at 9 T: wrong sign and 40 times too small. The same values give MR ≈ 460 % (measured 13 %). Calculation: σi = ni e μi; σxx = Σσi/(1+(μiB)2); σxy = σh μh B/(1+(μh B)2) - σe μe B/(1+(μe B)2); invert the tensor. ρ(0) = 1/(e(ne μe + nh μh)) = 0.17 μΩ cm. The fit therefore does not describe the data, and no fit curves are shown. A reversed lead convention would fix the sign but not the size or the MR.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6a-f, Eq. (2)
- **Would settle it:** Show the fit overlaid on ρxx(B) and ρxy(B) with stated sign convention and uncertainties.
- **Summary:** The measured Hall slope is negative, and the fitted parameters give a positive, far smaller ρxy and several-hundred-per-cent MR.

### F-12: Fitted mobilities

**Claim (verbatim).** "At 2 K, both carrier mobilities are comparable, with µh ≈ 2.5 × 103 cm2 V−1 s−1 and µe ≈ 2.2 × 103 cm2 V−1 s−1" (Sec. 3, Fig. 6f)

**Assessment.** With near-equal densities, MR ≈ μe μh B2 ≈ (0.235 × 9)2 ≈ 4.5 at 9 T. Measured 13 % implies μ ≈ 400 cm2/Vs. Fig. 6f also reads 2340, not 2200, for μe at 2 K, and the mobilities change by under 10 % while the paper attributes the decay to phonon scattering.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a, 6f
- **Would settle it:** Refit with ρxx(B) included and report covariances.
- **Summary:** Such mobilities with these densities imply MR of several hundred per cent, against 13 % measured.

### F-13: Absence of XMR

**Claim (verbatim).** "accounting for the absence of extreme magnetoresistance" (Abstract; Sec. 3; Conclusion)

**Assessment.** Compensated semimetals show large MR through high mobility and balance [C-006]. With the paper's numbers Δn/n = 6 % and μB ≈ 2.2, the imbalance barely matters: the two-carrier MR is about 460 %. So the stated imbalance does not explain 13 %. A low mobility (RRR 1.8, 13 % MR) does, which the paper does not consider.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6a,e,f; C-006
- **Would settle it:** A consistent two-carrier fit; MR predicted with and without the imbalance.
- **Summary:** A 6 % density imbalance cannot suppress MR at these mobilities; low mobility is what the data indicate.

### F-14: Carriers by direction

**Claim (verbatim).** "high-mobility electron carriers dominate low-field transport when field components lie within the basal plane, hole pockets govern the out-of-plane transport along the c axis" (Sec. 3, Fig. 6c)

**Assessment.** The premise (F-08) is contrary to Fig. 6c. A Hall sign also does not measure transport along c.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6c,d
- **Would settle it:** Resistivity tensor measurements with current along c.
- **Summary:** It rests on a sign change between 0 and 90 degrees that the figure does not show.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 7 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
