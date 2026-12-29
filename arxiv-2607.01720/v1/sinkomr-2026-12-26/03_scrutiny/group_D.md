# Group D: multipole interpretation

### D-01: Slowing down of multipole fluctuations

**Claim (verbatim).** "indicating the slowing down of fluctuations associated with multipole degrees of freedom." (Abstract)

**Internal evidence.** The evidence is a growing αT on cooling, read as a growing τ (C-06). No multipole susceptibility, softening or ordering is measured.

**Literature.** The same attenuation is described as electronic viscosity, about 1000 times larger for this mode than for the C66 mode [C-001], and the anisotropy is accounted for by electron-phonon coupling in the γ band [C-002].

**Alternatives.** Quasiparticle (electronic) viscosity: η proportional to the electron scattering time. The size fits: with the velocity of [C-001], 13,800 dB/m at 150 MHz is η ≈ 0.27 Pa s, against about 0.34 Pa s near Tc for this mode in Fig. 2 of [C-001] (read by eye; the two zeros are set differently). It predicts f^2 scaling (seen), growth as scattering freezes out (seen), a form 1/(ρres + A T^2) (fits better than a linear-in-T rate when the background is free, not when the paper's implied backgrounds are held fixed, C-07), the same effect in α11 and none in α66 (seen, A-03), and little change with field above Hc2 (seen, B-02). Nothing in the paper rules it out (P-8, P-17).

**Standard practice.** A tier-3 claim needs a signature that the ordinary mechanism cannot give (P-9).

**Strongest reading.** The attenuation of the (C11−C12)/2 mode grows on cooling in the normal state. Its relaxation time could be that of the conduction electrons. Viscosity is itself the slow relaxation of a B1g (quadrupole-like) distortion of the Fermi surface, so the authors could say a multipole relaxation is slowing down. That is a renaming of quasiparticle scattering, not the collective fluctuation with critical slowing down, assigned to a hexadecapole, that the paper means (Secs. 4, 5).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01, C-06
- **Basis:** paper: Figs. 1–3; C-001; C-002
- **Would settle it:** Compare αT(T) with resistivity on the same crystal (and versus disorder): viscosity tracks 1/ρ(T).
- **Summary:** Ordinary electronic viscosity, already reported for this mode, accounts for every observation offered.

### D-02: No softening accompanies the attenuation rise

**Check.** Figs. 1(b) and 2(b) show CT hardening from 15 K to Tc while αT rises.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly.

### D-03: αT and CT contain hexadecapole and quadrupole contributions

**Claim (verbatim).** "These symmetry considerations indicate that αT and CT contain contributions from Hαz and O x2 −y2 ." (p. 4)

**Internal evidence.** Eqs. (3)–(5) correctly give non-zero ε_x2−y2 and ω_xy. Table III's assignment of ω_xy to A2g and ε_x2−y2 to B1g is correct.

**Literature.** Ref. 45 introduces the rotation coupling for two-electron states and states that the one-electron torque vanishes by rotational invariance [C-005].

**Alternatives.** —

**Standard practice.** Symmetry says what may couple, not what does (P-20).

**Strongest reading.** B1g coupling to CT is allowed; an A2g coupling through rotation is allowed by symmetry only for particular states whose presence is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (3)–(5), Table III; C-005
- **Would settle it:** A measured rotation coupling, for example from the C66 mode (D-05).
- **Summary:** Symmetry permits the terms but does not show that either contributes through an A2g channel.

### D-04: Rotation carries no restoring force

**Check.** Uniform rotation costs no elastic energy; ref. 45 makes the same statement for central-force states [C-005]. It concerns the elastic restoring force, not any coupling to multipoles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Standard consequence of rotational invariance.

### D-05: The electric hexadecapole is responsible

**Claim (verbatim).** "Group-theoretical considerations suggest that the electric hexadecapole Hαz with the irrep A2g in the point group D4h is the electronic degree of freedom responsible for the slowing down." (Sec. 5)

**Internal evidence.** The paper's own data argue against it. The C66 mode (q//[100], ξ//[010]) rotates the lattice by the same ω_xy as the CT mode: for equal displacement and wavenumber, |ω_xy| = qξ0/2 in both (from Eq. (5)). A coupling of H_z to ω_xy must therefore attenuate C66 too, scaled by (vT/v66)^3: 0.71 with the velocities 2.94 and 3.30 km/s [C-001] (0.38 using CT = 34.5 GPa and C66 = 65.5 GPa). From a 9,200 dB/m rise in αT this predicts at least 3,500 dB/m in α66 at 158 MHz. Observed: about 50 dB/m. The α11 mode has no rotation at all yet rises by 600 dB/m (A-03). The paper's Table III itself lists α66 as a response of A2g.

**Literature.** [C-005], whose hexadecapole assignment in Ba(Fe,Co)2As2 rests on the C66 attenuation anomaly.

**Alternatives.** B1g strain coupling (electronic viscosity or quadrupole) reproduces the pattern α_T large, α11 about one tenth, α66 and α44 absent [C-001, C-002].

**Standard practice.** Check the proposal against every mode it couples to (P-20).

**Strongest reading.** None: the pattern across modes is that of the B1g strain.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1(a), Eqs. (3)–(5), Table III; C-001
- **Would settle it:** Already decided by α66 unless a selection rule is shown that cancels the rotation coupling in the [100] geometry only.
- **Summary:** A rotation coupling would attenuate the C66 mode strongly, and the paper's C66 attenuation is flat.

### D-06: Softening expected from Kramers-Kronig is absent

**Claim (verbatim).** "while the elastic softening of CT expected from the Kramers-Kronig relation is absent." (Sec. 5)

**Internal evidence.** Kramers-Kronig links the frequency dependence of the real and imaginary parts at fixed temperature; it does not require a modulus to soften on cooling when attenuation grows. In the paper's own Eq. (1) picture, α can rise through τ alone at fixed ΔC, and at ωτ ≪ 1 the measured modulus is C0.

**Literature.** —

**Alternatives.** Growth of the scattering time at constant relaxation strength.

**Standard practice.** —

**Strongest reading.** CT does not soften from 15 K to Tc (D-02). This neither demands a non-quadrupolar origin nor distinguishes it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Figs. 1(b), 3
- **Would settle it:** A calculation of the softening expected at the measured frequencies for each mechanism.
- **Summary:** An attenuation rising through a growing τ requires no softening, so its absence discriminates nothing.

### D-07: Conductivity cannot explain it because of symmetry selectivity

**Claim (verbatim).** "increase in αT due to enhanced electrical conductivity σ at low temperatures33) is unlikely to account for the present results because the observed ultrasonic attenuation exhibits strong symmetry selectivity." (p. 4)

**Internal evidence.** Only Fig. 1(a). The next sentence says further investigation of the link with conductivity "would be desirable to clarify this point" (p. 4); the abstract and Sec. 5 carry no such reservation.

**Literature.** Electronic viscosity, which grows with the electron scattering time and hence with conductivity, is strongly mode selective in Sr2RuO4: T100 is about 1000 times weaker than L100 or T110 [C-001], explained by the nearest-neighbour bond geometry of the γ band [C-002]. The textbook cited as ref. 33 was not opened; the classical free-electron conductivity mechanism discussed there may be what is meant, but the sentence dismisses conductivity on grounds of selectivity.

**Alternatives.** This is the alternative.

**Standard practice.** Compare with resistivity (P-17).

**Strongest reading.** An isotropic free-electron estimate would not give the selectivity; the real band structure does.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Resistivity and attenuation on one crystal.
- **Summary:** Electron-scattering attenuation in Sr2RuO4 is known to be extremely mode selective, so selectivity does not exclude it.

### D-08: Not explained solely by the viscosity tensor

**Claim (verbatim).** "…is likely to be associated with the slowing down of hexadecapole fluctuations rather than quadrupole ordering, and is unlikely to be explained solely by the anisotropic viscosity tensor." (p. 4)

**Internal evidence.** No argument is given beyond the absence of softening (D-06).

**Literature.** Ref. 30 reports the anisotropy as electronic viscosity of this very mode [C-001]; [C-002] accounts for it quantitatively.

**Alternatives.** Viscosity alone (D-01).

**Standard practice.** Quantify what viscosity fails to explain (P-17).

**Strongest reading.** Not excluded that something adds to the viscosity; nothing shows a remainder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 4; C-001; C-002
- **Would settle it:** A residual in αT(T) after the viscosity expected from the resistivity is subtracted.
- **Summary:** No observation is identified that the known electronic viscosity fails to explain.

### D-09: Rotation ω_xy plays an essential role

**Claim (verbatim).** "…the rotation ω xy introduced by the in-plane transverse waves plays an essential role in Sr2 RuO4 in addition to the strains." (Sec. 5)

**Internal evidence.** No measurement isolates rotation. The mode that shares ω_xy but not ε_x2−y2, C66, shows no anomaly (D-05); the mode that shares ε_x2−y2 but not ω_xy, C11, does (A-03).

**Literature.** [C-005] states that one-electron states feel no rotation torque.

**Alternatives.** B1g strain alone.

**Standard practice.** Separate strain from rotation by comparing modes or field orientations (P-20).

**Strongest reading.** The wave contains a rotation; no effect of it is shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 1(a), Eqs. (4), (5)
- **Would settle it:** An anomaly in a mode with rotation and no B1g strain.
- **Summary:** The data show an effect that follows the B1g strain and none that follows the rotation.

### D-10: Two-electron states develop below about 15 K

**Claim (verbatim).** "the CT softening above 35 K may enhance the quadrupole-quadrupole interaction. This enhancement may promote the development of such states below approximately 15 K." (p. 4)

**Internal evidence.** None; CT hardens below 35 K.

**Literature.** —

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** A conjecture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4
- **Would settle it:** Any spectroscopic or thermodynamic signature of such states.
- **Summary:** A conjecture without supporting data.

### D-11: yz and zx orbitals can soften CT

**Check.** Table IV: Eg ⊗ Eg contains B1g, so the doublet can couple to ε_x2−y2. The claim says "can".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct group theory.

### D-12: γ-sheet deformation is crucial for the softening

**Claim (verbatim).** "Therefore, the deformation of the γ-FS is likely to be crucial for the elastic softening of CT ." (p. 5)

**Internal evidence.** None; the paper says a strain study is needed.

**Literature.** Refs. 34–36 concern the response to uniaxial strain; they were not opened. [C-002] assigns the attenuation to the γ band.

**Alternatives.** Phonon anharmonicity; α and β sheets.

**Standard practice.** —

**Strongest reading.** A plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4
- **Would settle it:** The strain experiment the paper proposes.
- **Summary:** A hypothesis the paper itself says still needs testing.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 5 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
