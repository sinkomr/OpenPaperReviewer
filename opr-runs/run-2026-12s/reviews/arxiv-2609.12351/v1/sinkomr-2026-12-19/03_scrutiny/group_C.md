# Group C: Transport and Kondo interpretation

### C-01: Tc suppression

**Claim (verbatim).** "The superconducting transition temperature (Tc), defined as the onset temperature of superconductivity, is progressively suppressed by Fe doping, decreasing from 5.3 K for (x = 0) to 1.85 K for (x = 0.48)." (p. 6)

**Internal evidence.** Fig. 2c (readings ±0.1 K): Tc = 5.3, 4.7, 2.0, 1.9, 1.85 K for x = 0, 0.10, 0.27, 0.34, 0.48. The decrease is a step of about 2.7 K between x = 0.10 and 0.27 followed by a plateau to x = 0.48, not a progressive decrease; the step coincides with the jump in n_e (C-03). For x = 0 and 0.10 the diamagnetic drop in Fig. 3a confirms bulk superconductivity. For x ≥ 0.27 Tc ≤ 2 K lies at or below the lowest temperature of the magnetization data (2 K) and of the heat-capacity data (2 K, D-06); zero resistance and the 3He data are in the SI, so bulk superconductivity of the doped samples is not shown in the main text.

**Literature.** The earlier substitution work [C-002] found no superconductivity down to 1.5 K for its Fe-doped (about 1 Fe per f.u.) sample; compatible with strong suppression.

**Alternatives.** Magnetic pair breaking and non-magnetic disorder both suppress Tc in this compound ([C-005]: electron irradiation, which adds only non-magnetic disorder, suppresses Tc and Hc2), so the suppression does not by itself identify the magnetic pair-breaking channel. Inhomogeneous or filamentary superconductivity in regions with lower local x would also give an onset near 2 K.

**Standard practice.** Report zero-resistance and shielding Tc alongside the onset, and the volume fraction.

**Strongest reading.** The resistive onset Tc falls from 5.3 K (x = 0) to about 2 K at x = 0.27 and stays at 1.85-2.0 K up to x = 0.48.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 3a; C-005
- **Would settle it:** zero-resistance and shielding transitions for x ≥ 0.27.
- **Summary:** Tc falls in a step and then a plateau, shown by onset resistance only for x ≥ 0.27.

### C-02: No superconductivity for x = 0.67

**Check.** The only evidence is Fig. S14 (the 3He data), which is not available. Fig. 2a shows the x = 0.67 curve only down to 2 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. S14 not available
- **Would settle it:** the 0.4 K resistivity data (Fig. S14).
- **Summary:** The evidence is in a supplementary figure that was not supplied.

### C-03: Carrier density n_e

**Claim (verbatim).** "With increasing Fe content (x), superconductivity is gradually suppressed, whereas the carrier density ne initially increases with doping and then plateaus upon further Fe substitution." (p. 6)

**Internal evidence.** Fig. 2b at 9 T gives ρyx = -12, -10.5 and about -2 µΩ cm (±0.5) for x = 0, 0.10 and x ≥ 0.27, so n = B/(e ρyx) = 0.47, 0.54 and 2.8 × 10^27 m^-3 (Fig. 2c plots about 0.4, 0.5, 2.4-2.5). The slope changes five-fold between x = 0.10 and 0.27 and then not at all up to 0.67. With a cell volume of about 975 Å^3 (a ≈ 9.9 Å, 9.916 Å calculated in [C-003]; Z = 2 from the site multiplicities in Fig. 1a: 34 Rh + 30 S), n_e = 2.3-2.7 electrons per cell for x ≥ 0.27 against 0.5 for x ≤ 0.10. Replacing Rh by Fe at x = 0.27 changes the electron count by about -0.54 per cell (Fe has one valence electron fewer), so the Hall-derived increase of about +1.9 per cell is 3-4 times any rigid-band change and of opposite sign.

**Literature.** The Hall coefficient of the pristine compound changes sign near 60 K (p. 3); a Hall analysis of the pristine crystals gives n_s = 4.16 × 10^20 cm^-3 [C-001], the x = 0 value here, which [C-001] calls "a crude estimate", bounding the multiband error at a factor of 10. Because m* depends on n^(-1/3), a factor 10 changes m* by 2.2; but the five-fold step in n_e (1.7 in m*) is as large as the whole printed change of m* from x = 0 to 0.67 (28 to 45, a factor 1.6), so the m* trend is only as good as the n_e trend.

**Alternatives.** Two-band transport with compensating electron and hole pockets (two bands cross E_F, Fig. 1b); an anomalous Hall term in the magnetic samples (x ≥ 0.27; 10 K is below T* and near or above Tf); a change of scattering anisotropy. None is tested.

**Standard practice.** A single-band n = 1/(e R_H) holds only if one carrier type dominates and R_H is field-linear and free of an anomalous term; otherwise a two-band fit of ρxx(H) and ρyx(H) (P-25, P-26).

**Strongest reading.** |R_H| at 10 K drops about five-fold between x = 0.10 and 0.27 and is constant to 0.67. That this reflects the carrier density is not established, because the implied change in electron count cannot come from the substitution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c, p. 6; calculation (see Phase 7 log, section 2)
- **Would settle it:** a two-band analysis of ρxx(H) and ρyx(H) to higher field, with any anomalous Hall term separated, or quantum oscillations.
- **Summary:** R_H is measured, but the implied +1.9 electrons per cell with 0.27 Fe shows n_e is not a carrier count; m* and T_F inherit this.

### C-04: Logarithmic upturn

**Claim (verbatim).** "revealing a clear-cut logarithmic increase in resistivity with decreasing temperature, which is consistent with a Kondo-like scattering scenario" (p. 6-7)

**Internal evidence.** Fig. 2e (x = 0.27): ρ passes from a minimum of 223.4 µΩ cm at 33 K to a maximum of 227.1 µΩ cm at 7 K, an increase of 3.7 ± 0.3 µΩ cm (1.6 %), and the -ln T line is drawn over about 10-35 K, a factor 3.5 in temperature (0.54 decades). The residual resistivity is about 225 µΩ cm. The field suppression of the upturn and the discussion excluding electron-electron and weak-localization corrections are in the SI (not available). The upturn exists for x = 0.27 and 0.34 but not for x = 0.48 and 0.67 (p. 6), although those have more Fe.

**Literature.** The earlier substitution study [C-002] found resistivity minima in Fe-, Pd-, Ni-, Ir- and Se-substituted Rh17S15, including the non-magnetic Pd and Ni cases, attributed them to disorder and obtained a residual resistivity of about 260 µΩ cm at which quantum corrections become significant (opened in full); the x = 0.27 residual resistivity here is of that size.

**Alternatives.** (i) Disorder-induced quantum corrections to the conductivity: the sample is in the same high-ρ0 regime where [C-002] assigns the minimum to disorder; (ii) spin-disorder scattering from Fe moments before freezing; (iii) Kondo scattering from Fe or Rh moments. The paper lists (i) as unlikely but gives the reasons only in the SI. A ln T law over half a decade cannot separate (i) from (iii).

**Standard practice.** Compare with a non-magnetic substituent at similar ρ0, and test the ln T law over a wider range together with T^1/2 and T^2 behaviour, the field dependence, and scaling with a single-ion Kondo function (P-29).

**Strongest reading.** For x = 0.27 and 0.34 the resistivity has a minimum near 33-35 K and a ln T-like rise of about 1.6 % before flattening near 7 K; the shape is compatible with Kondo scattering but also with disorder-induced corrections.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, p. 6-7; C-002
- **Would settle it:** the same measurement on a non-magnetic substituent at matched ρ0 and a wider temperature and field range.
- **Summary:** A weak ln T rise is shown; it does not discriminate Kondo scattering from disorder-induced corrections.

### C-05: Negative magnetoresistance

**Check.** Fig. 2d shows negative low-field MR that becomes positive at higher field for the Fe-doped crystals, with a positive quadratic MR for x = 0 and 0.10. The text lists x = 0.27, 0.34 and 0.67, but Fig. 2d shows the x = 0.48 curve negative as well (wording omission). Negative MR is common to Kondo systems and to any magnetically disordered metal; the paper uses it only as "additional support".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The observation is shown in Fig. 2d; x = 0.48 is omitted from the sentence.

### C-06: Kondo-lattice coherence

**Claim (verbatim).** "the Kondo screening becomes coherent, manifested by a renormalized Kondo resonance, and the ground state exhibits a large quasiparticle effective mass" (p. 7)

**Internal evidence.** The evidence is one maximum in ρ(T) at T* = 7 K for x = 0.27 (Fig. 2e) and one at about 6 K for x = 0.34 (Fig. 3d), taken as the Kondo-lattice coherence temperature by analogy with CeCoIn5 and CeCu6, plus the γ and m* values (D-02, D-03). No hybridization signature (optical gap, ARPES, thermopower, Hall evolution, scaling, ρ ∝ T^2 below T*) is shown. The fall below the maximum is only about 0.4 µΩ cm, and it ends near the spin-glass freezing temperature (Tf = 2.7 K) where loss of spin-disorder scattering also gives a decrease. The comparison compounds have one Ce per formula unit; here Fe is 0.27 per 32-atom cell unit (about 5.5 × 10^20 Fe cm^-3, 0.8 at%), so a coherent lattice of Kondo scatterers is not obvious. The sample with the largest γ (x = 0.67) shows no upturn and no T* (p. 6), so the Kondo scenario does not account for the main γ result. The Kondo-active moments are not identified (Fe on an unknown Rh site, or Rh moments from DFT+U, E-07).

The abstract hedges ("possible heavy-fermion features"), and the sentence quoted above describes the regimes of the schematic in Fig. 2f; but the Results go on to state "We therefore identify T* = 7 K as the coherence temperature for x = 0.27 sample" (p. 7), and the title says "heavy electrons".

**Literature.** [39]-[44] describe coherence in dense Kondo lattices; not shown to apply to a dilute-substituted compound. [C-002] reports comparable resistivity minima in non-magnetic substituents (C-04).

**Alternatives.** Disorder-induced upturn plus loss of spin-disorder scattering on approaching Tf; Fermi-liquid behaviour of a strongly correlated, high-DOS d-band metal not involving local-moment screening.

**Standard practice.** At least a second independent signature of coherence (P-30), and a link between the proposed Kondo scale and the thermodynamic mass.

**Strongest reading.** The x = 0.27 and 0.34 crystals show a resistivity minimum at 33-35 K, a ln T-like rise, a broad maximum near 6-7 K, negative low-field MR, and an enhanced γ. These are compatible with Kondo physics; Kondo-lattice coherence and heavy-electron formation in a d-electron system are not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 3d, p. 6-7; C-002
- **Would settle it:** a non-magnetic substituent control at matched ρ0, together with a spectroscopic or thermoelectric signature of hybridization and the field-dependent scaling of the upturn.
- **Summary:** One weak resistivity maximum cannot establish coherence; the Kondo reading does not cover the x = 0.67 sample with the largest γ.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03 (D-03, D-08), C-04 and C-06 (G-04)
- Registry changes made in this phase: none
