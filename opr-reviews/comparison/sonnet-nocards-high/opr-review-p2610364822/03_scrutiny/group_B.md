# Group B: Magnetic and resistive transitions, characteristic fields

### B-01: Two-step transition in M(T) and chi(T)

**Check.** Figs. 1-2 show a main drop followed by a lower-temperature ZFC shoulder; Figs. 3-6 show chi' changing slope near 6.4-6.9 K below the onset near 7.3-7.6 K, and both features move down with field. This is the standard two-step signature of a granular superconductor (compare C-005, C-006, whose abstracts describe an upper transition and a lower Josephson-related one). Axes are in emu or arbitrary units with no sample-volume normalization, which does not affect the existence of the two steps.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: Double transition in magnetization and transport

**Claim (verbatim).** "Magnetization and transport reveal a double superconducting transition that depends on the applied field and current" (Abstract; Secs. II.II-II.III)

**Internal evidence.** Magnetization supports it (B-01). In transport, Figs. 14-15 show a single resistive drop with onset at 8.2 K that broadens into a tail with field; at H = 0 the resistance reaches about zero near 7 K. No separate lower transition is identified in R(T), and no dependence on measuring current is shown for either transition (the current enters only through the Ic criterion). The text says of these curves: 'we do not do these measured with the interest of visualizing the double transition' (p. 20).

**Literature.** C-005 and C-006 (abstracts) describe an upper transition that hardly moves with field and a lower one that moves strongly; in the paper's Figs. 3-6 the labelled upper transition shifts by 0.33 K for 1-5 Oe against 0.51 K for the lower one.

**Alternatives.** A distribution of Nb content or grain size (the 'cocoon effect', A-08) also gives two steps without Josephson coupling.

**Standard practice.** A claim that two probes agree needs both probes to show the feature at comparable conditions (P-12).

**Strongest reading.** Magnetization (M(T), chi'(T)) shows a two-step transition whose steps shift with field; transport shows a single onset at 8.2 K with field broadening.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 14-15 (single transition); Sec. II.III p. 20; C-005; C-006
- **Would settle it:** R(T) at several measuring currents and fields on the same strip, analysed for a lower, current-dependent step.

### B-03: Tc(0) = 8.2 K as the intragranular transition

**Claim (verbatim).** "Tc(H), with Tc(0)=8.2 K, associated with the intragranular (volumetric) response of the Nb grains" (Abstract; Figs. 14-15; Figs. 1, 3-6)

**Internal evidence.** The 8.2 K is the resistive onset read from Fig. 14b, a zoom on the first 0.8 % of the resistance drop where the point-to-point noise is 0.1-0.2 % of R; no criterion or uncertainty is given. The magnetic onsets labelled Tc(H) are 7.64, 7.57, 7.44, 7.31 K for 1-5 Oe (Figs. 3-6) and about 7.4 K at 15 Oe (Fig. 1), 0.6-0.9 K lower. The labelled 'Tc(H)' of Figs. 3-6 moves by 0.33 K between 1 and 5 Oe, whereas the paper's own Hc2 line (Fig. 7) has a slope of order 2.5-3 kOe/K, which would give about 0.002 K for 4 Oe. A transition that shifts 150 times more than the grain Hc2 line predicts does not behave as the grain Tc.

**Literature.** C-005 and C-006 (abstracts): the upper transition of a two-step system hardly shifts with field.

**Alternatives.** The 8.2 K onset can belong to a few high-Tc percolating paths and the lower magnetic onset to the bulk of the grains.

**Standard practice.** Define the criterion for Tc and give an uncertainty (P-3, P-8).

**Strongest reading.** The resistive onset is at 8.2 K; the magnetic onset is at 7.3-7.6 K; which of them marks the grains is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 14b vs Figs. 1, 3-6; Fig. 7 slope; C-005
- **Would settle it:** Tc from the same sample by both probes with a stated criterion and uncertainty.

### B-04: TcJ range used for E_J

**Claim (verbatim).** "7.31 K ≤ T cJ ( H ) ≤ 7.64 K : For dc magnetic fields 15 Oe ≤ H appl ≤ 150 Oe" (Sec. III, p. 27, Eqs. 32-33)

**Internal evidence.** Figs. 1-2 (the 15-150 Oe M(T) curves) label TcJ at about 7.01, 6.8, 6.6 and 6.5 K. The values 7.31-7.64 K are the labels 'Tc(H)' of the ac curves of Figs. 3-6 (7.64, 7.57, 7.44, 7.31 K at 1-5 Oe, a different sample), where the TcJ labels are 6.87, 6.81, 6.67, 6.36 K. Eqs. 32-33 therefore use a range that does not match the figures it cites for the lower transition.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Not applicable.

**Standard practice.** One value per quantity (P-15).

**Strongest reading.** TcJ from M(T) is 6.5-7.0 K at 15-150 Oe; 7.3-7.6 K is the upper transition of the ac data.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1-2 labels; Figs. 3-6 labels; p. 11 and p. 27
- **Would settle it:** Re-derive Eqs. 32-37 from the labelled TcJ values of Figs. 1-6.

### B-05: Josephson coupling energy E_J = kB TcJ

**Claim (verbatim).** "1.0093 × 10− 22 J ≤ E JMXT ≤ 1.0549 × 10− 22 J" (Sec. III, pp. 27, Eqs. 31-37)

**Internal evidence.** The arithmetic is right: kB x 7.31 K = 1.0093e-22 J, kB x 7.64 K = 1.0549e-22 J, kB x 6.36 K = 0.878e-22 J, kB x 6.87 K = 0.949e-22 J (recomputed). The inputs are the mislabelled range of B-04. The criterion E_J = kB T is a rough order-of-magnitude statement, quoted to five digits with no uncertainty; the energy is not compared with the E_J = Phi0 Ic/2pi of Eq. 30, and a per-junction critical current of about 0.3 microampere would follow, which is never connected to the measured 156 mA.

**Literature.** Ref. [36] and [39] could not be opened for this (C-015 unverified).

**Alternatives.** Not applicable.

**Standard practice.** Quote one or two significant digits with an uncertainty (P-3, P-4).

**Strongest reading.** E_J is of order 1e-22 J (about 7 K) if the coupling energy equals kB TcJ; the five-digit values are not meaningful.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Eqs. 31-37; recomputation (Phase 7)
- **Would settle it:** E_J from Ic(T) of single junctions or from Ambegaokar-Baratoff-type analysis with stated inputs.

### B-06: Characteristic fields Hc1, Hc2, Hc1J, Hc2J

**Claim (verbatim).** "The characteristic fields Hc1=400.03 Oe and Hc2 = 15 kOe (grains), and Hc1J = 99.93 Oe and Hc2J=199.25 Oe (intergranular coupling), were determined." (Abstract; Figs. 9-13)

**Internal evidence.** Features near 100, 200 and 400 Oe and a loop closing near 15 kOe are visible in Figs. 12-13, but the values are given to 0.01 Oe from loops whose points are tens of Oe apart, with no uncertainty or reading rule. Fig. 12 is labelled Cu20wt%Nb in the figure and Cu10wt%Nb in its caption; Fig. 11 (Cu10wt%Nb, 3 K) gives Hc1J = 3.61 Oe, 28 times smaller than the 99.93 Oe at 2 K; Fig. 8 shows the low-field HcJ line below about 12 Oe between 4.55 and 5.5 K. In Fig. 9 the field axis reads 'H [kOe]' with ticks at 0 and 300 while Hc2 is marked at 15 kOe. Demagnetization (thin plate, field direction unstated) and the magnet remanent field of the MPMS are not addressed; only the PPMS residual field (0.21 Oe) is. Against the paper's own kappa = 2.86, Ginzburg-Landau theory gives Hc1/Hc2 = ln(kappa)/(2 kappa^2) = 0.064, so Hc1 about 960 Oe, not 400 Oe; and with Bc of about 200 mT for Nb (C-001), Hc2 = sqrt(2) kappa Bc is about 8 kOe, not 15 kOe.

**Literature.** C-001 (full text): pure Nb has Bc1(0) = 185 mT and kappa = 0.8; larger kappa lowers Bc1 and raises Bc2, so the direction of the values is plausible for dirty or strained Nb. The size relations above are not.

**Alternatives.** Demagnetization in a plate (reduces apparent Hc1 and Hc1J); history and remanent field; flux jumps.

**Standard practice.** Fields read with a stated rule, an uncertainty, a demagnetization correction and the sample named (P-3, P-5, P-8).

**Strongest reading.** The M(H) loop of the 20 wt % sample at 2 K has features near 100, 200 and 400 Oe and closes near 15 kOe; the quoted two-decimal values are not supported.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8-9, 11-13 and captions; C-001
- **Would settle it:** Reading rule and uncertainty for each field, sample label, and loops measured with a corrected field and demagnetization factor.

### B-07: Field regions of the magnetization loop

**Claim (verbatim).** "the magnetization response is completely due to the coupling of Nb grains in the matrix" (Sec. II.II, p. 13, Figs. 9, 12-13)

**Internal evidence.** The text says H below Hc1J gives 'exclusively Meissner', Hc1J to Hc2J gives a response 'completely due to the coupling of Nb grains', and above Hc2J the grains take over. No measurement separates the two contributions; no linear-Meissner check (slope against 1/(1-N)) is shown; the loops in Fig. 13 are open near zero field, which is ordinary pinning-related hysteresis in either network or grains.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Pinning hysteresis of the grains, flux trapped in the network, demagnetization, and a distribution of grain sizes could all produce the same features.

**Standard practice.** Check the low-field slope and compare ZFC and FC branches; separate the responses by ac amplitude or temperature dependence (P-7).

**Strongest reading.** Standard granular-superconductor reading is possible; completeness ('exclusively', 'completely') is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Figs. 12-13 (open loops at low field)
- **Would settle it:** Low-field M(H) with the Meissner slope compared with 1/(4 pi (1-N)) and loops at several ac amplitudes.

### B-08: Two nested phase boundaries

**Claim (verbatim).** "there is clearly a system “inserted within the other”" (Sec. II.II, p. 13; Figs. 7-8)

**Internal evidence.** For the same sample (Cu10wt%Nb-10-01) Figs. 1-2 show transitions at 7.4 K (upper) and 6.5-7.0 K (TcJ) for 15-150 Oe. Fig. 7 draws the Hc(T) line meeting H = 0 near 6.0 K, with Hc = 2 kOe at about 5.95 K, and Fig. 8 shows the low-field HcJ line at roughly 0.5-12 Oe between 4.55 and 5.5 K, reaching zero near 5.6 K. These lines do not contain the points of Figs. 1-2: TcJ = 6.5 K at 150 Oe would need HcJ of 150 Oe at 6.5 K, against a few Oe in Fig. 8 below 5.5 K and zero above. The text also says Fig. 7 is for 'Cu10wt%Nb' while the next paragraph describes the same diagram for Cu20wt%Nb ('Ref. [XX]').

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Different criteria (onset versus midpoint, ZFC versus FC) could shift the lines; the paper states onset criteria for both.

**Standard practice.** Phase boundaries plotted with the criteria used and the same points as the raw curves (P-15, P-17).

**Strongest reading.** Two field-dependent transitions are seen in the M(T) curves of Figs. 1-2; the H-T diagram of Figs. 7-8 does not reproduce their temperatures.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 (TcJ about 6.5 K at 150 Oe) vs Fig. 8 (HcJ about 0 above 5.6 K); Fig. 1 vs Fig. 7
- **Would settle it:** The H-T diagram regenerated from the labelled Tc and TcJ points of Figs. 1-6, with the criterion stated.

### B-09: Bulk Nb plus weak links in a non-superconducting matrix

**Check.** Two-step ZFC and chi' transitions (Figs. 1-6), a resistive onset with a field-broadened tail (Figs. 14-15) and weak-link-like I-V curves with a field-sensitive Ic (Figs. 16-18) are consistent with superconducting Nb grains coupled through a poorly superconducting matrix; the wording 'consistent with' is no stronger than the data. That the matrix is non-superconducting is an assumption: proximity-induced pairing in Cu next to Nb is known (C-012, abstract), and the paper itself invokes proximity effects on p. 25.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
