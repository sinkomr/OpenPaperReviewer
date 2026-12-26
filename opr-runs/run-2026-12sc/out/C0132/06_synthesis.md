# Review of "Search for dark photon dark matter near 1 meV using a superconducting mixer"

| | |
|---|---|
| Paper | arXiv:2611.02734v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a one-hour search for dark photon dark matter at 243 GHz with a plate, a horn and a superconducting-mixer receiver, finds no excess, and sets χ < (1.6–1.9) × 10⁻⁹ (95% CL) over 480 kHz. The receiver chain, the null result and the statistical treatment hold, and the noise level is consistent with the radiometer equation. The main qualification is that the limit assumes a dark photon polarization that re-orients at random. If the polarization is fixed during the 53 minutes of data, this review calculates that the bound weakens about 3.3 times, to about (5–6) × 10⁻⁹, and is then no longer comparable to the solar bounds. The projected χ ≲ 3.9 × 10⁻¹² is not reproduced from the stated assumptions (about 7 × 10⁻¹²), a point about the outlook rather than the result.

**In plain language.** The team built a very sensitive radio receiver and looked for a faint signal that a hypothetical kind of dark matter would produce, and saw none. How strongly this rules the particle out depends on an assumption about which way the particle's field points. The receiver demonstration stands; the headline numbers need that condition attached.

## 2. What the paper establishes

- A calibrated SIS-mixer receiver at 243 GHz took data with a plate as conversion surface (C-08, D-04): receiver noise about 140 K and gain about 62 dB (B-06), image rejection above 24 dB (B-01), a horn effective area of 18.4 mm² checked against a beam measurement (B-04, B-05).
- No positive excess appears at any of the 25 scanned frequencies; the smallest local p-value is 0.33 (C-04).
- The limit is built conservatively from measured null samples (C-07), and its scale agrees with an independent radiometer estimate (methods topic 3).
- The conversion-power formula, mass-frequency conversions, line shape model and listed systematic sum recompute (A-02, A-04, A-05, C-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The limit and the solar comparison hold only for randomly re-oriented polarization (D-01, D-02)

Sect. 1 states α = 1/3 "assuming randomly oriented DPDM polarization"; the abstract, Sect. 5 and Sect. 7 drop the condition. Caputo et al. treat a fixed polarization as the other bounding case [C-001]. The antenna here is linearly polarized and the data span 53 minutes, so for a fixed direction nearly perpendicular to the antenna axis the signal is strongly suppressed. Following their 95% recipe with the paper's latitude and antenna azimuth, the effective polarization factor is 0.031 rather than 0.333 and the χ bound rises by 3.3 (methods topic 1; assumes Gaussian noise and continuous data). That is about (5–6) × 10⁻⁹, above the solar and XENON1T bounds [C-006, C-017] and, as drawn in Fig. 6, above the cosmological limit. Random polarization is a stated and common convention, also used in the earlier DOSUE-RR search [C-014]; the difficulty is that the unqualified comparison with solar bounds, which do not depend on the halo polarization, holds only under it. The random-polarization result stands as a conditional statement. Resolution: quote both.

## 4. Minor and cosmetic points

- E-01, E-04: the projected χ ≲ 3.9 × 10⁻¹² for one day per band (Sect. 6, Fig. 6) is not reproduced. Scaling the paper's own estimator with its stated inputs (300 mm equivalent aperture, 140 + 40 K) gives about 7 × 10⁻¹², and scaling the achieved noise about 8 × 10⁻¹². An idealized estimate with no baseline fit and a threshold of 1.645σ over one line width gives 4.0 × 10⁻¹², which may be how the figure was made; that is a reconstruction. No optical design or efficiency is given for the 300 mm equivalent aperture, much larger than the present 80 mm window. These are Minor because the abstract and Sect. 7 claim only improved sensitivity, which stands. Resolution: publish the formula, inputs and mirror design.

- C-05: Table 1 has no entry for window or insulation loss or plate–horn reflections, and load positions are not stated; reflections could matter at the 5–15% level under an assumed reflectivity. The density term (3.8%) corresponds to ±0.03, slightly larger than Ref. [7] gives [C-016].
- D-03: Fig. 6 omits the cited Ref. [10] result, a preprint reporting about χ < 9 × 10⁻¹⁰ at this mass [C-008], stronger than this work; its analysis was not checked here.
- E-02: the 40 K load is argued, not shown; the present data imply about 260 K, so the system noise is about 400 K, a number worth stating.
- B-08: the isolator's effect on standing waves is asserted.
- A-07, B-07: the commercial amplifier figure could not be checked [C-009, unverified].
- The 1580-of-1800 selection criterion is not given; no data statement.
- Cosmetic: Eq. (6) writes v where v′ is meant; the printed HPBWs give 4.1% rather than 4.3% for the E-plane (rounding could explain it).

## 6. References

Refs. [3], [4], [8], [22], [19] and [10] support their uses. Ref. [7] supports the density and, approximately, its uncertainty. Refs. [15], [16] were read as abstracts only. Refs. [6] (abstract does not settle the point), [12] and [17] (hosts blocked) remain unverified; no headline claim rests on them.

## 7. Methods

Calibration with hot and cold loads, a measured check of the simulated beam, side-window noise estimation and difference-based null samples are sound. Gaps: polarization treatment (topic 1), optical path and reflections (topic 2), the projection (topic 3), untested baseline model in the null (topic 4), selection criterion and data availability (topic 5).

## 8. What would settle the open questions

1. A fixed-polarization limit from the recorded orientation and times. No new data needed; it resolves the Major finding.
2. The projection formula, inputs and mirror design.
3. Load positions, and a plate-distance scan to bound standing waves.
4. A signal-injection test and fit-range variations.
5. Ref. [10] added to Fig. 6, or the reason for leaving it out.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-08: search over 242.94935–242.94983 GHz | established |
| C-04: no significant excess | established |
| D-01: χ < (1.6–1.9) × 10⁻⁹ | established in part |
| D-02: comparable to solar bounds | established in part |
| D-04: viable platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Conversion at a metal surface | 1 | Supported | — | High |
| A-02 | Frequency at 1 meV | 1 | Supported | — | High |
| A-03 | Emission direction | 1 | Supported | — | High |
| A-04 | Line width | 1 | Supported | — | High |
| A-05 | Power normalization | 1 | Supported | — | High |
| A-06 | Prior constraints | 1 | Supported | — | High |
| A-07 | Amplifier noise above 100 GHz | 1 | Cannot Evaluate | Minor | Low |
| A-08 | SIS noise performance | 1 | Supported | — | High |
| B-01 | Image rejection | 1 | Supported | — | High |
| B-02 | Filter scheme advantage | 1 | Supported | — | Medium |
| B-03 | LO frequency accuracy | 1 | Supported | — | Medium |
| B-04 | Effective aperture | 1 | Supported | — | Medium |
| B-05 | Beam validation | 1 | Supported | — | Medium |
| B-06 | Gain and noise temperature | 1 | Supported | — | High |
| B-07 | Comparison with amplifiers | 1 | Cannot Evaluate | Minor | Low |
| B-08 | Isolator | 1 | Unsupported | Minor | Medium |
| C-01 | Stable-data selection | 1 | Supported | — | Medium |
| C-02 | Signal template | 1 | Supported | — | High |
| C-03 | Null samples | 1 | Supported | — | High |
| C-04 | No excess | 1 | Supported | — | High |
| C-05 | Systematic budget | 1 | Partially Supported | Minor | Medium |
| C-06 | LSB leakage | 1 | Supported | — | High |
| C-07 | Limit construction | 1 | Supported | — | Medium |
| C-08 | Search carried out | 1 | Supported | — | High |
| D-01 | Upper limit on χ | 2 | Partially Supported | Major | High |
| D-02 | Comparison with solar bounds | 2 | Partially Supported | Major | High |
| D-03 | Existing constraints shown | 1 | Partially Supported | Minor | Medium |
| D-04 | Viability of the method | 1 | Supported | — | High |
| E-01 | Mirror aperture | 2 | Unsupported | Minor | Medium |
| E-02 | Loading temperature | 2 | Unsupported | Minor | Medium |
| E-03 | Broadband spectrometer | 1 | Supported | — | High |
| E-04 | Projected sensitivity | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Caputo, A. J. Millar, C. A. J. O'Hare, E. Vitagliano, Dark photon limits: a handbook, Phys. Rev. D 104, 095029 (2021) | full_text | confirmed |
| C-002 | D. Horns, J. Jaeckel, A. Lindner, A. Lobanov, J. Redondo, A. Ringwald, Searching for WISPy cold dark matter with a dish antenna, JCAP 2013(04), 016 | full_text | confirmed |
| C-003 | P. Arias, D. Cadamuro, M. Goodsell, J. Jaeckel, J. Redondo, A. Ringwald, WISPy cold dark matter, JCAP 2012(06), 013 | full_text | confirmed |
| C-004 | J. Jaeckel, S. Knirck, Directional resolution of dish antenna experiments to search for WISPy dark matter, JCAP 2016(01), 005 | full_text | confirmed |
| C-005 | P. Sikivie, Experimental tests of the "invisible" axion, Phys. Rev. Lett. 51, 1415 (1983) | abstract | unverified |
| C-006 | N. Vinyoles et al., New axion and hidden photon constraints from a solar data global fit, JCAP 2015(10), 015 | full_text | confirmed |
| C-007 | S. Knirck et al., First results from a hidden photon dark matter search in the meV sector using a plane-parabolic mirror system, JCAP 2018(11), 031 | full_text | confirmed |
| C-008 | I. Ourahou et al., First dark photon search results from the Dandelion experiment (2026) | full_text | confirmed |
| C-009 | Virginia Diodes, Inc., Low noise amplifiers: operational manual, VDI-795.38 (2026) | none | unverified |
| C-010 | T. Nakajima et al., A new 60-cm radio survey telescope with the sideband-separating SIS receiver for the 200 GHz band, PASJ 59, 1005 (2007) | full_text | confirmed |
| C-011 | Y. Hasegawa et al., Observational demonstration of a high image rejection SIS mixer receiver using a new waveguide filter at 230 GHz, PASJ 69, 91 (2017) | abstract | confirmed |
| C-012 | S. Asayama et al., A novel compact low loss waveguide image rejection filter based on a backward coupler with band pass filters for 100 GHz band, J. Infrared Millim. Terahertz Waves 36, 445 (2015) | abstract | confirmed |
| C-013 | Keysight Technologies, E8257D PSG microwave analog signal generator data sheet, 5989-0698EN | none | unverified |
| C-014 | S. Adachi et al., Search for dark photon dark matter in the mass range 41–74 μeV using millimeter-wave receiver and radioshielding box, Phys. Rev. D 109, 012008 (2024) | full_text | confirmed |
| C-015 | S. Kotaka et al., Search for dark photon dark matter in the mass range 74–110 μeV/c² with a cryogenic millimeter-wave receiver, Phys. Rev. Lett. 130, 071805 (2023) | full_text | confirmed |
| C-016 | R. Catena, P. Ullio, A novel determination of the local dark matter density, JCAP 2010(08), 004 | full_text | confirmed |
| C-017 | H. An, M. Pospelov, J. Pradler, A. Ritz, New limits on dark photons from solar emission and keV scale dark matter, Phys. Rev. D 102, 115022 (2020) | full_text | confirmed |
| C-018 | H. Takeuchi, J. Suzuki, S. Adachi, O. Tajima, Broadband, dead-time-free spectrometer using RFSoC for WISP dark matter searches, PTEP 2025, 053H02 | full_text | confirmed |
| C-019 | P. W. Graham, J. Mardon, S. Rajendran, Vector dark matter from inflationary fluctuations, Phys. Rev. D 93, 103520 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- Not reached: the VDI manual and Keysight data sheet (hosts blocked). Sikivie, Hasegawa and Asayama as abstracts only.
- Other sources were read as arXiv versions; published versions were not opened.
- No data or code; the polarization factor, noise estimate and projection scaling are this review's calculations, not checks against raw spectra.
- The SIS mixer paper is in preparation and was not available.
- Record and notice checks used identifier lookups; [30] was not checked.
