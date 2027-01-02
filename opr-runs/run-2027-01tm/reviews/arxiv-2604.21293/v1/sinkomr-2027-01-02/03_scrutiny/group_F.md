## Group F: Mechanism

### F-01: Berry curvature multipoles as origin

**Claim (verbatim).** "Theoretical analysis indicates that the higher odd-order nonlinear Hall effect responses may arise from the Berry curvature multipoles." (Abstract)

**Internal evidence.** Fig. 4 and Supplementary Note 6 compute multipoles of an isotropic two-surface Dirac model (with an isotropic Dk² term). No voltage is predicted: no scattering time, field or device width enters.

*Angle.* Zhang et al. give, for isotropic resistivity, V⊥ ∝ (Qxx+Qyy) + (Qxx−Qyy) cos 2θ + 2Qxy sin 2θ [C-001]. The paper's model is isotropic (Qxx = Qyy, Qxy = 0), so only the θ-independent term survives. Anisotropic linear resistivity does not rescue it: for a symmetric 2×2 tensor ρ and the 90° rotation J, ρJρ = (det ρ)J, so the Hall-type voltage is proportional to (det ρ)|ρn|², which varies with θ but keeps one sign for a positive-definite ρ. (This neglects the antisymmetric part of ρ, about 3% here, and holds while the local current is within 90° of the lead axis.) Fig. 2d changes sign: +19 µV at 30°, −25 µV at 120°. An anisotropic quadrupole (Qxx−Qyy larger in size than Qxx+Qyy, or a large Qxy) could give the sign change, but the paper computes none.

*Order.* A perturbative (2n+1)th-order response goes as I^(2n+1). The traces do not (B-02).

**Literature.** Zhang et al. [C-001] tie each order to a multipole and state that rotational symmetry of order above 2 removes the cos 2θ terms of the quadrupole.

**Alternatives.** Resistive or electron heating, or any other longitudinal-type nonlinearity mixed into the transverse probes by anisotropy, gives a transverse harmonic that can change sign with θ. Nothing shown excludes it (E-01). No magnetization-reversal test is shown, although a Berry curvature multipole term must reverse with magnetization (P-21) [C-002].

**Standard practice.** Compare a predicted magnitude and angle dependence with data, and show the time-reversal parity (P-21, P-23).

**Strongest reading.** An isotropic Dirac model has nonzero multipoles near its gap edges. The data are not shown to come from them, and the main angular part cannot.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2a–d, Fig. 4, p. 10; C-001
- **Would settle it:** V3ω before and after reversing the magnetization by field training, with the part odd in magnetization compared with a calculated voltage.
- **Summary:** Model cannot give the measured sign change with angle; current powers do not match; no reversal test.

### F-02: Same mass term on both surfaces

**Check.** For an odd number of layers in an A-type antiferromagnet the outer layers are parallel, so equal Dirac masses of the same sign follow within the stated model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from odd-layer A-type order.

### F-03: Inversion symmetry removes even orders

**Check.** With inversion, Ω(k) = Ω(−k), so moments with an odd number of k-derivatives integrate to zero over inversion-symmetric occupation; these are the ones that give even-order responses. The argument holds for the average crystal. The paper's data for 2ω are in supplementary material (B-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard symmetry argument.

### F-04: Calculated peaks match experiment

**Claim (verbatim).** "all of them exhibit peaks near the CNP, which are consistent with experimentally observed third-order, fifth-order, and seventh-order NLHE responses." (p. 10)

**Internal evidence.** In Fig. 4f–h every multipole is zero for |Ef| below about 10 meV and peaks just outside, giving two peaks and a null at neutrality. Fig. 3a shows one broad extremum at neutrality, still 40–50% of maximum at ±10 V.

**Literature.** None needed.

**Alternatives.** A resistance-derivative (heating) signal would also peak where Rxx(T) is steepest, which is near the resistance maximum.

**Standard practice.** Compare on a common energy axis, including broadening (P-23).

**Strongest reading.** Theory and data both show their largest values within a region around neutrality; the shapes differ at neutrality itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 4f–h
- **Would settle it:** Vtg converted to Ef and the model, with stated broadening, overlaid on Fig. 3a.
- **Summary:** Model has a null at neutrality where the data have a maximum.

### F-05: Disappearance above TN matches the model

**Check.** The model does give zero when m = 0. The data show a signal that falls smoothly and drops below visibility near 20 K at this current, with no feature at TN (D-02), so the agreement does not select this mechanism. The claim says only that theory and data are consistent, so a caveat is enough.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3b
- **Would settle it:** V3ω(T) at higher current with an independent TN for the same flake.
- **Summary:** Data show fading below noise, not a transition at TN.

### F-06: Sb doping gives an average C2z symmetry

**Claim (verbatim).** "the Sb-doping process introduces an emergent C2z rotational symmetry of the average crystal structure, resulting in the observed two-fold symmetric behaviors of all the higher-order responses." (p. 10)

**Internal evidence.** Asserted. The same page argues that random doping keeps the average inversion symmetry; by the same averaging, random substitution on Bi/Sb sites keeps the parent threefold axis.

**Literature.** MnBi2−xSbxTe4 is rhombohedral, R-3m, over the whole composition range [C-005]; MnBi2Te4 flakes show threefold symmetry in optical and electrical second-harmonic measurements [C-012], and a bare 6SL flake has isotropic resistance [C-003]. A threefold axis forces Qxx = Qyy and Qxy = 0 [C-001].

**Alternatives.** Supplementary Note 1 proposes that doping brings unevenly distributed defects. That, like transfer strain or geometry, could break the threefold axis in one flake, but it would not be an average property of Sb doping, which is what the claim states.

**Standard practice.** Polarized second-harmonic generation or diffraction on the flake (P-22).

**Strongest reading.** The measured anisotropy shows that something in this device is not threefold symmetric.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10; C-005; C-012; C-003; C-001
- **Would settle it:** a structural or optical symmetry measurement of the measured flake.
- **Summary:** The reported average structure keeps the threefold axis, which forbids the twofold term.

### F-07: Offset surfaces give a signal at neutrality

**Claim (verbatim).** "there may exist a slight energy shift (~meV, comparable to the Dirac mass) between the top and bottom Dirac surface states … the total NLHE responses contributed by the two misaligned surface states remain nonzero near the CNP." (p. 10)

**Internal evidence.** No calculation is shown. From Fig. 4f–h each surface contributes nothing for |E| < m, with m about 10 meV. With surfaces shifted by ±δ/2, the total at E = 0 is nonzero (at 5 K, kT = 0.43 meV) only if δ/2 is about m or more, that is δ of about 20 meV or more.

**Literature.** None cited.

**Alternatives.** Disorder broadening or potential puddles could fill the gap; neither is modelled.

**Standard practice.** Plot the summed two-surface response for the assumed shift (P-23).

**Strongest reading.** A shift of order twice the mass or larger, or broadening of that size, could fill the null.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f–h, p. 10
- **Would settle it:** the summed response of both surfaces computed for stated shift and broadening.
- **Summary:** A meV-scale shift does not fill a gap of about 20 meV in the paper's own curves.

### F-08: Layer-resolved model for even layers

**Claim (verbatim).** "similar NLHE responses can emerge in both odd- and even-layer samples, originating from a mismatch between the out-of-plane magnetic moments of the top and bottom layers due to suppressed moments in the top SL" (p. 11)

**Internal evidence.** Supplementary Note 7 states the argument and describes layer-resolved quadrupole calculations. The figures that show the result for different thicknesses (Supplementary Fig. 24) were not recovered, and only the third-order moment is said to be computed. The note also relies on a strong mass mismatch between top and bottom, whereas the 5SL model of Fig. 4 takes equal masses.

**Literature.** Yang et al. report a net surface-related magnetization in even-layer MnBi2Te4 [C-010]; that does not show the calculated response.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** Supplementary Figs. 23 and 24.
- **Summary:** Result figures not recovered.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
