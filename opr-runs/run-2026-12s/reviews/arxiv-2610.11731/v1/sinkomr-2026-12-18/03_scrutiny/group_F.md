# Group F: First-principles calculations and comparison with experiment

### F-01: Substantial pressure-induced enhancement of the calculated interlayer exchange

**Claim (verbatim).** "a substantial pressure-induced enhancement of the interlayer exchange interaction" (Abstract; p. 8)

**Internal evidence.** Fig. 8(g): ΔE = (E_L-AFM - E_L-FM)/2 = 19.6, 22.0, 24.2, 26.6 meV per interface at 0, 0.5, 1.0, 1.5 GPa; slope 4.72 meV/GPa (Table I). Recomputed: 4.72 × 1.5 / 19.6 = 36%, as stated; 6.9 meV rise / 19.6 = 36%. Fig. 8(d) shows E(L-AFM) - E(L-FM) of about 0.04 eV at 0 GPa, consistent with 2ΔE = 39 meV. The ΔE values lie on a straight line within the plotted markers, as expected for two total energies relaxed at each pressure. The 1.5 GPa endpoint is beyond the measured 1.13 GPa. The calculation is a ground-state, collinear, two-configuration energy difference with PBE+D3, no on-site U, and the magnetic moments, relaxed lattice parameters, c-axis compression and convergence thresholds on energy are not reported (P-2, P-24); the relaxed lattice is not compared with a measured c-axis under pressure. So the result is as reported but its sensitivity to the functional is untested.

**Literature.** The software and dispersion correction are standard ([44]-[47], records match in Phase 1; no verdict rests on them). The method of mapping energies to exchange is described in Xiang et al. (C-009, metadata only).

**Alternatives.** A different functional or including U could change ΔE and dΔE/dP; the absolute value is the less robust quantity.

**Strongest reading.** In this calculation the layered-FM state is lower than the layered-AFM state by about 2ΔE = 39 meV per cell at 0 GPa, rising by about 36% at 1.5 GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(d, g), Table I
- **Summary:** ΔE rises from 19.6 to 26.6 meV (36%) at 1.5 GPa in the paper's calculation; method details are thin.

### F-02: ΔE and dΔE/dP compared with Fe3GeTe2

**Check.** Table I: Fe3GaTe2 19.6 meV and 4.72 meV/GPa; Fe3GeTe2 -1.96 meV and -0.13 meV/GPa. Ratios of magnitudes: 10.0 and 36, matching "approximately one order of magnitude" and "more than one order". Same code and settings, as the text says. The sign for Fe3GeTe2 (layered AFM) agrees with the literature the paper cites ([53]-[55]; the record of [53] matches and is titled "Competing antiferromagnetism in a quasi-2D itinerant ferromagnet: Fe3GeTe2"; its content was not read). The comparison is a calculation in one scheme, with the same limits as F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table I ratios (10 and 36) match the text; one calculational scheme.

### F-03: Fe3GaTe2 has strong interlayer coupling among vdW ferromagnets

**Claim (verbatim).** "strong interlayer magnetic coupling among van der Waals ferromagnets" (p. 8)

**Check.** The only comparison offered is a single other compound (Fe3GeTe2) in Table I. "Among van der Waals ferromagnets" would need a set (CrI3, Cr2Ge2Te6, CrTe2, Fe4/5GeTe2 and others, which the paper cites) computed or measured by the same method. The statement rests on D-03 (Tinf2 as an interlayer-order temperature) as well.

**Strongest reading.** The calculated interlayer exchange energy is about ten times that of Fe3GeTe2 in the same scheme.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** only one other compound is compared; "among vdW ferromagnets" is a broader claim.

### F-04: Short-range orbital hybridization drives the enhancement

**Claim (verbatim).** "the enhancement of ∆E is directly correlated with the pressure-induced increase in the occupied-state spectral redistribution originating from interlayer orbital overlap" (p. 8, Fig. 8e, f)

**Check.** Fig. 8(e, f) shows the spin-up Fe-d DOS of the upper layer in L-FM and L-AFM states, with the difference shaded; the shaded area is larger at 1.5 GPa. Any difference in the DOS of the two configurations is a restatement of the energy difference: the DOS difference is not independent of ΔE, so "directly correlated" is two views of one calculation, shown at two pressures and not quantified (no integrated measure versus ΔE). The dipolar alternative is excluded by construction (the calculation contains no dipolar term), not by a result. The charge and spin density maps (S4) were not supplied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(e, f); S4 not supplied
- **Summary:** the DOS change accompanies the larger ΔE but is not independent evidence of its mechanism.

### F-05: DFT reproduces Tinf2 and its pressure dependence

**Claim (verbatim).** "reasonably reproduced Tinf2 and its pressure dependence" (Abstract; p. 8; Fig. 9a)

**Internal evidence.** Fig. 9(a): the DFT points are ΔE/kB: 227.4, 255.3, 280.8, 308.7 K at 0, 0.5, 1.0, 1.5 GPa (recomputed from Fig. 8g with kB = 0.08617 meV/K, matching the plotted 227, 255, 281, 309). Measured Tinf2: about 251, 261, 261, 269, 274 K at 0, 0.47, 0.57, 0.85, 1.13 GPa. Recomputed comparison: at 0 GPa the calculation is 24 K (9%) below the measurement; the calculated slope is 54.8 K/GPa against 20.4 K/GPa measured (ratio 2.7); in relative terms 24%/GPa against 8.1%/GPa (ratio 3.0); at 1.13 GPa the calculation (288 K by interpolation) is 14 K (5%) above the measurement. So the calculation gets the sign and the order of magnitude of Tinf2 and of its increase, and overstates the pressure coefficient by about a factor of 3. The text gives no uncertainty for the measured values (the red markers in Fig. 9a carry small bars, about ± 2 K by eye), and Tinf2 itself was read from a shallow derivative minimum (B-01).

The match in absolute value depends on the identification kB Tinf2 = ΔE (F-06) with ΔE per interface per in-plane cell. Normalising ΔE per Fe atom instead (3 Fe per layer per in-plane cell, from the Fe3GaTe2 structure) gives 6.5 meV or 76 K, so the same calculation spans about 76 to 227 K depending on the normalisation chosen (a sensitivity calculation).

**Literature.** None needed beyond F-06.

**Alternatives.** The agreement in order of magnitude is expected from any scale of tens of meV and does not discriminate the mechanism; a mean-field estimate of an ordering temperature carries a coordination number and a spin factor of order 1 to 10 that are not included.

**Standard practice.** A quantitative comparison states what is held fixed and what is fitted, gives uncertainties on both sides, and tests a second condition or compound (P-4, P-24, P-25).

**Strongest reading.** In one compound, the calculated ΔE expressed as a temperature has the sign, the order of magnitude (within about 10% at 0 and 1.13 GPa for this normalisation) and a monotonic increase with pressure that match Tinf2, but the pressure slope is about three times the measured one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a), Fig. 8(g), Table I; recomputed values above
- **Would settle it:** a derived scaling (including intralayer stiffness) tested on at least one more pressure-tuned compound and on the field dependence of Tinf2.
- **Summary:** the calculation matches Tinf2 to about 10% in size but its pressure slope is about 3 times too large.

### F-06: The relation kB Tinf2 ~ ΔE

**Claim (verbatim).** "using the relation kB Tinf2 ∼ ∆E" (p. 8)

**Check.** The relation is asserted with a "~" and no derivation. It sets an ordering temperature equal to a single-cell energy difference per interface. An interlayer ordering temperature in a layer-correlated magnet depends on the in-plane correlation length (ξ² ΔE ~ kB T for a cluster of ξ² cells), on spin value and on the number of neighbours; none enters (see D-03, P-25). The normalisation (per interface, per cell, per Fe atom) changes the number by a factor of up to 3 (F-05). Because the DFT line in Fig. 9(a) is ΔE/kB with no free parameter, the figure shows a unit conversion, not a fit or a prediction.

**Strongest reading.** ΔE/kB is a temperature of the same magnitude as Tinf2; its identification with an ordering temperature is not derived.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 9(a)
- **Would settle it:** a Monte Carlo or mean-field estimate of the interlayer ordering temperature from the DFT-derived exchange constants (intralayer and interlayer) for this structure.
- **Summary:** the conversion of ΔE to a temperature is asserted, not derived; it carries the DFT-experiment match.

### F-07: D(EF) nearly unchanged with pressure

**Check.** Fig. 8(a) and inset: D(EF) is flat within the markers from 0 to 1.5 GPa. It supports a small change of the Stoner criterion, as stated. D(EF) is not the intralayer exchange or the anisotropy (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** D(EF) is flat to 1.5 GPa in Fig. 8(a).

### F-08: Interlayer ordering "can be predicted" from the microscopic exchange

**Claim (verbatim).** "These results demonstrate that the emergence of interlayer magnetic ordering can be predicted from the microscopic interlayer exchange coupling" (Abstract; also "establish a quantitative link", p. 2; "a direct connection", p. 10)

**Internal evidence.** The claim needs (i) that Tinf2 is an ordering onset (D-03), (ii) a derived mapping from exchange to ordering temperature (F-06), (iii) agreement between calculation and measurement (F-05), and (iv) a prediction made without knowledge of the answer and tested in more than one case. Of these, (i) is a hypothesis, (ii) is absent, (iii) holds in order of magnitude and sign with a pressure slope three times too large, and (iv) is not met: the calculation was made after the measurement for a single compound, and the only other compound (Fe3GeTe2) has no measured counterpart. The paper's own Fig. 9(a) is therefore a comparison, not a prediction.

**Alternatives.** The agreement in magnitude is expected for any energy of tens of meV compared with a temperature of a few hundred kelvin.

**Standard practice.** A predictive framework is tested on cases not used in building it (P-9, P-11).

**Strongest reading.** For Fe3GaTe2 the calculated interlayer energy per interface, converted to temperature, is of the same order as Tinf2 and increases with pressure in the same direction; the link to an ordering temperature is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, F-05, F-06
- **Basis:** paper: Fig. 9(a), p. 8-10
- **Would settle it:** the same comparison (with a derived mapping) for a second material and for the field dependence of the onset temperature, and an interlayer-order probe.
- **Summary:** one-compound, after-the-fact comparison with an asserted mapping does not establish prediction.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-05, F-06
- Registry changes made in this phase: none
