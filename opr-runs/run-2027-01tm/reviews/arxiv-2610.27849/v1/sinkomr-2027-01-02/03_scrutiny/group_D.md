# Scrutiny: Group D, Mechanism

### D-01: SML-inhomogeneity mechanism

**Claim (verbatim).** "We suggest that the nonreciprocal response is attributed to the inhomogeneity of spin–momentum locking in the topological surface states." (Abstract; conclusion)

**Internal evidence.** Two observations are offered: a maximum near neutrality with sign reversals (Fig. 3), and no xz-plane signal (Fig. 4). The second does not exclude warping (D-08); sign reversals do not discriminate (D-06). No quantitative fit is in the main text.

**Literature.** The theory predicts a 1/|ε_F|³ single-surface amplitude that dominates at low ε_F, valid only for |ε_F| ≫ B, Γ0 [C-003].

**Alternatives.** (i) Warping with top/bottom competition (D-06). (ii) Nernst voltage from a vertical temperature gradient: odd in B_y, linear in I and B, absent in xz, the same symmetries as observed; no Hall-configuration or heat-gradient test. My order estimate (48 nW Joule power over an assumed ~50 µm², flux ~1 kW/m², ∇T ~1 kK/m at κ ~1 W/mK) needs a Nernst coefficient near 1 mV/K/T to give the observed ~1.6 V/m (16 µV over an assumed 10 µm), which makes it unlikely but untested. (iii) Gate self-modulation is even in B for an in-plane field and removed by antisymmetrization, unless the field is tilted.

**Standard practice.** P-20 unmet.

**Strongest reading.** The gate dependence is qualitatively consistent with scattering from spin–momentum-locking inhomogeneity on two competing surfaces; it is a candidate, as the word 'suggest' allows. The conclusion's 'indicating that the response originates' is stronger than this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 4; p.4-5; C-003; C-002
- **Would settle it:** Fit the gate dependence with independently determined ε_t, ε_b for both models; add a thermoelectric control.
- **Summary:** The gate shape is compatible with the mechanism but does not discriminate it from warping or exclude thermoelectric signals.

### D-02: energy scaling of the two mechanisms

**Check.** The preprint of Ref. 14 gives a warping amplitude ∝ λ²|ε_F| and a scattering amplitude ∝ 1/|ε_F|³ [C-003]. Both are single-surface results, and the second holds for |ε_F| ≫ B, Γ0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The cited theory gives these two scalings for a single surface.

### D-03: opposite surfaces

**Check.** Established, and used the same way for HgTe [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Opposite helicity of the two surfaces gives opposite-sign contributions.

### D-04: two-surface expression

**Claim (verbatim).** "the total nonreciprocal response can be written as 𝛾 ∝ 𝐼𝑇𝑆𝑆 ×" (p.5)

**Internal evidence.** The expression is γ ∝ I_TSS (|ε_b|−|ε_t|)/(ε_b²+ε_t²). **Recomputation from the paper's inputs** (parallel channels, G_i ∝ ε_i², single-surface γ_i ∝ ±1/|ε_i|³, I_i = I G_i/ΣG): V = I/G + B I² Σγ_i G_i²/G³ with G = ΣG_i, so γ_total = Σγ_i (G_i/G)² ∝ (|ε_t|−|ε_b|)/(ε_t²+ε_b²)² up to overall sign. The denominator is squared, and γ should not carry a factor I_TSS.

**Literature.** The printed form matches Eqs. 3 and 4 of the HgTe work (up to overall sign) [C-002], whose supplement, with the derivation, was not read.

**Strongest reading.** Both forms change sign at |ε_t| = |ε_b|. With ε_b fixed, the side-lobe to peak ratio is about 0.21 for the printed form and 0.05 for the squared form; Fig. 3b shows about 0.24.

The Fig. S4/S5 discussion may state other assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; Fig. 3b; C-002
- **Would settle it:** The derivation, with its assumptions, and a fit to Fig. 3b.
- **Summary:** The sign-change condition follows; the stated energy denominator does not follow from the stated inputs.

### D-05: origin of the maximum

**Claim (verbatim).** "Near the CNP, the (𝜀F_t(b) ) are very small, strongly amplifying the nonreciprocal coefficient. This accounts for the maximum magnitude of 𝛾 near the CNP." (p.5)

**Internal evidence.** If both ε_t and ε_b are very small and comparable, the numerator vanishes with them: at ε_t = ε_b the expression is zero for any size. A one-signed peak needs one surface near its Dirac point while the other stays away from it, which the text does not say in words, although its definition of separate E_CNP_t and E_CNP_b (p.5) allows it. The HgTe work explains its similar curve that way and notes that a single-surface maximum is expected at the Dirac point in the scattering model [C-002].

**Literature.** The 1/|ε_F|³ law is derived for |ε_F| ≫ B, Γ0 [C-003], so 'amplification' at ε_F → 0 is outside its range; disorder broadening and puddles cut it off.

**Alternatives.** Any response scaling inversely with carrier density peaks near neutrality.

**Strongest reading.** The two-surface model can produce a peak with two sign changes if |ε_b| stays finite while ε_t crosses zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5; C-002; C-003
- **Would settle it:** Independent ε_t(Vg), ε_b(Vg) from Hall or quantum-oscillation data.
- **Summary:** A peak needs the two surfaces to be unequal at neutrality, and the theory is not valid as ε_F → 0.

### D-06: sign reversals as support

**Claim (verbatim).** "the sign reversals on both sides of the CNP provide further support for this interpretation" (p.5)

**Alternatives.** Apply the paper's own decomposition to its other mechanism, γ_i ∝ ±|ε_i| and G_i ∝ ε_i²: γ_total ∝ (|ε_t|⁵−|ε_b|⁵)/(ε_t²+ε_b²)². With ε_b fixed this is negative at ε_t = 0 and changes sign at ε_t = ±ε_b: one extremum and two reversals, as observed. It then grows as |ε_t| at large ε_t, unlike Fig. 3b, unless bulk shunting suppresses it. So the reversals reflect two opposite surfaces, not the scattering mechanism. Assumptions: ε_b fixed, ε_t linear in Vtg.

**Strongest reading.** The reversals support competition between two surfaces of opposite sign.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4-5; Fig. 3b
- **Would settle it:** Quantitative fits of both two-surface models, including the large-|Vtg| decay.
- **Summary:** A warping response summed over two surfaces also changes sign on both sides.

### D-07: angular symmetry

**Check.** Fig. 4 shows sinusoids of about 0.3 Ω in xy and yz and |R2ω| < 0.02 Ω in xz, as P ∥ z, I ∥ x requires. Caveats: the scans are at zero gate, the current is not stated, and the sign at B ∥ +y is positive while the zero-gate field sweeps in Fig. 5b are negative for the lowest temperatures (reading of small traces).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The angle dependence matches γ I·(P×B) with P along z.

### D-08: warping not dominant

**Claim (verbatim).** "the hexagonal warping is unlikely to be the dominant origin of the nonreciprocal response in our work" (p.6, Fig. 4c)

**Internal evidence.** The argument is that R2ω(xz) ≈ 0.

**Literature.** The cited Bi2Se3 study reports that the zx signal depends on the current direction relative to the crystal: sizeable along ΓK, negligible along ΓM, while in-plane signals persist; all with hexagonal warping [C-001]. The pattern in Fig. 4 is the pattern of their ΓM device.

**Best reply for the authors.** In that study's ΓK device the zx amplitude is more than half the in-plane one (Fig. 3a), and in its warping theory the out-of-plane to in-plane ratio grows as ε_F falls (Eq. 3: ∝ λ/ε_F against λ²ε_F) [C-001]. A null this deep would then need the current within a few degrees of ΓM, unlikely for a flake of random orientation. The paper does not make this argument, gives no orientation, and its two-surface, different-material case has no computed ratio; so the null counts against warping but does not settle it.

**Alternatives.** Current along ΓM in this flake; averaging of top and bottom contributions.

**Standard practice.** P-22: crystal orientation not determined.

The scans were also taken at zero gate, where the signal is an order of magnitude smaller than at neutrality (E-01), so they do not probe the regime of the headline.

**Strongest reading.** No out-of-plane-field response is resolved for this current direction at zero gate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; p.5-6; C-001
- **Would settle it:** Determine crystal axes, or measure a second current direction 30° away, at (−2 V, 2 V).
- **Summary:** With hexagonal warping the xz-plane signal vanishes for current along ΓM, and the current direction here is unknown.

### D-09: prior xz responses

**Claim (verbatim).** "previous works have observed a finite and clearly response in the xz plane" (p.5)

Ref. 12's preprint reports a zx response for current along ΓK and ΓK', and none along ΓM [C-001]. The sentence omits that condition, which is what makes D-08 fail.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Cite the work and state the current direction.
- **Summary:** Prior xz responses exist but depend on current direction; no reference is given.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
