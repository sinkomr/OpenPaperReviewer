# Group B: Spectra, orientation and scan direction

### B-01: shape of the forward spectrum

**Check.** Fig. 1 shows a signal that starts slightly below zero and rises smoothly, flattening toward 7000 G (0.10 units per 1000 G between 6000 and 7000 G against 1.6 between 0 and 1000 G). The low-field feature is visible only as a small kink at this scale; Figs. 2 and 3 show it. The y axis has no labels.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 1-3 show a low-field feature and a smooth rise that flattens toward 7000 G.

### B-02: orientation independence

**Claim (verbatim).** "Rotating the macroscopic crystal through polar angles 0° ≤ θ ≤ 180° relative to the applied magnetic field B produces no measurable shift in resonance field, no variation in spectral amplitude, and no change in line shape within experimental noise." (Sec. III)

**Internal evidence.** No figure, table or number shows any spectrum at any second angle. The angle step, the number of angles, the rate and the noise level are not given. No resonance field is visible in any spectrum, so a "shift in resonance field" cannot be read from these data.

**Literature.** None cited.

**Alternatives.** A null result can also come from a signal that does not originate in the crystal (resonator, rod or magnet background), which would not turn with the goniometer.

**Standard practice.** An overlay or an angle series with the noise level (P-13, P-8).

**Strongest reading.** The paper reports that no change was seen; nothing lets a reader check it or bound its size.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III; Figs. 1-3
- **Would settle it:** Overlaid spectra at several angles, with an empty-rod spectrum.
- **Summary:** No data at any second orientation are shown, so invariance is asserted and not demonstrated.

### B-03: confinement to quasi-2D interfaces

**Claim (verbatim).** "demonstrates that the microwave-active spins reside within thin, quasi-2D Bi/Bi₂O₃ interfacial layers coating the stepped hopper terraces." (Sec. III)

**Internal evidence.** The only evidence is B-02.

**Literature.** None establishes the inference.

**Alternatives.** Orientation independence is what an isotropic bulk paramagnet, a polycrystalline sample, a powder of particles or a background from outside the sample would give. A thin magnetic film by itself has a large angle dependence; recovering invariance needs an isotropic set of facet normals. Stepped faces at right angles give three normal directions, which is not the same as an isotropic distribution; the paper does not measure the facet orientations.

**Standard practice.** An interface assignment needs a dependence on interface area or on the oxide: oxide removal or regrowth, crystals of different area, unoxidized Bi (P-6, P-7, P-9).

**Strongest reading.** If B-02 holds, the signal shows no net anisotropy. That says nothing about depth or dimensionality.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Sec. III
- **Would settle it:** Compare oxidized, oxide-stripped and vacuum-cleaved crystals of known area.
- **Summary:** Orientation independence does not localize spins at an interface or make them two-dimensional.

### B-04: nonhysteretic wing

**Claim (verbatim).** "a nonhysteretic broad FMR wing that overlaps identically on both scan directions" (Abstract)

**Internal evidence.** Fig. 1 is forward only. No backward trace above 700 G is shown anywhere. In Fig. 2 (0-700 G) the traces are close but not identical: from 200 to 700 G the backward trace is higher by 0.09-0.11 gridline units, about five times the point-to-point noise (0.02) and about 2 % of the 4.6-unit rise. In Fig. 3 the blue forward trace stays below the dotted backward one up to 100 G.

**Literature.** Not applicable.

**Alternatives.** The offset may be field lag or drift (A-03).

**Standard practice.** Both directions over the full range, with the difference plotted (P-11, P-13).

**Strongest reading.** Over 0-700 G the two directions agree to a few per cent of the rise, with a systematic offset; above 700 G nothing is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; Fig. 2
- **Would settle it:** Plot the forward minus backward difference over 0-7000 G.
- **Summary:** Only 0-700 G is compared, and there the traces show a systematic offset well above noise.

### B-05: dip absent on the backward scan

**Claim (verbatim).** "On the backward scan (700 G → 0), however, this sharp low-field dip is completely absent" (Sec. III)

**Internal evidence.** In Fig. 2 the backward trace falls monotonically to zero field while the forward one has a shallow minimum. In Fig. 3 the dotted backward trace has no dip while the three forward traces do. The sweep rate of Fig. 2 and the number of crystals and repeats are not stated.

**Literature.** Hysteretic low-field absorption is a known effect in magnetic materials [C-011].

**Alternatives.** An instrumental cause of the asymmetry is open (A-03); that bears on the origin, judged in C-09, not on what the traces show.

**Standard practice.** Repeated cycles (P-14).

**Strongest reading.** As written, for the traces shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 3
- **Summary:** Forward traces show a low-field minimum that the backward traces shown do not.

### B-06: characteristic dip field

**Claim (verbatim).** "a scan-direction-asymmetric LFMA drop emerging exclusively during the forward scan (0 → 7000 G) at a characteristic minimum field Bmin ≈ 10–15 G" (Abstract)

**Internal evidence.** Fig. 2, digitized, has its forward minimum near 21 ± 8 G. Fig. 3 has minima at 0.6, 3.6 and 11.6 G. Fig. 4 has B_min from 0.57 to 15 G, rising with rate (C-03); only the points at 50-70 G/s lie at 9.5 G or above.

**Literature.** Not applicable.

**Alternatives.** Not applicable to a readout.

**Standard practice.** Quote the field with its sweep rate (P-3, P-11).

**Strongest reading.** A forward-scan minimum whose position runs from about 0.6 G to about 15 G between 1 and 70 G/s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2-4
- **Would settle it:** State the rate for each quoted B_min.
- **Summary:** B_min has no single characteristic value: it spans 0.6-15 G with sweep rate.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
