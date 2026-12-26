# Phase 3: Group D, Loss mechanism

### D-01: Loss is transmission into helium

**Claim (verbatim).** "efficient transmission of athermal phonons into the superfluid is the only credible loss mechanism" (IV B, p. 4)

**Internal evidence.** The signal drops and the pulse shortens on filling, while the impulse response barely changes. A new sink at the surfaces explains all three.

**Estimate.** In the paper's own random-bounce picture, collection probability per bounce is 0.015 × 0.34 = 0.51 %. Reproducing a 117-fold suppression needs a helium loss per bounce of about 116 × 0.51 % ≈ 60 %, if the other dry-state losses happen after absorption in the metal. That is large but in line with 'anomalous' transmission on conventionally prepared surfaces [C-012][C-002][C-016].

**Alternatives.** Quasiparticle transport in Al: excluded only via thesis [31], not opened. TES change: excluded by the impulse response. A change confined to quasiparticles in the Al would not by itself be expected to shorten a collection time of hundreds of microseconds set by phonon lifetime (judgement), so C-04 counts against it independently of [31]. Inelastic down-conversion at the helium-covered surface below the Al gap would also remove signal; it is a surface loss caused by helium, but the energy need not all enter the liquid. Photon delivery: see C-02.

**Strongest reading.** Helium in contact with the surfaces removes most athermal phonon energy, most plausibly by transmission into it. No measurement of the energy in the helium is made.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5; IV B; C-012; C-002
- **Summary:** Signal, timing and impulse response together point to a surface sink due to helium.

### D-02: Quasiparticle diffusion unaffected

**Claim (verbatim).** "superfluid has been demonstrated not to perturb quasiparticle diffusion in aluminum films [31]" (IV B, p. 4)

The source is a PhD thesis without identifier; it was not opened in this run [C-017].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: IV B; C-017
- **Would settle it:** The thesis measurement, or a published version of it.
- **Summary:** The thesis was not accessed.

### D-03: Pulse shape and early collection

**Claim (verbatim).** "the faster energy arrival to the tungsten TES when wet are consistent with preferential collection of phonons that take a near straight-line path to an aluminum film" (IV B, p. 4)

A shorter phonon lifetime favours early arrivals, so the statement of consistency holds. It is not a test: the wet current pulses still have 264-302 µs fall components, long compared with ballistic transit times, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; III B
- **Summary:** Consistent with a shortened phonon lifetime; the slow tail is unexplained.

### D-04: Losses exceed the standard estimate

**Claim (verbatim).** "the observed signal losses are too large to be explained by standard phonon-roton transmission as described in [32]" (IV B, p. 4)

Acoustic-mismatch transmission from a solid into liquid helium is very small [C-013]; [32] treats that theory and states no 1 % figure [C-007]. A 1 % input is therefore generous to the standard picture, and the observed loss needs far more (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: IV B; C-007; C-013
- **Summary:** Even a generous 1 % input falls far short.

### D-05: Toy-model bound

**Claim (verbatim).** "Our estimate of a 3× reduction in collection efficiency due to helium is therefore a worstcase scenario, and in substantial tension with our observations." (IV B, p. 5)

Recomputed: 0.34 × 1.5 % = 0.51 % collection and about 1.0 % escape per bounce give 0.51/1.51 = 34 %, a factor 3. Adding other per-bounce losses moves wet/dry closer to 1. The model uses 1.5 % coverage as the hit probability, ignoring the bare back face; with about 0.6 % the factor becomes about 6, still far from 117. The Si/Al input agrees with 0.3-0.55 in [33] [C-005]. Summing the reflections with the stated inputs gives 34 % pair breaking, 0.27 % escape and 66 % return per incidence, as quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: IV B; C-005
- **Summary:** The arithmetic reproduces and the conclusion survives the coverage choice.

### D-06: Transmission well above 1 % if ballistic

**Claim (verbatim).** "If the loss indeed occurs from ballistic phonons, our results suggest that phonons with energies below 5 meV, including a substantial population greater than 1.49 meV [36], have transmission probabilities significantly greater than 1%." (IV B, p. 5)

The conditional follows: if the loss is by ballistic phonons and 1 % gives only a factor 3, the probability must be far higher. That the phonons extend above 1.49 meV rests on down-conversion physics [C-011], not on [36] (see D-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: IV B; C-011
- **Summary:** The conditional inference follows from the toy model.

### D-07: Loss mainly above 1.49 meV

**Claim (verbatim).** "we expect the loss to manifest primarily through phonons with energies greater than 1.49 meV" (IV B, p. 5)

Stated as an expectation. 3.06 eV photons produce high-frequency phonons that down-convert quasidiffusively [C-011]; anharmonic decay slows steeply as frequency falls, so phonons above a few hundred GHz are plausibly present when they first reach the surfaces. The measurement does not resolve energy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: IV B; C-011
- **Summary:** A reasonable expectation, worded as one.

### D-08: Source for the phonon population

**Claim (verbatim).** "including a substantial population greater than 1.49 meV [36]" (IV B, p. 5)

[36] is inelastic neutron scattering on silicon powder measuring the thermal phonon density of states from 100 to 1500 K [C-006]. It does not give the non-equilibrium population after a photon absorption at millikelvin temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** A down-conversion calculation or a source for the post-absorption spectrum.
- **Summary:** [36] measures the density of states, not the athermal population.

## Group D summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
