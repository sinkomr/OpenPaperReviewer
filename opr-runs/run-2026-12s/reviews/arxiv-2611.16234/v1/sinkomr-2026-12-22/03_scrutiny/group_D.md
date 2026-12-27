# Group D: transport

### D-01: mobility near 19 000 cm²/Vs

**Claim (verbatim).** "Transport measurement reveals an electron mobility near 19 000 cm²/Vs." (Abstract)

**Internal evidence.** One device (A), one sweep direction, one fit (Fig. 5b) to G = (Rs + L²/(μC(V−Vth)))⁻¹. The fit follows the trend but departs visibly from the data over parts of the range. Self-consistency check at V = 20 V: G = 3.95 × 7.75×10⁻⁵ S gives R = 3.27 kΩ; minus Rs = 2.2 kΩ leaves 1.07 kΩ; μ = L²/(C ΔV R) = (1.0×10⁻⁶ m)²/(2.44×10⁻¹⁷ F × 20 V × 1.07×10³ Ω) = 1.9 m²/Vs. So the number follows from the inputs, and μ scales as 1/C. C is model-dependent (D-02): 24 aF gives 19 000; 27 aF (the value [36] plots for L = 1 μm, thinner wire and oxide) gives about 17 000. My electrostatics with a 20% quantum reduction gives 30-34 aF (14 000-15 500), but it reads about 20% above [36]'s model for [36]'s own geometry; scaled to that model it gives 25-29 aF (16 000-18 500). Without the reduction C is higher and μ lower. No uncertainty, no V_th, no fit range, and no second device in the main text (p. 16 refers to S6, not supplied, for more mobility data).

**Literature.** [36] used 11 devices per run and both sweep directions, and notes that capacitance uncertainty enters mobility directly [C-001].

**Alternatives.** Hysteresis, choice of fit range, and quasi-ballistic transport in a 1 μm channel all shift a field-effect value.

**Standard practice.** Several devices, stated capacitance model, uncertainty (P-13, P-14, P-2).

**Strongest reading.** The one device shown has a field-effect mobility of about 1.4-1.9×10⁴ cm²/Vs if the cited method's 20% reduction applies (down to about 1.1×10⁴ without it).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c, p. 15; C-001
- **Would settle it:** Mobility of several devices with the capacitance model and its uncertainty stated.
- **Summary:** One device in the main text and no uncertainty; the value fits the cited capacitance method but lies at the upper end of the model range.

### D-02: capacitance 24.4 aF

**Claim (verbatim).** "we estimate C = 2.44 × 10-17 F using a finite element method following Ref. [36]." (p. 15)

**Internal evidence.** Geometry read from Fig. 5a,c: L = 1.0 μm, wire about 120-130 nm, SiO2 about 320 nm. My finite-difference Laplace solution (method and numbers in 05_methods.md, Topic 4) gives 51-53 aF/μm for an infinite wire and 37-43 aF for L = 1 μm with metal contacts, wire treated as metal, SiO2 ε = 3.9. A 20% quantum reduction, as in [36], gives 30-34 aF.

**Literature.** [36] computes a 3D Laplace capacitance with contacts and subtracts 20%; its plotted value at L = 1 μm (100 nm wire, 285 nm SiO2) is about 27 aF [C-001]. The paper's 24.4 aF is about 10% below that and about 20-45% below my unscaled estimates. My solver gives about 41 aF for [36]'s own geometry against about 34 aF implied there before the quantum reduction (141 against about 120 aF at L = 3 μm), so it reads about 20% high relative to that model; scaled by that, the paper's geometry gives 25-29 aF with the reduction, close to 24.4 aF.

**Alternatives.** Different contact shape, dielectric constant or quantum correction.

**Standard practice.** State geometry, ε, contacts and correction (P-13).

**Strongest reading.** C is a few tens of aF; 24 aF is compatible with the cited method and at the low edge of the range of models.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 5c, p. 15; C-001
- **Would settle it:** The authors' model geometry and correction factor.
- **Summary:** The model inputs are not given and 24 aF is at the low edge of independent estimates.

### D-03: quasi-ballistic transport

**Claim (verbatim).** "the observation of quasi-ballistic transport" (Abstract)

**Internal evidence.** Device B (about 320 nm), Fig. 5f: with rising B a broad low-conductance region near 0.5 × 2e²/h (e²/h) opens; in the 4.15 T cut it spans about 3.3-4.4 V and rises from about 0.45 to 0.6. No zero-field plateau at 2e²/h is evident. A 1 kΩ contact resistance is "assumed" (at e²/h, 25.8 kΩ, this is a 4% effect). One device in the main text; S6 has more, not supplied.

**Literature.** Zero-field and half-integer plateaus with bias spectroscopy are the established demonstration in InSb wires [C-014].

**Alternatives.** Resonances or a gate-defined dot in a short channel can give flat regions near e²/h at one field; no bias spectroscopy is shown to separate them.

**Standard practice.** Bias spectroscopy, several field cuts, second device (P-4, P-15).

**Strongest reading.** One short device shows a field-developed level near e²/h consistent with quasi-ballistic transport through a spin-resolved subband.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f; C-014
- **Would settle it:** Bias spectroscopy and plateau positions against gate and field in device B and another.
- **Summary:** Evidence is one plateau-like level in one device at finite field.

### D-04: 0.5, 1.0 and 1.5 plateaus

**Check.** In the Fig. 5f cut the level near 0.5 is broad; the features at 1.0 (about 4.8-5.05 V) and near 1.4 (about 5.2-5.4 V) are short shoulders a few points wide, followed by further steps of similar size that are not at quantized values. Their positions also depend on the assumed series resistance (at 2e²/h × 1.5 = 8.6 kΩ, 1 kΩ is 12%).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f
- **Would settle it:** Several line cuts and a transconductance map.
- **Summary:** Only the 0.5 level is clear.

### D-05: g-factor about 25

**Claim (verbatim).** "Based on the size of this 0.5 plateau and its evolution in B, we extracted a Landé g-factor of ~ 25." (p. 16)

**Internal evidence.** Fig. 5f is in gate voltage at V = 0. Converting a gate-voltage width ΔV to energy, gμ_B B = η e ΔV, needs the lever arm η, which is not given or shown. For g = 25 at 4.15 T, gμ_B B = 25 × 57.9 μeV/T × 4.15 T = 6.0 meV; with ΔV ≈ 1 V this implies η ≈ 0.006, which cannot be checked. No uncertainty.

**Literature.** The lever arm is obtained from finite-bias diamonds [C-014].

**Alternatives.** Any g follows from a suitable η.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f, p. 16; C-014
- **Would settle it:** The bias-spectroscopy data and lever arm used.
- **Summary:** No lever arm is shown, so g cannot be derived from what is presented.

### D-06: quantum dots and Kondo correlations

**Claim (verbatim).** "quantum dots, and Kondo correlations demonstrates the coherent quantum transport capability of the MBE-grown InSb nanowires." (Abstract)

**Internal evidence.** The main text only says Figure S5 shows a short device where a dot forms "resulting in Kondo effects" (p. 16). The supplement was not available.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 16
- **Would settle it:** Figure S5 with bias, temperature and field dependence of the zero-bias peak.
- **Summary:** All quantum-dot and Kondo evidence is in the unsupplied supplement.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-06
- Registry changes made in this phase: none
