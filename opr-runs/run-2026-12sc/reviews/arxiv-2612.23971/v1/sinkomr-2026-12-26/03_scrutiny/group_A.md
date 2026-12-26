# Group A: Methods and thermal history

### A-01: Creep regime and pulse timing

**Check.** The only support is [37] [C-002]. That work describes tuning as creep of a driven disordered system, but with sinusoidal lock-in drive at about 100 Hz to 1 kHz on Dolan junctions of about 8.9 × 10⁴ nm², and it reports that the creep boundary moves with frequency; it does not test 1 s pulses or these junctions. Fig. 3b shows breakdown inside the voltage range used here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-002
- **Would settle it:** a rate-versus-voltage-and-pulse-width map for these junctions.
- **Summary:** The cited work supports the creep picture, not that 1 s pulses keep these micron junctions stably in that regime.

### A-02: RN unchanged by pre-annealing

**Claim (verbatim).** See registry (p. 2; Fig. 2a).

**Internal evidence.** Fig. 2a shows RN between 7.69 and 8.34 kΩ with no trend over 0–24 h. Each time point is a different junction, so RN is not followed on any device, and RN before heating is not shown separately.

**Literature.** [37] reports about 4 % resistance rise in junctions heated at 85 °C without bias [C-002], a change that the scatter here (about ±4 %) would not resolve.

**Alternatives.** A change of a few per cent hidden by device-to-device spread.

**Standard practice.** Follow the same junctions before and after heating (P-2, P-10).

**Strongest reading.** No trend in RN larger than the junction-to-junction scatter of about ±4 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, caption; C-002
- **Would settle it:** RN of the same junctions before and after each heating time.
- **Summary:** Shows no trend beyond about ±4 % across different junctions, not constancy on a device.

### A-03: Efficiency falls and saturates with pre-annealing

**Claim (verbatim).** See registry (Fig. 2a).

**Internal evidence.** ΔRN/RN falls from 35.3 % to about 18 % and is flat (17.5–18.4 %) from about 15 h. The fall (17 points) is far larger than the small non-monotonic steps (up to about 0.8 points, e.g. near 6 h and 14 h).

**Literature.** [36] notes a suppressed response in junctions previously heated above room temperature [C-001], in the same direction.

**Alternatives.** Device-to-device variation cannot produce so smooth a trend. Exposure to air at 80 °C (moisture, surface oxidation) is an alternative cause of the same trend; it affects the mechanism (A-04), not the observation.

**Standard practice.** One junction per time, no error bars, no replicate (P-10); acceptable given the size of the trend.

**Strongest reading.** As claimed, for 200 Torr 6 h, 1.5 µm junctions heated at 80 °C in air and annealed at 1.1 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-001
- **Summary:** A large, smooth fall from about 35 % to 18 % that levels off after about 15 h.

### A-04: Structural relaxation

**Claim (verbatim).** See registry (p. 3).

**Internal evidence.** Only the trend of Fig. 2a. No structural, thickness or defect measurement.

**Literature.** [36] also sees suppression after heating [C-001] and discusses relaxation in the barrier as a possibility that needs further imaging and modelling.

**Alternatives.** Water or oxygen uptake and further oxidation in air at 80 °C; interface Al diffusion; contact or bandage changes. None is excluded.

**Standard practice.** Compare heating in vacuum or inert gas with air; structural analysis (P-4, P-7).

**Strongest reading.** Prior heating at 80 °C in air lowers the later ABAA response; structural relaxation is one plausible reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2a; C-001
- **Would settle it:** the same series heated in vacuum or N2.
- **Summary:** The trend does not by itself identify structural relaxation over ambient-air effects.

### A-05: 24 h standard makes the parameters govern the variation

**Claim (verbatim).** See registry (p. 3).

**Internal evidence.** Fig. 2a was taken on a hotplate at 80 °C in air; the standard adopted is 24 h in NMP at 85 °C, and no data show the two are equivalent. Nominally matching conditions (100 Torr 6 h, about 1.5 × 1.5 µm², 1.05 V) give 19.8 % (Fig. 2b, 80 °C), 16.5 % (Fig. 3a, temperature and size not restated), 16.6 % (Fig. 4a) and 14.6 % (Fig. 4c, 80 °C). The 5.2-point spread exceeds the quoted error bars (0.2–1.2) and is comparable to the 4.4-point range of the aspect-ratio series. The general protocol (p. 2) gives 200 pulses; Figs. 2b and 4c both refer to 80 °C and 1.05 V. Within each sweep, however, the dependence is smooth (Figs. 4a, 4c).

**Literature.** None needed.

**Alternatives.** Chip-to-chip or run-to-run variation, different actual dimensions, air exposure time.

**Standard practice.** A repeated reference condition on each chip (P-8).

**Authors' best reply.** The claim concerns variations within the sweeps, and those are smooth and much larger than their scatter (Figs. 4a, 4c, p. 5). This answers it for within-series trends, not for comparing values between series.

**Strongest reading.** Within one series the changes follow the swept parameter; absolute values are not shown to carry over between series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Figs. 2b, 3a, 4a, 4c
- **Would settle it:** a common reference junction set measured with every series, with chip, pulse number and waiting time listed.
- **Summary:** Trends within a series are smooth, but nominally matching conditions differ by up to 5 points between series, so absolute values are not comparable.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
