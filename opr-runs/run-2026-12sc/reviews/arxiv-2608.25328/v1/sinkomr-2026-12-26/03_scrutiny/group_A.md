# Phase 3: Group A, Device, materials and scope

### A-01: Junction amplifiers need field-free zones

**Check.** Reference [19], read in full as a preprint, reports millitesla-scale sensitivity of junction TWPAs and an order of magnitude better tolerance for its kinetic-inductance device [C-001]. Reference [13] itself was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Field sensitivity of junction amplifiers is consistent with the comparison study that was opened.

### A-02: The lower critical field

**Claim (verbatim).** "Nevertheless, the large penetration depth implies a lower critical field HC1 ≈ 18 mT, allowing magnetic vortices to enter the film." (p. 2)

**Internal evidence.** The text quotes λ_L = 200–380 nm and ξ = 3.8 nm, and Fig. 3 uses λ_L = 450 nm. No formula is given. With the textbook H_C1 = Φ0/(4πλ²)·(ln κ + 0.5): λ = 200 nm gives 4.11 mT × 4.46 = 18.3 mT; λ = 380 nm gives 1.14 mT × 5.10 = 5.8 mT; λ = 450 nm gives 0.81 mT × 5.27 = 4.3 mT.

**Literature.** [C-005] assumes λ_L = 200 nm and ξ = 3.8 nm. For a narrow strip in a perpendicular field, [C-001] uses H_s = (2Φ0/πW²) ln(2W/πξ). With W = 1 µm and ξ = 3.8 nm: 1.32 mT × 5.12 = 6.7 mT.

**Alternatives.** Vortices may enter the wide Nb ground plane first; nothing in the paper separates the two films.

**Standard practice.** State the formula and the λ used, and use the thin-strip criterion for perpendicular field (P-9).

**Strongest reading.** Vortices can enter the NbTiN at millitesla perpendicular fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 and Fig. 3 caption; C-005; C-001
- **Would settle it:** A statement of the λ_L of this film (from the measured sheet inductance and Tc) and the entry field computed for the strip geometry.
- **Summary:** 18 mT is the bulk value for the shortest quoted penetration depth and does not set vortex entry in a 1 µm strip.

### A-03: Upper critical field

**Check.** Φ0/(2πξ²) with ξ = 3.8 nm [C-005] is 2.07e-15 Wb / (2π × 1.44e-17 m²) = 23 T, consistent with the quoted ~22 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Agrees with Φ0/(2πξ²) for the quoted coherence length.

### A-04: Critical current against field

**Claim (verbatim).** "A weak enhancement of the critical current is observed at low fields before monotonically decreasing at higher fields." (p. 2)

**Internal evidence.** Table I, KTWPA∥ (µA): 490, 530, 400, 540, 450, 440 at 0 to 1.25 T. KTWPA⊥: 400, 460, 300, 330, 260, 250, 240, 230 at 0 to 35 mT. ∥ drops by 130 µA at 0.50 T and recovers by 140 µA at 0.75 T; ⊥ rises again from 10 to 15 mT. All entries carry ±5 µA.

**Literature.** Not needed.

**Alternatives.** Switching at flux-entry events, trapped flux, or thermal history could give scattered values; the quoted ±5 µA then understates the run-to-run spread.

**Standard practice.** Repeated sweeps with their spread as the uncertainty (P-2, P-10).

**Strongest reading.** Ic rises above its zero-field value at some low fields, and over the upper part of each range (15–35 mT ⊥, 0.75–1.25 T ∥) it decreases monotonically; between these it jumps up and down.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Repeated Ic sweeps at each field, up and down.
- **Summary:** Ic falls steadily only at the top of each range; below that it jumps far outside ±5 µA.

### A-05: Scope of the exploration

**Claim (verbatim).** "we explore operational characteristics of these devices under harsh conditions as a function of overall field strength, device orientation within the field, applied bias current, and pump power & frequency." (Abstract)

**Internal evidence.** Field, bias and pump frequency dependence are shown (Figs. 4, 5). Pump power (21–23 dBm) is only averaged over (Fig. 4 bottom, Fig. 5). Orientation is compared using two different chips, one per orientation.

**Literature.** Not needed.

**Alternatives.** Chip-to-chip differences are mixed with orientation: at zero applied field the two differ in Ic (400 vs 490 µA) and peak gain.

**Standard practice.** Show each swept variable, and separate chip from orientation (P-10).

**Strongest reading.** Gain was mapped against field, bias and pump frequency for one chip per orientation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II, Figs. 4–5
- **Would settle it:** A plot of gain against pump power, and both chips measured in the same orientation.
- **Summary:** Pump-power dependence is never shown; orientation is two devices in two mountings.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
