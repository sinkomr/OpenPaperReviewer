# Group E: Nanosecond decay and the polarization picture

### E-01: The superlattice decay continues for hundreds of ps, peaks near ~1 ns and then recovers

**Check.** Fig. 2e (SR, 3.7 mJ cm-2, IRF ≈ 100 ps): ΔI/I ≈ -0.55 to -0.65 (point noise ≈ ±0.05) from ≈ 0.4 to 1 ns, ≈ -0.5 at 10 ns and ≈ -0.27 ± 0.03 at 100 ns; SI p. 9-10 gives ≈ -0.65 by ~1 ns. The XFEL trace (Fig. 2b) shows the decay continuing from ≈ -0.08 at 3 ps to ≈ -0.16 at 50 ps. The trace is flat within noise between ≈ 0.4 and 1 ns, so the time of "maximum suppression" is only known as "somewhere between ~0.4 and ~1 ns" and no time constant is fitted. SI Fig. 5b reproduces the trace as a fit channel. The SI notes that the peak width of the superlattice is unusable (SI Fig. 5f).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The superlattice intensity keeps falling to ~-0.6 by 0.4-1 ns and then recovers partially by 100 ns; no time constant is fitted.

### E-02: The superlattice intensity "continues to independently decay over ~1 ns"

**Claim (verbatim).** "the superlattice intensity continues to independently decay over a timescale of ~1 ns" (Abstract)

**Internal evidence.** What is shown: after the ≲ 1 ps drop, the superlattice intensity falls further (Fig. 2b, 2e) while the film-averaged Δq has peaked at ≈ 16 ps (XFEL) and is flat between ≈ 0.2 and 1 ns (SR), and the SHG sits on a plateau. "Independently" is not tested: (1) No fluence dependence of this slow response is shown (A-05). (2) No heating estimate is given; absorbed fluence, pump penetration depth and the heat capacity are not stated (Methods pp. 24-27). (3) The experiment starts on the steep part of the static curve (A-09): SI Fig. 2b gives I(300 K) = 11.5e3 ± 1e3 and I(341 K) ≈ 4.6e3, I(346 K) ≈ 4.0e3, I(318 K) ≈ 8.4e3 (reading ± 0.3e3).

My calculation (assumptions in brackets; recomputed in `07_verification.md`). SI Fig. 2b digitised in Phase 7: I(300 K) = 11.5e3; the intensity is 0.40, 0.35 and 0.73 of that at 341.4, 346.2 and 318.3 K. The 1-ns suppression ΔI/I = -0.60 to -0.65 therefore matches a static temperature 341-346 K (ΔT ≈ +41-46 K, ± 3 K from the reading); the 100-ns value -0.27 matches ≈ 318 K (+18 K). The temperature rise from the pump is ΔT = A·F/(d·C). With F = 3.7 mJ cm-2 (incident), d = 100 nm (as stated, A-03) and C = 3.38 J cm-3 K-1 [Dulong-Petit for 21 atoms per 257.3 Å3 cell; 2.8 as a lower value at 300 K], the absorbed fraction needed for ΔT = 41-46 K is A ≈ 0.31-0.42 (0.27-0.46 over ΔT = 36-50 K and C = 2.8-3.4). A single-pass estimate from the bulk LuFe2O4 conductivity at 1.55 eV (≈ 240 Ω-1 cm-1, C-002; ε2 ≈ 1.15; n = 2-3 assumed) gives a penetration depth of 0.22-0.33 µm (the first-pass statement "of order 100 nm" was wrong) and an absorbed fraction (1 - R)(1 - e^(-αd)) ≈ 0.19-0.32 for 100 nm, hence ΔT ≈ 21-42 K for C = 3.4-2.8 (central ≈ 27 K, which the static curve turns into ΔI/I ≈ -0.40). Heating can therefore account for about two thirds of the 1-ns suppression with central assumptions and for all of it at the upper end of the plausible range; the paper gives no spectrum or thickness uncertainty for this film, and interference, anisotropy and the thickness each move A by tens of percent. The ΔT and the plateau Δq = -1.2e-3 Å-1 (Δc/c = 5.3e-4) imply an effective c-axis expansion coefficient of 1.3e-5 K-1 for ΔT = 41 K, an ordinary value for an oxide. The 1-100 ns recoveries of Δq (-1.15e-3 → -0.3e-3) and ΔI/I (-0.6 → -0.27) occur over the same decade, as expected for cooling by heat flow into the substrate. The paper's own SI (p. 9) attributes a small (0 0 9) Debye-Waller intensity reduction in the SR data to "lattice heating", so some lattice heating at nanosecond delays is acknowledged; for ΔT ≈ 40 K at q = 2.25 Å-1 the expected reduction is only ≈ 0.4% (assumed B ≈ 0.5 Å2), far below the ±2% noise, so that channel cannot confirm or exclude the estimate. Static data of ref. 25 (bulk YbFe2O4; "a minor change between 300 and 400 K") show the SHG intensity nearly flat while the 3D charge order is lost [C-010]; in the thermal scenario a loss of superlattice intensity at constant SHG is what is expected, so the observation offered as evidence of independence is also what a modest temperature rise produces.

A thermal origin would still need an order-parameter response that continues for ~1 ns while Δq is flat, i.e. slow melting near T_CO; so the slowness of the decay is real, and what is not shown is that it is independent of heat deposited in the lattice (a lattice degree of freedom). The authors' likely reply is that "independently" means independent of the acoustic strain wave; the abstract and p. 23 go on to say that "the lattice cannot rate-limit charge-order melting", which heating would contradict.

**Literature.** Ref. 25 for the static behaviour [C-010]; no source on the time-resolved heating of this film. Buzzi et al., used here as a benchmark for pump-probe practice, does not discuss heating in the version read [C-052].

**Alternatives.** (i) Heating of the film to ≈ 340 K with slow response of the order parameter near T_CO; (ii) growth of melted domains; (iii) loss of c-axis stacking correlation without a thermal origin (the paper's picture, E-03). Only (iii) is discussed. At the 945 Hz of the SR experiment the pump average is higher than at 30 Hz, and no baseline check against accumulated heating is described.

**Standard practice.** Pump-probe studies near a thermally driven transition normally state absorbed fluence, estimate ΔT, and compare the dynamics at several fluences and base temperatures (P-24).

**Strongest reading.** After the prompt response, the superlattice intensity continues to fall for ~0.4-1 ns, on a timescale much longer than the film-averaged strain wave and without a matching change of Δq or SHG. That this decay is independent of the lattice, in the sense of heat as well as strain, is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Fig. 2e; SI Fig. 2b; SI Note 4; C-010
- **Would settle it:** The SR delay scan at several fluences and base temperatures (at ~100 K, where the static intensity is flat, a thermal origin predicts little slow decay), with the absorbed fluence and ΔT reported.
- **Summary:** The slow decay is real, but heating by a few tens of K (+41-46 K matches its size; my estimate +21-42 K) could explain most of it, and no fluence or temperature series tests it.

### E-03: Charge hopping between the Fe3+-rich and Fe2+-rich sheets

**Claim (verbatim).** "suggesting charge hopping between the Fe3+-rich and Fe2+-rich sheets within each bilayer" (Abstract)

**Internal evidence.** The argument (p. 21): the slow decay "must therefore involve a degree of freedom to which in-plane SHG is insensitive", namely the layer-to-layer randomization of which sheet is Fe3+-rich. This rests on (a) the SHG tracking only in-plane order (C-04), (b) the exclusion of thermal and other origins (E-02), (c) a direct decorrelation measurement, which is absent. The paper itself says that the superlattice intensity cannot separate a disordered arrangement from a homogeneous Fe2.5+ state and that this "requires a probe with direct sensitivity to local valence" (p. 22); no diffuse scattering or in-plane peak-width analysis is shown (SI Fig. 5f is dominated by noise). "Hopping" is a dynamical description for which no evidence (dependence on temperature or fluence, a rate) is given.

**Literature.** Ref. 25 reports, for the equilibrium high-temperature phase, in-plane Fe order maintained at 440-450 K with c-axis correlation lost, giving partial cancellation of the polarization (sub-agent's reading of the full text) [C-010]. That supports decorrelation as an equilibrium possibility, not as the pathway here.

**Alternatives.** Heating and slow melting (E-02); in-plane melting that the SHG is not sensitive to (C-04); inhomogeneous domain growth.

**Strongest reading.** The slow decay is consistent with loss of the stacking correlation of the charge order along c, as in the equilibrium high-temperature phase; charge hopping as the mechanism is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, C-04
- **Basis:** paper: p. 21-22; Fig. 4; C-010
- **Would settle it:** Femtosecond diffuse scattering or resonant diffraction at the Fe K edge, and the temperature dependence of the slow component.
- **Summary:** Decorrelation along c is a consistent picture, but hopping is not tested and rests on the SHG proxy and on excluding heating.

### E-04: The polarization rotates toward c with its magnitude unchanged

**Check.** The statement is an inference (the paper says "we infer"). Its premise is that the in-plane SHG fall (25-33% in intensity) reduces the in-plane component while "leaving the interlayer valence imbalance ... unchanged". No out-of-plane SHG or other c-axis probe is measured; the reference the paper builds on found that in bulk LuFe2O4 the c-polarised SH first dips and then rises by ≈ 7.5% within ≈ 0.3 ps [C-001], which suggests the c-axis component is not static; the same source supports the authors' direction of inference by analogy (in-plane SH down, c-polarised SH up in bulk LuFe2O4), but that is a different compound and does not constrain the magnitude in this film. The magnitude statement is not constrained by any measurement. The rotation is also drawn in Fig. 4b as a result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 21; Fig. 4b; C-001
- **Would settle it:** The c-axis (d33) SHG component measured under the same pump.
- **Summary:** No measurement of the out-of-plane polarization supports the inferred rotation with unchanged magnitude.

### E-05: Disordered arrangement more likely than homogeneous Fe2.5+

**Check.** The first half is a statement of what the paper cannot do and is correct. The preference for the disordered picture is an analogy with the equilibrium high-temperature phase, where the source reports the in-plane pattern preserved with the c correlation lost [C-010]. It is explicitly flagged as a judgement and as untested, and the paper names the measurements that would decide it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The limitation is stated and the preference is a hedged analogy to the equilibrium high-temperature phase.

### E-06: Δq "has already entered the relaxation regime" and recovers gradually

**Check.** Fig. 2a (XFEL, 3.7 mJ cm-2): Δq ≈ -1.1e-3 ± 0.1e-3 at 16 ps and ≈ -0.72e-3 ± 0.1e-3 (band ±0.2-0.3e-3) at 45-50 ps, i.e. already relaxing by ≈ 35%. Fig. 2d (SR, same nominal fluence): Δq ≈ -1.3e-3 ± 0.05e-3 at 0.2-0.3 ns and ≈ -1.15e-3 at 1 ns, i.e. a plateau with a ≈ 12% change over this window, before the recovery to ≈ -0.3e-3 at 100 ns. The difference between ≈ -0.72e-3 at 50 ps and ≈ -1.2e-3 at 0.2-1 ns is ≈ 0.5e-3, about 2σ of the XFEL band, and has the wrong sign for a continuous relaxation. The two experiments differ in pump incidence (1° vs 15°), repetition rate (30 Hz vs 945 Hz), spot sizes and probe averaging, and the paper does not discuss the mismatch. After ≈ 0.3 ns the SR recovery is gradual and continuous, as stated.

**Strongest reading.** In the SR data Δq peaks within ≈ 0.2 ns and recovers by ≈ 75% over 100 ns; the XFEL and SR traces are not mutually consistent in the 50 ps-1 ns window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 2d; Methods pp. 25-26
- **Would settle it:** Both datasets measured at overlapping delays in the same geometry and repetition rate.
- **Summary:** The SR Δq plateau at 0.2-1 ns is larger than the XFEL value at 50 ps, so the "relaxation regime" is not seen consistently.

### E-07: Different timescales, "not correlated with one another"

**Check.** The timescales differ: lattice extremum ≈ 16 ps (XFEL) or ≲ 0.2 ns (SR) against superlattice ≈ 0.4-1 ns. "Not correlated" is not tested by any analysis. Both quantities recover partially over the same 1-100 ns decade (Δq: -1.15e-3 → -0.3e-3; ΔI/I: -0.6 → -0.27), which is a correlation of sorts, and the common heating of E-02 would produce it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e
- **Summary:** The timescales differ, but "not correlated" is not tested and the 1-100 ns recoveries are similar.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (E-03, F-01, F-03), E-01
- Registry changes made in this phase: none
