# Group D: temperature dependence and diode effect

### D-01: transmission 0.805 ± 0.027

**Claim (verbatim).** "Fitting the Ic-T curve yields 𝜏 = 0.805 ± 0.027, suggesting highly transparent edge transport channels." (p.8)

**Internal evidence.** Eq. 1 needs Δ(T); neither Δ(0), Tc nor the T law is given. I read the 12 points of Fig. 3b from a 600 dpi crop, calibrated on the axis ticks (31.8 nA at 20 mK, against ≈35 nA in the text), and refitted Eq. 1 with BCS-like Δ(T) = Δ0 tanh(1.74 √(Tc/T − 1)), maximising over φ and leaving the amplitude free. Fits of nearly equal quality exist for very different τ: Δ0/kTc = 1.4 gives τ = 0.18 (Tc 0.67 K, rms 2.8 %); 1.76 gives τ = 0.67 (0.67 K, 2.9 %); 2.2 gives τ = 0.89 (0.66 K, 3.0 %); 3.0 gives τ = 0.98 (0.65 K, 3.4 %). τ is set by the assumed gap, not by these data, so ±0.027 is not the uncertainty. Also, EJ = ħIc/2e for 35 nA is 0.83 K in temperature units, comparable to the temperatures where Ic falls, so thermal phase fluctuations can shape the apparent Ic(T) [C-003].

**Literature.** Ic = N eΔ0/ħ and the transparent-channel forms [C-002].

**Alternatives.** Gap closure of the induced superconductivity; phase diffusion [C-003].

**Standard practice.** State Δ, Tc, fit parameters and their covariance (P-5, P-14).

**Strongest reading.** Eq. 1 can describe Ic(T); the data do not determine τ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Fig. 3b; C-002; C-003
- **Would settle it:** an independently measured induced gap, or the CPR measured in an asymmetric SQUID.
- **Summary:** A refit shows τ from about 0.2 to 0.98 fits, depending on the unstated gap.

### D-02: short-junction behaviour excludes bulk

**Claim (verbatim).** "the observed short-junction behavior cannot be explained by diffusive bulk states alone and instead reflects highly phase-coherent edge channels" (p.9)

**Internal evidence.** The argument is that Ic saturates at low T, and that ξbulk = 23.8 nm < L. ξbulk comes from Fig. S4, not supplied, and the gap used in it is not stated (ξ = √(ħD/Δ) changes by √12 ≈ 3.5 between the Nb gap and a 0.09 meV induced gap). Saturation of Ic below a temperature set by the smaller of the gap and Thouless energy also occurs in long junctions at low enough T. JJ-13, with a larger bulk contribution, does not saturate (ED Fig. 7). The paper's strongest reply is JJ-10D: at L = 200 nm, about 8 ξbulk, it also follows Eq. 1 (ED Fig. 8e). That fit leaves τ free and states no gap, which D-01 shows to be flexible; its Ic keeps changing down to about 0.1 K; and no Thouless energy is given to compare with the temperature range.

**Literature.** Transparency and length regimes [C-002].

**Alternatives.** A diffusive junction with L of order ξ; a small induced gap limiting Ic(T).

**Standard practice.** Thouless energy and induced gap compared for the bulk (P-14).

**Strongest reading.** Ic(T) of the d = 10 junctions saturates and can be described by a short-junction form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-01
- **Basis:** paper: p.8-9, ED Figs. 7, 8e; Fig. S4 not supplied
- **Would settle it:** bulk diffusion constant, induced gap and Thouless energy stated, or L-dependence of Ic.
- **Summary:** Saturation does not by itself single out phase-coherent edge channels.

### D-03: diode effect and skewed CPR

**Check.** Fig. 3e and ED Figs. 8b, 9b,e show Ic+ and |Ic−| shifted against each other and odd in Bz, clearest in JJ-10D. Geometric inductance at tens of nA gives far less than 0.01 Φ0 of self-flux (L of a few pH), so it does not explain the shift. A two-path interferometer with sinusoidal junctions has no diode effect, so higher harmonics are implied [C-004]. Current sweep direction is not stated; the CPR shape itself is not measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Diode effect shown in four devices; a non-sinusoidal CPR follows.

### D-04: diode effect consistent with helical edge states

**Claim (verbatim).** "Therefore, the observed JDE provides evidence for a skewed edge-channel CPR, consistent with coherent transport through helical edge states." (p.10)

**Internal evidence.** As D-03.

**Literature.** The effect needs no spin-orbit coupling or topology, only two junctions with non-sinusoidal CPR and a flux [C-004].

**Alternatives.** Any two transparent, unequal paths.

**Standard practice.** Say what the diode effect cannot discriminate (P-15).

**Strongest reading.** The diode effect is evidence for non-sinusoidal interfering paths; its consistency with helical states carries no weight for them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-004
- **Would settle it:** a helicity-sensitive measurement.
- **Summary:** Skew is indicated; the diode effect does not bear on helicity.

### D-05: diode efficiency values

**Check.** Fig. 3f gives about −0.1 near −0.5 mT, 0 at 0 and +0.05 to +0.1 at 0.5-0.75 mT. Ic steps of about 2 nA in 30 nA make each point uncertain by about ±0.05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees with Fig. 3f within its step noise.

### D-06: inequivalent edges from inversion breaking

**Claim (verbatim).** "inversion-symmetry breaking renders the helical modes at opposite edges inequivalent" (p.10)

**Internal evidence.** No calculation compares the two edges, and the slab used for the band calculation is described as centrosymmetric (p.5).

**Literature.** Unequal junction amplitudes and harmonics suffice for a diode effect [C-004].

**Alternatives.** Fabrication asymmetry of the two mesa edges.

**Standard practice.** A ribbon calculation of both edges (P-15).

**Strongest reading.** The (111) symmetry permits inequivalent edges.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5, p.10; C-004
- **Would settle it:** edge-resolved calculation for both terminations.
- **Summary:** Asserted; not calculated or measured.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
