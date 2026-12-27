# Group D: power dependence

### D-01: higher-energy weight and blueshift

**Check.** Fig. 2a shows the normalized high-energy side rising strongly from 1.3 to 670 µW and the main maximum moving up by about 6 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Both trends are visible in the data.

### D-02: all peaks saturate

**Check.** In Fig. 2b, X3 and X4 are sub-linear. X5 is linear within scatter and X6 is super-linear (about 0.047 to 0.33, a factor of 7 for a factor of 5 in power). The next sentence of the paper itself says X6 keeps growing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** data to higher power.
- **Summary:** Only the lower peaks saturate in the measured range.

### D-03: saturation onset rises with energy

**Check.** Fig. 2c gives 1/S = 0.45 (X1), 1.9 (X2), 4.0 (X3), 1.05 (X4), about 0 (X5, X6). The ordering holds from X3 upward; X1 and X2 saturate at higher power than X3, against the sentence as written.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** restating the trend for X3–X6.
- **Summary:** The monotonic trend holds only from X3 to X6.

### D-04: one saturation power for amplitude and shift

**Claim (verbatim).** "For each resonance, both the amplitude and energy shift are well described by the same saturation power" (p. 4)

**Internal evidence.** Recomputed with 1/S = 4.0 mW⁻¹ for X3: P/(1 + P/S) from 0.133 to 0.67 mW rises by 2.10, data 0.455 to 0.945 rise by 2.08. X4 (1/S = 1.05): 3.4 predicted, 3.2 amplitude and 3.4 shift observed. For X6 the amplitude curves upward, which Eq. 1 with 1/S ≥ 0 cannot produce; the fit line misses points systematically. For X5 and X6 the data do not determine S. The plotted points start at about 0.13 mW although spectra start at 1.3 µW. No fit uncertainties on the spectral decomposition are propagated.

**Literature.** Sub-linear intensity and blueshift of moiré peaks are reported in ref. 15 [C-002].

**Alternatives.** Correlated errors from the six-Gaussian decomposition can move weight between neighbouring components.

**Standard practice.** State fit uncertainties and the fit range (P-4, P-24).

**Strongest reading.** Eq. 1 with a shared S describes X3 and X4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** fits with uncertainties over the full power range.
- **Summary:** Holds for X3 and X4; X6 is super-linear and X5, X6 do not fix S.

### D-05: X3 has the largest 1/S

**Check.** Fig. 2c shows 4.0 ± 0.8 mW⁻¹ for X3, above all others including their bars. X1 and X2 data are in Supplementary Section VI, so their values are taken from Fig. 2c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** The fitted values show X3 highest.

### D-06: saturation as support for quantization

**Claim (verbatim).** "The observed saturating behavior supports our assignment of the PL peaks to quantized energy levels within the moiré potential" (p. 4)

**Internal evidence.** Only X1–X4 show any saturation; X5 and X6 do not (Fig. 2b, c).

**Literature.** Ref. 20 reads saturation as localized states and linear growth as delocalized states, and assigns its third peak as delocalized for that reason [C-003]. So saturation of X1 to X4 is compatible with localized states, while by the same criterion X5 and X6 are not shown to be localized.

**Alternatives.** Exciton–exciton annihilation, state filling of any localized or defect states, laser heating (670 µW through a 0.8 NA objective on a polymer substrate is an estimated 10^5 W/cm²), and redistribution of weight among fitted components all give sub-linear components.

**Standard practice.** A discriminating test: time-resolved cascade data as in ref. 15, temperature-controlled or pulsed excitation (P-8, P-24).

**Strongest reading.** Saturation of X1 to X4 is compatible with filling of localized states. It does not by itself establish quantized moiré levels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c; C-003
- **Would settle it:** time-resolved PL showing cascade between the components, and a heating control.
- **Summary:** Saturation of X1 to X4 is compatible with localized states, is absent for X5 and X6, and does not exclude other causes.

### D-07: blueshift from same-level repulsion

**Claim (verbatim).** "We interpret the blueshift of PL peaks as arising from repulsive dipole–dipole interactions among excitons occupying the same energy level" (p. 4)

**Internal evidence.** The text speaks of excitons occupying the same level, and page 4 describes each level filling across different moiré sites, so the repulsion can be read as acting between cells. This agrees with the page 6 statement that multiple occupation within a cell is suppressed. No density estimate or interaction calculation shows that same-level partners dominate over others.

**Literature.** Ref. 15 attributes blueshift at low power to dipolar interaction between localized excitons, without the same-level restriction [C-002].

**Alternatives.** Interaction between excitons in neighbouring cells on any level, screening by photocarriers, and fit cross-talk.

**Standard practice.** Estimate of exciton density per moiré cell from absorbed power and lifetime (P-8).

**Strongest reading.** A power-dependent blueshift of a few meV is consistent with exciton–exciton repulsion of some kind.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; p. 5; C-002
- **Would settle it:** density per cell at each power and a model of the inter-site repulsion between levels.
- **Summary:** Repulsion is a plausible, explicitly interpretive reading; the same-level specificity is not tested.

### D-08: R-type power dependence

**Check.** Evidence only in Supplementary Section VI, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Supplementary Section VI.
- **Summary:** R-type power data were not available.

### D-09: population dynamics elucidated

**Claim (verbatim).** "Power-dependent photoluminescence measurements elucidate the population dynamics of the moiré exciton states" (Abstract)

**Internal evidence.** The data are steady-state spectra. They show that higher components gain relative weight with power. The rate-equation model that is offered as the dynamics is linear in the pump (E-05), and the interpretation of saturation and shift is not established (D-06, D-07).

**Literature.** Cascade dynamics in this system were measured by time-resolved PL in ref. 15 [C-002].

**Alternatives.** As D-06.

**Standard practice.** Time-resolved measurement for a statement about dynamics (P-12).

**Strongest reading.** Power-dependent PL characterizes how the fitted component weights and energies change with pump power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Eq. 3; C-002
- **Would settle it:** time-resolved PL of the components.
- **Summary:** Steady-state power trends are shown; dynamics are inferred, not measured or modelled.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06, D-07
- Registry changes made in this phase: none
