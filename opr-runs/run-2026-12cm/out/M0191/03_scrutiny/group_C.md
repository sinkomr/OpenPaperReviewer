# Group C

### C-01: 6–34 % heat fraction

**Claim (verbatim).** "For DBT:AC, we expect between 6% and 34% of the absorbed optical power to be converted to heat, with the spread stemming from the uncertainty in our knowledge of the quantum efficiency (36)." (p. 3)

**Internal evidence.** Imported; the paper gives no derivation from the quantum efficiency to the range.

**Literature.** Reference 36 measures DBT in para-dichlorobenzene, not anthracene, and reports many molecules above 50 %, some above 70 %, with 70 ± 20 % as its conclusion [C-003]. A 34 % upper bound corresponds to an efficiency near 70 % once a few per cent of Stokes loss is added.

**Alternatives.** Lower efficiencies in the source's spread would give heat fractions above 34 %; a different host may differ.

**Standard practice.** State the host and the mapping (P-2).

**Strongest reading.** The heat fraction is of order tens of per cent, uncertain by a factor of several.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; paper: p. 3
- **Would settle it:** A quantum-efficiency measurement for DBT in anthracene.
- **Summary:** Source is another host and allows a wider range.

### C-02: femtowatt-scale heat

**Claim (verbatim).** "we investigate femtowatt-scale heat generation from individual DBT molecules" (Abstract)

**Internal evidence.** The heat is computed, not measured: excitation rate × photon energy × heat fraction. At 1 µs⁻¹: 1e6 × 2.55e-19 J × (0.06–0.34) = 15–90 fW; at 30 µs⁻¹: 0.46–2.6 pW. The noise floor in Fig. 3A corresponds to about 150 fW.

**Literature.** Heat fraction from reference 36 [C-003].

**Alternatives.** No other source of heat is at issue for the molecule itself.

**Standard practice.** An estimate should be labelled as one.

**Strongest reading.** A driven molecule dissipates between tens of femtowatts and a few picowatts at the drives used.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude follows from drive rates; it is an estimate.

### C-03: TLS rate follows the heater resonance

**Claim (verbatim).** "Figure 3A confirms that the fluorescence signal ... correlates with changes in the switching rate rslow of the slow TLS" (p. 4; Fig. 3A)

**Internal evidence.** Fig. 3A: r_slow rises from about 17.5 to 28.5 per ms and follows the heater's fluorescence line over ±600 MHz. Fig. 3B is linear in excitation rate.

**Literature.** No prior report was checked.

**Alternatives.** Direct absorption of the heater laser by the chromium or the substrate would not follow the molecular line, so it is excluded.

**Standard practice.** The frequency scan is a built-in off-resonance control (P-3).

**Strongest reading.** Exciting a molecule about 100 nm away raises the TLS switching rate in proportion to its excitation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The response follows the molecular line.

### C-04: switching efficiency β

**Check.** The slope of Fig. 3B, about 10.5 per ms over 30 µs⁻¹ = 3.5e-4, agrees. How the excitation rate is obtained from the counts, and whether it is averaged over the 2 µs interleave, are not stated; either shifts β by a factor of order two (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; p. 3
- **Would settle it:** The calibration from count rate to excitation rate.
- **Summary:** Arithmetic agrees; rate calibration is not described.

### C-05: temperature rise from one molecule

**Claim (verbatim).** "the temperature rise deduced from it (right axis) on the excitation rate of the heater molecule." (Fig. 3B caption)

**Internal evidence.** Fig. 3B converts r to ΔT through the equilibrium Arrhenius law, up to about 47 mK at 30 µs⁻¹, at d ≈ 100 nm.

**Literature.** Small-source conduction departs from Fourier's law when the source is smaller than the mean free path [C-006].

**Alternatives.** Calculation, not measurement. Heat power p ≤ 2.6 pW. Ballistic energy density at r: u = p/(4π r² v) = 2.6e-12/(4π × 1e-14 × 2000) = 1.0e-2 J/m³ (v = 2 km/s, the paper's value). Debye heat capacity C = (2π²/5) kB (kB T/ħv)³ = 1.2e2 J/(m³ K) at 2 K. Equivalent ΔT = u/C ≈ 85 µK, about 500 times below 47 mK; for v = 1.5–3 km/s the factor is about 250–1000. Diffusion with mean free path l raises u by about 3r/l, so closing the gap needs l below 1 nm. Assumptions: an isotropic unconfined medium and no trapping in the crystal.

**Standard practice.** A deduced temperature should be checked against the source power (P-9, P-10).

**Strongest reading.** The axis is an equivalent temperature: the rate that equilibrium heating of that size would give. No conclusion in the text uses the mK value: the results are stated as rates, β and watts (pp. 3–4), and p. 5 treats molecular heating as non-equilibrium, so relabelling the axis leaves them as written. Whether the carrier is heat is judged under C-08.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, p. 4; C-006
- **Would settle it:** The fast-TLS rate under the same heater drive: a true ΔT must move both rates as in Fig. 2D.
- **Summary:** The stated power cannot produce a thermal rise that large at 100 nm.

### C-06: 3 pW at saturation

**Claim (verbatim).** "The data in Fig. 3A,B let us estimate a generated heat of 3 pW from a heater molecule at saturation" (p. 4)

**Internal evidence.** Calculation from the paper's inputs: a lifetime-limited 40 MHz line gives Γ = 2π × 40 MHz = 2.5e8 s⁻¹; saturated emission Γ/2 = 1.26e8 s⁻¹; times hc/780 nm = 2.55e-19 J gives 32 pW absorbed; at the 34 % upper limit, 11 pW of heat. The paper says it used the upper limit and quotes 3 pW. Reading "saturation" as a saturation parameter of one (a quarter excited) halves this to about 5 pW. 3 pW matches 34 % at about 34 µs⁻¹, near the largest drive in Fig. 3B (30 µs⁻¹).

**Literature.** A 30 MHz line [C-008] still gives about 8 pW.

**Alternatives.** A 50 % duty cycle from interleaving would give about 5 pW, still not 3.

**Standard practice.** Show the arithmetic (P-7).

**Strongest reading.** About 3 pW is the heat at the largest drive used; full saturation gives about 11 pW.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 1, 3, 4; Fig. 3B
- **Would settle it:** The saturation excitation rate used for the estimate.
- **Summary:** Paper's own inputs give about 11 pW at saturation.

### C-07: about 5 aW absorbed

**Claim (verbatim).** "a power of PTLS = V × rmol ≈ 5 aW (i.e., part per million) is absorbed by the TLS." (p. 4)

**Internal evidence.** 5 aW / V (40 K) gives r_mol ≈ 9 per ms, the increase seen at the largest drive in Fig. 3B (about 10 per ms), not at saturation (β × 1.26e8 = 44 per ms, about 24 aW). The ratio to heat, about 2 × 10⁻⁶, is the same either way.

**Literature.** Not applicable.

**Alternatives.** As for B-10, V×r is turnover, not net absorption.

**Standard practice.** State the drive at which the value applies (P-7).

**Strongest reading.** About 5 aW of energy turnover is added at the largest drive used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3B, p. 4
- **Would settle it:** The drive level for the estimate.
- **Summary:** Applies at the largest drive, and is turnover rather than absorption.

### C-08: attowatt-scale heat transfer between molecules

**Claim (verbatim).** "attowatt-scale heat transfer to the sensor molecule located at sub-micrometer separations" (Abstract)

**Internal evidence.** Established: the response follows the heater's resonance (Fig. 3A), is linear in drive (3B) and falls with distance (3D). The aW figure is V × the added rate, not a measured flow. Only the slow TLS is shown for the eight heaters.

**Literature.** The paper's own estimate puts the decay length of high-energy phonons at about 20 nm (p. 4), far below the 100–800 nm used.

**Alternatives.** Thermalized phonons are too weak by about two orders of magnitude or more (see C-05). Surviving high-frequency phonons are possible. Couplings that are not heat, such as a change of electric or strain field at the TLS on excitation, or light emitted by the heater, also follow the heater's line; none is tested.

**Standard practice.** Test the fast TLS, a TLS-independent readout or a geometry that blocks one channel (P-4, P-6). One sensor TLS carries all distance data (P-8).

**Strongest reading.** Exciting one molecule changes the switching of a TLS seen by another molecule up to about 800 nm away. That the carrier is heat is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; p. 4
- **Would settle it:** The ratio of fast to slow rate increase for a distant heater, compared with 0.65 (self-drive) and about 20 (thermal).
- **Summary:** Remote action is shown; its identity as heat transfer is not.

### C-09: noise floor

**Check.** The scatter in Fig. 3A is about one twentieth of the peak rise; one twentieth of 2.6–3 pW is about 150 fW and of 5 aW about 0.2 aW. These rest on the same heat fraction and drive as C-06 and C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the panel and the drive used.

### C-10: 10 nm localization

**Check.** No localization method, data or uncertainty is given. The distance bar of the nearest heater in Fig. 3D is about ±15 nm.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 3D
- **Would settle it:** Localization method with repeatability for one molecule.
- **Summary:** No method or data for the precision.

### C-11: β ∝ d^-1.5

**Claim (verbatim).** "we found that β decreases by more than an order of magnitude as d increases, following a trend that is well described by an empirical power law β ∝ d^n, where n = −1.5 ± 0.1." (p. 4; Fig. 3D)

**Internal evidence.** A log-log fit to my reading of Fig. 3D gives n = -1.50 ± 0.11, agreeing with the paper; dropping any one point leaves -1.45 to -1.59.

**Literature.** Not applicable.

**Alternatives.** Heaters may differ in heat fraction and drive calibration. d is lateral only; with random axial offsets up to ±150 nm in my simulation, the same β give a median n near -1.66 (95 % range -1.5 to -1.9). The paper states that depth is ignored but interprets the exponent anyway.

**Standard practice.** Eight molecules around one sensor in one crystal (P-8).

**Strongest reading.** β falls roughly as the lateral distance to the -1.5 power for these eight molecules.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C, 3D
- **Would settle it:** Three-dimensional positions of the molecules.
- **Summary:** Fit reproduces, but in projected distance only.

### C-12: first mapping of heat propagation from a point source

**Claim (verbatim).** "To our knowledge, these results represent the first direct mapping of the nanoscale heat propagation from a point-like heat source." (p. 4)

**Internal evidence.** Fig. 3D maps the TLS response against distance. That it maps heat is not established (C-08).

**Literature.** SQUID-on-tip thermometry has imaged temperature around individual atomic defects acting as point-like phonon emitters, at 4.2 K [C-005]. Reference 4 maps temperature around a laser heat source at micrometre scale [C-002]. The paper says "to our knowledge", which does not remove the earlier work.

**Alternatives.** As for C-08.

**Standard practice.** A priority claim states what is new against the closest work (P-11).

**Strongest reading.** A first use of single molecules as source and sensor may be new; mapping heat from a point-like source at the nanoscale is not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: p. 4; C-005
- **Would settle it:** Establishing the carrier (C-08) and narrowing the priority to molecular source and sensor.
- **Summary:** Heat mapping not established, and nanoscale point-source mapping has precedent.

### C-13: Fourier scaling

**Check.** In a three-dimensional steady state a point source gives ΔT ∝ 1/r. Applying it to β assumes β measures temperature, which C-05 questions; as a textbook statement it stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Textbook result.

### C-14: shortened mean free path

**Check.** Offered as a possibility. A crossover between ballistic and diffusive transport for small sources is established in outline [C-006]; nothing here tests it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated as a possibility only.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-08
- Registry changes made in this phase: C-11 and C-12 set to not headline
