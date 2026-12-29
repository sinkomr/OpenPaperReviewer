# Phase 3: Group D, Flow, solute properties and stress

### D-01: Myelins grow along the flow

**Claim (verbatim).** "the myelin figures grow towards the droplet center along the direction of Marangoni flow (Video S1)" (Marangoni section, p. 8)

**Internal evidence.** Fig. 4b and Fig. S5 show tubules extending from the rim deposit into the droplet. The co-located flow direction at the substrate is not measured (Fig. 4i is a droplet-wide average of both signs).

**Literature.** Tubules also grow outward from a lipid source into free water without flow [C-003].

**Alternatives.** Growth away from the lipid reservoir into the only available space.

**Standard practice.** Simultaneous tracers and tubules in one field and focal plane.

**Strongest reading.** Rim tubules point toward the droplet interior.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,i
- **Would settle it:** Tracers imaged next to growing tubules.
- **Summary:** Inward orientation is shown; alignment with a measured local Marangoni flow is not.

### D-02: Strong inward flow measured

**Claim (verbatim).** "The velocity values confirm the presence of a relatively strong inward flow, average values of ∼ 0.1 µm/s" (Marangoni section, p. 9; Fig. 4i)

**Internal evidence.** Fig. 4i gives inward and outward speeds of the same size, 0.08–0.13 µm/s, over 6.5 min, and Fig. S4 shows both sets covering the whole field. Splitting displacement vectors by the sign of their radial component yields two populations of similar mean speed even with zero net flow; no net radial velocity is reported. Bead size, frame interval, depth and track number are not given. For a 1 µm bead in water, diffusion gives an rms 2D displacement of about 1.3 µm in 1 s, so whether 0.1 µm/s exceeds noise depends on the unstated averaging time. The tracks in Fig. S4 are coherent and radial over much of the droplet, which diffusion alone would not give, so tracers do move inward and outward. Many segments look about 50–150 µm long, against 39 µm for 0.1 µm/s over 390 s; unless S4 covers a longer record, speed and tracks do not agree.

**Literature.** Ref [47] is a PTV method paper, not opened.

**Alternatives.** Brownian motion and drift; a capillary-buoyancy circulation [C-007]; sampling of different heights.

**Standard practice.** Signed radial velocity as a function of r and height, with a noise floor (P-12).

**Strongest reading.** Tracers move coherently with both inward and outward radial components (Fig. S4). The speed, its height above the film, any net near-substrate flow and its solutal origin are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i; Fig. S4
- **Would settle it:** Signed u_r(r,z) with tracking parameters and a no-evaporation noise measurement.
- **Summary:** Coherent inward and outward tracks are visible, but speed, depth, net flow and solutal origin are not established, so a strong Marangoni inflow is not shown.

### D-03: Osmotic pressures

**Claim (verbatim).** "The osmotic pressure and solutal Marangoni numbers are significant in all the cases of sucrose and PEG concentrations (Table S1)." (Shear stress section, p. 10; SI Table 2)

**Internal evidence.** Π = cRT for 0.2 M sucrose is 200 mol/m³ × 8.314 J/(mol K) × 298.15 K = 496 kPa, not the 0.49 kPa tabulated (a factor of 1000; with the 0.04 M of A-01 it would be 99 kPa). PEG 20k at 1 % w/w is about 0.5 mol/m³, Π ≈ 1.24 kPa, matching 1.23; 3 % gives 3.7 kPa, matching. Since PEG droplets also contain sucrose (p. 16), their total osmotic pressure is sucrose-dominated. The Marangoni numbers are treated in D-05.

**Literature.** van 't Hoff law.

**Alternatives.** Not applicable.

**Standard practice.** Unit check.

**Strongest reading.** Osmotic pressures are non-zero, and for sucrose far larger than tabulated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Table 2; p. 16
- **Would settle it:** Corrected table including all solutes.
- **Summary:** The sucrose osmotic pressure is 496 kPa, 1000 times the tabulated value, and PEG droplets also contain sucrose.

### D-04: Surface tension slope of sucrose

**Claim (verbatim).** "For sucrose (0.2 M), the value is −2 × 10−4 N·m−1 /(mol·m−3 )" (SI, p. 8 (Table 1))

**Internal evidence.** The value is said to come from experimental data, which are neither shown nor cited. Taken linearly, it would lower the surface tension of 0.2 M sucrose by 200 × 2×10⁻⁴ = 0.040 N/m, from about 72 to 32 mN/m, a strong surfactant.

**Literature.** Sucrose raises the surface tension of water: the largest positive increment among the nonelectrolytes surveyed, about +1.4 mN m⁻¹ per osmolal [C-001]; the paper's own SI reference [1] states that the surface tension of aqueous sucrose rises with concentration [C-002]. For 0.2 M that is about +0.3 mN/m, slope about +1.4×10⁻⁶ N·m⁻¹/(mol·m⁻³): opposite in sign and about 140 times smaller.

**Alternatives.** Surface-active impurities could lower tension; then the effect is not a property of sucrose and is uncontrolled.

**Standard practice.** Measure γ(c) of the buffer used, or cite it.

**Consequence.** With a positive slope, enrichment at the contact line raises γ there; surface flow would run toward the edge, the reverse of the flow in the paper's schematics (Fig. 4g, S3h). In a thin droplet the return flow along the substrate would then point inward, so the error does not exclude an inward flow at the film; it removes the quantitative support (speed, Ma, the mechanism of ref [45]). Thermal Marangoni and buoyancy effects are not considered. The velocity used for the stress (p. 12) is measured, not derived from the slope, so the force question is separate (D-07).

**Strongest reading.** None for the value as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Table 1; C-001; C-002
- **Would settle it:** A tensiometry curve of the hydration buffers.
- **Summary:** Sucrose raises water surface tension; the assumed slope has the wrong sign and is about 140 times too large, removing the quantitative support for the solutal Marangoni mechanism.

### D-05: Marangoni numbers

**Claim (verbatim).** "Considering that the Marangoni number for pure water is 0, the experiments highlight that the Marangoni flow plays a key role in the formation of lipid assemblies inside the hydration droplet." (Shear stress section, p. 10; SI Table 2)

**Internal evidence.** The tabulated Ma reproduce from the inputs (sucrose: 2×10⁻⁴ × 0.005 × 10⁻³ / (10⁻³ × 5×10⁻¹⁰) = 2.0×10³). The inputs are the problem: ∆c is assumed, and the sucrose slope is wrong (D-04); with +1.4×10⁻⁶ the sucrose value is about 14, of opposite sign. The paper's own ∆γ = 10⁻⁶ N/m implies a Marangoni speed of order ∆γ h0/(4µR) = 10⁻⁶ × 5×10⁻⁴/(4 × 10⁻³ × 10⁻³) ≈ 1×10⁻⁴ m/s, about 1000 times the measured 1×10⁻⁷ m/s; the paper does not compare them. With the literature slope the same estimate is about 1 µm/s, near the measured order, but it then rests wholly on the assumed ∆c and the surface flow points outward. Ma = 0 for water ignores thermal Marangoni flow. The SI's support for ∆c < 0.01 % cites refs [1],[2]; ref [1] as read gives no such number [C-002], ref [2] was not opened.

**Literature.** Inward solutal flow in ref [45] requires the less volatile residue to have the lower surface tension [C-006], which sucrose does not.

**Alternatives.** Hydration-gradient growth [C-003]; thermal Marangoni and buoyancy flow.

**Standard practice.** Measured ∆c or a transport model, and predicted versus measured speed (P-3).

**Strongest reading.** None for a key role of solutal Marangoni flow.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-06, D-04
- **Basis:** paper: SI Tables 1–2; C-001; C-006
- **Would settle it:** Predicted and measured surface velocities with measured γ(c).
- **Summary:** Marangoni numbers rest on assumed concentration differences and a wrong-signed sucrose slope, and the control is inadequate.

### D-06: Shear stress magnitude

**Claim (verbatim).** "The shear forces are in µP a range (Figure 5b)" (Shear stress section, p. 12; Eq. (2), Fig. 5b)

**Internal evidence.** Eq. (2) with µ = 10⁻³ Pa s, U = 10⁻⁷ m/s, h0 = 5×10⁻⁴ m gives 0.2 µPa at r = 0 and 10 µPa at r = 0.99R. The plotted 'sucrose' curve is half that (0.1 and 5 µPa), and the '1% PEG' curve (0.2 and 10 µPa) is twice the sucrose one although the stated viscosities differ by 1.5 and PEG should then give 0.3 µPa at r = 0. No PEG velocity was measured. The text calls U the average, the SI the maximum; R is 1 mm in Fig. 5 and Table 1 and '2 mm of radius' on SI p. 10. The divergence at r → R follows from the chosen form.

**Literature.** Refs [52], [53] not opened.

**Alternatives.** Not applicable.

**Standard practice.** Curves that follow the stated equation; uncertainty from U.

**Strongest reading.** If U ≈ 0.1 µm/s, wall stresses are of order 10⁻⁷–10⁻⁵ Pa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Fig. 5b, SI p. 10
- **Would settle it:** Replot from Eq. (2) with stated inputs and R.
- **Summary:** The order of magnitude follows from the inputs, but the plotted curves do not match Eq. (2) and stresses, not forces, are computed.

### D-07: Stress sufficient to pull tubules

**Claim (verbatim).** "which is sufficient to pull the lipid buds and form them into tubule shapes" (Shear stress section, p. 12)

**Internal evidence.** A stress in µPa is not compared with any force or threshold.

**Literature.** Ref [54] extracted tubes from 1–2 µm radius DOPC vesicles with a drag force of about 7 pN, using flows of roughly 60–180 µm/s [C-005]. It reports no µPa threshold. For scale, 10 µPa acting over the whole side of a 100 µm long, 5 µm wide tubule (1.6×10⁻⁹ m²) is 1.6×10⁻¹⁴ N, about 0.02 pN, some 400 times less than 7 pN. The flow-driven myelins reported in ref [55] used a water flow of about 1 cm/s [C-003].

**Alternatives.** Swelling-driven extrusion from bilayer edges, which needs no flow [C-003, C-004]. A hydrated stack may have a much lower threshold than a tense vesicle; this is not argued or measured. A slender-body drag estimate on a 100 µm tubule at 0.1 µm/s (about 0.03 pN) gives the same order.

**Standard practice.** Estimate of force against a measured threshold in the same system (P-15).

**Strongest reading.** None: sufficiency is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 12; C-005; C-003
- **Would settle it:** A threshold force for these hydrated films, or flow on/off experiments at matched hydration.
- **Summary:** The cited work needed piconewton forces at far faster flows; the estimated force here is hundreds of times smaller.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-07
- Registry changes made in this phase: none
