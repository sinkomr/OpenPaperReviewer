# Group B: Magnetic force microscopy

### B-01: Magnetic contrast along the terrace step edges

**Claim (verbatim).** "right – phase image showing a magnetic response of the step edges of the crystal." (Fig. 3 caption, p. 6)

**Internal evidence.** The right image follows the outer perimeter of one crystal, dark along the top and bright along the bottom. No inner spiral step is distinct. The image is labelled "Frequency" (8 Hz range), not phase. Broad horizontal bands cross crystal and substrate.

**Literature.** C-005 reports that a non-magnetic tip also gives some small phase contrast over Bi2Te3 plates, attributed to surface forces.

**Alternatives.** Topography-following or electrostatic signal at a tall edge; particles on the edge.

**Standard practice.** P-9.

**Strongest reading.** The second channel shows contrast at the crystal's outer edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Phase images at several lift heights and both tip magnetizations on a crystal with resolved steps.
- **Summary:** Contrast follows the outer outline only; magnetic origin not shown.

### B-02: Induced current flows continuously along each step

**Claim (verbatim).** "The magnetic edge contrast is caused by faraday-induced currents and suggests that the current flows continuously along each step edge of the spiral." (Fig. 3 caption, p. 6)

**Internal evidence.** One image at unstated lift height and amplitude. No current is extracted. Contrast of opposite sign at opposite edges is not explained by the loop model, and inner steps are not resolved.

**Literature.** The authors' earlier preprints use lift-height and amplitude series on Bi2Te3 (C-005, C-013); none of that is shown for Sb2Te3. C-005 also notes that a fit of its current model gave values that do not seem physical.

**Alternatives.** Electrostatic force gradient at edges; topographic cross-talk; eddy currents in any conducting plate; residue or oxide at edges. Nothing shown excludes them.

**Standard practice.** P-9, P-3.

**Strongest reading.** An edge-localized signal exists in one image; its origin and continuity are open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Fig. 3; C-005
- **Would settle it:** Lift-height and amplitude series with tip-magnetization reversal and a non-magnetic tip on the same crystal, against a trivial plate of equal height.
- **Summary:** No control separates induced current from electrostatic or topographic contrast.

### B-03: Substrate makes no difference

**Check.** Only one substrate image set appears (Fig. 3) and its substrate is not named (P-3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; no comparison images
- **Would settle it:** Show the paired images with identical scan settings.
- **Summary:** The comparison is asserted, not shown.

### B-04: Electrostatic contrast cannot produce the lines

**Claim (verbatim).** "for the tip imaging relatively close to the sample, the Δφ is relatively insensitive to small changes in the dielectric. Height differences over a step for example will not show up as the strong lines of contrast we observe." (Sec. 2.2, p. 8)

**Internal evidence.** Δφ should be dimensionless. Q_l = ½kA²/(ωε tanδ (U_c/z)²) has units (N m)/[s⁻¹ (F/m)(V²/m²)] = s·m³, not dimensionless; Δφ_elec = πA²R/(2ω tanδ) has units m³·s. The first expression, (Q/k)πεRU_c²/z², is dimensionless and depends on U_c and z, both of which change at a step. The conclusion about "dielectric" does not address them.

**Literature.** C-005, the source, writes a related expression, shows small contrast with a non-magnetic tip, and says its electrostatic estimate gives a phase shift of the order observed on Bi2Te3; it also argues that electrostatics are negligible at larger lift heights. Neither is a test on these crystals.

**Alternatives.** Contact-potential or capacitance-gradient contrast at edges.

**Standard practice.** Measure it (P-9).

**Strongest reading.** Nothing here bounds the electrostatic contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, equations for Q_l and Δφ_elec; C-005
- **Would settle it:** A dimensionally consistent model, or better a measured electrostatic map (KPFM or non-magnetic tip).
- **Summary:** The final expression has wrong units and ignores contact-potential changes.

### B-05: Magnetic phase-shift model

**Claim (verbatim).** "for relatively modest lift heights, we can approximate each spiral plane as a loop of radius r giving" (Sec. 2.2, p. 7)

**Internal evidence.** First term: μ0 I m/z³ is N/m; divided by k it is a pure number. Second term: μ0²m² [T²m⁶] × (Aω r dr/[z²(z²+4r²)^(5/2)]) [m⁻⁴s⁻¹] / (ρ k). With ρ a bulk resistivity (Ω·m) this gives 1/m. With ρ a sheet resistance of one layer (Ω) it is a pure number. The paper calls ρ "the resistivity" and does not say which. The model is not derived or fitted here.

**Literature.** Not needed for a units check.

**Alternatives.** The loop of "each spiral plane" may intend a two-dimensional (sheet) resistivity.

**Standard practice.** Dimensional check (P-7).

**Strongest reading.** A qualitative loop model, dimensionally consistent if ρ is a sheet resistance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7 equation
- **Would settle it:** State that ρ is a sheet resistance (or add the layer thickness), derive the expression and fit it to data.
- **Summary:** Dimensionally consistent only if ρ is a sheet resistance; not fitted.

### B-06: No closed loop, no magnetic response

**Claim (verbatim).** "If the coil doesn’t form a closed loop, there can be no current flow along the edge and thus no magnetic response of the system." (Sec. 2.2, p. 5)

**Internal evidence.** No derivation. A localized, oscillating tip field induces closed eddy paths inside any conducting region under the tip. The outline of a single terrace or plate also closes on itself without any dislocation link, so contrast there would not test the connection. The authors could reply that the terraces show no strong bulk response (p. 8), but local induction in a conducting rim is not excluded by that.

**Literature.** Standard electromagnetic induction; the paper's own model also includes a resistive bulk term.

**Alternatives.** Local eddy currents; capacitive coupling.

**Standard practice.** Show the discriminating case (P-3).

**Strongest reading.** A macroscopic persistent loop would need connectivity; a local response does not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; no argument excluding local eddy currents
- **Would settle it:** MFM on a deliberately cut or open spiral, or a model of local induction.
- **Summary:** Local or single-terrace induced currents need no dislocation-linked loop.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
