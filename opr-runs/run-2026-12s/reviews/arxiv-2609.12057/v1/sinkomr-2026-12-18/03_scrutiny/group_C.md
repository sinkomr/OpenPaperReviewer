# Group C: Nature of the order: density, metallicity, nesting, transitions

### C-01: Crystal density about ten times lower than the hole density

**Claim (verbatim).** "the crystal density is approximately an order of magnitude lower than the gate-induced hole density" (p. 6)

**Internal evidence.** Fig. 2i, read at 400 dpi (nCrystal ±0.003, n ±0.02, units 10¹² cm⁻²):

| n | −1.1 | −1.0 | −0.9 | −0.8 | −0.7 | −0.6 | −0.55 | −0.5 | −0.45 |
|---|---|---|---|---|---|---|---|---|---|
| nCrystal | 0.100 | 0.095 | 0.093 | 0.080 | 0.063 | 0.055 | 0.033–0.047 | 0.026 | 0.015 |
| nCrystal/|n| | 0.09 | 0.095 | 0.10 | 0.10 | 0.09 | 0.09 | 0.06–0.085 | 0.05 | 0.03 |

(calculation). The ratio is 0.09–0.10 over |n| = 0.6–1.1 and falls to 0.03–0.05 near the honeycomb end. The plotted quantity is the unit-cell density; the honeycomb cell has two sites, so the site density is twice it (ratio about 0.2 for |n| = 0.6–0.85), and the wording "crystal-site densities … an order of magnitude lower" (p. 3) applies fully only to the oblique phase. The density calibration (d, ε, n0) is not given, so the absolute ratio carries an uncertainty of order 10–20 % (assumption: the Fig. 1f axis slope is accurate to 10 %); an order-of-magnitude statement is robust to it.

**Literature.** Not applicable beyond Group F.

**Alternatives.** The ratio could be set by the way n is counted (all holes against holes of one flavor); this changes factors of 2–4 and keeps "much lower".

**Standard practice.** Error bars on nCrystal and n are absent (P-3, P-23).

**Strongest reading.** nCrystal is about 0.1 |n| over most of the range, and 0.03–0.05 |n| near the end of the honeycomb range; for the honeycomb phase the site density is about 0.2 |n|.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i, p. 3, p. 6, Methods p. 16
- **Summary:** nCrystal/|n| ≈ 0.1 in most of the range; honeycomb site density ≈ 0.2 |n|.

### C-02: Inconsistent with a one-carrier-per-cell Wigner crystal

**Claim (verbatim).** "inconsistent with a conventional Wigner crystal containing one doped carrier per primitive unit cell" (p. 6)

**Check.** With about ten carriers per cell (C-01) a crystal with one doped carrier per cell is excluded for any reasonable density calibration. The claim is narrow and follows from Fig. 2i.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2i
- **Summary:** a factor of 10 in density excludes one carrier per cell.

### C-03: Angles of 80–85° and about 60°

**Claim (verbatim).** "It remains near 80-85° throughout the oblique phase before jumping to approximately 60° upon entering the honeycomb phase." (p. 6)

**Internal evidence.** Fig. 2j (400 dpi, ±1.5°): oblique points range from 73° (−3.1 V) to 86°, with most near 80–85°; honeycomb points from 60° to 72° (up to 71° at −1.7 V at 1.6 K, 69° at −1.5 V), clustering at 61–66° only between −2.5 and −2.0 V. The jump from ≈ 83° to ≈ 63° is real; "near 80–85°" and "≈ 60°" are narrower than the plotted scatter (73–86°, 60–72°).

**Standard practice.** No error bars on θ (P-23).

**Strongest reading.** θ jumps by about 20° at the transition; the oblique values span 73–86° and the honeycomb values 60–72°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j
- **Would settle it:** θ with uncertainty from the peak-fit.
- **Summary:** the jump is real; the quoted ranges are narrower than the data.

### C-04: nCrystal continuous across the transition

**Check.** Fig. 2i is smooth across the yellow line within about ±0.005 (0.09 at −0.85 on both sides). Supported as an observation. The cell is a single site in the oblique phase and two sites in the honeycomb, so carriers per site halve if the carriers per cell are fixed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the curve is continuous across the boundary.

### C-05: Electron crystal favored over a charge-density wave

**Claim (verbatim).** "This behavior suggests that a well-defined population of carriers crystallizes and reorganizes between oblique and honeycomb configurations, favoring an electron crystal interpretation over a conventional charge-density-wave interpretation." (p. 6)

**Internal evidence.** The argument is continuity of nCrystal across a symmetry change (Fig. 2i, j). From C-01 nCrystal ≈ 0.1 |n| over most of the range, i.e. the crystal wavevector scales as |n|^1/2, the same scaling as kF. A Fermi-surface-derived modulation also follows |n|^1/2, so continuity of nCrystal with n does not separate the two pictures; neither does the symmetry change (a change of nesting vector across a Lifshitz-type transition would also change the lattice). The ratio is not constant over the whole range (it falls to 0.03–0.05 for |n| < 0.55, C-01); neither picture predicts that without the Fermi surface, and the paper does not claim a constant ratio. A localized-carrier crystal would be distinguished by a charge per site, a compressibility or a dependence on a quantity other than n, none of which is measured.

**Literature.** Whether the period follows the Fermi surface is the natural test between a density wave and a localized-carrier crystal (the reviewer's own reasoning: Grüner, C-011, abstract only, describes CDWs as an electron–phonon ground state of anisotropic band structures and does not address this test); the paper does not cite it.

**Alternatives.** A strong-coupling or interaction-driven density wave of the itinerant carriers with a wavevector tied to the annular Fermi surface; a nematic/stripe order of the kind reported in transport (C-002, C-007).

**Standard practice.** The tier-3 distinction needs a measurement that differs between the two (P-8, P-12).

**Strongest reading.** The data show a gate-tunable translation-symmetry-breaking order with period tied to carrier density; they do not show that localized carriers form it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2i, j; calculation in C-01
- **Would settle it:** the dependence of the period on field-tuned Fermi-surface size at fixed density, or a measurement of charge per site or compressibility.
- **Summary:** continuity and n-scaling are equally expected for a Fermi-surface-tied density wave.

### C-06: First order within the oblique phase

**Claim (verbatim).** "The abrupt reorientation, together with its gate-voltage hysteresis, indicates a first-order transition between two orientationally distinct oblique states." (p. 6)

**Internal evidence.** B-04 and B-09: a jump of about 20° and a sweep-direction difference at one gate voltage. This is consistent with first order but rests on one hysteretic point (sweep rate, repeat and tip-drift controls not stated).

**Alternatives.** Domain pinning; a continuous crossover with sweep-dependent domain selection.

**Strongest reading.** The reorientation is abrupt and shows history dependence at one gate voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2k inset; ED6
- **Would settle it:** a hysteresis loop at several gate voltages with the sweep rate stated, repeated.
- **Summary:** consistent with first order; hysteresis is shown at one voltage.

### C-07: Honeycomb to oblique through a first-order quantum transition

**Claim (verbatim).** "we observe electronic lattice patterns that evolve from a honeycomb structure to an oblique structure through a first-order quantum phase transition with increasing hole density" (abstract)

**Internal evidence.** (i) The lattice symmetry changes abruptly (Fig. 2j); (ii) oblique and honeycomb regions coexist in space with a sharp boundary at VG = −2.57 V (Fig. 2l, ED5); (iii) the critical density is temperature independent (Fig. 3k). The two lattices have no group–subgroup relation (a one-site oblique cell and a triangular two-site cell), so a continuous transition between them is not expected; that supports first order independently of the data. No hysteresis in the position of this transition is shown (the yellow line is the same in both sweeps, ED6). Coexistence in a sample with disorder can also arise from a smooth crossover.

**Literature.** Not needed.

**Alternatives.** A broadened continuous crossover between two orders; the coexistence evidence is one image plus ED5.

**Standard practice.** Coexistence at several gate voltages or hysteresis would be stronger (P-20). "Quantum" is used for a transition at T ≥ 0.3 K with a T-independent boundary; this is loose wording and not tested at T → 0.

**Strongest reading.** The transition has real-space coexistence and a symmetry change that favors first order; "quantum" means the density-driven nature at low temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j, l; Fig. 3k; ED5; ED6
- **Summary:** coexistence and the symmetry change support first order; "quantum" is loose.

### C-08: Not a nesting charge-density wave

**Claim (verbatim).** "the gate-dependent crystal orientation, unconventional crystal symmetries, large modulation amplitude, and mismatch between the crystal and QPI wavevectors are inconsistent with a conventional weak-coupling charge-density wave driven by Fermi-surface nesting" (p. 7)

**Internal evidence.** Of the four items, only the last is a quantitative test. A gate-dependent orientation, unusual symmetries and large amplitude are also compatible with a CDW whose wavevector is a Fermi-surface-derived vector. The mismatch is shown for the dominant QPI ring (B-06), which is the 2kF-type vector; the paper does not compare the crystal vector with the small vector between the inner and outer Fermi surfaces of the Mexican-hat annulus (width kout − kin), nor with inter-flavor or inter-layer vectors. In the crystal range the QPI is faint (ED7), the Fermi level lies in a band the tip sees weakly (ED3), and the QPI at VG = −1 V is outside the crystal range. Nesting here is also not "weak coupling" in a strongly flat-band system, so the tested alternative is narrow.

**Literature.** Grüner (C-011, abstract only) is the general review of charge-density waves; the paper does not cite it. Ref. 9 (C-006) predicts a crystal wavevector set by a compromise between the density and the Mexican-hat scale k0, i.e. Fermi-surface-related scales, which shows that Fermi-surface scales cannot be dismissed.

**Alternatives.** Interaction-driven density wave with wavevector kout − kin or inter-flavor.

**Strongest reading.** A simple 2kF nesting vector from the dominant QPI ring is excluded; other Fermi-surface vectors are not tested.

**Phase 7 re-rating (Major to Minor).** The claim as written excludes a "conventional weak-coupling charge-density wave driven by Fermi-surface nesting" (p. 7). The authors' reply from the paper: the crystal vectors are 2–3 times smaller than the dominant QPI vector (Fig. 1d, ED7), and a modulation of more than a factor of two in dI/dV (ED4; B-03) is not a weak-coupling amplitude, so the narrow alternative named is excluded. That reply stands for the alternative as named. The open question, whether a Fermi-surface-tied but unconventional order is excluded, is carried by C-05 and C-10 (both Major), so this block needs only the caveat above and every conclusion it states stands as written (Minor test).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1b–d; ED3; ED7; C-006
- **Would settle it:** an extracted Fermi surface at crystal-range gate voltages (inner and outer radii and flavor) plotted against the measured crystal vector.
- **Summary:** conventional 2kF nesting is excluded; small and inter-pocket vectors are untested (carried by C-05, C-10).

### C-09: Both crystals emerge in a metallic regime

**Check.** Rests on A-08 (finite tip-contact conductance, about 75–115 µS, one temperature) and on ED2 transport of another device (Rxx ≲ 2 kΩ). Supports "non-insulating"; no temperature dependence at fixed gate. See A-08.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; ED2a
- **Would settle it:** conductance against temperature in the crystal range.
- **Summary:** non-insulating, but metallic temperature dependence is not shown.

### C-10: The QPI Fermi surface lacks the geometry for nesting

**Claim (verbatim).** "The Fermi surface extracted from quasiparticle-interference measurements lacks the geometry to account for the observed crystal patterns through conventional nesting." (abstract)

**Internal evidence.** The abstract speaks of an extracted Fermi surface. The paper shows QPI maps and one dispersion at VG = −1 V, outside the crystal range, and faint rings in ED7 inside it; no Fermi-surface contour, radius or vector is extracted and plotted against gate voltage or compared with the crystal vectors. B-06 gives only a ratio of about 2–3 between the dominant QPI ring and the crystal vector. The band at E_F is bottom-layer and weakly visible to the tip (ED3). Ref. 59 (C-002) reports two-fold transport anisotropy in the same triangular region of another device, which a C3-symmetric QPI at a different gate voltage and field neither confirms nor excludes.

**Literature.** See C-08.

**Alternatives.** Nesting between inner and outer annulus edges or between flavors, not visible in the QPI maps shown.

**Standard practice.** P-26: Fermi surface measured at the same gate and field as the order, with all candidate vectors compared.

**Strongest reading.** The dominant QPI ring (at −1 V and, faintly, in the crystal range) is much larger than the crystal vector, which excludes simple 2kF nesting from the visible ring. A Fermi surface was not extracted and compared at the crystal gate voltages.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1b–d; ED3; ED7; C-002
- **Would settle it:** a quantitative Fermi-surface extraction (FS radii, flavor) at several crystal gate voltages with candidate vectors drawn against the crystal peaks.
- **Summary:** simple 2kF nesting is excluded; an extracted Fermi surface at crystal gates is not shown.

### C-11: Metallic electron crystals in which a subset of carriers crystallizes

**Claim (verbatim).** "Together with metallic transport and a crystal-site density much lower than the doped carrier density, this supports metallic electron crystals in which a subset of the carriers crystallizes." (abstract)

**Internal evidence.** The three inputs: non-insulating conductance (A-08, C-09), nCrystal ≈ 0.1 |n| (C-01), and a modulation larger than a factor of two (B-03). Together they establish a spontaneously ordered state at carrier density about ten per cell that is not insulating. Missing: any direct evidence that a definite subset of the carriers is localized, such as charge per site, compressibility, or a site-resolved charging measurement; carriers per cell of about 10 is read from a density ratio and an uncertain n scale. The picture also differs from the cited basis: in refs. 7 and 8 (C-004, C-005) a metallic Wigner crystal has near-integer carriers per cell with a small itinerant fraction (at most 15 %, electron side); in ref. 9 (C-006) fillings are about 1–2 per cell. Here the proportions are reversed (about 10 % crystallized) and the cell holds about ten carriers. In the nearest theory, ref. 1 (C-003), a ν = 1 honeycomb AHC at n = 0.93 × 10¹² cm⁻² would have a ≈ 11 nm (calculation) against 36–46 nm observed.

**Alternatives.** An interaction-driven density wave of the itinerant carriers (C-05, C-08).

**Standard practice.** A tier-3 claim needs a measurement that identifies localized carriers (P-12); a quantitative comparison with a stated theoretical crystal (P-13).

**Strongest reading.** The paper establishes a gate-tunable, metallic-conductance translation-symmetry-breaking order with an unusually large cell holding about ten carriers; that it is a crystal of a localized subset is a proposal consistent with the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1f, Fig. 2i, ED4; C-003; C-004; C-005; C-006
- **Would settle it:** a measurement of charge per crystal site or a compressibility/charging map, together with a comparison of the observed periods and symmetries with the theory of refs 1, 7 and 9.
- **Summary:** metallic ordered state with ~10 carriers per cell is shown; localization of a subset is inferred.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05, C-07, C-10, C-11
- Registry changes made in this phase: none
