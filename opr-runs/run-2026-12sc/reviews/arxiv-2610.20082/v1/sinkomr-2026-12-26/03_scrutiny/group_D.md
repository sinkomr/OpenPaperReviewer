# Group D: comparison, interpretation and outlook

### D-01: measured responsivity ratio about 1

**Check.** 5.9/5.8 = 1.02. Ref. 8 gives ∼5.8 mrad/keV in phase [C-001]; its energy scale used a photomultiplier-calibrated source cross-checked with X-rays, a different route from photon statistics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratio follows from the two quoted responsivities, obtained with different calibrations.

### D-02: expected responsivity ratio 1.6

**Claim (verbatim).** See registry.

**Internal evidence.** With Δ_Al ≈ 182 µeV: η 0.45 × α 14.0 × S2 1.06 × Q 0.0544 × N0 1.18 × Δ² 3.65 = 1.56, so the arithmetic reproduces (Δ_Al is not in Table I). Three inputs are weak. (1) η = V_KID/V_Metal: for Calder17 it gives 240/580 = 0.41 (×0.57 pair-breaking = 0.24), while the measured efficiency is 7.4-9.4% [C-001], about three times lower. (2) The paper says the new device sits on Teflon supports (p. 3) but gives neither their contact area nor the substrate dimensions, so equal losses cannot be assumed. (3) Δ0 is model-dependent: with 77 µeV the ratio becomes 2.4. N0 = 1.46e10 is not derivable from what is printed (a thickness-weighted mean giving it would need W at half of Al's density of states).

**Literature.** The phonon study cited (ref. 40) simulates Teflon supports as well as Al as absorbers, and for one single-KID prototype finds about 60% of phonons absorbed in Teflon [C-004].

**Alternatives.** Not applicable (model).

**Standard practice.** Absorption by supports and area-dependent film absorption (P-17); matched operating conditions (P-18).

The paper says this η ratio carries the greatest uncertainty (p. 5) and that the collection efficiency is still to be measured (Conclusions), and no conclusion uses 1.6 itself, hence Minor.

**Strongest reading.** An order-of-magnitude estimate that the two devices should respond comparably, within a factor of a few.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 8, p. 5; C-001; C-004
- **Would settle it:** a phonon-collection estimate including supports and substrate for both devices, with uncertainties.
- **Summary:** Arithmetic reproduces, but the efficiency model misses supports and the gap is uncertain; 1.6 has factor-level uncertainty.

### D-03: discrepancy points to lower Si-W transmission

**Claim (verbatim).** See registry.

**Internal evidence.** The inference is the residual of D-02. A factor 1.6 is within the uncertainty of the inputs listed there; Δ0 alone moves the expected value between 1.6 and 2.4. All metal on this chip sits on 15 nm W (Table III), so under the paper's own model, where only active and passive metal compete, a lower transmission common to both does not change the share taken by the active part. It would matter if non-metal sinks such as the supports took a large share.

**Literature.** Ref. 40 finds that support and feedline absorption set the efficiency [C-004].

**Alternatives.** Different substrate or supports; the efficiency model; Δ0; quasiparticle losses and the short decay time; proximity-bilayer pair-breaking efficiency; the two calibrations. None is excluded.

**Standard practice.** Measure transmission or efficiency with a control.

The paper words this as "points to", says the transmission is not known (p. 5) and that the collection efficiency is still to be measured (Conclusions); no conclusion rests on it, hence Minor.

**Strongest reading.** Lower Si-W transmission is one possible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 5, Table III; C-004
- **Would settle it:** Al-only and W/Al devices on identical substrates and mounts, same calibration.
- **Summary:** The residual cannot single out Si-W transmission; in the paper's metal-only efficiency ratio a common factor cancels.

### D-04: 1.9 times smaller transmission gives 0.8

**Claim (verbatim).** See registry.

**Internal evidence.** 1.6/1.9 = 0.84. Normal-incidence longitudinal impedance matching with textbook values (Si Z ≈ 20, Al ≈ 17, W ≈ 100, in 1e6 kg m^-2 s^-1; recalled, not sourced) gives a ratio near 1.8, so 1.9 is plausible for bulk half-spaces. Applying it to η is not consistent with η = V_KID/V_Metal: W underlies both active and passive metal, so the factor cancels. It would enter only through competition with non-metal sinks, which the model omits; a division by 1.9 is then right only in the limit where those sinks dominate, in which the metal-volume ratio no longer applies. A 15 nm film is also not a half-space.

**Literature.** Ref. 41 is a seismology paper on bulk interfaces; not opened.

**Alternatives.** As D-03.

**Standard practice.** Include all sinks, then vary transmission.

The paper calls this a rough estimate (p. 5) and no conclusion rests on it, hence Minor.

**Strongest reading.** Bulk Si-W transmission is lower than Si-Al.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 5, Table III
- **Would settle it:** a phonon simulation with all absorbers for both devices.
- **Summary:** Dividing by 1.9 does not fit the paper's metal-only efficiency ratio, because W lies under active and passive metal alike.

### D-05: responsivity limited by low Q

**Check.** Eq. 2 is proportional to Q and Q = 8000 is far below 147k, so Q is one evident limit on static response; efficiency and time constants limit too (D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Low Q is an evident limit under the responsivity formula.

### D-06: factor of up to 20 with Calder17-like Q

**Claim (verbatim).** See registry.

**Internal evidence.** Static scaling: measured ratio 1.02 × 147/8 = 19. But Eq. 2 is a static response. Ring time at Q = 147k and 715 MHz is 147000/(π × 715e6) = 65 µs, longer than the 50 µs pulse decay (Fig. 3). For an exponential decay τd filtered by ring time τr the peak fraction is r^(r/(1-r)), r = τr/τd: 0.82 now (r = 0.071), 0.32 at r = 1.3. The peak gain then falls to about 19 × 0.32/0.82 = 7 (instantaneous rise, decay unchanged; a 6 µs rise changes this somewhat). Also Calder17's Q needs Qc raised from 11k to about 156k and Qi far above 31.7k. "Mostly due to the α and ∆0 contributions" describes the gain over Calder17, not over this device.

"Up to" allows a smaller gain, but the sentence names Q as the only limit, and the responsivity it scales was measured on pulses.

**Literature.** Calder17 noted that SNR did not scale linearly with Q [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Include resonator and quasiparticle time constants (P-18).

**Strongest reading.** Slow-signal responsivity would rise in proportion to Q if nothing else changed; peak pulse response would rise by much less, about 7 times on the review's estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2, 8, Fig. 3; C-001
- **Would settle it:** a pulse-response model with ring time, or measurement of a higher-Q device.
- **Summary:** Static scaling gives about 19, but a 65 µs ring time against 50 µs decay cuts peak gain to about 7.

### D-07: low Qi possibly from sputtering

**Check.** No comparison isolates deposition method; magnetic field, interface, two-level and readout-power effects are not addressed. The paper says "possibly".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** evaporated and sputtered Al resonators of the same layout.
- **Summary:** A tentative cause with no test.

### D-08: strong potential for highly responsive KIDs

**Claim (verbatim).** See registry.

**Internal evidence.** The present device matches the Al comparison in responsivity (5.9 vs 5.8 mrad/keV) and has 1.7 times its noise (1.02 vs 0.61 mrad), so its energy noise is higher. The potential rests on the projection of D-06.

**Literature.** Lowering Tc by proximity is an established route [C-003].

**Alternatives.** Thin or disordered Al may offer similar α without W [C-002].

**Standard practice.** State resolution beside responsivity (P-9).

**Strongest reading.** A lower-gap bilayer is a route worth testing; the present data show no gain over Al.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Table I; C-001; C-002
- **Would settle it:** a higher-Q W/Al device with better energy resolution than an Al control.
- **Summary:** A reasonable prospect, but this device matches Al in responsivity with higher noise.

## Group D summary
- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
