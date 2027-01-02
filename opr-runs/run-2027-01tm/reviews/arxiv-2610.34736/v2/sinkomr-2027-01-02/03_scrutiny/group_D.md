# Phase 3: Group D, Tetragonal D022 magnetometry

### D-01: D022 loops unsaturated to 7 T

**Check.** Fig. 4 shows both loops still rising near 7 T. The signal (under 20 emu/cm3) is small against the sapphire background, whose subtraction is not described (P-14), so the high-field shape is only as good as that step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The plotted loops keep rising to the maximum field; the background subtraction behind them is not described.

### D-02: Non-saturation expected from tilted easy axis

**Check.** Calculation from Kurt et al.'s values (Ku = 0.91 MJ/m3, Ms = 73 kA/m) [C-005]: μ0 Hk = 2Ku/Ms = 25 T, well above 7 T. Anisotropy at 10 K and for this composition may differ, but the argument holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-005
- **Summary:** With D022 anisotropy the hard-axis field exceeds 7 T, so a tilted axis gives unsaturated loops.

### D-03: Easy axis 58.4 deg from the normal

**Claim (verbatim).** "the easy axis is therefore expected to be tilted 58.4◦ from the normal" (Sec. III D; Supplemental Note 1)

**Internal evidence.** The (112) normal is (1/a, 1/a, 2/c), so cos θ = (2/c)/√(2/a² + 4/c²), tan θ = c/(√2 a). With a = 3.78 Å, c = 7.22 Å: tan θ = 1.351, θ = 53.5 deg (53.7 deg with a/c = 0.52). Eq. (2) as printed, 1/√(1/2 + (a/c)²), equals 1.14 and is not a cosine. 58.4 deg is close to arccos(a/c) = 58.7 deg.

**Literature.** None needed.

**Alternatives.** None; this is geometry.

**Standard practice.** Recompute (P-3).

**Strongest reading.** The easy axis is tilted about 54 deg; the qualitative argument of D-02 is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplemental Note 1; recomputed
- **Would settle it:** Correct Eq. (2) and the value.
- **Summary:** The angle between the (112) normal and c for a/c = 0.52 is 53.5 deg, not 58.4 deg.

### D-04: Soft component from polycrystalline regions

**Claim (verbatim).** "We attribute this effect to polycrystalline regions in the film" (Sec. III D)

**Internal evidence.** The out-of-plane loop has a sharp low-field step. No film without polycrystalline regions, and no bare Ru/sapphire reference, is shown.

**Literature.** Garg et al. find coercivity falling with thickness in nanometre D022 films with perpendicular anisotropy; no crystallite-size explanation was found in the preprint [C-009]. [24] (1990) was not opened.

**Alternatives.** Substrate or holder contamination; a Mn-rich second phase; subtraction artefact [C-010].

**Standard practice.** Blank substrate measurement (P-5, P-14).

**Strongest reading.** The film has a small low-coercivity component of unassigned origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-009
- **Would settle it:** A blank Ru/sapphire run and a film with fewer polycrystalline regions.
- **Summary:** No measurement links the soft step to polycrystalline regions, and other sources of it are not excluded.

### D-05: Small D022 moment and coercivity from excess Mn

**Claim (verbatim).** "We attribute the measured smaller net magnetisation for both in-plane and out-of-plane magnetic field configurations compared to (001) textured thin films [9] and the smaller coercivity for the in-plane field (0.75 T compared to 2.25 T [9]) to excess manganese atoms" (Sec. III D)

**Internal evidence.** The 3.4 ratio is measured on an annealed D019 film, not the D022 film of Fig. 4. The comparison with (001) films is across different geometry (tilted axis) and unsaturated loops, so 'net magnetisation' at 7 T is not Ms.

**Literature.** Kurt et al. report Ms = 73 kA/m for (001) D022 films [C-005].

**Alternatives.** Tilted axis with unsaturated loops; polycrystalline regions; subtraction error.

**Standard practice.** A composition series (P-6).

**Strongest reading.** Excess Mn is one plausible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (annealed film only), Fig. 4; C-005
- **Would settle it:** EDX/RBS on the D022 film and films of two compositions.
- **Summary:** No composition series; the EDX is on the annealed film, and texture, disorder and polycrystallinity also lower moment and coercivity.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
