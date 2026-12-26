# Phase 3: Group E, Twist-angle dependence

### E-01: Coupling depends on twist

**Claim (verbatim).** "the Josephson coupling strength exhibits a pronounced dependence on twist angle, with characteristic voltages maximized near crystallographically equivalent orientations and suppressed at intermediate angles" (Abstract; §3.5; §4)

**Internal evidence.** Fig. 5a: six junctions, one per angle. D (~31°) is 0.17 mV; the rest 4.05 to 6.4 mV. B (45°, an intermediate angle) has 5.9 mV, 92% of A. Three observations say the ~mA currents of A to C may not be the interface's: (i) D, while resistive, shows hysteretic jumps at about ±1.2 mA, the current at which A to C switch (Fig. 1c); (ii) no Fraunhofer minima up to 3 T (C-03); (iii) IcRn above the ballistic limit (B-07). No flake or lead critical current is reported.

**Literature.** Farrar et al. found twist-dependent dynamics in NbSe2 junctions and verified with extra voltage probes that the flakes' Ic exceeded the junction's [C-001]. Li et al. found no twist dependence in Bi2212 c-axis twist junctions [C-003], a different material.

**Alternatives.** Series element limiting A to C; device-to-device variation (one junction per angle); twist. Only the last is argued.

**Standard practice.** Several junctions per angle and a flake control (P-12, P-15).

**Strongest reading.** If A to C are limited by a series element, their interface currents are at least as large as measured, so D is still far weaker than they are. That supports suppression in one junction near 30°. It does not give the maxima, their values or a curve. E and F could not be inspected.

A narrower form stands, so the headline rule gives Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2a-c, 5a; C-001; C-009
- **Would settle it:** Flake and lead Ic measured in each device, Fraunhofer patterns, and two or more junctions per angle.
- **Summary:** A large contrast between the ~30° junction and the others stands; the plotted values for the others are not shown to be junction properties.

### E-02: |cos 3θ| form

**Claim (verbatim).** "approximately captured by a 60∘-periodic form such as" (§3.5, p. 12, Fig. 5a)

**Internal evidence.** |cos 3θ| × 6.5 mV against data: 45° nominal 4.6 vs 5.9; 40° 3.3 vs 4.05; E at its estimated 22° 2.6 vs 4.5. The amplitude is chosen to fit; its shape near 30° rests on D alone. Using estimated angles worsens some points and improves others. Derivation: with uniform T_k and Δ(φ) = Δ0(1 + a cos 6φ), ∫Δ(φ)Δ(φ+θ)dφ ∝ 1 + (a²/2)cos 6θ, which never vanishes for |a| < 1. A |cos 3θ| zero arises from a sign-changing cos 3φ (f-wave-like) gap, since ∫cos 3φ cos 3(φ+θ)dφ ∝ cos 3θ, which is not the gap the text describes.

**Literature.** Klemm et al. treat angular dependence for given gap symmetries and tunnelling coherence [C-004] (abstract).

**Alternatives.** Momentum-selective T_k with the multiband Fermi surface could give a strong minimum; not calculated.

**Standard practice.** A calculation with stated T_k, gap and Fermi surface.

**Strongest reading.** The 60° symmetry of the lattice is expected; this particular form is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; §3.5 p. 12
- **Would settle it:** Model calculation, plus junctions between 20° and 40°.
- **Summary:** The curve misses several points, and a six-fold s-wave gap cannot produce a zero at 30°.

### E-03: Twist-junction framework

**Claim (verbatim).** "Within the c-axis twist-junction framework12, the angular dependence of the Josephson coupling can be expressed as" (§3.5, p. 12)

**Internal evidence.** The formula writes IcRn as a gap-overlap integral.

**Literature.** No record exists for Phys. Rev. B 58, 118; the listed title is that of Klemm et al., PRB 58, 1051 [C-004], with a different author list. The related experiment by Li et al. found Jc independent of twist and concluded tunnelling was incoherent [C-003].

**Alternatives.** Incoherent tunnelling removes the angle dependence for an isotropic gap.

**Standard practice.** Cite the theory and state the coherence assumption.

**Strongest reading.** For coherent tunnelling, coupling depends on the gap overlap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** A corrected reference.
- **Summary:** The overlap expression is a textbook form, but the reference as listed could not be found.

### E-04: Trend confirms momentum-space control

**Claim (verbatim).** "The observed trend therefore confirms that the Josephson coupling strength in clean NbSe2/NbSe2 vertical junctions remains strongly governed by twist-angle-controlled momentum-space alignment" (§3.5, p. 12; §4)

**Internal evidence.** Fig. 5a; see E-01 and E-02.

**Literature.** Farrar et al. offered momentum selectivity as a hypothesis and noted that interface atomic arrangement could also cause the dependence [C-001].

**Alternatives.** Stacking registry, device variation, series-limited currents.

**Standard practice.** Test against an alternative that predicts differently (P-8).

**Strongest reading.** The contrast at 30° is compatible with momentum mismatch.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 5a; C-001
- **Would settle it:** Controlled twist series with replicates.
- **Summary:** One junction per angle with unverified currents cannot confirm a mechanism; the data are only compatible with it.

### E-05: Efficiency small and twist independent

**Claim (verbatim).** "the supercurrent diode efficiency remains negligibly small and shows no systematic twist-angle dependence" (Abstract; §3.5; §4)

**Internal evidence.** Fig. 5b (0.07 T, 2 K): five junctions ≈ 0, D ≈ 7%. Fig. 2e: B up to 8.4%, C 5% at 3 T. No field sweeps of E and F are in the paper. D, at the angle extreme, is the one junction with a large value, so "no dependence" rests on treating it as extrinsic (C-09 not established).

**Literature.** Ren et al. report that twist angle controls diode efficiency in NbSe2/NbSe2 junctions, strongly enhanced near 30° [C-002] (abstract). The paper cites that work without saying it reports the opposite.

**Alternatives.** 0.07 T may be too low a field to show a field-linear effect (C-12).

**Standard practice.** Compare junctions at several fields, with uncertainties (P-13).

**Strongest reading.** At 0.07 T, |η| ≲ 1% in the five junctions with IcRn of 4 to 6 mV, with no trend among them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2e, 3e, 5b
- **Would settle it:** Full field sweeps for all junctions and more junctions near 30°.
- **Summary:** It holds at 0.07 T within about 1% for five junctions; at higher field B reaches 8%, and the ~30° junction is the exception.

### E-06: Coupling and nonreciprocity decoupled

**Claim (verbatim).** "These results establish a clear decoupling between Josephson coupling and supercurrent nonreciprocity in twisted NbSe2/NbSe2 junctions." (Abstract; §1)

**Internal evidence.** Fig. 5: Vc 4 to 6.4 mV with η ≈ 0 in five junctions; D has Vc 0.17 mV and η ≈ 7%. The one large change in coupling coincides with the one large change in η, which the paper's §3.6 itself presents as a link between weak coupling and diode response.

**Literature.** Ren et al. report both changing together with twist [C-002].

**Alternatives.** D's η may be noise (C-09), in which case decoupling is untested at weak coupling.

**Standard practice.** A correlation needs spread in the coupling values with replicates (P-12).

**Strongest reading.** Over a factor of about 1.6 in Vc, η at 0.07 T does not change.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Figs. 5a, 5b
- **Would settle it:** Junctions with intermediate Vc and several weakly coupled ones.
- **Summary:** Among the well-coupled junctions η shows no trend; the only weakly coupled one is also the only one with large η.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
