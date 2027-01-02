# Group D: Comparisons and model

### D-01: Similar spin Hall angle to SrIrO3

**Claim (verbatim).** "the measured voltage VSCC is close to what has been reported for SrIrO3 using the same method with the SCC efficiency of ∼0.3-0.4 (26); therefore, we can correlate the similar magnitude of spin Hall angle in Bi2 Te3" (p.10)

**Internal evidence.** No angle is extracted for Bi2Te3.

**Literature.** In the source, 0.33–0.4 is a spin-torque efficiency of SrIrO3 from ferromagnetic resonance, not derived from the nonlocal voltage; its nonlocal SrIrO3 output at fixed power is quoted as about 1 µV, and its own estimate divides by the conductivity [C-001]. Inverse spin Hall voltage scales with layer resistance [C-007].

**Alternatives.** A smaller angle in a more resistive layer gives the same voltage.

**Standard practice.** P-25.

**Strongest reading.** The two material stacks give nonlocal voltages of microvolt order under different conditions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-007
- **Would settle it:** A model extraction of the angle with measured ρ, spin diffusion length and transmission, or an independent torque measurement on these bilayers.
- **Summary:** Similar voltages do not give similar spin Hall angles: voltage depends on resistivity, geometry, current, spacing and interface transmission.

### D-02: Orders of magnitude above Pt

**Claim (verbatim).** "The magnitude of the measured voltage output is orders of magnitude larger than that of conventional heavy metals such as Pt, providing compelling evidence of the superiority of topological insulators for efficient spin–charge conversion." (Conclusion, p.13; Fig. 3D)

**Internal evidence.** Fig. 3D plots V/(I·L). Bi2Te3 points (1.8–3 µm) lie at about 50–2000 Ω/m; Pt points at 0.10–0.35.

**Literature.** The Pt series in Fig. 3D, at 1, 2, 3, 4 µm, reproduces the relative values of the "BFO/Pt Thermal" series in Fig. 4e of the preprint of reference 26 [C-001]: measured from pixel positions, offsets from the 1 µm point are 0.30, 0.42, 0.53 decades in this paper and 0.28, 0.41, 0.52 there. That series is a second-harmonic, spin-Seebeck signal at fixed power. If so, a thermal signal is being compared with a DC electrically driven one. The SrIrO3 points at 0.5 and 1 µm, by contrast, keep the ratio of the electrical "BFO/SIO Spin" series. The two comparison series also appear to be scaled differently: at 1 µm the source's SrIrO3 (electrical) and Pt (thermal) voltages at fixed power differ about 60-fold, while the plotted R values differ about 6,500-fold (values read from both plots). Converting voltage at fixed power to V/(I·L) depends on each electrode's resistance, which is not given; equal geometry would need a resistance ratio near 10^4 to explain the extra factor of about 100, which seems unlikely for these materials (reviewer judgement; Pt resistivity not verified). The published version of reference 26 was not opened and may differ. Open-circuit conversion voltage depends on the layer's resistivity and thickness [C-007]; Bi2Te3 here is 3–20 µΩ·m, far more resistive than Pt films (a few tenths of µΩ·m, typical value not verified).

**Alternatives.** Leakage through BiFeO3 would also give a larger voltage for a more resistive electrode.

**Standard practice.** No Pt device was made for this study, as far as the paper states.

**Strongest reading.** No like-for-like comparison with Pt is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3D; Fig. 2B; C-001; C-007
- **Would settle it:** Pt and Bi2Te3 electrodes on the same BiFeO3 film, same geometry and current, first harmonic, converted to efficiency using measured resistivities.
- **Summary:** The Pt points match thermal second-harmonic data in the source, and raw voltage ratios across unlike resistivities do not measure conversion efficiency.

### D-03: Insensitive to layer resistance

**Claim (verbatim).** "our measurements are insensitive to the resistance of the metallic layer (as discussed below), since the detected signal corresponds to the voltage difference between the two electrically controlled antiferromagnetic states of BiFeO3" (p.12)

**Internal evidence.** The paper's own Methods 0.3 writes the bulk conversion field as proportional to ρ. A difference between two states multiplies, not cancels, that factor.

**Literature.** Conversion voltage depends on layer resistance [C-007]; reference 26 divides by conductivity [C-001].

**Alternatives.** None.

**Standard practice.** P-25.

**Strongest reading.** The difference removes polarization-independent backgrounds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.18, E_ISHE = θ_SH ρ (Js × σ); C-007; C-001
- **Would settle it:** Normalize ΔV by the measured injector current and detector sheet resistance.
- **Summary:** Differencing two states removes offsets, not the proportionality of the signal to layer resistance.

### D-04: Comparable to or above SrIrO3

**Claim (verbatim).** "The magnitude of ∆VSCC is comparable to, or even exceeds, that of existing materials, including state-of-the-art all-epitaxial Bi2 FeO3 /SrIrO3 heterostructures (22, 26)." (p.12, Fig. 3D)

**Internal evidence.** At 2 µm Bi2Te3 points run from about 65 to 2000 Ω/m against about 400 for SrIrO3; at 3 µm 80–100 against 250.

**Literature.** The SrIrO3 points at 0.5 and 1 µm keep the ratio of the electrical series in the preprint of reference 26; that preprint shows no electrical points at 2 or 3 µm, so the values compared with Bi2Te3 there could not be checked [C-001].

**Alternatives.** Device-to-device variation.

**Standard practice.** Which devices and thicknesses are plotted is not said (P-22).

**Strongest reading.** Some Bi2Te3 devices give values of the same order as those plotted for SrIrO3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D; C-001
- **Would settle it:** Same-geometry devices measured the same way, with per-device identification.
- **Summary:** Bi2Te3 points scatter about 40-fold and mostly lie below the SrIrO3 points at the same spacing.

### D-05: Tuning can reach 100 mV

**Claim (verbatim).** "by tuning the band structure of the topological insulators such as Bi2 Se3 or Bix Sb1−x , etc (as per reported works (14)), VSCC can be amplified for device applications, for example, to reach VSCC =100 mV for MESO device" (p.10)

**Internal evidence.** Calculation: 100 mV / 4 µV = 2.5×10⁴. The paper says "we suggest"; it offers no estimate.

**Literature.** Reference 14 was not opened.

**Alternatives.** Not applicable.

**Standard practice.** A projection needs a scaling law.

**Strongest reading.** Lower bulk doping is a plausible direction to explore.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.10, Fig. 3B
- **Would settle it:** A quantitative scaling estimate with stated geometry and power.
- **Summary:** The gap is about four orders of magnitude and no scaling estimate is given.

### D-06: Edelstein spin density, eq. 5

**Claim (verbatim).** "Substituting Eq. (1) and evaluating the angular integral over the Fermi circle yields" (p.17, eq. 5)

**Internal evidence.** Units: eτvE is an energy (J); times D (J⁻¹m⁻²) gives m⁻²; a spin density then needs ħ (J·s/m²). The printed eτDv²E has units s⁻¹m⁻¹. With spin ħ/2 and eq. 1 one obtains magnitude ħeτ v_F D E/4.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Dimensional check.

**Strongest reading.** Spin density proportional to ẑ × E.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eqs. 1-5
- **Would settle it:** Correct eq. 5.
- **Summary:** eτD(E_F)v_F²E/2 does not have units of spin density; ħv_F should replace v_F², up to a numerical factor and sign.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
