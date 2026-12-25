# Group D

### D-01: Simulation reproduces the experiment

**Claim (verbatim).** "we conducted micromagnetic simulations reproducing the experimental conditions" (Abstract, p.1)

**Internal evidence.** The model uses a uniform ideal sphere (R = 35 µm, 0.72 T) and a CPW ending 50 µm from the centre, while the devices end at 40 µm and 60 µm. Damping, Ms, cell size, domain and boundary treatment are deferred to the missing supplement.

**Literature.** MuMax3 is a documented and verified solver [C-002]; that does not fix the parameters used here.

**Alternatives.** Not applicable.

**Standard practice.** Cell size against exchange length, boundary damping and matched geometry would be stated (P-14, P-15).

**Strongest reading.** An idealized model close to, not identical with, the measured devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2, p.4; C-002
- **Would settle it:** Supplement with parameters, and runs with 40 µm and 60 µm antenna ends.
- **Summary:** Geometry differs from both devices and parameters are not given.

### D-02: Simulated waves loop at least twice

**Claim (verbatim).** "We distinguish successive packets of oscillations alternating in time between both regions 2 and 4 (respectively at ± 90◦ from region 1), region 3 (at 180◦ ), and region 1 (at 0◦ , where the perturbation is launched), which confirms that spin-waves loop around at least twice during 400 ns." (p.4)

**Internal evidence.** Fig. 4(a): packets alternate through regions 4 (46 ns), 3 (67 ns), 2 (95 ns), back to 1 (≈125 ns), and continue to 11/4 at ≈350 ns; second and third returns are weak but visible.

**Literature.** Solver is established [C-002].

**Alternatives.** Reflections from the simulation boundary could add packets; boundary handling is not stated, but the ordering and alternation fit circulation.

**Standard practice.** Boundary and damping settings should be stated (P-14).

**Strongest reading.** As written, within the model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** Ordered, alternating arrivals in the four regions show repeated passage in the model.

### D-03: Simulated and measured delays

**Check.** 46 ns against ≈42 ns at 80 µm, and 95 ns against ≈120 ns; the paper states the second is quicker.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Numbers match the figures, including the stated discrepancy.

### D-04: Alternating amplitude in the simulation

**Check.** Fig. 4(a): region 4 is larger at 1/4, region 2 at 3/4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 4(a).

### D-05: Packet spreads and distorts

**Check.** Fig. 4(a): later packets are broader and split.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 4(a).

### D-06: 976 MHz as the peak frequency

**Check.** 976 MHz lies among the strongest lobes of the region-3 spectrum and inside the measured band (Fig. 2b), but the largest lobe for regions 2 and 4 in Fig. 4(b) is near 1.007 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** State which region and criterion define f3.
- **Summary:** 976 MHz is in the band but is not the overall spectral maximum of Fig. 4(b).

### D-07: Wavelengths near the excitation region

**Check.** Fig. 4(c) shows broader fringes near the inner end of region 1 than farther out, compatible with the stated 30 and 10 µm; no line cut is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Qualitatively visible; values not independently measurable from the panel.

### D-08: Refraction and inward spiral

**Claim (verbatim).** "Upon refraction, the spin wave beam tends to orient about 110-120◦ inward from local magnetization, causing the spin-wave beam to spiral inward." (p.5)

**Internal evidence.** Asserted from the snapshot; no wavevector or energy-flow analysis in the main text. Supplement Sec. III and IV are cited for the dependence and are missing.

**Literature.** The paper cites [25, 42] for caustic beams; neither was opened, and no statement here rests on them.

**Alternatives.** Interference of several routes can give similar-looking patterns in a snapshot.

**Standard practice.** A windowed Fourier analysis or energy-flux map would be expected.

**Strongest reading.** The simulated pattern is complex and not a pure azimuthal wave.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); supplement not supplied
- **Would settle it:** Local wavevector and group-velocity maps from the simulation.
- **Summary:** The stated angles and spiral rest on analysis not shown.

### D-09: Feature feeding region 3 in the simulation

**Check.** In Fig. 4(c) the long-wavelength fronts right of region 3 are what reach that detection area.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The simulated region-3 signal and the feature coincide in space.

### D-10: Longer wavelength at larger height

**Check.** Fig. 4(c,d): the feature grows from about 30 to 42 µm while the field-maximum radius grows from about 57 to 77 µm (ratios 1.4 and 1.35, calculation). Two cases that also differ in frequency; the paper calls the correlation only plausible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Two simulated cases move together, as stated.

### D-11: Naive circular estimate is adequate

**Claim (verbatim).** "the range of frequencies and delay time extracted from such naive analysis are still in reasonable agreement with the realistic ones, suggesting the circular spin wave path is a relevant starting point" (p.5)

**Internal evidence.** Quarter turn: 42 ns estimate, 46 ns simulated, ≈42 ns measured. Three-quarter turn: 126 ns by the same scaling, 95 ns simulated, 120 ns measured. Half turn: 84 ns, 67 ns simulated, ≈140 ns measured. Frequencies are partly by construction, since kM is obtained from the measured frequency.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** No tolerance for 'reasonable' is given.

**Strongest reading.** The circular picture gives the right scale and matches the 90° measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d), 3(d), 4(a)
- **Would settle it:** A stated tolerance and the comparison for every arrival.
- **Summary:** Holds for the 90° arrivals, not for the 180° delay.

### D-12: Same feature identified with the measured 180° signal

**Claim (verbatim).** "we associate the 180◦ transmission signal (both simulated and measured) to this feature, as it matches quite well with the geometry of the corresponding detection area." (p.5 (the measured-signal half of the sentence; D-09 is the simulated half))

**Internal evidence.** The simulated half-turn packet arrives at ≈67 ns at z = 80 µm; the measured peak is ≈143 ns at 85 µm and ≈115 to 128 ns at 100 µm. No measured wavevector or spatial information exists.

**Literature.** Not applicable.

**Alternatives.** A different or longer route in the real device.

**Standard practice.** A match of delay and spectrum between simulation and the 180° data would be required (P-11, P-15).

**Strongest reading.** Not established for the measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(d), 4(a)
- **Would settle it:** Simulated S21 for the 180° geometry compared with the measured spectrum and delay.
- **Summary:** Simulated and measured half-turn delays differ by about a factor of 2.

## Group D summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-09
- Registry changes made in this phase: D-09 split into D-09 (simulated) and D-12 (measured); D-01 set to not headline, being a description of method and not a result the abstract rests on
