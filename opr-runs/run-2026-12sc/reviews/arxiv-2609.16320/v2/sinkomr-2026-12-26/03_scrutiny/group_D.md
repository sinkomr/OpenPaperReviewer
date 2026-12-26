# Scrutiny, group D: Spatial dependence

### D-01: Gap decreases with distance

**Claim (verbatim).** "close-ups of the corresponding Coulomb diamonds reveal a reduction of the induced gap from FG 1 to FG 3, while for FG 4 no resolvable gap feature remains." (Results, p. 6)

**Internal evidence.** Figs. 4a and S9 show tip separations giving 83, 46 and 29 µeV. The trend also holds with the alternative FG2 tunneling value (D-03). One device, one gate setting per position.

**Literature.** Jünger et al. use the same dot-probe method [C-002].

**Alternatives.** Gate-to-gate differences in tunnel coupling could shift values but are unlikely to give this ordering together with the tunneling data.

**Standard practice.** Heading to a law needs more positions or devices (P-13). (P-4, P-13, P-16)

**Strongest reading.** As written, for this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a, S9
- **Summary:** Dot gaps of 83, 46 and 29 µeV, and none resolved at FG4.

### D-02: Suppression beyond 1 µm

**Claim (verbatim).** "The local density of states remains suppressed over distances exceeding 1 µm." (Abstract, p. 1)

**Internal evidence.** At FG3 (x ≈ 1115 nm) the dot data show zero-bias conductance about four to six times below the value at ±45 to ±60 µV (deposited array, maximum over gate, with the notebook's 0.1 e2/h offset subtracted; only 1.5 to 2 times with no offset) and the tunneling trace dips by about half (Fig. S5c) on a sloped background. FG4 shows only about a 20 % dip in the same measure (same offset), which is a useful spatial reference. Field dependence is shown for FG1 and FG2 only (Figs. 3, S6); the deposit holds no field series for FG3 [C-001].

**Literature.** Micrometre-scale proximity correlations are reported in other hybrids [C-016].

**Alternatives.** Dynamical Coulomb blockade, disorder resonances or a suppression of the same origin as the weak FG4 dip are not excluded at FG3 by a switch-off test.

**Standard practice.** Field or temperature closure at the farthest position (P-4). (P-4, P-5, P-9)

**Strongest reading.** A clear zero-bias suppression, stronger than at FG4, is present at about 1.1 µm and continues the trend of FG1 and FG2; its superconducting origin is inferred from that trend.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, S5c, S6, S9c; C-001
- **Would settle it:** The FG3 spectrum at B = 0 and above 10 mT.
- **Summary:** A low-bias suppression is seen at 1.1 µm; no field or temperature control there ties it to superconductivity.

### D-03: Tunneling gap values

**Claim (verbatim).** "including complementary values obtained from tunneling spectroscopy (see Supporting Information, Section S4), is summarized in Fig. 4(b)." (Results, p. 6)

**Internal evidence.** S5 defines the gap as half the separation of the coherence peaks. In the deposited FG2 trace the largest maxima are at -94 and +52 µV, giving 73 µeV; 50 µeV follows only from the shoulder near -50 µV [C-001]. In the notebook the FG2 and FG3 tunneling values are typed in as 50.0 and 45.0. FG1 (85.5) agrees with its trace.

**Literature.** Not applicable.

**Alternatives.** The inner feature may be the right one (it is symmetric about zero), but the paper does not say it was chosen.

**Standard practice.** One rule for all traces, or the exception stated (P-16). (P-7, P-11, P-16)

**Strongest reading.** FG2 and FG3 tunneling gaps are smaller than at FG1; FG2 lies between about 50 and 73 µeV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4b, S5b; SI S5; C-001
- **Would settle it:** The extraction rule applied to FG2 stated, with both features discussed.
- **Summary:** The FG2 trace gives 73 µeV by the stated rule; 50 µeV is plotted, which needs an inner shoulder.

### D-04: Dwell-time energy scale

**Claim (verbatim).** "In this picture, the relevant excitation energy is set by the time of flight from the lateral NbSe2 /BLG interface and scales as ∆∗ (x) ∼ πℏv/(4x), where x denotes the distance" (Results, p. 6)

**Internal evidence.** Stated as a picture, without derivation beyond S7.

**Literature.** Melsen et al. find no gap for a rectangular billiard, only for a chaotic one [C-008]. Cserti et al. find a density of states that is linear at low energy with singularities at (n + 1/2)πħv over a path length (plus a coherence-length correction), which for length 2x starts at πħv/4x [C-009].

**Alternatives.** A Thouless-energy (diffusive) law, which the paper mentions.

**Standard practice.** Say that the scale is a characteristic energy, not a hard gap (P-19). (P-19)

**Strongest reading.** πħv/4x is the natural lowest energy scale for a ballistic path of this length.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008; C-009
- **Would settle it:** Wording that matches the sources.
- **Summary:** The energy scale appears as a density-of-states feature; the cited rectangular billiards are gapless.

### D-05: The 1/x law and its velocity

**Claim (verbatim).** "This one-parameter model describes the data using v ≃ 5.2 × 104 m/s [dashed black line in Fig. 4(b)], compatible with the reduced band velocity of gapped BLG close to the band edge." (Results, p. 6)

**Internal evidence.** With the values and uncertainties typed into the notebook [C-001], a weighted 1/x fit gives v = 5.2e4 m/s with χ² = 29 for five degrees of freedom (p ≈ 2e-5, review's own fit); an exponential in log space gives χ² = 7 for four. The 1/x curve misses the FG3 tunneling point (45 against 24 µeV). With the FG2 trace read by the stated rule, χ² = 71 for 1/x. The dot points alone do not discriminate as strongly (χ² = 3 for 1/x, 0.1 for exponential).

**Literature.** The lever arm gives n ≈ 1.4e12 cm^-2 at VBG = -2.4 V; with m* = 0.034 me [C-017] the Fermi velocity is about 7e5 m/s, 14 times the fitted value, and πħv/4x at FG1 would exceed the parent gap.

**Alternatives.** A lower true density in the channel (the measured 7 to 11 e2/h allows few modes) would lower v; series resistance and transmission are unknown, so this cannot be decided. Transverse trajectories also lower the effective velocity.

**Standard practice.** An independent density or velocity for the S* segment (P-18). (P-18, P-19)

**Strongest reading.** The gap falls with distance roughly as fast as 1/x; a 1/x law with v ≈ 5e4 m/s is one rough description.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, S2, S7; C-001; C-017
- **Would settle it:** Shubnikov-de Haas or conductance-step measurement of the density in the channel at the operating gate voltages, and more positions.
- **Summary:** The 1/x curve fits poorly with the paper's own uncertainties, and no independent estimate supports the velocity.

### D-06: Exponential decay length

**Claim (verbatim).** "yielding ∆∗0 ≈ 110 µeV and ξ ≈ 740 nm [solid gray line in Fig. 4(b)]" (Results, p. 6)

**Internal evidence.** The grey curve passes through 110 µeV at x = 0 and 41 µeV at 930 nm: ξ = 930/ln(110/41) = 943 nm. At 740 nm it would read 31 µeV there. A weighted fit of the six deposited values gives ξ = 1.0 ± 0.1 µm, Δ0 = 111 µeV (review's own code) [C-001]. The dot points alone give about 0.77 µm with Δ0 ≈ 122 µeV. S7 repeats 740 nm and derives from it a factor 2.4 and a velocity 1.24e5 m/s; with 950 nm these are about 3.1 and 1.6e5 m/s.

**Literature.** Not applicable.

**Alternatives.** 740 nm may come from an earlier or dot-only fit; the figure does not show it.

**Standard practice.** Fit inputs, weights and uncertainty stated (P-2). (P-2, P-11)

**Strongest reading.** An exponential with Δ0 ≈ 110 µeV and ξ of roughly 1 µm describes the six points.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** A corrected value with its uncertainty.
- **Summary:** The drawn curve has a decay length near 950 nm, and a fit to the deposited values gives about 1.0 µm.

### D-07: Ballistic regime

**Claim (verbatim).** "favors a ballistic or quasi-ballistic interpretation" (Results, p. 6)

**Internal evidence.** The mean free path 250 nm comes from oscillation onset at n = 4.0e11 cm^-2, which by the lever arm is VBG ≈ +0.7 V (electrons, split gates at zero), not the hole channel at -2.4 V. It recomputes (ħ√(πn)/eB = 246 nm). It is a quantum length, which S7 calls a likely lower estimate of the transport one, but it is shorter than most distances fitted. The paper states the limit: diffusive contributions "cannot be excluded" (p. 6), and S7 says the data cannot distinguish the two descriptions and the velocity comparison cannot establish the regime, while still saying the evidence favours ballistic. The abstract and conclusion make no regime claim, so the rubric's stated-caveat rule applies.

**Literature.** Ballistic transport with 4e2/h steps is shown in BLG point contacts [C-018], in another device.

**Alternatives.** Diffusive or quasi-diffusive decay, which the exponential fits better than 1/x.

**Standard practice.** Mean free path in the channel at the operating point (P-18). (P-9, P-18, P-19)

**Strongest reading.** The data do not decide between ballistic and diffusive transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, SI S7, Fig. S3; C-018
- **Would settle it:** The same measurement as for D-05 plus a mean free path at the operating density.
- **Summary:** Neither the velocity nor the mean free path, taken at another density and carrier type, fixes the regime; S7 itself says it cannot be established.

### D-08: Distance axis of Fig. 4b

**Check.** Ticks are equally spaced and read 1000, 1250, 1250, 1500, 2000, 2250, so the labels at the 1500 and 1750 positions are wrong; the FG4 point itself is plotted at 1570 nm. The notebook plots FG4 at 1570 nm on a linear axis [C-001], consistent with the text's 1.5 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** Corrected tick labels.
- **Summary:** The labels at the 1500 and 1750 nm positions read 1250 and 1500, so the FG4 point reads near 1320 nm instead of 1570.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-05
- Registry changes made in this phase: none
