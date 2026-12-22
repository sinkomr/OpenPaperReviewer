# Group B: Film structure and annealing

### B-01: Peak A up to 600 °C

**Check.** The assignment is supported better than the paper argues: peaks at 35.68°, 39.94° and 43.9° fit A15 (200), (210), (211) with a = 5.03–5.05 Å (Cu Kα1). The A15 card for Mo–Re films is the one used in [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-001
- **Summary:** Peak A, with the peaks at about 39.9 and 43.9°, indexes as A15 (200), (210), (211) with a ≈ 5.04 Å.

### B-02: A15 to hcp on annealing

**Claim (verbatim).** "thermal annealing triggers a phase transition to a hexagonal close-packed (hcp) structure" (Abstract)

**Internal evidence.** Peak A weakens at 700 °C and vanishes at 800–900 °C while hcp reflections grow. MoO2 peaks appear at the same temperatures, and ED Fig. 4 shows an MoOx layer with Mo concentrated in the oxide and Re mainly in the remaining metal.

**Alternatives.** Preferential oxidation of Mo in the ~0.2 Pa anneal would leave Re-enriched metal, which favours hcp; this is a composition change, not a polymorphic transition. Nothing excludes it (no film composition is measured).

**Literature.** A15 in sputtered Mo–Re is known to be metastable [C-002].

**Strongest reading.** Films annealed at 700–900 °C in ~0.2 Pa contain hcp metal and Mo oxide and lose the A15 reflections; some hcp forms by 500 °C (ED Fig. 3).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; ED Fig. 4
- **Would settle it:** Anneal in ultrahigh vacuum with quantitative composition of each phase.
- **Summary:** hcp dominates only at 700–900 °C, together with oxidation that removes Mo, so a pure thermal transition is not isolated.

### B-03: IB/IC and loss of zero resistance

**Claim (verbatim).** "the temperature at which the zero-resistance state disappears agrees well with the temperature at which the value of IB/IC becomes below 1" (p. 4, Fig. 3b)

**Internal evidence.** Zero resistance is lost somewhere between 150 and 500 °C (no device in between); IB/IC crosses 1 near 400 °C (0.95). Any property changing monotonically in that interval would "agree". B/C is a ratio of different reflections of an unresolved mixture; the paper says their phases cannot be identified. B fits A15 (210) with the measured a = 5.04 Å, which the paper does not consider.

**Alternatives.** Texture changes; a bcc Mo(Re) contribution near 40.5°.

**Strongest reading.** Both change somewhere below 500 °C.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Devices at 200, 300 and 400 °C and Rietveld phase fractions.
- **Summary:** Devices exist only at 150 and 500 °C, so the loss temperature is not located; peak C is not identified.

### B-04: Phase change causes the degradation

**Claim (verbatim).** "These XRD results demonstrate that the annealing-induced structural transformation of MoRe causes the degradation of the Josephson effect in GJJs." (p. 4; restated in Conclusions)

**Internal evidence.** Fig. 3b(i): IA/ID stays ≈ 25–37 through 600 °C and falls only at ≥ 700 °C. Fig. 2e(iii): zero resistance is already lost at 500 °C. Peak A is still strong in the 500 and 600 °C patterns, and ED Fig. 3 shows A15 columnar grains still present at 500 °C. The XRD therefore does not show the transformation at the temperature where the junction fails.

**Alternatives.** ED Fig. 3 shows some hcp next to SiO2 at 500 °C, which could matter at the edge; this is a film on SiO2, not the contact, and no annealed contact was imaged. Lower electrode Tc, oxidation, interface reaction with graphene or resist residue, and device variation are all open.

**Standard practice.** No control separating heating from phase change (P-3).

**Strongest reading.** Annealing to 500 °C or more removes the supercurrent, and annealing to 700 °C or more removes A15 from the film; the two are not shown to be the same event.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. 2e; ED Fig. 3
- **Would settle it:** Cross-section diffraction at the contact of the 500 °C device, plus Tc of films annealed at 200–600 °C.
- **Summary:** Supercurrent is gone at 500 °C while XRD peak A is still strong; IA/ID falls only at 700 °C.

### B-05: A15 is essential

**Claim (verbatim).** "using as-deposited MoRe electrodes predominantly composed of the A15 phase is essential for forming highly transparent graphene/MoRe contacts." (p. 4)

**Internal evidence.** Every working and failed device started from the same A15-containing deposition; no contact of MoRe without A15 was made and compared. **Literature.** MoRe edge contacts from other laboratories work [C-004]; their phase is not reported in the text read. **Strongest reading.** As-deposited films containing A15 gave working junctions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. 3a; C-004
- **Would settle it:** Junctions with a deposition that yields bcc MoRe, same stacks.
- **Summary:** No non-A15 as-deposited contact was tested, so necessity cannot be inferred.

### B-06: Columnar grain is A15

**Check.** Fig. 4c,d show the square motif expected for A15 along [100]; FFT in 4e. No simulated image or measured spacing with uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c-e
- **Summary:** The [100] projection and FFT have the A15 motif.

### B-07: As-deposited A15 and changes on annealing

**Check.** As written it holds. Note for B-08: the upper part of the as-deposited film is labelled hcp (Fig. 4b, ED Fig. 2) yet XRD shows no hcp peak D there, so XRD intensity ratios are a weak measure of phase fraction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; ED Figs. 3, 4
- **Summary:** Supported as written; the same images show the as-deposited film also has an upper hcp layer.

### B-08: A15 dominant

**Claim (verbatim).** "XRD and bulk STEM analyses establish the A15 phase as the dominant structure in the as-deposited MoRe films" (p. 5)

**Internal evidence.** In Fig. 4b the hcp layer is roughly the top third of the film. No refinement gives fractions. **Strongest reading.** The lower, larger part of the film is A15.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Rietveld phase fractions.
- **Summary:** A15 is present and prominent; no phase fraction is measured and a thick upper layer is hcp.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06
- Registry changes made in this phase: none
