# Phase 3: Group C, Front formation and depth

### C-01: front from oxygen preference

**Claim (verbatim).** "The front comes from the oxygen preference" (abstract)

**Internal evidence.** Fig. 4B shows cells collecting at the bottom and a band climbing against gravity, as the aerotaxis model does (Fig. 4A). Upward swimming alone cannot do this.

**Literature.** No outside source bears on it.

**Alternatives.** Phototaxis or chemotaxis to another solute is not excluded by a control; the companion preprint notes a possible light response (C-004).

**Standard practice.** P-9.

**Strongest reading.** The band follows an oxygen-dependent response.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Summary:** A front that forms at the bottom in oxygenated water and climbs is not explained by upward swimming alone.

### C-02: same resting place from both starts

**Check.** A 1D (no flow) solution of the paper's equations by this review gives the front 0.189 Lz below the surface for c_init = 0 and 1. The patterns differ in detail (Fig. 3 vs 4A), which does not affect the depth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both arrows are near 0.2 Lz, and an independent 1D solution gives 0.19 Lz from either start.

### C-03: experiment reproduces oxic sequence

**Check.** Fig. 4B frames at 1.5 to 7.2 min show the sequence qualitatively. Time scales differ greatly (simulation t = 245 is about 9 h at Lz/Vc ≈ 2 min), so only the order of events is compared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The four frames show the three stages.

### C-04: oxic front climbs to same distance

**Claim (verbatim).** "From an oxic start, the front forms at the bottom and climbs to the same distance below the free surface as from an anoxic start" (Fig. 4 caption title)

**Internal evidence.** At 7.2 min the experimental front is still roughly a centimetre or more below the top of the frame (scale bar 1 cm), not 0.1–0.25 mm. No matched anoxic and oxic H measurement is reported.

**Literature.** No outside source bears on it.

**Alternatives.** The front may rest elsewhere once flow or cell loss is considered.

**Standard practice.** P-5, P-12.

**Strongest reading.** In the model the two starts give the same depth; the experiment shows the front climbing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4A,B
- **Would settle it:** H measured after the oxic-start front stops, beside an anoxic run of the same suspension.
- **Summary:** Shown in simulation; the experimental frames end while the front is still far from the surface and compare no anoxic run.

### C-05: rests where consumption balances supply

**Claim (verbatim).** "rests where consumption balances diffusive supply" (abstract)

**Internal evidence.** Steady oxygen transport requires supply to equal uptake; the simulated front reaches a steady depth from both starts, and depth falls when Λ rises (this review's 1D solution). The two-layer simplification of where the uptake happens is judged in C-07.

**Literature.** No outside source bears on it.

**Alternatives.** Sulfide oxidation or co-occurring bacteria may also consume oxygen in experiment; not separated.

**Standard practice.** P-9.

**Strongest reading.** The band's depth is set by an oxygen supply-demand balance.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4A
- **Summary:** At steady state the model front sits where the downward oxygen flux equals uptake; the simplified formula is judged separately.

### C-06: shallower front when denser

**Claim (verbatim).** "nearer the surface in denser suspensions." (abstract)

**Internal evidence.** Fig. 4C means fall from 0.244 to 0.100 mm over n_b = 17 to 160 cells/µL and are 0.138 mm at 213. The direction holds overall; the densest point is stated as an exception in the text. The method for H is not described, and the magnitude of n_b is questioned in C-08.

**Literature.** No outside source bears on it.

**Alternatives.** Meniscus or imaging resolution effects at 0.1 mm; not addressed.

**Standard practice.** P-21, P-23.

**Strongest reading.** Denser front samples go with shallower fronts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Summary:** Measured depth falls from about 0.24 mm to 0.10–0.14 mm as front density rises, the qualitative direction stated.

### C-07: two-layer depth formula

**Claim (verbatim).** "Solving the steady-state oxygen diffusion equation in each layer and matching the oxygen flux leaving the gap to the rate the band consumes it" (Sec. III.C, Eq. (11))

**Internal evidence.** Eq. (S16) with Pe_oxy = 5000, Λ = 0.1, c* = 0.04 gives H/Lz = 24/sqrt(1000 n_b/n0). With n_b/n0 ≤ 2 (Fig. 3 colour scale) H/Lz ≥ 0.54, while the arrow in Fig. 3 is about 0.2. This review's 1D solution gives H/Lz = 0.189 with peak n_b/n0 = 1.71 (Eq. gives 0.58), with 84% of the oxygen uptake occurring above the c* contour, in the layer the derivation calls cell-free. H scales there as (Λ n_b)^−0.68, not ^−0.5.

**Literature.** The two-layer algebra itself is correct.

**Alternatives.** The formula could be meant only as an estimate for experiments; but SI 2.3 uses it to set the simulation's front depth. This review's 1D discretisation agrees with the Fig. 3 depth.

**Standard practice.** P-4: the formula should be checked against the simulations.

**Strongest reading.** The formula is a scaling estimate for a sharp band with a cell-free gap, not a description of the simulated front.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (S16) and Fig. 3
- **Would settle it:** Plot simulated H against Λ and compare with Eq. (S16).
- **Summary:** At the simulation's own parameters Eq. (11) gives about 0.55–0.6 Lz, but the simulated front is near 0.2 Lz.

### C-08: data bear out the formula

**Claim (verbatim).** "Measuring H against the cell density within the front bears this out (Fig. 4C)" (Sec. III.C, p. 8)

**Internal evidence.** "This" is the preceding sentence: the front sits closer to the surface the more oxygen the band consumes. The five means fall from about 0.24 to 0.10 mm, then rise to 0.14 mm. A log-log fit gives slope −0.29, not −0.5; the paper states the departure from Eq. (11) and does not resolve it. n_b = 1.7×10⁴ to 2.1×10⁵ cells/mL is 5 to 600 times below the n0 of SI 2.3. A textbook diffusion-limited uptake estimate (not checked against a source) would need a band 1 to 8 cm thick.

**Literature.** Not a literature question.

**Alternatives.** Pipette dilution (stated by the paper, without its size); other oxygen sinks in the non-axenic culture.

**Standard practice.** P-13, P-26.

**Strongest reading.** The depth falls overall with sampled density; neither the exponent nor the absolute density is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C; paper: Sec. III.C; paper: SI Sec. 2.3
- **Would settle it:** Measure n_b optically in situ, or report the bulk density and dilution of each sample.
- **Summary:** The data show the overall fall with density, with stated departures from n_b^−1/2; absolute n_b values look far too low.

### C-09: depth about 200 µm

**Claim (verbatim).** "the c∗ contour normally sits just ∼ 200 µm below the air–water interface" (Sec. III.A, p. 7)

**Internal evidence.** Fig. 4C gives 0.10 to 0.25 mm for the cell-free gap. No oxygen measurement locates c*; calling the band position the c* contour is a model identification. Imaging method and resolution for H are not stated.

**Literature.** No outside source bears on it.

**Alternatives.** Meniscus curvature.

**Standard practice.** P-23.

**Strongest reading.** The bright band lies of order 0.1–0.25 mm below the surface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Would settle it:** A microsensor oxygen profile and a calibrated close-up of the meniscus region.
- **Summary:** A cell-band depth of 0.1–0.25 mm is reported; the oxygen contour itself is not measured and the method for the depth is not given.

### C-10: simulation keeps the balance

**Claim (verbatim).** "without altering the diffusion–consumption balance that governs its position." (Sec. VI.A, p. 12)

**Internal evidence.** Matching H/Lz = 0.0026 in Eq. (S16) needs Pe_oxy·Λ of order 4×10⁷; the simulations use 500. The SI says this is done to move the front to a resolvable depth. It should be read as a qualitative analogue, including the time scale of the climb.

**Literature.** No outside source bears on it.

**Alternatives.** Not applicable.

**Standard practice.** P-19.

**Strongest reading.** The simulation keeps the mechanism, not the magnitudes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Sec. 2.3
- **Would settle it:** One run at a stretched-grid resolution with larger Pe_oxy·Λ.
- **Summary:** The form of the balance is kept, but the product Pe_oxy·Λ is lowered by about 10⁵, which is what sets the position and time scale.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
