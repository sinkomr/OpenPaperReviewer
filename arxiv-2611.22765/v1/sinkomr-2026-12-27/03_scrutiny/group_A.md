# Scrutiny, group A: Method and thermal calibration

### A-01: Seeding and tracking method

**Claim (verbatim).** "Here we introduce an experimental method to trap and monitor hundreds of inclusions in ice under controlled temperature gradients." (Abstract; p. 1, Fig. 1)

**Internal evidence.** Fig. 1A shows many fluorescent inclusions in one field; Fig. 2a (169 points) and Fig. 6 (625 points across four salts) are bin averages of tracked trajectories with small standard errors. The abstract's "hundreds" rests on the text (p. 1, "hundreds of trajectories"); trajectory counts per experiment are not given, and the movie was not available.

**Literature.** Ref. [20] (read as arXiv:1712.08510) describes the Peltier translation stage, built for thin cover-glass cells [C-003].

**Alternatives.** Dye-bright spots that are not liquid brine would not migrate up the gradient in the systematic way seen.

**Standard practice.** Tracking parameters and exclusion rules (merging, pinned or elongated films) are not stated (P-8); this affects reproducibility, not the claim.

**Strongest reading.** The protocol traps many inclusions and measures their velocities.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Figs. 2a and 6
- **Summary:** Fig. 1 and several hundred binned data points from tracked trajectories show that the protocol seeds and follows many inclusions.

### A-02: Range of conditions

**Claim (verbatim).** "Using four solutes, three imposed gradients and two order of magnitude in initial concentration, we quantify migration dynamics over a broad range of conditions." (Abstract)

**Internal evidence.** Four salts (Fig. 6) and three gradients (Fig. 2) are shown. Methods 1.1 says solutions were prepared at 1e-1, 1e-2 or 1e-3 M, but the only concentration comparison, NaCl in Fig. 2 and p. 2, uses 1e-2 and 1e-3 M. No figure or table identifies 1e-1 M data, and concentrations for KCl, CaCl2 and MgSO4 are not stated. The six NaCl series of Fig. 2a, fitted as Methods 7 describes, reproduce 241 ± 8 µm²/s to within 1%, and the 169 points of Fig. 6b coincide with the 169 of Fig. 2a, so the NaCl value contains no 1e-1 M experiment.

**Literature.** None needed.

**Alternatives.** 1e-1 M data may sit unlabelled inside the Fig. 6 panels of other salts.

**Standard practice.** A table of experiments by salt, concentration and gradient (P-14, P-18).

**Strongest reading.** Four salts, three gradients, and at least one decade in concentration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. Methods 1.1; p. 2; Fig. 2 caption
- **Would settle it:** A table listing every experiment with salt, c0, G0 and number of trajectories.
- **Summary:** Four salts and three gradients are shown; the only concentration comparison shown spans one decade (NaCl, 1e-2 and 1e-3 M).

### A-03: Temperature gradient in the ice

**Claim (verbatim).** "we obtain xc = −1.57 mm and a temperature gradient Gi = 0.63 G0 ." (Methods 2.1, Eq. (2), p. 7)

**Internal evidence.** Eq. (2) follows correctly from flux continuity through ice and water alone (λi = 2.2, λl = 0.6 W/m/K). The sample is a 100 µm layer between two glass slides (Methods 1.1, Fig. 4) whose thickness is not given.

**Literature.** For translation gradient stages, Chasnitsky et al. write the effective conductivity on each side as η k(ice or water) + (1−η) k(glass), with fitted η = 0.35 for a 100 µm capillary [C-002]. The stage paper [20] used 0.13–0.16 mm cover slips [C-003].

**Estimate** (reviewer; glass λ ≈ 1 W/m/K assumed from general knowledge; 1D, walls and sample in parallel). Conductance per width, ice side / water side, in 1e-4 W/K: two 0.15 mm slips: 3+2.2 = 5.2 / 3+0.6 = 3.6, so Gi/G0 = (5.2+3.6)/(2×5.2) = 0.85. Two 1 mm slides: 22.2 / 20.6, Gi/G0 = 0.96. Against 0.63 this raises every T0−T by 1.3–1.5×. The product v_b(T0−T)/Gi equals v_b×(distance to front) and does not change, but the inclusion sits in the composite field, so A_λ would also move towards 1.

**Alternatives.** Thin or poorly contacting walls, or vertical heat flow near the Peltiers, could move the true value.

**Standard practice.** Measure the profile (thermocouples, a temperature-sensitive dye) or the front position: the model predicts the front 0.43 mm from the warm module, not mid-gap (P-5, P-22).

**Strongest reading.** Gi lies between about 0.63 G0 and G0; which value applies is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods 2.1, Fig. 4; C-002
- **Would settle it:** An in-cell temperature measurement, or the measured front position between the Peltiers with the slide thickness.
- **Summary:** The model omits heat conduction through the glass slides, which surround a 100 µm sample; no temperature measurement in the cell is reported.

### A-04: Latent-heat term

**Claim (verbatim).** "In our experimental setup, the ratio of both terms Aλ Gi /Bλ ρi L vb > 102 is such that we neglect the second term" (Methods 2.2, p. 7)

**Internal evidence.** Recomputed with the paper's constants (A = 1.571, B = 1/2.8, ρ = 920, L = 3e5). G0 = 15 K/mm, v = 3.8 µm/s: A Gi = 1.50e4 K/m; B ρ L v = 375 K/m; ratio 40. G0 = 35 K/mm, v = 7.4 µm/s: 3.50e4 / 729 = 48. The ratio exceeds 100 only for velocities below roughly 1.5–3 µm/s.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Recompute (P-15).

**Strongest reading.** The latent-heat term is at most a 2–3% correction and may be neglected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods 2.2, Eq. (3); Fig. 2a
- **Would settle it:** Stating the ratio at the highest velocity.
- **Summary:** With the paper's own constants and velocities the ratio is about 40–50 near the front, not above 100; the correction stays about 2%.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03, A-04
- Registry changes made in this phase: none
