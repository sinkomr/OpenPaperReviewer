# Group E: The long-time decay and its interpretation

### E-01: The superlattice intensity "continues to independently decay" over about 1 ns

**Internal evidence.** The decay is shown (C-05, C-06): about -0.08 at 3 ps, -0.16 at 50 ps, about -0.6 from 0.4 ns. "Independently" is a causal statement (independent of the lattice). Three points against taking it as shown. First, in the synchrotron data the c-axis shift is at or near its extremum (-1.15e-3 to -1.3e-3 Å-1) throughout the decay, 0.2 to 1 ns (B-07, B-08), so the lattice is not relaxing while the superlattice decays. Second, the static temperature scan (SI Fig. 2b; C-001 gives the same dimensional crossover near 400 K) shows the intensity at 300 K at about 38 per cent of its low-temperature value, falling about 1.3 per cent per kelvin; by my reading of the scan a static intensity change of -0.65 corresponds to a temperature rise of about 46 K and -0.6 to about 41 K (work/R0006/heat_estimate.py). Third, the same 1-ns record has Δc/c of about 0.05 per cent, which with a temperature rise of about 43 K implies a c-axis expansion coefficient of about 1.2e-5 per kelvin, an ordinary value for an oxide (general knowledge, not from the sources). An order-of-magnitude estimate of the deposited energy, for an unstated absorbed fraction of 0.4 to 1 of 3.7 mJ cm-2 in 100 nm and 2.5 to 3.4 J cm-3 K-1, is 45 to 150 K, the same order. The paper gives no absorbed fraction, penetration depth or temperature-rise estimate, and does not compare the decay with the static scan. At 15 ps the same comparison does not hold (Δc/c = 0.049 per cent but the intensity change is only about -0.08 to -0.10, equivalent to about 7 K), so the early lattice shift is not thermal; the quasi-thermal alternative concerns the 0.1 to 1 ns decay.

**Literature.** Ref. [25] reports the loss of c-axis correlation with temperature in equilibrium (C-001). Thermal-expansion and heat-capacity values here are my assumptions and are not verified.

**Alternatives.** (i) Heating of the film after energy transfer to the lattice (a lattice-driven, not independent, process); (ii) inhomogeneous excitation with depth; (iii) the paper's decorrelation by interlayer charge hopping; (iv) homogeneous valence averaging. Nothing in the paper excludes (i), (ii) or (iv).

**Standard practice.** Estimate the temperature rise and compare with the static dependences of the same observables (P-25); calibrate the absorbed fluence (P-24).

**Strongest reading.** The superlattice intensity decays over 0.1 to 0.4 ns to about -0.6 and recovers over tens of nanoseconds, while the mean c-axis shift stays near its maximum; whether the decay is independent of lattice heating or expansion is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2d,e; SI Fig. 2b; C-001
- **Would settle it:** the absorbed fluence and temperature rise, the static ΔI/I and Δq versus temperature compared with the delay data, and a fluence series of the ns decay
- **Summary:** the decay is shown; its independence from the lattice is not, and a quasi-thermal explanation matches both observables at 1 ns

### E-02: "Suggesting charge hopping" between the two sheets of each bilayer

**Internal evidence.** The argument (p. 21): the superlattice decay continues while in-plane SHG is on a plateau, so the decay "must therefore involve a degree of freedom to which in-plane SHG is insensitive", taken to be the randomisation of which sheet is Fe3+-rich. Weak links. (a) The SHG was measured only to 50 ps (Fig. 2c), while the main part of the superlattice decay lies at 0.1 to 1 ns, where SHG was not measured. (b) Over 3 to 50 ps the superlattice changes by about -0.08 and the SHG by less than its scatter (±0.02), against an initial step ratio of 3 to 4 between the two; the comparison is not quantitative and the probes differ in depth. (c) Ref. [25], which the paper cites for the SHG-correlation-length link, reports that SHG falls when correlation along c is lost [C-001], which would predict an SHG decrease, not insensitivity. (d) No measurement of interlayer correlation, local valence or diffuse scattering is made; the paper says so (p. 22). (e) The alternatives in E-01 are not excluded.

**Literature.** [C-001] as above; the paper cites it in support of its picture.

**Alternatives.** Heating (E-01); homogeneous Fe2.5+ (E-04); loss of in-plane order beyond what SHG records because of its depth sensitivity; polaron hopping within sheets.

**Standard practice.** An observable that distinguishes interlayer decorrelation from in-plane loss of order: diffuse scattering, resonant diffraction, SHG in the 0.1 to 1 ns window (P-8, P-12).

**Strongest reading.** The superlattice decay at 0.1 to 1 ns is compatible with loss of correlation along c, in the manner of the equilibrium high-temperature phase; it is also compatible with heating and with valence averaging, and it is not selective for charge hopping.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Abstract p. 3; pp. 21-22; Fig. 2c; Fig. 2e; C-001
- **Would settle it:** SHG over 0.1 to 1 ns with the d11 geometry, femtosecond diffuse X-ray scattering, or resonant diffraction
- **Summary:** the decay fits decorrelation but is also fitted by heating and homogenisation; the SHG that would test it was not measured on that timescale

### E-03: The equilibrium high-temperature phase as an analogue (ref. [25])

**Check.** Ref. [25] reports, above about 400 K, rod-like superlattice profiles along c with in-plane order maintained, and SHG falling with the c-axis correlation length [C-001]; the paper's description of the equilibrium phase is accurate. "Direct equilibrium analogue of the decorrelation mechanism proposed here" overstates the case: the analogue shows what the phase looks like after thermal decorrelation, and it is a thermal state, which supports the heating alternative as much as the hopping picture; and in it the SHG falls with decorrelation, unlike the claim of insensitivity (E-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 22; C-001
- **Would settle it:** SHG and superlattice intensity measured on the same photoexcited film as a function of delay and compared with the static temperature curves
- **Summary:** the equilibrium description is accurate, but the analogue is thermal and predicts an SHG decrease

### E-04: Disordered arrangement preferred over homogeneous Fe2.5+

**Check.** The paper states the limitation (the intensity cannot tell them apart, and absorption or resonant scattering would be needed) and prefers the disordered picture on the basis of the equilibrium high-temperature phase (E-03). Both statements are fair as stated; the preference is a judgement, labelled as such.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 22
- **Would settle it:** X-ray absorption or resonant scattering at the Fe K edge, as the paper says
- **Summary:** limitation stated; the preference rests on a thermal analogue

### E-05: The polarization rotates toward c with magnitude largely unchanged

**Internal evidence.** The paper measures only the in-plane (ab) SHG component and an X-ray intensity. The inference has two steps: the in-plane component falls, and "the interlayer valence imbalance that determines its c-axis component" is "left unchanged". The second step is assumed, not measured. The SHG plateau (about -0.24, an amplitude fall of about 13 per cent) is partial, and the film was not measured in an out-of-plane SHG geometry. In bulk LuFe2O4 the same group found the c-axis SHG to increase, an indirect hint for a related compound [C-002]. Fig. 4b draws the rotated vector as an established state.

**Literature.** Ref. [22] (full text, arXiv version) shows an increased c-axis SHG in LuFe2O4 [C-002]; not this compound, not a film.

**Alternatives.** A reduced vector magnitude, or an unchanged vector whose in-plane SHG decreases for other reasons (C-03).

**Standard practice.** A measurement of the out-of-plane component (for example ac-plane SHG; P-6, P-13).

**Strongest reading.** The in-plane SHG component is partly reduced; the other components were not measured in the film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 20-21; Fig. 4b; C-002
- **Would settle it:** SHG polarimetry of the film in an out-of-plane (ac-plane) geometry after excitation
- **Summary:** a vector rotation is inferred from the in-plane SHG component only; no out-of-plane measurement on the film

### E-06: Orientational cancellation rather than disappearance of local dipoles

**Internal evidence.** An inference built on E-02 and E-04, drawn in Fig. 4d. Local dipoles and their orientation are not measured; the paper lists the measurements needed and says they are left for future work (p. 22). The discussion nevertheless states the conclusion in the indicative ("is therefore suppressed").

**Alternatives.** Valence averaging, in which the local dipoles vanish (E-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02, E-04
- **Basis:** paper: p. 22; Fig. 4d
- **Would settle it:** the measurements the paper itself names: absorption or resonant scattering at the Fe K edge and femtosecond diffuse scattering
- **Summary:** a mechanism stated as a conclusion, resting on two other inferences and acknowledged to need other probes

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02 (F-01, F-02)
- Registry changes made in this phase: none
