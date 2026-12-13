# Group A: Device and measurement

Passages re-read: p. 2 paras 7–9, Fig. 1a,b,d and caption, SI p. 10 (fabrication), Table S1.

### A-01: Ballistic graphene Josephson junction

**Claim (verbatim).** "We investigate a ballistic graphene Josephson junction fabricated with Niobium (Nb) superconducting edge-contacts." (p. 2, para 7)

**Internal evidence.** The paper gives no mobility, mean free path or normal-state resistance above Tc for this device. Its evidence for ballistic transport is indirect: regular FP oscillations in the hole regime (Fig. 2a inset, Fig. 2c–e), with a cavity length from Fourier analysis (427 ± 30 nm and 460 ± 25 nm) that is shorter than L = 600 nm, as expected when the n-doped regions next to the contacts are subtracted. Phase-coherent multiple reflection over ~0.45 µm requires a mean free path of at least that order. A supercurrent of ~200 nA through a 600 nm junction is also shown (Fig. 1d).

**Literature.** Ben Shalom et al. [C-002] report, for similar hBN-encapsulated junctions with Nb-type edge contacts, mean free paths limited by the contact separation and FP oscillations in the hole regime that "indicate that charge carriers can cross the graphene strip several times preserving their monochromaticity and coherence". Calado et al. [C-003] use the same signature.

**Alternatives.** Aperiodic conductance fluctuations in a diffusive device could mimic oscillations, but they would not give one sharp Fourier peak at a length set by the geometry (Fig. 2f).

**Standard practice.** Mobility or a length-independent resistance on the electron side is usual (P-40 is relevant only for generality); FP periodicity matching the geometry (P-24) is the accepted signature, and it is shown.

**Strongest reading.** Transport across the p-doped cavity is phase-coherent and quasi-ballistic over ~0.45 µm.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a inset, Fig. 2e,f, p. 6; C-002

### A-02: Carrier density at VBG = −20 V

**Check.** With the CNP at −6.3 V (Fig. 2a), n = 8.2 × 10¹¹ cm⁻² at −20 V implies a lever arm of 6.0 × 10¹⁰ cm⁻² V⁻¹ (8.2/13.7). A parallel-plate estimate for 285–300 nm SiO2 plus 30 nm hBN gives 6.5–6.8 × 10¹⁰ cm⁻² V⁻¹, so the value is in the expected range. Table S1's α = 27 meV V^−1/2 gives µ ≈ 100 meV and n ≈ 7.3 × 10¹¹ cm⁻² at ΔV = 13.7 V for vF = 10⁶ m/s, within ~10% of the quoted value. How the lever arm was calibrated (quantum Hall, Hall, geometry) and the SiO2 thickness are not stated (P-5, P-27, P-32); no conclusion depends on the 10% level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Tip-to-graphene distance of 100 nm

**Check.** A set-point of the flying-mode SGM, stated consistently (p. 2; p. 4 inset to Fig. 2b). How the height above the hBN surface is referenced (touch-down point, topography) is not described (P-5). The value enters only as context; the models use a fitted Lorentzian radius instead (P-45).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Extraction of Isw and G from V–Ibias curves

**Check.** The method is shown in Fig. 1d: Isw at the voltage jump, G from a linear fit at 300–400 nA. The threshold voltage, the number of sweeps per pixel and the sweep rate are not stated (P-48); the step at Isw is sharp in both curves of Fig. 1d, so the threshold choice is unlikely to move Isw by more than a few nA. The fitted G is a sub-gap slope (V ≈ 45–90 µV, see B-06 and Topic 4), which the paper acknowledges on p. 4.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (all FP claims), A-04 (B-02 to B-07)
- Registry changes made in this phase: none
