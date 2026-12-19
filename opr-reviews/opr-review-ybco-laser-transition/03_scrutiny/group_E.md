# Group E: Thickness and magnetic field

Re-read: p. 7–9, Fig. 3 (zoomed at 300 dpi), Fig. 4, Fig. 1(f,g).

### E-01: 15 nm film values

**Check.** Fig. 3(c) gives onset ≈81.7 (0), ≈82.1 (27.7), ≈75.9 (155.9), ≈76.4 (172.9), ≈79.1 (241.8), ≈75.5 (417.6) and ≈69.0 K (833 mW cm-2), as the text says. The "second peak" is a single point (241.8) about 3 K above its neighbours, with no point between 172.9 and 241.8. Note that the "enhanced" 82.1 K equals the dark onset given for the 15 nm film in Fig. 1(g) (82.10 K), while the zero-power onset here is 81.7 K; and this film's Rn (≈37.5 Ω) differs from the 15 nm film of Fig. 1(f,g) (≈150–180 Ω near 90–100 K) (Q-4). Reproducibility is weighed under F-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Similar evolution, smaller suppression in 15 nm

**Check.** At 155.9 mW cm-2 the onset drops ≈5.8 K in the 15 nm film and ≈12 K in the 300 nm film (Figs. 2g, 3c); both show a dip and a partial recovery. The comparison holds as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Thickness comparison confirms intrinsic, not substrate, origin

**Claim (verbatim).** "a behavior consistent across both film thicknesses, though the 15 nm film shows a less pronounced superconducting suppression, confirming the intrinsic nature of this dynamics (rather than substrate-induced effects, as discussed earlier)." (p. 9)

**Internal evidence.** Both films are on MgO(001) (p. 3) and were measured in the same setup. Comparing two thicknesses on the same substrate does not vary the substrate, so it cannot separate film from substrate (or holder) contributions. The paper's own penetration depth (70–80 nm, p. 9) implies that a 15 nm film absorbs a much smaller fraction of the light than a 300 nm film (about 1 − e^(−15/75) ≈ 18 % against nearly all of it, neglecting reflection; `07_verification.md`, Section 2). Less absorbed power means less heating, so "less pronounced suppression" in the thinner film is what a thermal explanation predicts. For the 15 nm film the increase of Rn(90 K) divided by the decrease of the onset is ≈0.25–0.35 Ω/K at every power from 138.9 to 833 mW cm-2, including the dip (≈0.29) and the recovery (≈0.35) (Figs. 3c,d); at 87.9 mW cm-2 it is ≈0.45 Ω/K, where the Tc change is only ≈1 K and read-off error dominates, close to this film's normal-state slope just above Tc (≈0.25–0.3 Ω/K between 90 and 100 K, Fig. 3b). A single sample-temperature offset at each power therefore reproduces both Tc and Rn of this film, including its non-monotonic part.

**Literature.** None cited for this inference. The bolometric response of films held in their transition is standard (Richards 1994, [C-008], record only, unverified).

**Alternatives.** (1) Heating of the film (or of the substrate and holder by transmitted light) through absorbed power that scales with thickness; (2) a substrate-mediated effect common to both films. Neither is tested: there is no bare-substrate, heater-equivalent or sample-thermometer control (P-4, P-13, P-23, P-29).

**Standard practice.** An estimate of absorbed power and temperature rise per film; a control in which the same power is delivered as heat in the dark; a film on a different substrate (P-23, P-29, P-30).

**Strongest reading.** Two films of different thickness on the same substrate both show a non-monotonic Tc(P), with a smaller dip in the thinner film. This says nothing about intrinsic vs substrate origin, and the size difference fits the difference in absorbed power.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 3, p. 9; Fig. 3(b–d); Fig. 2(g)
- **Would settle it:** The same power series on a film on a different substrate, plus a dark heater-equivalent run showing the Tc and Rn shifts that a pure temperature offset produces.

### E-04: 9 T broadens the 300 nm transition; two dR/dT bumps

**Check.** Fig. 4(a) under 172.9 mW cm-2: at 0 T a sharp transition near 78–82 K with one dR/dT peak; at 9 T a transition spread over ~60–85 K, with a dR/dT peak near 66 K and a second, weaker shoulder near 73 K. The observation holds as described. The field orientation is not stated (P-10).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: 15 nm film: Rn unchanged by 9 T "relative to the dark condition"; one bump

**Claim (verbatim).** "the application of a 9 T magnetic field does not alter the normal-state resistance relative to the dark condition. The dR/dT curves exhibit only one bump-like feature, regardless of the magnetic field." (p. 8–9)

**Internal evidence.** Fig. 4(b) shows 0 T and 9 T curves, both under illumination, merging above ≈80 K, and one dR/dT peak at each field. No dark curve is shown in Fig. 4, so "relative to the dark condition" has nothing to compare with; read as "relative to zero field", it holds.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Dark curves at 0 and 9 T alongside the illuminated ones (P-10).

**Strongest reading.** Under illumination, 9 T leaves the 15 nm film's normal-state resistance unchanged relative to 0 T and broadens the transition with a single dR/dT peak.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** The dark 0 T and 9 T R–T curves of the same film.

### E-06: 532 nm penetration depth 70–80 nm

**Claim (verbatim).** "The penetration depth of the 532 nm laser in YBCO has been reported to be 70–80 nm21. Consequently, the 15 nm YBCO film is fully penetrated by the laser, whereas only approximately one-fourth of the 300 nm YBCO film is penetrated." (p. 9)

**Internal evidence.** The arithmetic (75/300 ≈ 1/4) follows. "Fully" and "one-fourth" treat an exponential decay as a sharp boundary.

**Literature.** The value could not be checked: ref. [21]'s abstract (Raman of laser-written patterns) gives no penetration depth, and the full text was not reachable [C-003].

**Alternatives.** Not applicable.

**Standard practice.** An optical-constant source for YBCO at 532 nm and the oxygen content concerned.

**Strongest reading.** If the cited value is right, the 300 nm film absorbs most of the light in its top ~100 nm.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** The page of ref. [21] giving the value, or measured reflectance and transmittance of the films at 532 nm.

### E-07: Two humps = irradiated layer + intrinsic film, enhanced by vortex–antivortex pairs

**Claim (verbatim).** "the appearance of two humps in the 300 nm YBCO film likely arises from contributions from both the intrinsic superconducting film and the region within the laser penetration depth, with the magnetic field further enhancing photon-induced vortex–antivortex pairs22,23" (p. 9)

**Internal evidence.** No dark 9 T curve is shown, so whether the second feature exists without light is unknown. The field orientation is not stated. The 300 nm film contains a-axis grains (Fig. 1e, Fig. S3): with the field along c, c-axis grains have the lower upper critical field and a-axis grains the higher, which can give a two-step transition in field without light. Heat deposited in the top ~75 nm spreads through 300 nm of YBCO in far less than a measurement time, so a steady temperature difference across the thickness is not evident; the paper gives no estimate. Only one power (172.9 mW cm-2) and one field were used.

**Literature.** Ref. [22] proposes single-photon vortex–antivortex pair creation in two-dimensional films at zero field; its abstract does not address thick films or enhancement by an applied field [C-004]. Ref. [23]'s abstract states its aim but not its result [C-005].

**Alternatives.** Grain-orientation (anisotropy) inhomogeneity; thickness inhomogeneity in oxygen content; field-dependent flux-flow broadening. None tested.

**Standard practice.** Dark vs illuminated R–T at the same field, several fields and both orientations, and several powers (P-10, P-26).

**Strongest reading.** Under illumination at 9 T, the 300 nm film shows a two-feature dR/dT and the 15 nm film one; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 1(e), Fig. 4(a), p. 9; C-004
- **Would settle it:** Dark R–T at 9 T (H ∥ c and H ⊥ c) of the same 300 nm film, compared with the illuminated curve.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03 (F-03), E-07 (F-05)
- Registry changes made in this phase: E-07 marked not headline (see `00_extraction.md`, section 8)
