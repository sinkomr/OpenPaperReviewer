# Scrutiny, group C: Neighbouring phases and in-plane field

### C-01: Adjacent correlated insulator

**Claim (verbatim).** "a correlated insulator in proximity at v = -2 for D/ε0 < -0.04 V/nm, highlighted by the red color." (p. 3, Fig. 2a)

**Internal evidence.** Fig. 2a has a region saturating its 0–400 Ω scale at both 10 and 300 mK. No R(T), activation energy or value of the resistance is given in the main text.

**Literature.** Ref. [47] identifies a ν = -2 insulator with D tuning in a related device [C-002].

**Alternatives.** A resistive semimetal or a domain-wall-dominated region would also saturate a 400 Ω scale.

**Standard practice.** An insulator needs dR/dT < 0 or a gap. Figs. S5 and S8 may bear on it but are not supplied.

**Strongest reading.** A strongly resistive state borders the pocket at negative D.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** R(T) inside the region from 10 mK to several kelvin.
- **Summary:** A highly resistive region is shown; insulating temperature dependence or a gap is not.

### C-02: Effect of in-plane field on the phases

**Check.** The resistive region reaches higher D in Fig. 3a than in Fig. 2a despite its doubled colour scale, and the dark pocket is somewhat smaller. The direct comparison is in Fig. S5, not supplied. Ref. [47] reports a slight expansion of its zero-field pocket with B∥ [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 3a
- **Summary:** Comparing Figs. 2a and 3a shows the expected shifts.

### C-03: Lobe-shaped phase and hysteresis

**Check.** Fig. 3b and 3c show step-like loops several tenths of a volt wide. The wording is a suggestion; sweep-rate dependence would exclude charging lag.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3c
- **Summary:** Large gate hysteresis at the lobe boundary supports a first-order suggestion.

### C-04: Quarter metal

**Claim (verbatim).** "Inside the metallic region, the oscillations extracted after background subtraction indicate a one-fold degeneracy, g ≈ 1" (p. 4, Fig. 3d, 3e)

**Internal evidence.** Marked period Δn ≈ 0.023×10^12 cm^-2; eB⊥/h at 1 T = 0.0242×10^12 cm^-2, so g = Δn h/(eB⊥) ≈ 0.95. Neighbouring minima of the pink trace are unevenly spaced.

**Literature.** Ref. [3] is the cited precedent for quarter metals; not opened.

**Alternatives.** Noise or a mixture of periods; a spectrum would exclude them.

**Standard practice.** Periodicity analysis over many periods (P-13); Fig. S7 is not supplied.

**Strongest reading.** One period in the trace matches one-fold degeneracy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** The Fourier spectrum of the oscillations (Fig. S7).
- **Summary:** The one marked period gives g ≈ 0.95, but other spacings in the trace differ and the spectral analysis is not supplied.

### C-05: Fourfold metal outside the lobe

**Check.** The evidence is wholly in Fig. S8.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S8.
- **Summary:** The frequency spectra are in Fig. S8, not supplied.

### C-06: In-plane field survival and Pauli limit

**Claim (verbatim).** "The characteristic SC evidence persists in in-plane magnetic fields up to 2T, which indicates a strong Pauli limit deviation" (p. 4, Fig. 3a, 3f)

**Internal evidence.** Fig. 3a keeps the pocket at 2 T and the Fig. 3f inset gives Tc ≈ 0.185 K. With BP ≈ 1.25 kB Tc/μB = 1.86 T/K × 0.18 K = 0.33 T [C-002], 2 T is about six times BP.

**Literature.** Ref. [47] reports more than four times BP in a related system [C-002].

**Alternatives.** In-plane misalignment would add B⊥ and tend to destroy, not preserve, the pocket. Spin-orbit enhancement is not expected to be large without a proximitizing layer.

**Standard practice.** Only resistance-based evidence is shown at 2 T; no dV/dI map (in Fig. S5 if anywhere). Alignment procedure not stated.

**Strongest reading.** The superconducting-like pocket survives to 2 T, well beyond the g = 2 singlet limit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3f; C-002
- **Summary:** The low-resistance pocket and a finite B⊥c persist at 2 T, about six times the weak-coupling Pauli field.

### C-07: Coherence-length change

**Claim (verbatim).** "in which ξGL decreases from 467 nm at B// = 0 to 145 nm at B// = 2 T." (Abstract; p. 4, Fig. 3f)

**Internal evidence.** Recomputed: ξ = [Φ0/(2π B⊥c(0))]^1/2. The 2 T inset intercept of 15.5 mT gives 146 nm. 467 nm requires B⊥c(0) = 1.5 mT. In Fig. 2e, which the text uses as the zero-field reference, zero-bias dV/dI is near zero at 3 mT, ≤ 25 Ω at 5 mT and reaches half of the ≈ 170 Ω normal value only near 8–8.5 mT, which would give ξ ≈ 200 nm.

**Literature.** Ref. [24] and Ref. [47] use the same orbital relation [C-003] [C-002].

**Alternatives.** Fig. 2e and Fig. 3f may be at different (ν, D), which neither caption states; a different RN or threshold could shift the zero-field value, but not easily by a factor of five.

**Standard practice.** The raw zero-field and 1 T B⊥c(T) data (Fig. S6), the gate point and an alignment correction are needed (P-12).

**Strongest reading.** ξ ≈ 145 nm at 2 T. The zero-field value, and hence the size of the change, is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, 3f
- **Would settle it:** R(B⊥, T) at B∥ = 0, 1 and 2 T at one stated (ν, D), with RN shown.
- **Summary:** 145 nm at 2 T follows from the data shown; 467 nm at zero field is at odds with Fig. 2e, which keeps low resistance to about 8 mT.

### C-08: Critical current under in-plane field

**Claim (verbatim).** "whereas the critical current Ic barely changes." (Abstract)

**Internal evidence.** No main-text figure or sentence outside the abstract gives Ic at more than one B∥.

**Literature.** No outside source applies.

**Alternatives.** Not assessable without the data.

**Standard practice.** A headline comparison needs the data shown (P-6). Any evidence would be in supplementary figures not supplied.

**Strongest reading.** Nothing can be concluded from the material posted.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Figs. 2, 3
- **Would settle it:** Ic versus B∥ at fixed (ν, D, T).
- **Summary:** No Ic versus B∥ data appear in the main text or figures.

### C-09: Tighter Cooper pairs

**Claim (verbatim).** "The observations conclusively indicate more tightly bound Cooper pairs under in-plane fields" (p. 4)

**Internal evidence.** Fig. 3f gives Tc ≈ 0.185 K at 2 T against 0.18 K at zero field; the abstract says Ic barely changes.

**Literature.** No source is cited.

**Alternatives.** ξGL also depends on Fermi velocity, carrier density, mean free path and phase stiffness, all of which in-plane field can change through polarization. The zero-field value itself is uncertain (C-07).

**Standard practice.** A gap or pairing-strength measurement would be needed (P-6).

**Strongest reading.** The B⊥c behaviour changes with B∥; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 3f; Abstract
- **Would settle it:** Tunnelling or point-contact gap versus B∥, or a mean-free-path analysis.
- **Summary:** A GL length from B⊥c does not by itself measure binding, and Tc and Ic are reported nearly unchanged.

### C-10: Spin-polarized scenario

**Check.** The Pauli violation (C-06) is a reasonable motivation, as worded. Ref. [47] draws a similar, partially spin-polarized, reading in a related system [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-002
- **Summary:** Survival far above the Pauli field motivates, without proving, spin polarization.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07
- Registry changes made in this phase: none
