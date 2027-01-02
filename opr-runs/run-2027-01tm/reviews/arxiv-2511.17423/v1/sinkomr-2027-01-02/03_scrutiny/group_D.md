# Scrutiny, group D: Zero displacement field and the bulk

### D-01: SC2 and SC3 on opposite surfaces

**Check.** Fig. 4a shows the two trajectories with opposite slopes. SC2 and SC3 also respond differently to B∥ (Fig. S6d: SC2 T_c rises, SC3 falls), which the paper does not discuss; it does not contradict the assignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** At |D| ≈ 0.05 V/nm the two branches move along opposite single-gate directions.

### D-02: Superconductivity persists to D = 0

**Claim (verbatim).** "superconductivity can persist to zero displacement field where the system is inversion symmetric." (Abstract; p. 7, Figs. 4a,b, S6g)

**Internal evidence.** At D = 0, R_xx drops from about 45 Ω to 29 Ω at 8 mK and recovers by 60 mK (Fig. 4b). The region is continuous with the D = ±0.02 V/nm pockets (Fig. 4a), and R_xx(n, B∥) at D = 0 survives to about 1 T (Fig. S6g).

**Literature.** Dual-carrier superconductivity in R8G and R6G is reported at non-zero D [C-001, C-009].

**Alternatives.** A resistance dip from a phase transition without superconductivity would not be expected to merge continuously with pockets that show critical currents. A small residual D from offset calibration cannot be excluded at the 0.01 V/nm level, but the domain spans a finite D range.

**Standard practice.** The paper's own criteria include dV/dI and B⊥ suppression, shown at D = 0.02 V/nm (Fig. S6b,c) and not at D = 0 (P-16). This is a note: continuity makes the identification reasonable.

**Strongest reading.** The superconducting domain includes D = 0.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Fig. S6g
- **Summary:** A continuous low-resistance domain reaches D = 0 with the same temperature onset and in-plane-field response.

### D-03: Differs from previous multilayer studies

**Claim (verbatim).** "In contrast to previous studies of rhombohedral multilayers, however, we find that superconductivity can persist to zero displacement field" (Abstract (novelty))

**Internal evidence.** The claim is that earlier studies did not see superconductivity persisting to D = 0.

**Literature.** Kumar et al. report R8G pockets at finite D and moiré R7G pockets at non-zero D [C-001]; Deng et al. report R6G superconducting-like states at non-zero electric field [C-009]; the hexalayer pockets of reference 21 lie at large D or, for the weakest, near |D| ≈ 0.1 V/nm [C-013]. None reports superconductivity at D = 0.

**Alternatives.** An unsearched or uncited work could exist; the search in this review was limited.

**Standard practice.** Novelty claims need a survey of prior work; this one cites the closest preprints.

**Strongest reading.** No counterexample was found in the sources opened.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001, C-009, C-013
- **Summary:** The dual-surface superconductivity found in the opened prior works sits at non-zero displacement field.

### D-04: Merged domain tuned by total density

**Check.** Fig. 4a: between D ≈ −0.01 and +0.01 V/nm the domain runs at nearly constant n ≈ −5.75×10^12 cm^-2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Near D = 0 the trajectory is vertical in the (n, D) plane.

### D-05: Simultaneous spin onset on both surfaces at D = 0

**Check.** Fig. 4d shows the merging of two derivative peaks into one of roughly summed height. With the inversion symmetry at D = 0 this supports onset on both surfaces; a layer-selective state cannot be excluded by the edge measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** ∂B/∂n has one peak at D = 0 and two at 0.04 V/nm.

### D-06: Two independent superconductors coupled by tunneling

**Claim (verbatim).** "Energetic considerations suggest that superconductivity in this regime is described by the existence of two independent surface superconductors coupled via tunneling through the insulating single crystal graphite bulk." (Abstract; pp. 7-8)

**Internal evidence.** The argument on p. 8 is that interactions are stronger within a surface than between surfaces and that conduction and valence bands are nearly degenerate at D = 0, so pairing is 'not likely to be layer indifferent'. No inter-surface tunneling energy, pairing energy or coherence length is compared, although the abstract refers to energetic considerations. The paper's best support is its own band structure: at D = 0 the valence and conduction bands are nearly degenerate over a wide range of momenta near K (p. 3, Fig. 1a), which indicates weak mixing of the two surfaces, but the plot cannot resolve a splitting on the scale of a gap set by T_c below 100 mK (microelectronvolts). The paper proposes critical-current and plasmon measurements, so no Josephson signature is in hand.

**Literature.** Kumar et al. describe the dual-surface regime as two nearly isolated electron gases with a small layer-delocalized fraction [C-001].

**Alternatives.** A single condensate in hybridized surface states, or two surfaces locked so strongly that the phase difference is irrelevant, would give the same transport. A 13-layer crystal is about 4 nm thick; coupling strength is the open quantity.

**Standard practice.** A tier-3 statement needs an estimate of the single-particle tunnel splitting at the Fermi momentum against T_c, or an inter-surface measurement (P-7).

**Strongest reading.** Carriers at D = 0 are surface weighted on both faces, so a coupled two-surface model is a reasonable hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8 (no energy estimate or measurement)
- **Would settle it:** The calculated inter-surface splitting at the pairing momentum compared with the gap, or a surface-contacted critical-current measurement.
- **Summary:** Surface polarization makes a two-surface description plausible; 'independent' and 'Josephson coupled' are neither estimated nor measured.

### D-07: Bulk rhombohedral graphite is insulating at large N

**Claim (verbatim).** "evolve into the physics of separate surface states at the boundaries of the insulating, incompressible three dimensional graphite bulk for large N ." (Discussion, p. 8)

**Internal evidence.** The devices are 13-14 layers, where bulk-like subbands are split by confinement.

**Literature.** Heikkilä and Volovik find that as N → ∞ the interior is a semimetal with a spiral nodal line [C-004]. Xiao et al. find gapped bulk-like states for thin slabs but a semimetallic ideal bulk [C-005]. Shi et al. report gapped bulk states in films up to 50 layers, which supports the finite-thickness statement [C-003].

**Alternatives.** Disorder or stacking faults could localize bulk carriers in real thick films; that is not what the sentence says.

**Standard practice.** State the thickness range over which the bulk is gapped.

**Strongest reading.** For the measured and moderately thicker films, the bulk is effectively insulating near neutrality.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004, C-005
- **Would settle it:** Replace 'for large N' by the thickness range, or show a bulk gap calculation against N.
- **Summary:** Theory for ideal rhombohedral graphite gives a semimetal in the large-N bulk, with a gap in bulk-like states only at finite thickness.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
