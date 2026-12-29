# Group E: Model and estimates

### E-01: Model field scale

**Claim (verbatim).** "Equation 26 with Ψ = 0 leads to the decay field scale Bc ≃ ⟨ET h /geff ⟩µB ≃ 0.6 T, in qualitative agreement with the experimental results of Fig. 3 and Fig. 4." (Sec. III.3, p10)

**Internal evidence.** With ETh = 2 K, geff = 30 and μB/kB = 0.672 K/T, ETh/(geff μB) = 2/(30 × 0.672) = 0.099 T. With Eq. 26 and the saw function a phase π is reached at about 0.3 T. Neither is 0.6 T. Even ETh = 4 K (Murani et al. [C-001]) gives 0.2 T. Fig. 6 is plotted in reduced units; its curves fall to half near φZ ≈ 0.7, which with φZ = μB geff B/ETh is about 0.07 T, and about 0.2 T even if φZ were in units of π. p13 also gives EZ = 15 K/T for g = 30, where gμB/kB = 20 K/T.

**Literature.** [C-001] gives ETh = 4 K for a 1 µm-scale wire; g ≈ 33 is a surface-state value [C-002].

**Alternatives.** A smaller g or larger ETh would be needed (g ≈ 5 for 0.6 T at 2 K).

**Standard practice.** Parameters should be stated and used consistently. (P-21)

**Strongest reading.** The model reproduces the shape of an interference envelope, not its field scale with the stated parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p10, Eq. 26
- **Would settle it:** Show the calculation and the converted field axis of Fig. 6.
- **Summary:** The paper's own parameters give about 0.1 T.

### E-02: Imbalance is needed for a diode

**Check.** For equal pairs I(−φ,B) = −I(φ,B), so Ic+ = Ic−; checked from Eqs. B10–B20. The simulations in Fig. 6a,b agree. The code is not given (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B1, Fig. 6
- **Summary:** Follows from the symmetry of the current-phase relation.

### E-03: Two-pair toy model conditions

**Check.** The second-harmonic quadrature Q = 8rWaWb(Wa−Wb) sin³δ cosδ/R² was rederived; Ic+ − Ic− ≈ −2Q. The result holds for orbital as well as Zeeman phases, so a diode in this model does not require spin physics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B1
- **Summary:** The perturbative derivation checks out.

### E-04: Single channel gives no diode

**Check.** Translating a current-phase relation does not change its extrema. Dolcini et al. treat this model and note that the spin axis is assumed not to rotate with momentum [C-003]; [52] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003; paper: App. B1 case 4
- **Summary:** A phase shift of one channel leaves the extrema unchanged.

### E-05: Edelstein phase explains Bmax

**Claim (verbatim).** "We therefore propose a third scenario, case iii), in which the same imbalance, along with a self-consistent Edelstein phase shift, lead to a skewness of the CPR and a critical current whose maximum occurs at non zero magnetic field" (Sec. III.3, p10; App. B2)

**Internal evidence.** A spin polarization is assigned an equivalent Zeeman field whose phase is απI/I0 with α set to 1. No interaction constant appears, so the size and sign of the back-action are assumed. With it, the simulation peaks away from zero; without it, it does not. Fig. 6c also uses a two-thirds imbalance while p10 speaks of about 20 %.

**Literature.** Gorini et al. introduce an explicit exchange constant for a related effect and estimate it dimensionally [C-004].

**Alternatives.** An ordinary series inductance, or orbital phases with unequal channels and skewed CPR (E-03), also move the maximum.

**Standard practice.** The assumption should be derived or tested. (P-2, P-12)

**Reply from the paper.** The paper words this as a proposal: p10 says "we surmise", App. B2 says the polarization is "expected" to shift the phase, and Sec. IV (p14) says "We suggest" and that further experiments are needed. Fig. 6c does show that the assumed term shifts the maximum. The mechanism is therefore a stated, untested assumption, and the paper's conclusions do not treat it as established.

**Strongest reading.** A negative-inductance-like term, if it existed with α near 1, would reproduce a shifted maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B2, Fig. 6c, Sec. IV
- **Would settle it:** Derive the coupling strength α from an exchange interaction and test Bmax against a gate or current-controlled prediction.
- **Summary:** The simulation shows the shift for an assumed coupling; no interaction giving a phase απ is derived.

### E-06: 2D Rashba estimate

**Claim (verbatim).** "we estimate γR (π/2) to be on the order of 100 A−1 T−1 , which is comparable to the experimental value" (Sec. III.4.2, p12)

**Check.** With αR = 15 meV nm, τ = 10⁻¹³ s, εF = 100 meV, g = 30 and W = 200 nm, Eq. 27 gives 124 A⁻¹T⁻¹. The paper takes the formula from Vaz et al. [C-005], whose Eq. 12 for the normalised amplitude is (3π/2)(gμB/eħ)(αR τ²/εF) jB. Eq. 27 has no 3π/2 (about 4.7). With it, the same inputs and j = I/W give about 580 A⁻¹T⁻¹, about 2.6 times the quoted experimental 225 and about 3.7 times the Fig. 8 value at 90°. The comparison value inherits C-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 27; C-005
- **Summary:** Eq. 27 omits a factor 3π/2 of its cited source; with it the estimate is about 580, still of broadly similar size.

### E-07: 1D helical estimate

**Claim (verbatim).** "and ϵF /kB = 1000 K, we obtain γ = fh RBMR /R0 ≃ 300A−1 T−1 for fh = 0.3, which is in reasonable quantitative agreement with our experimental data" (Sec. III.4.2, p13)

**Internal evidence.** With RQ = h/2e² the stated numbers give about 350 A⁻¹T⁻¹, with h/e² about 700. γ scales as fh/N², so N and fh move it by orders of magnitude.

**Literature.** Gorini et al. obtain agreement with a different set (g = 15, M = 100, δM = 10) [C-004]. ΓSO is taken from thin films; only the abstract of [69] was read [C-007].

**Alternatives.** The 2D estimate also matches (E-06), so magnitude does not discriminate.

**Standard practice.** A range should be given. (P-4)

**Strongest reading.** A 1D mechanism can reach the observed order of magnitude for suitable parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 28, 29; C-004; C-007
- **Would settle it:** Fix N and fh independently, or give the range of γ over plausible values.
- **Summary:** Agreement depends on freely chosen channel number and imbalance.

### E-08: Source of the g factor

**Check.** Du et al. obtain geff ≈ 33 ± 1 from the Zeeman splitting of a van Hove peak in tunnelling spectra with the field perpendicular to the (111) surface, not from quantum oscillations [C-002]. It is applied here to hinge states in in-plane fields, a transfer that p14 acknowledges is limited.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The source gives about 33 from a Zeeman splitting in STM spectra, out of plane.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07
- Registry changes made in this phase: none
