# Group E: Slow charge-order decay and mechanism

### E-01: superlattice keeps decaying over tens of ps, unlike the lattice

**Check.** Fig. 2a-b (XFEL): between ~10 and 50 ps, ΔI/I(superlattice) goes from about -0.08 to -0.16 (±0.01) while Δq relaxes from -1.1e-3 to about -0.75e-3 Å^-1 (±0.1e-3). The two curves move in opposite directions in that window. Recomputed shape comparison from the readings; consistent with the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** In 10-50 ps the superlattice ΔI/I doubles while Δq relaxes by about a third (Fig. 2a-b).

### E-02: maximum suppression at ~1 ns, recovery to 100 ns

**Check.** Fig. 2e and Supp. Fig. 5b (SR, 100 ps resolution): ΔI/I reaches about -0.6 by ~0.5 ns and stays near -0.6 to -0.65 to 1 ns, then recovers to about -0.25 at 100 ns. The scatter is ±0.05 and the main-text trace has no error bars. "~1 ns" is a position of a broad minimum, not a fitted time constant (none is given). Description accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2e shows a broad minimum of about -0.6 to -0.65 between 0.5 and 1 ns and recovery to about -0.25 at 100 ns.

### E-03: different timescales, not correlated

**Check.** Visual comparison of Fig. 2d and 2e (SR). Differences: in 10-50 ps the superlattice falls as the lattice relaxes (E-01). Similarities: on the SR record Δq is at its extremum from ~0.2 ns (-1.3e-3 Å^-1) to 1 ns (-1.15e-3) and ΔI/I reaches its extremum at 0.5-1 ns, within a factor of 2.5-5 in time (B-07); both then recover on a scale of tens of ns, Δq by about 85% (-1.3e-3 to -0.2e-3) and ΔI/I by about 60% (-0.65 to -0.25) by 100 ns (readings ±0.05). The recoveries are of the same kind though not proportional. No correlation, parametric (ΔI/I against Δq) plot or fitted time constant is given for either data set. "Fundamentally different" and "not correlated" are stronger than a visual comparison that shows opposite trends at 10-50 ps and parallel recovery at 10-100 ns can bear. The parametric comparison is also what a thermal picture would test (E-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** fitted time constants with errors for Δq and ΔI/I over 0.01-100 ns, and ΔI/I plotted against Δq at every delay.
- **Basis:** paper: Fig. 2a, 2b, 2d, 2e; Supp. Fig. 5b-c
- **Summary:** Opposite trends at 10-50 ps, but both extrema fall within 0.2-1 ns and both recover over tens of ns; no quantitative correlation test.

### E-04: superlattice decay on ~1 ns independent of the lattice

**Claim (verbatim).** "However, the superlattice intensity continues to independently decay over a timescale of ~1 ns" (Abstract; Discussion pp. 21-23)

**Internal evidence.** Shown: after the c-axis strain has peaked (~15 ps, XFEL) the superlattice ΔI/I continues from about -0.08 to -0.16 at 50 ps and to -0.6/-0.65 at 0.5-1 ns (Fig. 2b, 2e; Supp. Fig. 5b). So the decay is not paced by the acoustic strain wave. "Independently" is stronger. In the paper's own data: (i) the lattice is not separate from the same timescale (B-07: Δq near its extremum until 1 ns); (ii) the response at 1 ns is seven times the linear extrapolation of the 150 fs response (-0.089 at 3.7 mJ cm^-2; C-05) and no fluence dependence was taken for it; (iii) the superlattice reaches -0.65 of its intensity. By the static temperature curve of the same film (Supp. Fig. 2b, readings ±1.5e3): I(300 K) ≈ 11.5e3, I(350 K) ≈ 4e3, so a ΔI/I of -0.65 corresponds to a temperature rise of about 50 ± 10 K (and -0.16 at 50 ps to about 10 K). An estimate of the heating from the excitation, mine: 3.7 mJ cm^-2 deposited in ~100 nm is 370 J cm^-3; with Dulong-Petit 21 k_B per formula unit at 1.17e22 formula units cm^-3 (from the stated lattice constants, 3 formula units in 257 Å^3) the heat capacity is ≈ 3.4 J cm^-3 K^-1, so if 70-90% of the energy is absorbed in the film (R = 0.1-0.3 unknown) and none is lost to the substrate in ~1 ns, ΔT ≈ 77-98 K (about 110 K if all the energy were absorbed). The actual absorbed fraction is unknown (the film's absorption at 800 nm is not shown), so this is an order-of-magnitude bound, comparable to and above the ~50 K that the static curve requires. The expansion in the SR data, Δc/c = 5.8e-4, is also of the size produced by a ~50 K rise for a thermal-expansion coefficient of order 1e-5 K^-1 (an assumed typical oxide value, not sourced). The static dissociation between SHG (little change between 300 and 400 K in bulk YbFe2O4, [C-001]) and the superlattice (falling to zero by 390 K, Supp. Fig. 2b) is the same dissociation the transient data show (SHG plateau, superlattice decay). Against a purely thermal picture: the recoveries at 100 ns are not proportional (ΔI/I back by 60%, Δq by 85%), and the thermal estimate carries unknown absorption. The paper treats "lattice" only as the c-axis strain of (0 0 9) and does not compare with the heating of the film.

**Literature.** [C-010] (abstract only): picosecond light pulses generate very short stress pulses (coherent longitudinal phonons) at the surface of an absorbing film. The abstract does not state the link between deposited energy, temperature rise and strain; that link (thermoelastic expansion) is the reviewer's own physical reasoning, not something read in this source, and the paper under review does not use it. [C-001]: bulk SHG intensity changes little between 300 and 400 K while the c-axis correlation length drops above 400 K.

**Alternatives.** (a) Quasi-thermal loss of the charge-order superlattice as the lattice temperature rises by a few tens of kelvin; (b) the paper's electronic hopping/randomization; (c) domain formation. (a) is a lattice response that need not follow the c-axis strain curve; it is not examined.

**Standard practice.** Estimate the deposited energy and temperature rise, compare the transient order-parameter change with its static temperature dependence, and take a fluence series in the regime of the claim (P-24, P-5).

**Strongest reading.** The superlattice intensity continues to decrease from ~15 ps to ~0.5-1 ns, after the c-axis strain peak, reaching -0.6 to -0.65, and is not paced by the acoustic strain wave. Whether the decay is independent of lattice heating is not established; the paper's own static data allow a thermal reading of the end state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** the transient ΔI/I and Δq at 0.2-1 ns compared with static I(T) and c(T) curves of the same film, an energy-balance temperature estimate with the measured absorption, and the SR fluence dependence at 1 ns.
- **Basis:** paper: Fig. 2b, 2d, 2e; Supp. Fig. 2b, Supp. Fig. 5b-c; reviewer estimates shown above; C-001; C-010
- **Summary:** The decay continues after the strain peak, but the -0.65 end state corresponds to about +50 K on the paper's own static curve and heating of tens of K is expected; independence of the lattice is untested.

### E-05: charge hopping between the sheets

**Claim (verbatim).** "suggesting charge hopping between the Fe3+-rich and Fe2+-rich sheets within each bilayer" (Abstract)

**Internal evidence.** No measurement in the paper is sensitive to interlayer or intersheet hopping (no transient absorption, no THz conductivity, no resonant or valence-sensitive probe, no diffuse scattering; the paper says these are "left for future work", p. 22-23). The mechanism is reached by elimination from E-07 and by the picture of Fig. 4c-d. The Abstract says "suggesting" and the Results use "consistent with", so the claim is hedged in wording, but Fig. 4c-d draws it as the sequence of events and the polarization inferred from it (E-08).

**Literature.** [C-001] describes the high-temperature phase as having random orientations of the polarization along c with unchanged in-plane ordering (so the disordered picture has a static analogue); it does not address dynamics or hopping.

**Alternatives.** Thermal loss of the order (E-04), a homogeneous Fe2.5+-like state (which the paper admits it cannot exclude), domain or defect formation, structural relaxation (lattice) of other kinds.

**Standard practice.** A probe of the valence state or of the hopping itself at the relevant time (P-7).

**Strongest reading.** The paper establishes a decay of the superlattice intensity beyond 15 ps; hopping is one of several possible causes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** time-resolved Fe K-edge absorption or resonant scattering, or time-resolved diffuse scattering around (1/3 1/3 L), as the paper itself proposes.
- **Basis:** paper: pp. 21-22, 22-23; Fig. 4c; C-001
- **Summary:** Hopping is inferred by elimination; no probe of hopping or valence is used, and heating and other causes are not excluded.

### E-06: randomization of which sheet is Fe3+-rich, with local valence contrast retained

**Check.** The paper says the superlattice intensity "alone cannot distinguish a disordered arrangement from a genuinely homogeneous Fe2.5+ state" and calls the disordered picture "more likely" because of the high-temperature analogue in [C-001], in which the in-plane pattern is retained while the c correlation is lost. That analogue is an equilibrium result in bulk crystals above 400 K. Here the superlattice at 1 ns is reduced by 65% in a transient state; the analogy is consistent with, and does not demonstrate, the picture. The limitation is stated in the text (p. 22-23).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** time-resolved resonant diffraction or diffuse scattering, as proposed on p. 22-23.
- **Basis:** paper: p. 22-23; C-001
- **Summary:** The disordered-layer picture is an analogy with the equilibrium high-temperature phase; the paper itself states it cannot be separated from a homogeneous state.

### E-07: the continued decay needs a degree of freedom to which in-plane SHG is insensitive, namely layer-to-layer randomization

**Claim (verbatim).** "This continued decay must therefore involve a degree of freedom to which in-plane SHG is insensitive: the progressive randomization, from one W layer to the next, of which sheet is Fe3+-rich" (p. 21)

**Internal evidence.** The first half is an observation turned into a logical step: SHG sits on a plateau (Fig. 2c) while the superlattice keeps falling (Fig. 2b, 2e), so something that lowers the superlattice does not lower the in-plane SHG. That is a fair description. The second half, naming the layer-to-layer randomization as that something, is not derived: the same observation holds for any quantity that lowers the superlattice and not the SHG, including a rise of the lattice temperature (E-04: static bulk SHG changes little between 300 and 400 K, [C-001]) or a difference in probed depth (C-04). The text just before cites the established correlation between SHG intensity and charge-order correlation length (p. 21).

**Literature.** [C-001] (opened): "This result shows that the SHG signal is correlated with the coherence length of the charge ordering along the [001]h of the iron layers", and it explains the drop of SHG above 400 K by the "random orientations of the polarization along the [001]h" causing "partial cancelation". In the same material, then, a randomization of the stacking reduces the SHG in the geometry used there (reflection from the (001) plane, analyzers in plane), the opposite of what the paper assumes for its in-plane d11 SHG while the superlattice falls by 65%.

**Alternatives.** Thermal loss of the order with the SHG only weakly dependent on temperature; probe-depth differences; a transient state with a different SHG susceptibility. None is addressed.

**Standard practice.** A calculation of the SHG response to a layer-to-layer randomization against the measured (d11), or a measured in-plane and c-axis SHG tensor after excitation (P-27, P-7).

**Strongest reading.** The superlattice decay involves something that in-plane d11 SHG does not follow; that it is the interlayer randomization is a hypothesis in tension with the source cited for the SHG-correlation link.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** SHG polarimetry (d11, d12, d26 and c-axis components) at 1 ns and an SHG model of stacking randomization.
- **Basis:** paper: Fig. 2b-c, 2e, p. 21; C-001
- **Summary:** Only the plateau-versus-decay difference is observed; naming interlayer randomization is not derived and is in tension with [C-001], where SHG falls when stacking randomizes.

### E-08: polarization rotates toward c at unchanged magnitude, then decreases

**Check.** The only polarization-related signal measured is the in-plane d11 SHG intensity (falls ~25-35%). The c-axis component, and so the vector's direction and magnitude, was not measured on this film. For bulk LuFe2O4 [C-002] (preprint version) measured an increase of the c-axis SHG (d33 up by about 3% at 0.2 ps) and a 14% decrease of d11, d12 and d26 at 10.7 mJ cm^-2, which supports the direction of the inference for that compound; the paper adds "magnitude remains largely unchanged" and later a decrease of the c-axis component "inferred" from the superlattice decay (p. 21-22). Neither is supported by a measurement here, and the second depends on E-05/E-07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** time-resolved SHG with c-axis sensitivity (ac-plane polarimetry) on this film.
- **Basis:** paper: pp. 20-22, Fig. 4b-c; C-002
- **Summary:** No c-axis polarization measurement in this film; the analogy with bulk LuFe2O4 [C-002] is suggestive only.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04 (E-05, E-06, F-01, F-02), E-01 and E-02 (B-07, E-03, E-04)
- Registry changes made in this phase: E-07 claim text extended to the full sentence including the identification clause, so that the claim judged is the claim the paper makes.
