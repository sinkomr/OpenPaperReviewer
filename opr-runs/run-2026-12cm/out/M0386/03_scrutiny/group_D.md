# Scrutiny: group D, Dark zones

### D-01: No early exponential in dark zones

**Claim (verbatim).** "no initial mono-exponential decay is observed, due to the ultrafast decay of the initially excited singlet state" (p. 5, Fig. 3a)

**Internal evidence.** Digitized slope -0.52 to -0.61 from 0.13 to 3 ns. The cause given (singlet fission) is plausible but not tested here; the authors earlier report an exponential component for the >600 nm light of tilted sectors [C-001], which a spectrally unresolved trace would hide.

**Literature.** [C-001].

**Alternatives.** A mixture of spectral components.

**Standard practice.** P-16.

**Strongest reading.** No single exponential dominates the unfiltered dark-zone decay.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The dark-zone decay is straight on log-log axes before 3 ns, not exponential.

### D-02: Power laws as a random-walk signature

**Claim (verbatim).** "This is indicative of continuous time random walk based on Montroll-Weiss [35, 36]." (p. 5)

**Internal evidence.** Before 3 ns the slope is about -0.55, over 1.4 decades. Over 3.5-20 ns the plotted points give -1.0 to -1.35, not -1.45; steeper values (-1.3 to -1.9) appear only after subtracting a triplet background of 0.015-0.03, and the result moves with that choice. So the sum of -2 is not established. The pair of exponents β-1 and -β-1 belongs to time-of-flight transients with a transit time; no absorbing boundary or transit is identified for exciton PL.

**Literature.** In the authors' earlier work the same sectors give exponent -1.5, assigned to geminate fusion with three-dimensional diffusion [C-001]. Geminate-fusion kinetics in rubrene follow power laws set by transport dimensionality [C-004].

**Alternatives.** Geminate re-encounter in one to three dimensions gives exponents -0.5, -1 and -1.5 without energetic disorder [C-004]; this is a sufficient ordinary explanation.

**Standard practice.** P-7: not tested.

**Strongest reading.** The dark-zone decay steepens from about t^-0.55 after roughly 3 ns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-001
- **Would settle it:** Show both exponents over at least a decade each with stated background treatment, and a model linking a PL decay to Scher-Montroll transit, tested against geminate-fusion diffusion.
- **Summary:** The second exponent depends on unstated background removal, and a transit-current result is applied to PL without a model; the authors earlier read the -1.5 slope as geminate fusion.

### D-03: Early spreading in dark zones

**Claim (verbatim).** "In this sector with dominant 564 nm and 600 nm emission the singlet-like diffusion is almost fully suppressed" (p. 5, Fig. 3b)

**Internal evidence.** Digitized: 0.2 um at 0.1 ns, 0.33 um at 6-12 ns, 0.28 (a) and 0.22 um (c) at 20-50 ns. The variance rise is about 0.07 um^2 against about 0.45 um^2 in the bright zone. A width that then shrinks shows that sigma is not tracking one diffusing population.

**Literature.** None needed.

**Alternatives.** Changing weights of populations with different widths.

**Standard practice.** P-6: this zone is a useful internal comparison.

**Strongest reading.** Early broadening is about six times smaller in variance than in bright zones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Report the variance increase in each zone with uncertainty.
- **Summary:** Early broadening is much smaller than in bright zones but not absent: about 0.2 to 0.33 um, then back to 0.2-0.3 um.

### D-04: Dark-zone c-axis D

**Claim (verbatim).** "diffusion remains extremely weak along the c-axis with a diffusion constant of D=(0.67 ± 0.002)×10−3 cm2 s−1" (p. 5, Fig. 3b)

**Internal evidence.** With the offset form that reproduces the other legends, D = 0.67e-3 would add sqrt(2 × 0.67e-3 × 4e-6 cm^2) = 0.73 um to the 0.19 um offset, reaching 0.92 um at 4 us. The drawn curve ends near 0.42 um; 0.42 - 0.19 = 0.23 um gives D = (0.23e-4)^2/(2 × 4e-6) = 0.7e-4 cm^2/s. My fits give 0.68-0.77e-4 (offset form) and 1.6e-4 (variance form).

**Literature.** None needed.

**Alternatives.** No fit form tried gives 0.67e-3.

**Standard practice.** P-15, P-16.

**Strongest reading.** c-axis D in dark zones is of order 1e-4 cm^2/s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Correct the exponent in text and legend, or show the curve for 0.67e-3.
- **Summary:** The drawn c-axis curve and points correspond to about 0.7e-4, ten times smaller than stated.

### D-05: Same late diffusion in both zones

**Claim (verbatim).** "Both types of zones experience identical long-time triplet exciton diffusion suggesting that despite their distinct initial dynamics, triplet exciton diffusion results in the same population of mobile triplet excitons" (p. 5)

**Internal evidence.** a: 3.5e-3 and 3.78e-3 (quoted uncertainties ±0.01 and ±0.003 would make even these differ). c: 1.2e-4 against 0.67e-3 quoted; against about 0.7e-4 as plotted. Variance-form refits: a 5.6 and 4.1e-3; c 4.6 and 1.7e-4. Equal D would also not show that the triplet populations are the same.

**Literature.** None needed.

**Alternatives.** Differences in optics or tilt of the c-axis in dark sectors.

**Standard practice.** P-14.

**Strongest reading.** Late-time a-axis spreading is comparable in the two zones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, p. 5, Figs. 2b, 3b
- **Would settle it:** Compare D from one model in both zones over several crystals with uncertainties.
- **Summary:** a-axis values are similar; c-axis values differ by 5.6 as stated, or about 2-3 as plotted, so the diffusion is comparable, not identical.

### D-06: Comparison with earlier T0 gamma

**Claim (verbatim).** "This is consistent with our previously reported values [10], indicating that the parameter T0 γ is smaller in the zone with dominant 564 nm and 600 nm bands, compared to zones with 650 nm bands." (p. 5)

**Internal evidence.** Present: 0.37/1.80 (dark, a/c), 0.90/3.10 (bright).

**Literature.** The preprint of [10] gives T0γ = 1.25 in tilted (diamond) and 1.9 per us in triangular b-oriented sectors, not resolved by axis [C-001].

**Alternatives.** Different pulse energy and repetition rate (20 kHz there, 250 kHz here).

**Standard practice.** P-14.

**Strongest reading.** Both studies find smaller T0γ in the sectors with 600 nm emission.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** State the earlier values beside the new ones with excitation conditions.
- **Summary:** The ordering agrees with the earlier work (1.25 against 1.9 per us), but the values differ, especially along a in dark zones (0.37).

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
