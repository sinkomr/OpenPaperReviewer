# Group D: Thickness and multi-exponential decay

### D-01: flake-2 T1 below flake-1

**Check.** At 9.59 mT in the paramagnetic range flake-2 is shorter than flake-1 (2.44 against 3.93 ms at 250 K; 5.83 against 6.66 ms at 100 K; Figs. S4, S7, S8). Below about 45 K its slow component is longer than flake-1, which the sentence, made in the context of higher temperatures, does not cover. One flake each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The labelled values show shorter T1 for flake-2 above 100 K.

### D-02: explained by more noise from a thicker flake

**Claim (verbatim).** See registry (p. 6, citing ref. 43).

**Internal evidence.** Flake-3, the thickest, has longer T1 than flake-1 at 80-100 K at 9.59 mT (8.33 and 7.52 ms against 6.86 and 6.66 ms; Figs. S4, S9), so the ordering with thickness is not monotonic.

**Literature.** The cited work reports that results under an about 100 nm flake closely resemble those under a thin one, because the NV senses only its close surroundings [C-001].

**Alternatives.** Computed here, assuming uncorrelated fluctuating moments filling the flake and a flat flake in contact 6 nm above the NVs: the dipolar rate scales as 1 − [6/(6+t)]³, that is 0.92 of the thick-film value already at t = 8 nm. Thickness alone then changes the rate by less than 9 %. In-plane correlations or a gap under a flake would change this; the latter differs from flake to flake. NV-to-NV and position-to-position variation is another explanation (P-27).

**Standard practice.** Several flakes per thickness, or the estimate above.

**Strongest reading.** These two flakes differ; why is not shown. No conclusion in the abstract or summary rests on thickness adding noise, p. 6 calls the origin of the thick-flake behaviour not clear, and p. 7 asks for systematic thickness measurements.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Figs. S4, S9
- **Would settle it:** Several flakes per thickness with measured flake-diamond gaps.
- **Summary:** The cited study found no significant thickness dependence, and flake-3 does not follow the trend.

### D-03: two-component decay in thick flakes below 50 K

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** Raw curves show a clear step with a plateau for flake-2 and flake-3 (Figs. 3a, 3b, S7, S9, S11) and a single fall for flake-1 and off-flake (Figs. S4, S6). This is visible without any fit (P-10). The off and thin data are fitted with stretched, not pure, exponentials, and their η is not reported. The fast times of flake-2 (8-11 µs from 4 to 12 K) are at or below the first delay of 10 µs, so their values are weakly constrained.

**Literature.** Not needed.

**Alternatives.** Cause is judged under D-07. One thin flake and two thick.

**Strongest reading.** As written for the three flakes measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The step in the raw decays of both thick flakes is plain and absent in the thin flake and off-flake data.

### D-04: trends of the fast and slow components

**Check.** The fast component falls on cooling (48.5 µs at 45 K to about 9 µs at 4.3 K, Fig. S7). The slow component of flake-2 rises from about 5 ms at 40-45 K to 6-8 ms below 18 K; the later "decreasing" (8.15 ms at 15 K to 6.93 ms at 4.3-10 K) is within about 1σ to 2σ of scatter (P-23). The slow values do not show a feature at an ordering temperature. The Fig. S7 label at 4.3 K (15.12 ms) disagrees with the point plotted in Fig. 3c (about 6.9 ms) and appears mistyped.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3c, S7
- **Would settle it:** Error-weighted trend test or repeated sweeps.
- **Summary:** The fast trend holds; the rise-then-fall of the slow component is not resolved.

### D-05: falling stretching exponent means a broadening rate distribution

**Claim (verbatim).** See registry (p. 6).

**Internal evidence.** Flake-2 η falls from about 0.74 (100 K) to 0.38 (50 K) (Fig. 3d); flake-3 at 9.59 mT falls to 0.30 at 45 K (Fig. S10b). But η is also about 0.4-0.55 at 210-250 K in the Fig. 4a inset, and 0.41 at 200 K in Fig. S10b, where no two-component decay is claimed. A stretched fit to two well-separated times returns a low η by construction. The text cites the inset as "Fig 3a" (P-18, P-19).

**Literature.** Not needed.

**Alternatives.** Weak signal or poorly constrained fits (noise is visible in Fig. S11 at high temperature); a discrete second population switching on, not a continuous broadening.

**Standard practice.** η with fit residuals; amplitudes of the two components against temperature.

**Strongest reading.** For flake-2, one stretched exponential describes the data progressively worse between 100 and 50 K. The two time scales are visible in the raw decays without η (p. 6, Figs. 3a, S7), so no conclusion depends on reading η as a continuous broadening.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 4a inset, S10b, S11
- **Would settle it:** Two-component fits carried up to 100 K, with amplitudes, and η for flake-1 and off-flake.
- **Summary:** Flake-3 also has low η above 200 K, so low η alone does not mark a low-temperature evolution.

### D-06: cross relaxation and charge state unlikely

**Claim (verbatim).** See registry (p. 6).

**Internal evidence.** Argument only. The 30 nm NV spacing follows from the implantation dose only with an assumed conversion yield, which is not given; the implanted nitrogen itself is about 3 nm apart at 10¹³ cm⁻², and NV-nitrogen cross relaxation is not addressed.

**Literature.** In dense NV ensembles, NV⁰ to NV⁻ recharging in the dark adds a second fast component on top of T1 [C-011]; low-temperature cross relaxation involves nitrogen spins [C-010]. A low-temperature onset does not argue against either.

**Alternatives.** Charge dynamics that change with the local electrostatics under a thick flake and with temperature. The differential π-pulse readout removes charge signals only to the extent they do not depend on the spin state. Off-flake data show no step, which argues against a diamond-only effect but not against one induced by the flake (P-25).

**Standard practice.** NV⁰/NV⁻ spectra or a no-π-pulse trace under each flake; laser-power dependence.

**Strongest reading.** The mechanism is not a property of the bare diamond.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-011, C-010
- **Would settle it:** Dark-interval traces without the π pulse and a laser-power series under flake-2 at 10 K.
- **Summary:** Neither artefact is tested by any measurement.

### D-07: heterogeneous magnetic-noise environment

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** D-03 shows two time scales differing by a factor of several hundred. The slow time is like or longer than the value at 100 K, and for flake-3 at 9.59 mT about equal to the off-flake value near 20 K (9.76 ms at 17 K against 9.9 ms at 20 K). That suggests two groups of NVs or two processes, one of which sees little from the flake.

**Literature.** Not decisive.

**Alternatives.** Charge recharging (D-06); only part of the illuminated ensemble being under the flake or in contact; electric noise; local heating by 38 mW over a 23 µm beam (about 9 kW/cm², computed here), whose effect on a thick absorbing flake is not measured (P-28). None is excluded.

**Standard practice.** Spatial mapping of the two amplitudes; charge and power checks (P-8).

**Strongest reading.** Under the two thick flakes the ensemble signal has two widely separated time scales; this is consistent with heterogeneity whose magnetic origin is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S7, S9; C-011
- **Would settle it:** Power, charge-state and position dependence of the fast amplitude under a thick flake.
- **Summary:** Two time scales are shown; that they come from heterogeneous magnetic noise is not.

### D-08: same behaviour of flake-3 at 9.59 mT

**Check.** Figs. S9 and S10 show the same two-component onset and η drop at 9.59 mT, with data distinct from Fig. S11. The other field is given as 27.66 mT in the main text and Fig. 4a and as 22.66 mT for Fig. S11, whose labelled values match the Fig. 4a points (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The supplementary data show the same qualitative behaviour at 9.59 mT.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
