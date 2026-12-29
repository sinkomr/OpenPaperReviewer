# Review of "Evidence of picosecond crystallization in gold"

| | |
|---|---|
| Paper | arXiv:2612.27433v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single-shot diffraction of gold foils pumped by 50 fs, 25 nm FEL pulses and probed by 100 keV electron bunches, and reads a roughly 7.6 ps oscillation in a single-crystal Bragg peak and in a liquid diffuse signal as periodic crystallization. The measurement itself works and the Bragg-intensity oscillation survives an independent refit of the plotted points. The crystallization reading is not established. By the paper's own numbers only 10±5 % of the probe sees material that could melt and refreeze, yet the intensity swings by 0.23 of its unpumped value: more than twice what that region could give even if it switched entirely, and about 15 times what the paper's simulated swing implies (both assume the plotted value is integrated intensity, adding by probe share). A known non-melting mechanism, breathing motion changing how well a single crystal meets the diffraction condition, is not tested.

**In plain language.** The authors heated thin gold with a very short flash and watched its atomic order with electron pulses. The order rises and falls every few trillionths of a second. The paper says this is melted gold turning back into crystal. The signal is too large for the small patch where that could happen, and a vibrating but solid crystal could produce a similar flicker.

## 2. What the paper establishes

- A single-shot EUV-pump, keV-electron-probe measurement on free-standing gold foils, with fresh-spot referencing (Topic 1).
- Exponential loss of p-Au (311) intensity with tau = 2.0±0.2 ps (C-01).
- A modulation of c-Au Bragg intensity on a 7-8 ps scale (C-03, C-05), with no resolved change of scattering angle (C-07), and a diffuse signal varying roughly in antiphase (C-08, partly).
- Coexistence at 0.18 MJ/kg as previously reported (A-05); heating of the outer spot to that level somewhere (B-02); near-uniform heating through the film in the paper's model (A-04).
- Within TTM-MD, partial recrystallization on compression by a sub-THz breathing mode (E-01, E-04, E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The oscillation is not shown to be crystallization (D-01, D-02, D-03, D-04)

**Signal size (calculation).** Assumptions: the plotted 'intensity' is the fitted integrated intensity relative to the unpumped pattern, and regions add in proportion to their share of the probe. Melted gold gives no Bragg peaks and the cold rim is stated to be unchanged (p. 5), so only the coexistence region, 10±5 % of the probe, can modulate by refreezing. The (-3 1 -1) intensity goes from -0.24 at 5.3 ps to -0.47 at 9.8 ps (Fig. 2f), a swing of 0.23. The largest conceivable swing from 10 % of the probe is 0.10. The paper's simulated swing for that regime is at most about 0.16 of the region's intensity (Fig. 4c; its simulated solid fraction swings similarly, Fig. 4e), giving 0.10 x 0.16 ≈ 0.016, about 15 times less than observed (roughly 9-30 for fractions of 15-5 %). The paper's own p. 8 explanation, that averaging reduces experimental amplitudes, goes the wrong way here: the measured swing exceeds the undiluted simulated one. Raising the fraction does not help: the measured 41 % baseline loss limits a region losing about 85 % to at most 48 % of the probe, giving 0.08. Only a swing far larger than simulated, over a share far above the paper's estimate, would close the gap.

**The authors' strongest reply** is the diffuse signal in antiphase, which tilt cannot produce. That signal is noisy (C-08) and falls about 40 % (0.82 to 0.48), although 45 % of the probe sees permanently liquid metal by the paper's estimate and a 10 % region could change the total by only a few per cent. The other regions do not cycle in the paper's simulations (Fig. 4d,f).

**Alternative (established mechanism, untested here).** Breathing tilts and stretches a single-crystal foil's reciprocal lattice relative to the Ewald sphere and can modulate Bragg intensity without any phase change [C-002]. A powder would average this away, which would also explain p-Au. The period, 7.6 ps, matches a cold solid film of 13 nm (C-06). This is a hypothesis; it would be falsified if a c-Au fluence series below melting showed no oscillation.

**Consequences.** D-04's 3.8 ps transition time and D-03's experimental demonstration depend on the same reading. D-03 holds for the simulation only.

**Resolved by.** A below-threshold c-Au run; a probe smaller than the pump; a forward model of the measured signal.

#### I-2: "Never observed nor reported" (F-01)

Chen et al. reported melting followed by recrystallization of femtosecond-laser-excited Au(111) single-crystal films, with grain growth from about 10 to 20 ps, by time-resolved x-ray diffraction [C-001]. The paper cites that article in its SI for breathing periods only. Only a surface skin of thicker films melted, the pump was optical and recrystallization was inferred from integrated intensity and a model, so 'observed' can be argued; 'reported' cannot. A narrower statement about direct observation with a liquid diffuse signal would not be contradicted by that work, but it depends on I-1.

### 3.2 Major

#### I-3: Region fractions disagree with the Bragg-peak losses (B-01)

If 45 % of the probe is on fully melted gold, every Bragg peak should lose at least that. Measured losses are 19-23 % (p-Au) and 23-41 % (c-Au) (SI Tables 1, 4). The paper's third method does fit the main c-Au (-3 1 -1) peak (41 %) with 35 % melted (SI 1.3), but melting would deplete the other six reflections equally. Either the fractions, the fluence profile or an undescribed normalisation is wrong.

#### I-4: Simulation agrees only qualitatively (E-02)

The paper calls the agreement qualitative and attributes smaller amplitudes to averaging and the longer period to thickness (p. 8). Averaging can explain the smaller mean loss and peak shift, but not a measured oscillation (0.23) larger than the simulated one (about 0.16). Thickness covers only part of the period difference (16.8 against 7.6 ps). The claim to reproduce the experimental results holds only qualitatively.

#### I-5: Single crystal as a prerequisite (D-06)

The simulations contrast an oscillating c-Au film with a smooth p-Au one (Fig. 5), for one grain structure; the measured foils differ in thickness, grain structure, support and sampling. This shows no oscillation in those cases, not that single crystals are essential.

#### I-6: The methodological advance for order restoration (F-02)

The technique works; its demonstration of restoring order rests on I-1.

## 4. Minor and cosmetic points

- A-01: the "below 10 fs" jitter is the FEL-laser term only; Methods give larger electron-side terms and drift.
- A-02: bunch length is simulated, not measured.
- A-03: 17 nm mean free path at 100 keV is an extrapolation of a compilation that stops at 10 keV [C-004].
- C-02: Debye-Waller attribution ignores the melted fraction the paper itself assigns.
- C-04: common period and opposite phase are imposed by the fit.
- C-05: period spread 7.2-7.8 ps exceeds ±0.1 ps.
- C-06: period matches a cold 13 nm film, not the paper's coexistence estimate.
- C-08: antiphase of the diffuse signal is noisy and fitted at fixed frequency.
- D-05: no oscillation resolved in p-Au is not proof of none.
- D-07: grain-shrinkage explanation not quantified.
- E-03: thickness only partly explains the period gap.
- F-03: priority of the pump-probe combination could not be judged.
- Cosmetic: zone axis [130] versus [310]; "Science 1451, 360" transposed (SI 1.2).

## 6. References

[11] Mo et al. supports the coexistence regime and threshold [C-003]. [20] Seah and Dench does not support a 100 keV value [C-004]. Chen et al. supports the SI period comparison but contradicts the priority statement [C-001]. [37] and [31] could be read only as abstracts, which do not settle the specific statements [C-006, C-007]. [35] uses the 2L/v standing-wave relation, on an Al film [C-005]. [36]'s abstract ties its Bragg amplitude change to melting [C-008].

## 7. Methods

Fresh-spot single-shot referencing and model comparison for the oscillation are sound. The gaps are the large probe relative to the pump, the missing below-threshold control, sparse late sampling with no repeat scans, imposed fit phases, a simulation that does not match the measured observable, and no data or code statement.

## 8. What would settle the open questions

1. **c-Au below the melting threshold**, same delays: does the oscillation persist? (smallest set, with 2)
2. **Probe smaller than the pump, or annular pump**, selecting the coexistence region, with measured absorbed energy.
3. Dense, repeated delay scans over at least three periods.
4. Forward simulation in the measured geometry and thickness, summed over the fluence profile.
5. Release of frames, delay list and scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: reverse process never observed or reported | contradicted |
| D-01: first real-time observation of fcc formation | not established |
| D-02: 10-14 ps rise is evidence of crystallization | not established |
| D-03: liquid nuclei form fcc, demonstrated | established in part |
| E-01: simulated recovery with sub-THz mode | established |
| F-02: methodological advance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | pump-probe jitter below 10 fs | 1 | Contradicted | Minor | High |
| A-02 | electron bunch 500±200 fs | 1 | Partially Supported | Minor | Medium |
| A-03 | 17 nm inelastic mean free path | 1 | Unsupported | Minor | Medium |
| A-04 | homogeneous excitation through film | 1 | Supported | none | Medium |
| A-05 | coexistence known up to 0.18 MJ/kg | 1 | Supported | none | High |
| B-01 | probe fractions 45/10/45 | 2 | Contradicted | Major | Medium |
| B-02 | 0.18 MJ/kg in outer spot | 1 | Supported | none | Medium |
| C-01 | p-Au intensity decay | 1 | Supported | none | High |
| C-02 | p-Au decay is Debye-Waller | 1 | Unsupported | Minor | Medium |
| C-03 | c-Au intensity oscillates | 2 | Supported | none | Medium |
| C-04 | width and intensity, same period, opposite phase | 1 | Partially Supported | Minor | Medium |
| C-05 | period 7.6±0.1 ps | 1 | Partially Supported | Minor | High |
| C-06 | period fits 13 nm breathing | 2 | Partially Supported | Minor | Medium |
| C-07 | scattering angle unchanged | 1 | Supported | none | High |
| C-08 | liquid S(q) oscillates in antiphase | 2 | Partially Supported | Minor | Medium |
| D-01 | first real-time observation of fcc formation | 3 | Unsupported | Critical | Medium |
| D-02 | 10-14 ps rise is evidence of crystallization | 3 | Unsupported | Critical | Medium |
| D-03 | liquid nuclei form fcc on ps scale, demonstrated | 3 | Partially Supported | Major | Medium |
| D-04 | first-order transitions in 3.8 ps | 3 | Unsupported | Major | Medium |
| D-05 | no periodic crystallization in p-Au | 2 | Partially Supported | Minor | Medium |
| D-06 | single crystal is prerequisite | 2 | Partially Supported | Major | Medium |
| D-07 | p-Au broadening from grain shrinkage | 2 | Partially Supported | Minor | Medium |
| E-01 | simulated recovery with sub-THz mode | 2 | Supported | none | Medium |
| E-02 | simulations reproduce the experiment | 2 | Partially Supported | Major | Medium |
| E-03 | longer simulated period due to thickness | 1 | Partially Supported | Minor | High |
| E-04 | suppressing mode removes modulation | 1 | Supported | none | Medium |
| E-05 | oscillations exceed 2 GPa and 100 K | 1 | Supported | none | High |
| F-01 | reverse process never observed or reported | 3 | Contradicted | Critical | Medium |
| F-02 | significant methodological advance | 2 | Partially Supported | Major | Medium |
| F-03 | unprecedented EUV-FEL plus keV electrons | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., PNAS 2011 | full_text | confirmed |
| C-002 | Wei et al., Struct. Dyn. 2017 | full_text | confirmed |
| C-003 | Mo et al., Science 2018 | full_text | confirmed |
| C-004 | Seah and Dench 1979 | abstract | confirmed |
| C-005 | Wu et al., PNAS 2022 | full_text | confirmed |
| C-006 | Ivanov and Zhigilei 2003 | abstract | confirmed |
| C-007 | Nicoul et al. 2011 | abstract | unverified |
| C-008 | Musumeci et al. 2010 | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; values were read from the vector graphics of Figs. 2f and 3i and from plots.
- [36], [31], [37], [20] published full texts not opened; no open copy found by index and arXiv title search.
- Mo et al. read as the repository manuscript, not the published version.
- A modern value of the 100 keV mean free path was not accessible.
- Most background references were not record-checked.
- The literature search for earlier picosecond recrystallization was short and not exhaustive.
- The dynamical-diffraction alternative was not simulated.
- The signal-size argument assumes the plotted 'intensity' is integrated intensity; the raw patterns were not available to check.
