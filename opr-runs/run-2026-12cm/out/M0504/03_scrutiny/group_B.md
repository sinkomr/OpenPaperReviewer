# Phase 3: Group B

### B-01: All laser-induced domains are the same

**Claim (verbatim).** "The observations indicate similar signals for the stochastically nucleated domains, suggesting that all studied laser-induced domains are the same." (p. 4)

**Internal evidence.** Fig. 2b has one deterministic domain, Fig. 2c one stochastic domain. Fig. 1d shows many more domains but at a single tilt, where a Néel/Bloch test by tilt is not possible. The number studied is not stated.

**Literature.** None needed.

**Alternatives.** Domains differing in wall type, e.g. hybrid segments in long walls, would not be seen in two examples.

**Standard practice.** Number of domains tilted and the fraction showing the Néel signature (P-9).

**Strongest reading.** The two domains shown both lack contrast at 0° and reverse contrast with tilt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, c
- **Would settle it:** Tilt series statistics over many domains of both kinds.
- **Summary:** One deterministic and one stochastic domain are shown in tilt series.

### B-02: Null at zero tilt and reversal with tilt

**Check.** Seen directly in Fig. 2b (−15/0/15°) and 2c (−25/0/25°). This is the established Fresnel signature of walls without a detectable Bloch component [C-006, C-007]. How small a Bloch component it excludes is judged under B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2b and 2c show no visible wall contrast at 0° and reversed contrast at opposite tilts.

### B-03: Simulation imaging conditions

**Claim (verbatim).** "Images were generated at a defocus value of −100 µm, corresponding to typical experimental Fresnel imaging conditions." (Methods, p. 7)

**Internal evidence.** Fig. 1d and p. 3 state that detecting the domains required −15 mm. The simulation also uses µ0Ms = 1 T and 3 nm against 1310 kA/m (1.65 T) and 2.55 nm of Co, and skyrmions about 100–200 nm across against experimental domains of 1–10 µm.

**Literature.** Not needed.

**Alternatives.** None: the two numbers are printed in the paper.

**Standard practice.** Simulations at the experimental defocus, size and material values (P-13).

**Strongest reading.** The simulations illustrate symmetry (which walls vanish at zero tilt); they do not represent the experiment's sensitivity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p. 7; Fig. 1d caption
- **Would settle it:** Re-run at −15 mm, experimental sizes, with noise added.
- **Summary:** Simulated defocus is −100 µm; the experiment used −15 mm, 150 times larger.

### B-04: Bloch contrast is stronger than Néel

**Claim (verbatim).** "The stronger Fresnel LTEM contrast of Bloch-type skyrmions arises from their in-plane magnetization configuration…" (p. 4)

**Internal evidence.** Fig. 2d shows it at −100 µm. Calculation of this review: a 1D straight wall, Fresnel propagation at 300 kV, 2.55 nm Co with Ms = 1310 kA/m, Δ = 8.6 nm. At −100 µm with no blur, Bloch/tilted-Néel peak contrast is 2.0 at 15° and 1.1 at 25°. At −15 mm it is 0.66 and 0.40, falling to 0.30 and 0.17 with 100 nm Gaussian blur (the blurred ratios are the same at −100 µm, so resolution, more than defocus itself, sets the ordering).

**Literature.** Pöllath et al. [C-007] treat the zero-tilt null of Néel skyrmions; they do not establish that Bloch contrast always exceeds tilted-Néel contrast.

**Alternatives.** The ordering depends on tilt, defocus and blur, not only on wall type.

**Standard practice.** State the Bloch contrast expected at the experimental settings against the noise (P-12).

**Strongest reading.** In thin films Bloch walls give contrast at zero tilt and Néel walls do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2d, Methods; C-007; calculation in this block
- **Would settle it:** Simulated zero-tilt Bloch contrast at experimental conditions compared with measured noise.
- **Summary:** True for the simulated settings; at −15 mm an estimate puts Bloch contrast below the tilted Néel contrast.

### B-05: Induction map matches Néel; Bloch absent or too faint

**Claim (verbatim).** "The simulated induction map of the Néel-type skyrmion clearly matches the experimentally optically written, randomly nucleated domain, indicating that Bloch-type contrasts are either absent or too faint to detect." (p. 4)

**Internal evidence.** Fig. 2f: the experimental map is from a single image of one domain, visibly noisy, with an interior signal; the match is by eye. The tilt used for the map is not stated. The stronger evidence is the zero-tilt null of Fig. 2c, which shows no visible wall contrast.

**Literature.** A tilted Néel-wall film gives contrast from the domains, not from the wall [C-006]; a tilted-image induction map therefore tests mainly the absence of a Bloch signal, not the wall's internal direction.

**Alternatives.** A hybrid wall with a partial Bloch component below the noise. Nothing quantifies the noise floor; the estimate under B-04 suggests Bloch contrast could be 3–6 times weaker than the tilted signal at 100 nm blur (speculative: depends on blur and partial coherence).

**Standard practice.** A quantitative comparison and a stated bound on the Bloch fraction (P-12, P-5).

**Strongest reading.** No Bloch-wall signature is visible at zero tilt in the domains shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2f; C-006
- **Would settle it:** Zero-tilt images averaged to high signal-to-noise, with a simulated bound on the Bloch angle.
- **Summary:** The data favour Néel-like walls, but the map is noisy and no upper limit on a Bloch component is given.

### B-06: Wall defects would be seen

**Claim (verbatim).** "defects in the DWs produce a significant signal and that a series of measurements at varying azimuthal angles can be used to map these defects." (p. 5)

**Internal evidence.** Fig. 3c uses 100 nm scale bars and two inserted Bloch lines separated by a long Bloch-like segment. Fig. 3b uses 1 µm bars for a domain about 10 µm across.

**Literature.** None needed.

**Alternatives.** Short Bloch lines (width of order Δ, ~10 nm) would be heavily blurred at −15 mm and could go unseen; speculative estimate, depending on coherence and noise.

**Standard practice.** Detection limit from simulation at experimental size, defocus and noise (P-13).

**Strongest reading.** Extended Bloch segments in a small skyrmion would be visible in an ideal image.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 3b, c; Methods p. 7
- **Would settle it:** Simulate the measured domain at −15 mm with noise and find the shortest detectable Bloch segment.
- **Summary:** The simulation shows Bloch-line contrast for a ~200 nm object, not for the ~10 µm domain measured.

### B-07: Same topology as a Néel skyrmion, defect-free

**Claim (verbatim).** "We conclude that a laser-induced deterministic magnetic domain has the same topology as a Néel-type skyrmion." (p. 5)

**Internal evidence.** Fig. 3b shows one domain at φ = 0, 60, 120° with no obvious localized spots on the wall. Contrast fades along part of the wall in each view, which azimuthal rotation is meant to cover. The paper says on p. 4 that the tilt series alone cannot decide the topology.

**Literature.** None needed.

**Alternatives.** Closely spaced Bloch-line pairs, or short hybrid segments, below resolution. A µm-scale closed domain is usually called a bubble domain; the name does not change the test.

**Standard practice.** Detection limit and more than one domain (P-6, P-9).

**Strongest reading.** The imaged domain shows no extended Bloch segments.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 3b
- **Would settle it:** As for B-06, plus several domains.
- **Summary:** No defect is visible in one domain at three azimuths; the sensitivity to short defects is not shown.

### B-08: LTEM does not give chirality here

**Check.** For Néel walls in perpendicular films the contrast on tilting arises from the projected domain magnetization [C-006], so the paper is right to use another method for chirality.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Tilted Fresnel contrast of Néel walls comes from the domains, so it does not fix the wall's rotation sense.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
