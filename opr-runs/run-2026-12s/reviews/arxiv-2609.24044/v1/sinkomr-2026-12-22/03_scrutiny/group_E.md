# Scrutiny: group E, Model and duality

### E-01: Model explains sublinear transport

**Claim (verbatim).** "The interaction between Dirac and HOVHS-derived carriers can be captured by a minimal two-pocket model, manifesting as sublinear resistivity above ∼100 K" (Abstract; Sec. II.D, pp. 7–8)

**Internal evidence.** The model has ρ = impurity term (≥0, T-independent) plus an internode term ∝ T^(3/α). Then ρ(300)/ρ(100) ≤ 3^0.48 = 1.69; Fig. 2c gives 3.6, and matching exponent 0.53 needs ρ0 = −87 µΩ cm (B-01). The quartic dispersion claimed in C-03 would give 3/α = 0.75, not 0.48.

**Literature.** Ref. [32] states the law holds for µ_V ≪ T ≪ µ_d, with µ_d the Dirac chemical potential, and that for T ≫ µ_d intranode scattering dominates with ρ ∝ T [C-001]. Here µ_d = 18–30 meV (210–350 K) and µ_V ≈ 11 meV (≈ 130 K), against a fit range of 100–300 K: neither inequality holds.

**Authors' best reply.** Other channels add to the model's e–e term, so the total need not follow T^0.48. Any sum of a non-negative constant and terms in T^0.48 or T (the model's own T ≫ µ_d limit) still gives ρ(300)/ρ(100) ≤ 3, below 3.6. A steeper phonon term could close the gap, but the paper excludes phonons (p. 7), and the agreement of 0.48 with 0.53 would then no longer be a test.

**Alternatives.** Electron–phonon scattering with saturation; not tested (E-02).

**Standard practice.** Compare the calculated ρ(T), with its amplitude, to the data inside the window of validity. (P-12, P-14, P-15)

**Strongest reading.** A two-pocket e–e mechanism can bend ρ(T) downward in some window; it is not shown to describe these data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2c, p. 8, Fig. 3d,f; C-001
- **Would settle it:** A calculation with the measured µ_d and µ_V reproducing ρ(T) in absolute units with a non-negative residual term.
- **Summary:** The model cannot give the data's offset, and its temperature window is not met.

### E-02: Phonons excluded

**Claim (verbatim).** "This behavior cannot be attributed to conventional electron–phonon scattering, which typically produces 𝑛 ≥ 1 , nor to impurity scattering" (Sec. II.D, p. 7)

**Internal evidence.** The data rise by 100 µΩ cm between 100 and 300 K with decreasing slope. A phonon term plus resistivity saturation gives that shape; the exponent from a fit with ρ0 < 0 does not exclude it.

**Literature.** Ref. [32] assumes phonons are negligible [C-001]. The parallel-resistor description is textbook knowledge, not checked here.

**Alternatives.** Phonon plus saturation; spin fluctuations near the magnetic instability [C-003].

**Standard practice.** Fit a Bloch–Grüneisen plus saturation form and compare. (P-5)

**Strongest reading.** Phonons alone without saturation would give a near-linear high-T law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, p. 7
- **Would settle it:** A Bloch–Grüneisen–parallel-resistor fit of Fig. 2c.
- **Summary:** The n ≥ 1 argument does not apply to a fit with a large negative offset.

### E-03: Model for field-induced NFL

**Claim (verbatim).** "In the presence of magnetic field, Zeeman splitting drives one HOVHS branch towards EF, making the sublinear behavior more pronounced as an NFL feature" (Sec. II.D, p. 8)

**Internal evidence.** No calculation is shown. At 9–16 T the Zeeman energy g µ_B B/2 is about 0.5–0.9 meV for g = 2, small beside a VHS offset of about 11 meV (estimate; a large g would change it). The text itself says the persistence of n ≈ 1.5 at higher field is beyond the framework.

**Literature.** [C-001] treats no magnetic field in the parts read.

**Alternatives.** Ordinary MR (B-04).

**Standard practice.** Show the calculation and g used. (P-15)

**Strongest reading.** Not evaluable.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** The supplementary model with parameters.
- **Summary:** The calculation is only in the missing supplement.

### E-04: Dual carrier regime

**Claim (verbatim).** "we report a dual carrier regime in the kagome metal Co3In2S2, wherein the charge transport is governed by high-mobility electrons while the thermodynamic responses exhibit heavy-electron behavior." (Abstract)

**Internal evidence.** γ and heavy orbits are shown. The mobility rests on an unshown fit (B-06), and nothing shows the mobile carriers are electrons.

**Literature.** High mobility in Co3In2S2 was reported before [C-004]. McGuire et al. found positive R_H, hole-dominated conduction, in flux-grown crystals [C-003]; in a multiband metal this does not by itself exclude mobile electrons.

**Alternatives.** Holes carry much of the current; mobile and heavy behaviour may belong to the same multiband Fermi liquid.

**Standard practice.** Show Hall data with carrier signs, mobilities and densities. (P-7)

**Strongest reading.** A low-resistivity metal with enhanced γ and some heavy orbits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 7–8; C-003; C-004
- **Would settle it:** Hall data and multiband or mobility-spectrum analysis.
- **Summary:** Heavy thermodynamics is shown; high-mobility electron transport is not.

### E-05: Origin of duality

**Claim (verbatim).** "This exotic duality arises from the coexistence of topological Dirac fermions and flat-band high-order (4th-order) Van Hove singularities (HOVHSs) at the Fermi surface" (Abstract; Sec. III)

**Internal evidence.** The text infers that Dirac fermions carry the current from mobility plus large m*. No frequency, mobility or Hall component is linked to a Dirac pocket. A pocket with E_F 18–30 meV from a cone of velocity about 1.5 eV Å (read roughly from Fig. 3d) would give a frequency of only a few to tens of tesla, outside the plotted 1.8–5.3 kT window.

**Literature.** [C-003] notes linear MR is often, not always, tied to Dirac bands.

**Alternatives.** Other Fermi-surface sheets provide the mobile carriers.

**Standard practice.** Low-frequency quantum oscillations or a band-resolved transport analysis. (P-7, P-16)

**Strongest reading.** Dirac-like and flat bands coexist near E_F; this is a candidate explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3d, Fig. 4b
- **Would settle it:** Low-field-window FFT of torque or SdH data showing the light pocket with its mass and mobility.
- **Summary:** Both band features are near E_F; the assignment of carriers to them is not shown.

### E-06: Interactions govern transport

**Claim (verbatim).** "This interaction processes are demonstrated to govern the electronic transport, exhibiting distinct temperature-field-dependent behaviors" (Sec. II.D, p. 9; Fig. 5d)

**Internal evidence.** Fig. 5d is a schematic. The evidence is the sublinear and in-field exponents, judged in B-01, B-04 and E-01.

**Literature.** [C-001] is a model, not a demonstration in this compound.

**Alternatives.** Phonons, magnetoresistance, spin fluctuations.

**Standard practice.** A tuning experiment that moves the VHS and changes the exponent. (P-6)

**Strongest reading.** A proposed interpretation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d; C-001
- **Would settle it:** Doping or strain series moving E_VHS with exponent tracking.
- **Summary:** No measurement isolates Dirac–HOVHS scattering.

### E-07: Kohler scaling shows three regimes

**Claim (verbatim).** "The three different predominant interactions in the phase diagram can also be clearly demonstrated by Koler’s scaling rule of magnetoresistance [38]" (Sec. II.D, p. 9)

**Internal evidence.** Nothing in the main text shows it.

**Literature.** Not needed.

**Alternatives.** Kohler breakdown also arises in multiband metals.

**Standard practice.** Show the plot. (P-13)

**Strongest reading.** Not evaluable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** The Kohler plot.
- **Summary:** The Kohler plot is not supplied.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05, E-06
- Registry changes made in this phase: none
