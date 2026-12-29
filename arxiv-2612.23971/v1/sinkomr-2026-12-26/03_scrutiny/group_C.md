# Group C: Size and aspect ratio

### C-01: Efficiency falls with area

**Claim (verbatim).** See registry (Fig. 4a).

**Internal evidence.** Nine square sizes, 20.7 % at 0.90 µm to 11.4 % at 2.47 µm, monotonic, error bars 0.3–1.0 points. n per point not stated. The reviewer finds the data roughly follow a + b/L (about 6 % + 13 %·µm/L), as an edge contribution would.

**Literature.** None needed for the observation.

**Alternatives.** Series resistance lowering the voltage on large junctions is unlikely at kΩ junction resistance; size-dependent barrier uniformity is possible and does not change the observation.

**Standard practice.** Measured dimensions and n (P-10, P-14) would be good to have.

**Strongest reading.** As claimed, for 100 Torr 6 h squares at 1.05 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** A smooth fall over nine sizes, much larger than the error bars.

### C-02: Sub-micron area dependence of 31 ± 8 Ω/µm²

**Claim (verbatim).** See registry (p. 4).

**Internal evidence.** None; a literature value.

**Literature.** The main text of [36] states the size dependence is relatively small over nearly an order of magnitude in area and refers to its Supplementary Note 1 [C-001]; the number 31 ± 8 is not in the main text, and the supplement could not be opened. The areas 0.05–0.35 µm² and critical currents 20–30 nA that the paper attaches to this study describe, in the main text of [36], the treated qubit chips. [37] uses one junction geometry and reports no area dependence that the reviewer found [C-002]. The unit Ω/µm² is that of a resistance change per area and cannot be compared directly with the relative change of Fig. 4a.

**Alternatives.** Not applicable.

**Standard practice.** Quote the quantity with its definition (P-8).

**Strongest reading.** [36] reports weak sub-micron size dependence.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001; C-002
- **Would settle it:** Supplementary Note 1 of [36].
- **Summary:** The figure sits in a supplement not opened; [37] does not appear to be a source for it.

### C-03: Unlike sub-micron junctions

**Claim (verbatim).** See registry (conclusion).

**Internal evidence.** The strong dependence is shown (C-01). No sub-micron junctions were made or annealed here.

**Literature.** [36] found weak size dependence and inferred that edges are not the mechanism [C-001], on a different fabrication process and substrate (intrinsic Si), at other voltages and protocols.

**Alternatives.** The difference may come from the fabrication process (bridgeless double-angle, bandage, 24 h NMP, air annealing) and not from size. A 1/L edge term fitted to Fig. 4a would predict even stronger dependence below 1 µm in these junctions, so size alone is not shown to separate the two regimes.

**Standard practice.** One process spanning both sub-micron and micron sizes (P-4).

**Strongest reading.** These micron junctions show a strong area dependence, unlike what was reported for sub-micron junctions made elsewhere.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 4; C-001
- **Would settle it:** the Fig. 4a sweep extended below 0.5 µm on the same chip.
- **Summary:** The contrast with other groups' junctions cannot be attributed to being micron-scale.

### C-04: Aspect-ratio sensitivity

**Claim (verbatim).** See registry (Fig. 4c).

**Internal evidence.** Flat at 14.1–14.6 % for y/x ≤ 1, rising to 18.5 % at y/x = 11; the rise is several times the error bars. n and chip not stated; dimensions are nominal in the main text, and the measurements said to be in the supplement were not available. Nominal dimensions at the extremes are about 0.46 × 5 µm.

**Literature.** [33] found, for thermal annealing of small junctions, that resistance change depends on sidewall contribution [C-003].

**Alternatives.** Actual area differing from nominal in narrow junctions; since smaller area tunes more (C-01), this could contribute, though it would be expected for both extremes unless line-width bias differs between the two evaporation directions.

**Standard practice.** Measured dimensions (P-14), n (P-10).

**Strongest reading.** At fixed nominal area the tuning depends on which dimension is long.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-003
- **Summary:** A clear orientation-dependent rise for y/x above 1, at fixed nominal area.

### C-05: RN rises and saturates

**Check.** RN rises 8.47 to 9.87 (y/x 0.09 to 1), then stays 9.5–9.8; the point at 11 is slightly lower, within about two error bars. The axis has no unit (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4c shows the rise and plateau.

### C-06: RN × S rises monotonically

**Check.** The evidence is in the supplement. With S = xy ≈ 2.3 µm², RN × S would follow RN, which is not monotonic in Fig. 4c (9.87 at y/x = 1, 9.53 at 11). The supplement may use measured areas; this cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4c
- **Would settle it:** the measured areas and the RN·S plot.
- **Summary:** Its evidence is missing and it sits uneasily with Fig. 4c at nominal area.

### C-07: Critical role of asymmetric sidewalls

**Claim (verbatim).** See registry (conclusion).

**Internal evidence.** The asymmetry in Fig. 4c and a schematic (Fig. 4b). No image or analysis of either sidewall. The paper itself says that the area sweep and the resistance ordering point to "additional, as-yet-unclarified interface mechanisms", but the conclusion states the role as unveiled.

**Literature.** [33] shows by microscopy that sidewalls differ in oxygen content and affect thermal annealing [C-003], in another geometry and process. [36] argues against edge effects for ABAA from weak size dependence [C-001].

**Alternatives.** Direction-dependent line-width bias changing actual area; electrode series resistance or current crowding depending on which electrode is long and thin (bottom 40 nm, top 80 nm); step coverage over one electrode edge only. None is excluded.

**Standard practice.** Cross-section TEM of both edges; junctions that vary one sidewall length alone (P-4, P-7, P-14).

**Strongest reading.** The orientation dependence is consistent with unequal sidewall contributions, as a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c, p. 4; C-001; C-003
- **Would settle it:** TEM of both sidewalls and a series varying x and y independently with measured areas.
- **Summary:** An orientation effect is shown; its attribution to sidewall structure is not tested.

### C-08: Interface quality of the two sidewalls

**Check.** Fig. 4b is a drawing; no microscopy or other measurement shows either interface continuous or disordered. The schematic is consistent with shadow geometry but not with any stated "quality". The supplement's geometry section was not available.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 4
- **Would settle it:** cross-sectional TEM of the two edges.
- **Summary:** Interface quality is asserted from a schematic, and the sidewall explanation rests on it.

### C-09: Which sidewall sets modulation and RN

**Check.** The rise of RN and ΔRN/RN with y allows that the edge along direction 2 tunes more and conducts less per length, but this is one reading of two trends that change over different ranges (RN below y/x = 1, ΔRN/RN above it), which an additive per-edge model would not obviously produce. The passage also calls the interface a "high-resistance channel ... (determining RN)" shortly after saying it contributes less to RN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4c
- **Would settle it:** an explicit area-plus-two-edge model fitted to Figs. 4a and 4c together.
- **Summary:** No quantitative decomposition supports the assignment, and the two trends occur in different ranges.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
