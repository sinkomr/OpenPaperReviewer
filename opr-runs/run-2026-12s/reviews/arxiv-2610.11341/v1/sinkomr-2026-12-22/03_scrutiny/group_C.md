# Group C: Magnetic interference

### C-01: Field modulation in dV/dI map

**Check.** Three lobes are visible, with minima of dV/dI near -3.8 and +4.9 mT. The field step looks like 1 mT. Periodicity beyond one lobe each side is not visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The map shows a central lobe and two side lobes with nodes near -3.8 and +4.9 mT.

### C-02: Dashed lines track I_c

**Claim (verbatim).** "The black and red dashed lines track the switching current Ic" (Fig. 4 caption)

**Internal evidence.** Sampling Fig. 4 against its colour bar: dV/dI is about 2.6 ohm at B = 0, I = 0, about 4.7 ohm at side-lobe centres and about 8 ohm at nodes, against a colour (black) for zero that does not appear; only isolated single points at high current approach the bottom of the scale. The central dashed line peaks near 7 uA; Fig. 3(c) at the same 250 mK has zero voltage to about 43 uA and Fig. 3(b) R = 0 and R_N = 0.27-0.40 ohm. At 9.5 uA the map reads about 22 ohm.

**Literature.** None needed.

**Alternatives.** A different device, a different cooldown, a mislabelled colour bar or current axis, or heavy smoothing. The paper states none of these. The dashed lines do run roughly along the 8-10 ohm colour contour (about 8 ohm at the nodes and 10 ohm at the central peak), so they may follow a resistance threshold. A threshold 20 times or more above the normal resistance of Fig. 3 is not a switching current, and the paper states no such criterion.

**Standard practice.** Show the raw dV/dI traces and say how I_c was extracted (P-6).

**Strongest reading.** The dashed lines are guides around regions of reduced dV/dI.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 3b; Fig. 3c
- **Would settle it:** Raw dV/dI(I) traces of the mapped device at B = 0 with the device named.
- **Summary:** The map has no zero-resistance region, so no switching boundary exists for the lines to follow.

### C-03: Fraunhofer period matches geometry

**Claim (verbatim).** "Using the junction geometry, we obtain an expected oscillation period of ∆B ≈ 8 mT, consistent with the experimentally observed interference pattern in Fig. 4." (pp. 4-5, Eq. 2)

**Internal evidence.** Eq. (2) vanishes at Phi = n Phi0, so the first nodes are at B = ±(period): ±8 mT, with a central lobe 16 mT wide. Observed: central width 8.7 mT, side widths 7.5 and 7.4 mT (zeros of the dashed lines at about -11.3, -3.8, +4.9, +12.3 mT, reading ±0.5 mT), and side maxima 4.6/7 = 0.66 of the centre against 0.22 for Eq. (2). The paper gives no area. Width 1.1 um (from Fig. 3a) gives period = Phi0/(W L_eff) = 12.5 mT for L_eff = 150 nm; 8 mT needs L_eff = 235 nm and 4.4 mT needs 430 nm.

**Literature.** Interference pattern and current distribution are linked [C-009]; near-equal lobe widths indicate a non-uniform distribution.

**Alternatives.** An edge-weighted (SQUID-like) distribution has node spacing equal to the period, so the observed spacings of 7.4-8.7 mT would then agree with 8 mT. The paper itself says the side lobes "may be associated with a nonuniform current distribution" (p. 4). In that case Eq. (2), from which the period is introduced, is not the description of the data.

**Standard practice.** State the effective area including penetration depth and flux focusing (P-10).

**Strongest reading.** The observed node spacing (7.4-8.7 mT) is comparable to 8 mT, which corresponds to a plausible effective junction length of about 235 nm. The pattern is not the Eq. (2) Fraunhofer form, and agreement with a geometric prediction cannot be checked because no area is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 2; pp. 4-5; Fig. 4; C-009
- **Would settle it:** I_c(B) extracted over several periods, with the stated effective area.
- **Summary:** Node spacing is near 8 mT, but Eq. 2 would put the first nodes at ±8 mT, not ±4 mT, and no effective area is given to check the prediction.

### C-04: Pattern proves Josephson origin

**Claim (verbatim).** "This supercurrent is further accompanied by a well-defined magnetic-field-induced quantum interference pattern, providing direct evidence for genuine Josephson coupling." (Abstract; p. 2)

**Internal evidence.** See C-02 and C-03: at 250 mK the map reads at least 2.6 ohm inside and around the lobes (only isolated single points at high current are lower), about 7-10 times the normal resistance of Fig. 3; the lobes end near 7 uA against I_c of 43 uA. So Fig. 4 does not show the interference of the Fig. 3 supercurrent.

**Literature.** Interference of I_c(B) is the standard test [C-009].

**Alternatives.** Fig. 4 may come from another device or state with a weaker link. A field-modulated resistance can also arise without a global supercurrent.

**Standard practice.** Interference of the same zero-resistance state (P-2, P-10).

**Strongest reading.** Some Nb/CrSb structure measured in this work has field-modulated dV/dI with three lobes, suggestive of phase-coherent coupling.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3b; Fig. 3c; Fig. 4
- **Would settle it:** I_c(B) of the Fig. 3 device showing zero voltage and nodes.
- **Summary:** The mapped state has finite resistance and a sixfold smaller current scale than the supercurrent in Fig. 3, so the two are not linked.

### C-05: Side lobes from edge supercurrent

**Claim (verbatim).** "indicative of highly extended edge supercurrents under spin-orbit coupling." (Fig. 4 caption; p. 4)

**Internal evidence.** No inversion of I_c(B) is done, and the data span about one period each side. The text says "may be", the caption "indicative of".

**Literature.** Inversion of I_c(B) to current density is possible [C-009]; [39] is a model for MnBi2Te4 [C-008].

**Alternatives.** Non-uniform interfaces, width variation, flux focusing, vortices in the Nb.

**Standard practice.** Fourier inversion (P-10).

**Strongest reading.** The lobe ratio is incompatible with uniform current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; p. 4; C-008; C-009
- **Would settle it:** Dynes-Fulton inversion of extracted I_c(B) over many periods.
- **Summary:** No current-density reconstruction is shown; the text itself hedges this as possible.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
