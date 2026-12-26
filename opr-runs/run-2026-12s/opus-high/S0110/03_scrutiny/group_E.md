# Group E: Thermal simulation

Passages re-read: §3.2.5 (p. 9–10), Fig. 6 and caption (p. 10), Conclusion sentence on the simulation (p. 11).

Order-of-magnitude estimate used below (calculation; assumption: Debye law with θ_D(Si) ≈ 645 K, a textbook value not checked in this run). The Debye heat capacity at T ≪ θ_D is C = (12π⁴/5) R (T/θ_D)³ = 1944 J mol⁻¹ K⁻¹ × (4 K / 645 K)³ = 4.6 × 10⁻⁴ J mol⁻¹ K⁻¹. Dividing by 0.0281 kg mol⁻¹ gives ≈ 0.017 J kg⁻¹ K⁻¹ at 4 K, against the 700 J kg⁻¹ K⁻¹ the simulation uses, a ratio of ≈ 2 × 10⁻⁵. A ±10% change in θ_D changes this by ≈ ±30%, which does not affect the conclusion. Thermal time constants scale as heat capacity over conductance, and the conductances (tape, interfaces, convection) also change by large, unknown factors between 300 K and 4 K. So the simulated time scales of 30 s to 4 min cannot be carried over to the experiment, in either direction.

### E-01: Faster equilibration with convection

**Check.** Fig. 6 shows Tsample reaching ≈ 15 °C at 30 s with convection versus ≈ 3 °C without, and ≈ 22 °C versus ≈ 20 °C at 4 min. That is faster equilibration with convection, as stated, for the model as set up. Adding a heat-exchange boundary necessarily speeds equilibration, so the result is expected (P-36).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The simulated sample temperature approaches equilibrium faster when a convective boundary is added (Fig. 6).

### E-02: Consistent with faster thermalization observed experimentally

**Claim (verbatim).** "This provides a qualitative representation of enhanced heat removal and is consistent with the faster thermalization observed experimentally in the 14 T configurations." (§3.2.5, p. 10)

**Internal evidence.** No thermalization time was measured in either cryostat, so there is no "faster thermalization observed experimentally" to be consistent with. The transport difference is not a thermal measurement, and it may have other causes (C-03, D-07). The simulation uses room-temperature properties (p. 9) over 0–50 °C (Fig. 6). By the estimate above, the substrate heat capacity alone differs by ≈ 10⁵ from its 4 K value. No Joule source is included (p. 9), and the convective coefficient is not given. The paper states that the model "does not explicitly model helium-vapor flow or the detailed cryogenic boundary conditions" (p. 10), and calls it qualitative.

**Literature.** C-006 (Energy2D, abstract read) describes an educational heat-transfer simulation tool; it does not address cryogenic conditions.

**Alternatives.** Not applicable.

**Standard practice.** Cryogenic material properties, the measured Joule power as source, and a stated heat-transfer coefficient (P-35, P-36).

**Strongest reading.** In a room-temperature 2D model, adding convection speeds equilibration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** E-01
- **Basis:** paper: §3.2.5, p. 9–10; Fig. 6
- **Would settle it:** a measured thermal relaxation time of the mounted chip in each cryostat.
- **Summary:** No experimental thermalization time exists to compare with, and the model's room-temperature time scales do not transfer to 4 K.

### E-03: The simulations reproduce the two configurations' dynamics (conclusion)

**Claim (verbatim).** "The thermal simulations further reproduce the distinct equilibration dynamics of the two cooling configurations, linking the transport response to the thermalization pathway rather than to nominal cooling capacity alone." (Conclusion, p. 11)

**Internal evidence.** "Reproduce" needs measured dynamics to compare with; there are none (E-02). The model runs at room-temperature properties and temperatures. It applies an imposed gradient rather than the measured dissipation (≈ 1 mW after switching, ≈ 30 µW at retrapping; Group D), and its convective coefficient is not given. Its absolute time scales are not those of a 4 K experiment (estimate above). Nominal cooling capacity does not appear in the model at all, so the model cannot weigh "thermalization pathway" against "nominal cooling capacity". The limitations the paper states in §3.2.5 ("qualitative", no He-vapour flow) are ignored by this concluding sentence, so the rubric's cap at Minor for stated limitations does not apply.

**Literature.** C-006 (abstract only): Energy2D is an educational tool; no cryogenic validation is cited.

**Alternatives.** The cryostats differ in more than the cooling path (C-03); the model cannot speak to those differences.

**Standard practice.** P-35, P-36: cryogenic properties, the actual heat source, and a comparison against a measured thermal response.

**Strongest reading.** A room-temperature conduction model with an added convective boundary equilibrates faster than without, which illustrates, but does not test, the proposed difference between the two mounts.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-01
- **Basis:** paper: §3.2.5, p. 9–10; Fig. 6; Conclusion p. 11
- **Would settle it:** a cryogenic thermal model with the measured Joule power, validated against a measured relaxation time of the chip in each system.
- **Summary:** The model uses room-temperature properties and no heat source, and nothing measured exists to reproduce; it illustrates convection, no more.

Headline note: listed as H10 in Phase 0, but the title and abstract do not depend on the simulation, so it is not headline (registry corrected). It is a stated conclusion that needs evidence it lacks: Major.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (D-07)
- Registry changes made in this phase: none
