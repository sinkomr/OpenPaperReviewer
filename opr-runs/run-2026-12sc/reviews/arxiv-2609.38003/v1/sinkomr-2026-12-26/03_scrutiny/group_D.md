# Group D: Alternatives and mechanism

### D-01: Flux trapping ruled out by the reference sample

**Claim (verbatim).** "the memory effect of the non-linear magnetoresistance we observe in a reference structure without a superconducting layer shows that the anisotropic remanence itself originates in CuMnAs rather than from spurious flux trapping or vortex dynamics" (p. 6)

**Internal evidence.** The reference has no superconductor, so it can hold no vortices. It shows that CuMnAs has a remanence of its own; it cannot show what causes the remanence of the diode signal in another sample. The diode data carry signs of flux: switching currents 35 % lower after ±1 T (B-04), reversal and extremes near 0.1 T where the magnetic readout is unchanged (C-06). Scale estimate: for w = 5 µm, Φ0/w² = 83 µT. A tilt of 0.1° puts 0.17 mT out of plane at 0.1 T; 1° puts 17 mT at 1 T. Alignment, the temperature during excursions and any thermal reset are not reported.

**Literature.** A ±1 T in-plane poling field sets the sign of a zero-field diode effect through trapped flux in PtBi2 [C-002], which the paper itself cites. In Nb and V films diode polarity reversed for 0.01° misalignment of a nominally in-plane field [C-001].

**Alternatives.** Flux trapped in the Al strip or pads, or in the superconducting magnet (remanent field), is not excluded by any measurement.

**Standard practice.** Null B_z; warm above Tc at zero field after preparation and re-measure; control film without CuMnAs (P-4, P-11, P-12).

**Strongest reading.** CuMnAs has an anisotropic remanence. Whether it, or trapped flux, produces the diode reversal is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, p. 6; C-001; C-002
- **Would settle it:** After preparation, warm above Tc (far below the 480 K Néel temperature) in zero field and cool again: an antiferromagnetic memory survives, trapped flux does not.
- **Summary:** A sample without a superconductor cannot test vortices in the sample with one.

### D-02: Stray fields disfavoured by SQUID

**Claim (verbatim).** "Together with the vanishingly small residual magnetic moment measured using SQUID (Fig. 2b), this also disfavors a stray-field mechanism associated with uncompensated magnetization" (p. 6)

**Internal evidence.** The bound, 3e-3 µB/Mn, is M ≈ 6e2 A/m, µ0 M ≈ 0.8 mT (n_Mn = 2.2e28 m⁻³). That is about nine times the 83 µT scale of D-01. SQUID also averages signed moment over 15 mm², so domains or edges can cancel. The history, temperature and field range (±1 T) of the measured loop do not reproduce the device protocol.

**Literature.** Stray fields of an adjacent magnet can drive a field-free diode [C-008]; interfacial uncompensated Mn is observed in CuMnAs under an Fe layer [C-009].

**Alternatives.** Local stray fields at edges or domain walls.

**Standard practice.** A bound stated against the field that affects the device, or local magnetometry (P-15).

**Authors' best reply.** The text says only "disfavors", and only for uncompensated magnetization: the bound is some thirty times below one uncompensated plane (p. 3; Methods p. 7). That wording needs a caveat about local fields, not a different conclusion, hence Minor.

**Strongest reading.** A uniformly uncompensated interfacial plane is excluded on average. Perpendicular stray fields large enough to bias vortices are not excluded; the actual stray field of an in-plane film is much smaller than µ0 M except at edges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Methods p. 7; C-008
- **Would settle it:** Scanning-SQUID or NV imaging of the patterned bar after preparation.
- **Summary:** The bound rules out a full uncompensated plane, not stray fields at the vortex scale.

### D-03: The antiferromagnet controls the diode effect

**Claim (verbatim).** "By tuning the proximity effect through an insulating AlAs interlayer and correlating the reversal of the diode polarity with the reversal of the remanent Néel state, we establish that the antiferromagnet controls the superconducting diode effect." (abstract)

**Internal evidence.** AlAs tuning shows that Tc depends on the barrier (A-06); the 1.5 nm sample does not superconduct, so no diode data compare barriers. Reversal of the Néel state is not shown (C-05), and the correlation fails on field scale (C-06). No control without CuMnAs. Symmetry: for a uniform L exactly along ±[100], the mirror x → −x of P4/nmm (shared by the zinc-blende substrate surface) leaves each Mn moment unchanged and reverses a current along [100], so an ideal [100] bar would show I_c+ = I_c−. Ext. Data Fig. 4a shows η up to about 16 % on that bar. This does not by itself rule out a Néel origin: the double-headed arrows in Ext. Data Fig. 5 are drawn tilted by roughly 20° from [100], and domains tilted unequally, or a bar, steps or contacts that break the mirror, would allow a signal. The paper does not discuss why the [100] bar shows one.

**Literature.** Theory for Josephson junctions through a CuMnAs-like antiferromagnet finds a diode effect for one Néel orientation and none after a 90° rotation [C-012], in line with the selection rule. A field-polarity-set zero-field diode effect from trapped flux is reported in PtBi2 [C-002].

**Authors' best reply.** Bulk symmetry allows the effect (Fig. 1); the diode sign follows the preparation field (Fig. 3); a superconductor-free film has a remanence with the same axis anisotropy (Fig. 4). Each observation stands, but none ties the diode sign to the Néel sign (C-05, C-06, D-01).

**Alternatives.** As D-01 and D-02.

**Standard practice.** Control heterostructure without magnetic order; thermal-cycle test; symmetry-forbidden geometry as null (P-4, P-5, P-14).

**Strongest reading.** Al on CuMnAs shows a field-history-dependent zero-field diode effect. Control by the Néel state is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05, C-06, D-01
- **Basis:** paper: Figs. 2–4, Ext. Data Fig. 4; C-002
- **Would settle it:** Persistence of the written polarity through a warm-up above Tc, and reversal by current-induced Néel switching with no applied field.
- **Summary:** Neither the Néel reversal nor its correlation with the diode is shown, and alternatives remain.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
