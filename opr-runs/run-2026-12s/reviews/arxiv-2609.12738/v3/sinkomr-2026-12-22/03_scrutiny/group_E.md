# Group E: Symmetry, mechanism and significance

### E-01: sin 3θ reflects threefold symmetry

**Claim (verbatim).** "The appearance of the sin(3θ) term reflects the threefold rotational symmetry of the trigonal crystal structure" (Results, p. 4; Conclusion)

**Internal evidence.** The C3 operation is a rotation of the in-plane azimuth φ, and the cubic invariants of Eqs. (9),(10) are cos3φ and sin3φ. The experiment rotates B from c to the current direction at one fixed, unreported φ. Derivation: in that plane B = B(sinθ, 0, cosθ); any field-odd response containing terms cubic in the components (Bx³, Bx·Bz², and so on), in a crystal of any symmetry that allows them, contains sin 3θ or cos 3θ, since sin³θ = (3 sinθ − sin 3θ)/4. So sin 3θ does not test C3. Appendix D derives the φ dependence and then applies it to θ.

**Literature.** The threefold in-plane Hall signature is established by rotating the in-plane field and observing a 3φ period with nodes [C-005].

**Alternatives.** An easy-plane moment stays near the plane while B rotates, so M(θ) is strongly non-sinusoidal and generates odd harmonics without any crystal symmetry; angle-dependent ρxx mixed into the transverse voltage; both untested.

**Standard practice.** φ rotation (P-11).

**Reply from the paper.** Appendix D shows that a cubic in-plane term, allowed by C3, gives sin³θ and so sin 3θ. That shows the term is permitted, not that the observed harmonic comes from it.

**Strongest reading.** ρxy(θ) contains a third Fourier harmonic.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, Eqs. (7)-(12); C-005
- **Would settle it:** ρxy against in-plane azimuth φ at fixed |B|: a 3φ period with nodes on the symmetry directions.
- **Summary:** θ is a polar angle in a plane containing c; the threefold axis along c gives no 3θ periodicity there, so sin 3θ is not its signature.

### E-02: Linear in-plane coefficient proportional to M_ab

**Claim (verbatim).** "as Se substitution reduces the magnetic anisotropy and increases the in-plane saturation magnetization, Mab becomes progressively larger and the symmetry-allowed in-plane Hall coefficient Rxyx is expected to increase" (Appendix D, pp. 8-9)

**Internal evidence.** Derivation: the z component σ of the Hall pseudovector is unchanged by a 120° rotation R about z, while (Mx, My) rotates. A linear term σ = c·M then needs c·M = c·RM for all M, so c = R^T c, whose only solution is c = 0. Thus λ1 = 0 in Eq. (6) and the c1 B sinθ in-plane term of Eq. (13) has no symmetry basis; the leading in-plane term is third order, proportional to cos 3φ (measured from a suitable axis). The paper's appeal to the ordered state's symmetry (p. 9) does not rescue λ1 M_ab: an ordered direction φ may permit a value, but it varies as cos 3φ and is cubic in M. Independently, M_ab of MSTS30 is nearly saturated above about 0.1 T (Fig. 1(a)) while the Hall signal saturates at 1-3 T and vanishes by 30 K, so the signal does not track M_ab.

**Literature.** For D3d monolayer MST the in-plane AHE is periodic in the moment azimuth and vanishes where a mirror survives [C-003], consistent with the derivation. [C-004] gives the symmetry conditions.

**Alternatives.** Strain or lower magnetic symmetry could permit a linear term; the paper argues from the unbroken structure.

**Standard practice.** Symmetry-allowed expansion about the parent group (P-10).

**Strongest reading.** A cubic, cos 3φ in-plane term is allowed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (5),(6); C-003; C-004
- **Would settle it:** Corrected symmetry expansion and measurement of the φ dependence.
- **Summary:** A coefficient linear in the in-plane moment is forbidden by the threefold axis the paper invokes.

### E-03: Previous reports of IPAHE in monolayer MST

**Check.** [C-003] states it predicts a ferromagnetic monolayer with a periodic in-plane anomalous Hall effect. The sentence should say 'predict'. Its monolayer ferromagnet differs from the bulk ferrimagnetic flakes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Reword as a theoretical prediction.
- **Summary:** The cited work is a first-principles prediction, not an observation.

### E-04: Se weakens anisotropy (citation)

**Check.** [C-001] reports a falling effective anisotropy constant and a rising in-plane saturation magnetization. [C-002], mainly a current-control study, states that in Mn3Si2(Te1-ySey)6 the saturation magnetization is enhanced, but reports nothing on weaker anisotropy. The enhanced in-plane response is established; the weaker anisotropy is judged under A-05.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Cite [29] only for the magnetization; measure anisotropy as for A-05.
- **Summary:** Both cited works report a higher magnetization with Se; only one reports weaker anisotropy, from a model fit.

### E-05: Common mechanism for IPAHE and third harmonic

**Claim (verbatim).** "both phenomena originate from the same anisotropy-driven transport mechanism." (Results, p. 5)

**Internal evidence.** Both are larger in MSTS30 and weak at 30 K. Field dependences differ: the B∥ab signal saturates by 1-3 T, A3 is already large at 1 T and does not rise, and the 90° value of the sweeps falls at high field. Both features appear in the same voltage at the same angles, so correlation is expected from any single artefact or mechanism.

**Literature.** Not needed.

**Alternatives.** A common extrinsic source (current path, ρxx mixing) would also correlate them.

**Standard practice.** Scaling of the two amplitudes across several devices and temperatures (P-6).

**Strongest reading.** The two features co-occur.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Figs. 3, 7
- **Would settle it:** A3 against intercept amplitude over several devices and temperatures.
- **Summary:** Co-occurrence in two devices is shown; a common origin is not.

### E-06: Intrinsic symmetry-controlled mechanism

**Claim (verbatim).** "These observations support an intrinsic, symmetry-controlled transport mechanism enabled by reduced magnetic anisotropy" (Abstract)

**Internal evidence.** No ρxx, no σxy against σxx scaling, no φ rotation, no calculation for this material. The 'reduced anisotropy' premise conflicts with Fig. 1(b) (A-05) and the symmetry argument does not apply to θ (E-01).

**Literature.** A calculation for a monolayer [C-003] does not test these devices.

**Alternatives.** Extrinsic skew or side-jump contributions, and geometric mixing; none excluded.

**Standard practice.** Conductivity scaling and symmetry tests (P-11, P-13).

**Strongest reading.** A transverse response with third-harmonic angular content exists at low temperature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-05, E-01
- **Basis:** paper: Figs. 1(b), 3, 7
- **Would settle it:** σxy–σxx scaling over temperature or thickness, plus φ rotation.
- **Summary:** Neither intrinsic nor symmetry control is tested.

### E-07: Route to engineer higher-order Hall response

**Claim (verbatim).** "demonstrate that anisotropy tuning provides an effective route for engineering higher-order Hall phenomena in low-symmetry magnetic materials." (Conclusion, p. 5)

**Internal evidence.** Se substitution changes anisotropy, carriers, resistivity and T_C together [C-001]; the anisotropy trend claimed is not shown (A-05) and the higher-order field law is not shown (D-01).

**Literature.** Not needed beyond the above.

**Alternatives.** Any of the other Se-dependent quantities.

**Standard practice.** A series of compositions with measured anisotropy (P-9).

**Strongest reading.** Se substitution changes the harmonic content of the transverse voltage. This is not a narrower form of the claim: neither anisotropy as the control nor a higher-order response is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-05, D-01
- **Basis:** paper: Figs. 1(b), 3, 5
- **Would settle it:** A composition series with independently measured anisotropy and A3 conductivity.
- **Summary:** Two substituted devices with several variables changing cannot isolate anisotropy as the control parameter.

### E-08: Third harmonic reflects coherent in-plane magnetization

**Check.** M_ab of MSTS30 is saturated below about 0.1 T (Fig. 1(a)) while the harmonic content changes between 3 and 9 T (Fig. 3(e)). No magnetization against θ or domain probe is given. Marked not headline: it is an interpretive gloss on C-02 and E-06, which carry the abstract's conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(a), 3
- **Would settle it:** M(θ) and torque at the fields of Fig. 3.
- **Summary:** No measurement of coherence is made and M_ab is saturated long before the harmonics change.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
