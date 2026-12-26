# Review of "CCAT: Design and Characterization of the 350 GHz Instrument Module"

| | |
|---|---|
| Paper | arXiv:2608.05121v1 |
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

The paper describes the CCAT 350 GHz camera module and reports its lab tests before shipment. The module cooled and held about 100 mK, capacitor trimming cut resonator collisions sharply, a peak finder located 82% of designed resonators, and the measured passband (about 327-330 to 375 GHz) is close to the 330-370 GHz design found in the cited feedhorn work. The abstract and conclusion are broader than the tests in three places. Only two of the three detector arrays were in the tested module. The optical loading behind the yield was not measured. The beam-mapper positions are coarse and unvalidated. None of these overturns the main picture; each narrows a statement.

**In plain language.** This is a report on a new telescope camera before it was sent to Chile. The camera got cold enough, stayed stable and mostly sees the intended range of light. But only two of its three sensor wafers were tested, and some statements about how many sensors work and where each one sits go further than the data shown.

## 2. What the paper establishes

- Cryogenics: cooldown time (E-01, E-02), stable operation at 100 mK (E-04, E-05) with an 8 h RMS near 4×10⁻⁵ K (E-06), small compared with sky-induced signals by the cited 280 GHz analysis (E-08).
- Resonator editing: sharply better frequency targeting (C-05) with 35 of 9942 resonators lost (C-09, C-10), and a large projected fall in collisions (C-07, C-03).
- Resonances found: more than 5200, 82% of those designed on 11 networks (F-01).
- Noise: one dark witness resonator is flat to 0.1 Hz (C-01).
- Passbands: band centre near 351-353 GHz, low edges 327 and 330 GHz, high edge 375 GHz (G-01 to G-03), consistent with the 330-370 GHz design (G-04), with overlap into the upper water line (G-07).
- Re-plating: the replated array's low edge is at 330 GHz, above the roughly 320 GHz first-plating cutoff in the cited feedhorn work (G-05). Array 1's plating history and the FTS uncertainty are not settled (D-03, G-06).
- Forecasts quoted from the collaboration's forecast paper (B-01, B-02); array construction (A-03); Array 1 low edge at NIST (D-01).

Done well: the departures of the lab optics from the deployment optics are stated; Table 2 accounts for physical losses; the passband detector selection and its reason are given; the body text states that the mapping is preliminary and that collision fraction needs further work.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The tested module held two of its three arrays (F-03)

The abstract reports testing of the "fully-integrated module". Section 3.1.1 refers to "the two detector arrays installed for this cooldown", with 11 of 18 networks read out, and Figs. 10-12 contain no Array 3 data. The paper does not say whether Array 3 was tested in the module before shipping. The results apply to two arrays; the abstract and conclusion should say so.

#### I-2: The yield was not measured at a known, realistic loading (F-04)

The conclusion says "high yield in the detector arrays under realistic loading conditions". The loading was set with a smaller Lyot stop "expected" to bring it near on-sky levels (p. 9), but no optical power, Qi or noise from this cooldown is reported. The 82% counts resonances found by a peak finder, not detectors shown to respond and be free of collisions, and its closeness to the projected 81% uncollided yield compares different quantities (F-02). The Qi values in the existing VNA sweeps would largely settle this.

#### I-3: Physical locations of detectors are shown only coarsely (F-05)

Fig. 11 separates the networks into regions, but many points sit on the scan boundary (networks 1.3 and 2.3 almost entirely), although the caption says poorly localised or unphysical resonators were cut. No positional accuracy is given and there is no comparison with design positions or with the LED map that was made for trimming. The body says exact pixels are hard to identify, and the caption calls the map preliminary and edge positions poorly constrained; the conclusion carries none of these qualifications. The 280 GHz study [C-004] compared its map with the expected geometry.

## 4. Minor and cosmetic points

- A-02: the text puts 10 dB at 4 K and 6 dB at 100 mK; Fig. 3 shows the reverse.
- C-06: "less than a 1 percent deviation" is at odds with Fig. 6, which has a few dozen elements at the ends of its ±0.2 colour scale. Most resonators may well be within 1%, but the scale cannot show it; a histogram would.
- C-02: the reduction of 1/f noise by larger capacitors rests on one witness resonator against a literature knee that this review could not open.
- C-04: inductor linewidth as the cause of the radial pattern is one of several wafer-radial candidates.
- C-08: the "fourth array" equivalence holds at 5 linewidths (×1.40), not at 2.5 (×1.19).
- C-07: the collided fractions quoted for Qi 40,000-50,000 are those at 50,000.
- E-03: 80 mK is not shown; Fig. 9 shows about 88 mK before the servo.
- D-02: the claimed agreement with a VNA cutoff cannot be checked; no VNA value is given here, and the cited feedhorn paper gives none near 326 GHz.
- D-03: the paper says Array 2 received the added gold; the cited feedhorn papers say all 350 GHz arrays received a second plating. A plating record per array would settle it.
- E-07 (cosmetic): 3.9×10⁻⁵ K is 22% above the cited 3.2×10⁻⁵ K (18% if taken relative to the 350 GHz value).
- E-09: the Prime-Cam cooling statement rests on an unpublished manuscript.
- A-01: tile absorption at 350 GHz is an extrapolation from 90-170 GHz measurements.
- A-04: 10,344 detectors are designed; 9907 were physically intact after trimming.
- B-03: the cited forecast does not give a detection of r = 0.002; it finds r = (0.2 ± 2.7)×10⁻³ for zero input.
- G-06, G-08: FTS uncertainty and alignment result are not shown. The shaded bands in Fig. 12 are undefined, and the roughly 20% ripples and Array 2's gradual low edge are not discussed.
- H-01: the priority statement was not checked.
- Wording: "Fig. 8" should be Fig. 7 in Sec. 3.1.1; "right panel of Fig. 9" is the bottom panel; "Tab. 2.4" is Table 2; Table 2's total loss is 0.35% on the basis used in its rows; the water line is at 325 GHz rather than "around 320 GHz"; the scan is given as 20 cm and 21 cm.

## 6. References

The forecast paper supports the sensitivity statements and not the r = 0.002 detection level. The feedhorn paper supports the design band and plating as a method, leaves the Array 1 history unclear, and reports no VNA cutoff values after re-plating, although Sec. 3.1.3 cites it for VNA measurements of the shift. The Mod-Cam cryogenic paper supports the cooldown comparison and the negligible-fluctuation argument. The absorber paper measures well below 350 GHz. The 280 GHz readout paper is a sound precedent for the mapping and FTS methods. The 280 GHz array paper (noise knee) could not be opened. All sources read were preprints.

## 7. Methods

Sound: physical yield accounting, resonator trimming, slow thermal stability, passband detector selection through the deployment filters. Gaps: two-array scope not carried to the summaries; no loading measurement with the yield; no placement-error distribution; one resonator for noise; unvalidated beam mapping; no FTS uncertainty; no data availability statement.

## 8. What would settle the open questions

1. Say which arrays were tested, or report all three (I-1).
2. Qi or optical loading from the cooldown, and responding, uncollided detectors per array (I-2).
3. Beam-mapper positions compared with the LED map, with residuals and the cut rule (I-3).
4. Plating record and VNA cutoffs for each feedhorn array, with FTS uncertainty (D-02, D-03, G-06).
5. Correct the attenuator placement and the cross-references; give a histogram of post-trim deviation and the design band edges.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: most sensitive dust polarization forecast | established |
| E-04: stable performance at 100 mK | established |
| F-03: testing of the fully integrated module | established in part |
| F-04: high yield under realistic loading | established in part |
| F-05: detectors located with a translating source | established in part |
| G-04: passband comparable to design | established |
| G-05: re-plating confirmed by module passbands | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Absorption of the tiles at 350 GHz | 2 | Partially Supported | Minor | High |
| A-02 | Attenuator placement | 1 | Contradicted | Minor | High |
| A-03 | Array construction | 1 | Supported | none | Medium |
| A-04 | Detector count | 1 | Partially Supported | Minor | High |
| B-01 | Sensitivity forecast | 2 | Supported | none | Medium |
| B-02 | Factor of two over Planck | 2 | Supported | none | Medium |
| B-03 | Detection of r = 0.002 | 2 | Unsupported | Minor | Medium |
| C-01 | Flat noise of the witness resonator | 2 | Supported | none | Medium |
| C-02 | Capacitor geometry and 1/f noise | 2 | Unsupported | Minor | Medium |
| C-03 | Collided fraction before trimming | 1 | Supported | none | High |
| C-04 | Cause of the radial pattern | 2 | Partially Supported | Minor | Medium |
| C-05 | Targeting after editing | 2 | Supported | none | High |
| C-06 | One-percent frequency targeting | 2 | Contradicted | Minor | High |
| C-07 | Collision reduction | 2 | Supported | none | Medium |
| C-08 | Equivalent of a fourth array | 2 | Partially Supported | Minor | High |
| C-09 | Editing losses | 1 | Supported | none | High |
| C-10 | Scalability of editing | 2 | Supported | none | Medium |
| D-01 | Array 1 low edge at NIST | 1 | Supported | none | High |
| D-02 | Agreement with the VNA cutoff | 1 | Unsupported | Minor | Medium |
| D-03 | Which arrays were replated | 1 | Partially Supported | Minor | Medium |
| E-01 | Cooldown time | 1 | Supported | none | High |
| E-02 | Cooldown compared with 280 GHz | 1 | Supported | none | High |
| E-03 | 80 mK base temperature | 1 | Unsupported | Minor | Medium |
| E-04 | Stable 100 mK operation | 1 | Supported | none | High |
| E-05 | Week-long stability | 1 | Supported | none | Medium |
| E-06 | RMS temperature variation | 1 | Supported | none | High |
| E-07 | Within 20 percent of 280 GHz | 1 | Partially Supported | Cosmetic | High |
| E-08 | Thermal fluctuations negligible | 1 | Supported | none | Medium |
| E-09 | Prime-Cam cooling margin | 1 | Cannot Evaluate | Minor | Low |
| F-01 | Resonators found | 2 | Supported | none | Medium |
| F-02 | Found yield against uncollided yield | 2 | Partially Supported | Minor | Medium |
| F-03 | Fully integrated module | 1 | Partially Supported | Major | High |
| F-04 | High yield under realistic loading | 2 | Partially Supported | Major | High |
| F-05 | Locating detectors with the beam mapper | 2 | Partially Supported | Major | High |
| G-01 | Band centre | 1 | Supported | none | High |
| G-02 | Low-edge cutoffs | 2 | Supported | none | Medium |
| G-03 | High-edge cutoff | 2 | Supported | none | High |
| G-04 | Passband against design | 1 | Supported | none | Medium |
| G-05 | Re-plating confirmed by module passbands | 2 | Supported | none | Medium |
| G-06 | Run-to-run agreement | 1 | Unsupported | Minor | High |
| G-07 | Overlap with the upper water line | 1 | Supported | none | High |
| G-08 | FTS alignment | 1 | Unsupported | Minor | Medium |
| H-01 | First report | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Austermann et al., silicon-platelet feedhorns (arXiv:2604.22075) | full_text | confirmed |
| C-002 | Lin et al., Mod-Cam cryogenics (arXiv:2509.25018) | full_text | confirmed |
| C-003 | Xu et al., metamaterial absorber (arXiv:2010.02233) | full_text | confirmed |
| C-004 | Patel et al., 280 GHz readout (arXiv:2510.06491) | full_text | corrected |
| C-005 | CCAT science forecasts (arXiv:2107.10364) | full_text | confirmed |
| C-006 | Vaskuri et al., 280 GHz arrays (doi:10.1117/1.JATIS.11.2.026005) | metadata | unverified |
| C-007 | Laser-micromachined feedhorns (arXiv:2608.12577) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the cited works were not opened; arXiv preprints were read.
- The 280 GHz array paper (ref. [18]) was not reached: publisher record only, no arXiv listing found, repository host blocked.
- Figures of the cited feedhorn paper were inspected in Phase 7 and include no cutoff plot; figures of the laser-micromachined feedhorn preprint were not inspected.
- References [2]-[9], [12], [13], [15]-[17], [19]-[23], [25]-[29] were not checked.
- Values read from Figs. 7, 9 and 12 carry the stated reading uncertainties.
- No raw data were available.
