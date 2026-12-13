# Group D: Exclusion of alternatives

Re-read: Sec. IV p. 5 (first four paragraphs), Figs. 3-5.

### D-01: Nb-lead geometry is insignificant for the Ic(B) shapes

**Claim (verbatim).** "However, the zero-resistance region is suppressed at the same 1 T field for both field orientations in Fig. 4, so the geometry of the Nb leads (i.e. vortex penetration effects, etc) seems to be insignificant to explain the qualitatively different Ic(B) patterns" (Sec. IV, p. 5)

**Internal evidence.** The equal suppression field (B-05) concerns where Ic reaches zero, not the shape of Ic(B) below it. For a planar junction with thin-film leads, a perpendicular field causes flux focusing (the effective area grows with the lead width) and vortex entry into the 10 µm wide, 100 nm thick Nb films at fields far below 1 T; an in-plane field does neither. These effects act on the pattern shape at low fields, exactly where the two orientations differ. No estimate of flux focusing or of the vortex-entry field is given (P-24, P-27).

**Literature.** Refs 64 and 65 (Brandt; Brandt and Mikitik) treat thin superconductors in perpendicular and oblique fields; not opened, and the paper does not say what it takes from them. Ref 66 [C-007] shows from magneto-optics that flux fronts in Nb films are strongly shaped by edge indentations and sub-micrometre edge roughness, which, if anything, points to lead-geometry effects mattering.

**Alternatives.** Vortices trapped in the leads near the junction shift the local phase and distort Ic(B) irregularly, and do so only in perpendicular field: this alone could make the perpendicular pattern "qualitatively different". Not excluded.

**Strongest reading.** The Nb leads lose the zero-resistance state at a similar field in both orientations.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-05
- **Basis:** paper: Fig. 4, Sec. IV p. 5; C-007
- **Would settle it:** Ic(B) in perpendicular field after zero-field cooling, swept from zero both up and down over a few mT, compared with the flux-focusing estimate for this geometry.

### D-02: A Nb short is excluded

**Claim (verbatim).** "If the Nb short circuit existed, Ic would be almost independent of the magnetic field within the given range28, also, strong asymmetry between the critical and reverse currents would be observed67, in contrast to the data in Figs. 3 and 4." (Sec. IV, p. 5)

**Internal evidence.** The stated reasons are weak: a narrow Nb filament also loses its critical current as the field approaches the film's critical field (here about 1-2 T), so field dependence over ±1 T does not distinguish it; and switching/retrapping asymmetry depends on heating and damping rather than on what material the link is. Refs 28 and 67 were not opened in this run (ref 28 is C-011, unverified); no verdict here rests on them. A better argument is in the paper but not used: the zero-resistance state disappears above about 3.4 K (Fig. 3b) while the Nb remains superconducting to about 9 K, which a direct Nb-Nb short would not do.

**Strongest reading.** The data (Fig. 3b) are inconsistent with a direct Nb short; the reasons given in the sentence are not what establishes this.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Sec. IV p. 5
- **Would settle it:** A control junction pressed in the same way with an insulating flake, or the Fig. 3b argument made explicitly.

### D-03: Fast fluctuations cannot come from the Nb leads

**Claim (verbatim).** "Also, niobium is a conventional s-wave superconductor, so the fast aperiodic fluctuations in Fig. 5 can not be expected for 10 µm wide niobium leads66." (Sec. IV, p. 5)

**Internal evidence.** Being s-wave does not prevent field-dependent irregularities from vortex entry, pinning and flux jumps in the leads, which are history-dependent effects of the lead's vortex state, not of its pairing symmetry. The paper shows no test (B-07, B-08).

**Literature.** Ref 66 [C-007] (abstract read; full text not reachable) is a magneto-optical study of flux penetration in Nb films with edge indentations: flux fronts depend on indentation shape, temperature and edge roughness, and avalanches and thermomagnetic instabilities are discussed. It does not state that irregular Ic(B) cannot arise in Nb leads; its subject suggests the opposite concern. Does not support the use made of it.

**Alternatives.** Vortex dynamics in the leads; undersampled fine interference (B-08). Neither excluded.

**Strongest reading.** None beyond the fact that Nb is s-wave.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-06
- **Basis:** paper: Sec. IV p. 5; Fig. 5; C-007
- **Would settle it:** Ic(B) retraced in both sweep directions; a reference junction with a non-magnetic, non-topological flake in the same lead geometry.

### D-04: No bulk Josephson current because ξ << L

**Claim (verbatim).** "Despite Ti2MnAl is characterized by conductive bulk, one cannot expect the bulk Josephson current for 2 µm long Nb-Ti2MnAl-Nb junctions68,69, because of much smaller bulk coherence length ξ << L." (Sec. IV, p. 5)

**Internal evidence.** No value of ξ, mean free path, resistivity, diffusion constant or carrier density for Ti2MnAl is given, so ξ << L is asserted. Ti2MnAl is described as a spin-gapless semiconductor with low carrier density (ref 35 [C-001]); D could be small, but it is not measured.

**Literature.** Ref 69 [C-010] (paper's own citation) is the standard treatment of long diffusive SNS junctions. It shows that junctions with L much longer than the coherence length sqrt(ħD/Δ) still carry a supercurrent, with eRnIc ≈ 10.82 times the Thouless energy at T = 0; what suppresses it is kT large compared with the Thouless energy (L larger than the thermal length). So ξ << L is not by itself a reason to exclude a bulk supercurrent. Supports in part.

**Alternatives.** Bulk diffusive supercurrent close to the contacted face; supercurrent over a shorter effective length than 2 µm (B-01). Not excluded.

**Strongest reading.** If Ti2MnAl has a small diffusion constant, a bulk supercurrent over 2 µm at 1.4 K would be small; this is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p. 5; C-010
- **Would settle it:** Measured resistivity and carrier density (hence D and the Thouless energy) of the flakes, and Ic for a series of junction lengths.

### D-05: Effects belong to the proximitized Ti2MnAl surface

**Claim (verbatim).** "Thus, the observed effects should mainly be associated with the specific properties of the proximized fully compensated ferrimagnet Ti2MnAl surface." (Sec. IV, p. 5)

**Internal evidence.** The supercurrent does pass through Ti2MnAl (B-01, D-02), so the observed effects involve the proximitized Ti2MnAl. "Specific properties ... surface" requires D-01 and D-03 (lead effects excluded) and a comparison with a junction where the specific properties are absent (P-4); neither is shown.

**Strongest reading.** The supercurrent flows through the Ti2MnAl flake near its contacted face; which properties of it shape Ic(B) is open.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-01, D-02, D-03
- **Basis:** paper: Fig. 3b; Sec. IV p. 5
- **Would settle it:** A control device with a non-magnetic, non-topological metal flake pressed onto identical Nb leads, measured the same way.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05 (E-07)
- Registry changes made in this phase: none
