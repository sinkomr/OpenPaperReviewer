# Group D: Hall effect

### D-01: hall claim

**Check.** Slope of about 1.39 uOhm cm/T (Fig. 6a) gives 4.5e20 cm^-3 (calculation). "Semimetallic" is a loose inference from a single-band density; the order of magnitude is established.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The high-field slopes give hole densities of a few 10^20 cm^-3.

### D-02: hall claim

**Check.** R0/rho = 1.39e-8/6.0e-6 = 23 cm^2/Vs (I || c) and 1.2e-8/4.85e-7 = 247 cm^2/Vs (I || a) (calculation). These are single-band values without uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The values follow from R0 and rho_xx within reading error.

### D-03: hall claim

**Claim (verbatim).** "we attribute it to the THE." (Sec. III D, Figs. 5a, 6)

**Internal evidence.** rho_THE = rho_yx - R0 B - Rs mu0 M with constant Rs fixed at high field. In the same geometry (Fig. 3c) rho_xx at 2 K runs from 600 uOhm cm at 0 T to 785 at 0.5 T and 93 at 7 T (digitized). The high-field fit cannot fix how Rs depends on rho_xx, because rho_xx is nearly constant there. Calculation with AHE = 0.75 (rho(B)/rho(7 T))^beta M(B)/Ms, M/Ms = 0.6 ± 0.07 at 1.2 T (Fig. 6c): the AHE is 0.45 uOhm cm for beta = 0 (the paper's choice), 2.4 for beta = 1 and 13 for beta = 2. In an anisotropic crystal the product of two resistivities is more apt than rho_c^2; with rho_a from Fig. 3f as a stand-in for the unmeasured second one, the AHE is about 3.7. The claimed hump is 3.6, so its size, and even its sign, depend on an untested choice. The sharp negative extremum is different: no positive-coefficient M term removes it.

**Literature.** Standard treatments scale Rs with rho_xx or rho_xx^2 [C-008]; the paper's own ref. [29] subtracts S0 rho^2 M for the sister compound EuAgAs [C-004].

**Alternatives.** rho_xx-dependent or multi-channel anomalous Hall effect [C-009], field-dependent carrier density or two-band conduction as the Eu moments reorder, and Fermi-surface reconstruction. None is tested.

**Standard practice.** Show the decomposition for constant, linear and quadratic Rs, or fit Hall conductivity (P-9, P-10).

The paper's argument that rho_yx does not follow M (Sec. III D) holds only for a constant Rs.

**Strongest reading.** rho_yx below about 2.5 T for B || a, I || c deviates from R0 B + const x M. That deviation is a real, unexplained anomaly; that it is topological is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 5a, 6a; C-004; C-008
- **Would settle it:** Decomposition with rho_xx-dependent Rs, and a conductivity-tensor analysis on one crystal measured simultaneously.
- **Summary:** The subtraction assumes a constant Rs while rho_xx changes about eightfold with field.

### D-04: hall claim

**Claim (verbatim).** "The peak exhibits a maximum value of ∼ 3.5 µΩ cm at 2 K, a substantially large value among known topological systems [66–71]." (Sec. III D, Fig. 6b)

**Check.** Fig. 6 reads 3.6 uOhm cm, agreeing with the text. The value depends on the subtraction (D-03). EuCuAs is reported at 7.4 uOhm cm [C-005] and EuAgAs at about 7 uOhm cm in magnitude [C-004], both cited in the introduction. Refs. [66]-[71] were not opened for this comparison.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; C-004; C-005
- **Would settle it:** Comparison table with values and extraction methods.
- **Summary:** The number is the residual of one subtraction, and sister compounds report about 7 uOhm cm.

### D-05: hall claim

**Claim (verbatim).** "we observe a giant topological Hall effect arising from the scalar spin chirality" (Abstract; Secs. III D, V)

**Internal evidence.** The structure offered (Fig. 7) is a coplanar helix of ferromagnetic ab layers, with the field B || a in the spin plane. A fan distortion stays coplanar, where S_i . (S_j x S_k) = 0. Derivation: for any texture n(z) that varies along one direction only, the emergent field n . (d_i n x d_j n) vanishes identically, because two of the derivatives with respect to different coordinates cannot both be non-zero; this also covers conical spirals. A finite chirality needs variation in two directions (domain walls in two dimensions, multi-q order or fluctuations), none of which is measured. No THE appears for B || c, I || a (Fig. 5c), where an out-of-plane field cants the helix into a cone.

**Literature.** EuCuAs reports the effect with a transverse conical structure determined by neutron diffraction [C-005]. In EuAuSb neutron data show a helix that an in-plane field distorts, without establishing noncoplanarity [C-007].

A transverse cone also varies along one direction only, so the same static argument applies to it; such cases have been tied to fluctuations, which are not studied here. Sec. III D also raises a field-induced multi-Q texture as a "strong possibility", but no second wave vector is measured or computed, and the abstract and Sec. V still name the helix.

**Alternatives.** As in D-03; also fluctuation-induced chirality near TN, not discussed and not expected to be largest at 2 K.

**Standard practice.** A diffraction or resonant x-ray determination of the field-induced structure (P-13).

**Strongest reading.** There is a Hall anomaly for B || a whose origin is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 5c, 7; Sec. III D; C-005; C-007
- **Would settle it:** Neutron or resonant x-ray diffraction in B || a at 2 K.
- **Summary:** The proposed helix varies only along c and carries no emergent field; no noncoplanar texture is shown.

### D-06: hall claim

**Claim (verbatim).** "THE response is uniquely composed of two distinct parts. The first contribution, ρTyxHE1 , appears as a sharp, unconventional, low-field peak in the range 0–0.3 T, which coincides with an MMT" (Conclusion; Fig. 6)

**Internal evidence.** The raw rho_yx (Fig. 5a) shows a negative extremum near 0.2 T, about -11.5 uOhm cm, and a broad bump at 1-2 T; both exist before subtraction. The extremum is near, and slightly below, Bm1 (0.25-0.34 T). Its position and the MR maximum of Fig. 3c (0.47 T) lie where rho_xx changes fastest.

**Literature.** Refs. [29], [43] report single anomalies.

**Alternatives.** Incomplete antisymmetrization with hysteresis and a rapidly varying rho_xx, and rho_xx- or domain-dependent AHE, are not excluded; sweep protocol and raw +B/-B data are not shown (P-4).

**Standard practice.** Full loops, both sweep directions and a second crystal.

**Strongest reading.** rho_yx(B || a, I || c) has two features of opposite sign below 2.5 T at 2 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 5a, 6
- **Would settle it:** Raw Hall loops on two crystals.
- **Summary:** A sharp negative and a broad positive anomaly in rho_yx are shown; their separation and topological label are not.

### D-07: hall claim

**Claim (verbatim).** "The ρTyxHE1 amplitude drops by 87% at 5 K, indicating strong coupling to the magnetization." (Sec. III D, Fig. 6d)

**Check.** Fig. 6d gives 11.9 to 1.5 uOhm cm, 87 % (calculation). M(B) at 0.3 T changes far less between 2 and 5 K (Fig. 2d), so the drop does not by itself indicate coupling to the magnetization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 6d
- **Would settle it:** Scaling of the amplitude against M and rho_xx at each T.
- **Summary:** The 87 % drop is shown; coupling to M does not follow from it.

### D-08: hall claim

**Claim (verbatim).** "Such a transition in frustrated systems can proceed via nucleation and motion of domain walls, which act as chiral scattering centers for conduction electrons and could produce an anomalous Hall signal" (Sec. III D; Conclusion)

**Internal evidence.** Only the proximity of the two fields. The conclusion says the peak indicates "critical spin dynamics and domain-wall motion" without the "could" of the text.

**Literature.** No source is cited for chiral domain-wall scattering here.

**Alternatives.** As in D-03 and D-06.

**Standard practice.** Time, frequency or sweep-rate dependence, or imaging (P-3).

**Strongest reading.** The sharp feature occurs near the metamagnetic field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III D, Sec. V
- **Would settle it:** ac Hall and ac susceptibility against frequency and sweep rate.
- **Summary:** Domain walls are not observed, and the conclusion states the mechanism more firmly than the text.

### D-09: hall claim

**Claim (verbatim).** "This theoretical behavior is perfectly captured by our double peak feature in our experimental data (see Fig. 6b)." (Sec. III D)

**Internal evidence.** No calculation for EuAuAs and no evidence of a second propagation vector; the DFT structures are single-q.

**Literature.** The cited work reports a non-monotonic, sign-changing anomalous Hall conductivity against out-of-plane canting in a two-orbital square-lattice Kondo model with two orthogonal in-plane Q [C-006]. It is a k-space intrinsic mechanism; it makes no quantitative prediction for a hexagonal compound with B in the helix plane. Read as the arXiv preprint; a correction is listed for the published Letter.

The severity is Minor: Sec. V does not use the double-Q reading, and Sec. III D offers multi-Q only as a possibility, so the conclusions stand without this sentence.

**Alternatives.** A shape resemblance is shared by many two-feature curves.

**Standard practice.** Diffraction evidence for multi-q order (P-13).

**Strongest reading.** Both show a non-monotonic Hall response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; paper: Sec. III D
- **Would settle it:** Diffraction in field for a second Q.
- **Summary:** The cited model is a square-lattice double-Q state under out-of-plane magnetization; no second Q is shown here.

### D-10: hall claim

**Claim (verbatim).** "For the configuration with current along a-axis, ρyx shows no additional features, which confirms the absence of any anomalous contribution." (Sec. III D, Fig. 5c)

**Check.** Fig. 5c curves are smooth and slightly nonlinear. An AHE proportional to M (with Ms reached only above 3 T for B || c) would be a smooth contribution that this cannot exclude; no hump is visible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** Fit with R0 B + Rs M for this geometry.
- **Summary:** A smooth curve shows no visible anomaly, not the absence of an anomalous term.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
