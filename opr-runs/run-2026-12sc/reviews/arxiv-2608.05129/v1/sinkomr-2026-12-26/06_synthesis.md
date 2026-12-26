# Review of "A waveguide spectrometer for high-resolution millimeter-wave imaging"

| | |
|---|---|
| Paper | arXiv:2608.05129v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper is a progress report on SWISS, a design for a vacuum-waveguide filterbank spectrometer: a WR6 contactless pin flange measured across 110–170 GHz, SEM sections of etched and metallized silicon, field simulations, and a one-resonator prototype not yet measured. The flange result is real and useful: it removes large gap-induced losses over most of the band. The main limit is that several conclusions go further than the data. The flange's tolerance is shown only for axial gaps, not for the misalignment it is designed to absorb; no enclosed waveguide is shown; and the promised gains in resolution and efficiency have no spectrometer measurement or full comparison behind them.

**In plain language.** The authors are building a small device that splits millimetre-wave light into colours for astronomy. One connector part has been tested and mostly works. The colour-splitting part has been made but not yet measured, so how well it performs is not known.

## 2. What the paper establishes

- A WR6 pin flange was machined and measured; with it, |S21| stays near 0 dB for 10–50 µm axial gaps except around 160 GHz (D-01, D-04, D-05). The paired with/without sweep is a clear way to show this.
- The quoted skin depths recompute correctly: 160 nm and 226 nm for Au, 129 nm for superconducting Nb, 415 nm and 586 nm for normal Nb (E-04, E-05).
- Nb on an imaged WR3-process wall is about 650 nm thick (E-13), and a one-resonator WR6 wafer pair was made (E-09). The paper itself reports that Au coverage of the WR6 sidewalls is incomplete (E-10).
- The layout is geometrically able to move the filterbank out of the focal plane (B-02); the architecture is a new combination among the sources read (A-04); the cited vacuum-waveguide prototypes exist (A-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Tolerance is shown for axial gaps only, not for misalignment (B-03)

§2.1 says the choke prevents leakage between waveguides that are misaligned or gapped. §3 and Fig. 5a vary only the axial gap (10–50 µm), with the parts aligned laterally. Lateral offset, tilt, reflection (S11) and leakage were not measured, although differential contraction of Al and Si is the stated reason for the design. The claim is established for small axial gaps, except near 160 GHz, where the paper itself reports a dip. Offset and tilt sweeps would settle it.

![Measured S21 with and without the flange](figures/fig5a.png)

*Compare the traces near 160 GHz: the blue and purple (with flange) dip while the orange and red (without) stay at 0 dB. From Fig. 5a of Tan et al., arXiv:2608.05129v1; cropped to panel (a).*

#### I-2: Feasibility rests on cross-sections, not on a working guide (E-08)

Single sections show metal on etched walls. No enclosed guide, loss measurement or depth profile is shown, the bonding step is not shown, and WR6 coverage is stated to be incomplete. The paper defers more characterization to a forthcoming paper. A NIST group whose work the paper cites reports that DRIE waveguides metallized by sputtering alone were very lossy because scallop undersides stay bare, and that electroplating was needed ([Koc et al.](https://arxiv.org/abs/2511.02756), measured Qloss = 1116 for electroplated Au). That bears on the sputtered-Nb and e-beam-Au routes here. A loss-per-length measurement of a closed guide from each route would settle it.

#### I-3: Performance gains over current spectrometers are not yet shown (A-01, A-05)

No spectrometer has been measured. Removing the dielectric is a sound reason to expect higher loss Q, and the paper's best evidence for resolution is Fig. 3b, where one simulated resonator reaches Q of about 1050 (Au) and 6400 (Nb) at weak coupling, under unstated settings. The simulated ten-channel bank (Fig. 4) has Q of roughly 1.2e2 to ≳5e2 (read from the figure), with peak channel power 0.40–0.56. For comparison, DESHIMA 2.0 was [designed for F/ΔF ≃ 500](https://arxiv.org/abs/2110.14656) and a [NIST Si waveguide filter measured R = 263](https://arxiv.org/abs/2511.02756).

The Fig. 1 caption's "order of magnitude improvement in sensitivity" has no calculation; the curves shown are for a [hypothetical 64-pixel space instrument](https://arxiv.org/abs/1909.01591). At the filterbank stage, [SPT-SLIM expects about 60 % efficiency](https://arxiv.org/abs/2111.04631), so even a lossless bank would gain at most about 1.7 there (calculation: 1/0.6, photon-noise-limited detectors). Whole-instrument efficiencies are much lower (DESHIMA 2.0: 8 % baseline, 16 % goal), and denser packing could raise mapping speed, but the paper gives no loss budget or pixel count. A sensitivity estimate with common assumptions, and measured Q and efficiency, would settle it.

## 4. Minor and cosmetic points

- D-03: "significantly improved across the band" holds over most of it. Near 158–163 GHz the open joint stays within about 0.05 dB of 0 while the flange joint dips by 0.18, 1.17 and 2.55 dB at 10, 30 and 50 µm (Fig. 5a). The paper states the dip; it should also say that the open joint does better there. Traces reaching +0.65 dB show residual standing waves in the normalization.
- D-07: that the dip comes from the pin dimensions and can be moved out of band is not shown. A sweep over pin height, width, pitch and wall diameter would settle it. One candidate (hypothesis): the pin pitch looks to be about 0.9 mm in the photograph, near half a wavelength at 165 GHz.
- E-07 (contradicted): §4.1 says both coatings exceed the minimum thickness; Au's minimum is 160 nm and Fig. 6b gives 142–235 nm (mean of four labels 204 nm). At 142 nm (0.89 δ) the calculated surface resistance is about 19 % above bulk, and Au is only for room-temperature prototypes, so the sentence needs correcting but little follows from it.
- A-02: "fundamentally limited … microstrip" is too broad; µ-Spec is a diffractive design with about 90 % design efficiency.
- B-05: "b < a < d" fails for the built 1 mm × 1.573 mm cavity (d < a = 1.651 mm) and for channels above about 128 GHz. TE101 is still dominant.
- C-01, C-02: Fig. 3b's simulation settings are not given. At 700 µm the 40 and 60 nm rms curves fall below half the smooth Nb value, which a roughness factor capped at 2 on conductor loss could not produce (cap recalled from the Hammerstad–Jensen model, not verified). The simulated roughness (≤60 nm) does not cover the WR6 walls (≈300 nm scallops, about 100 nm rms if rms ≈ peak-to-valley/3).
- D-02: the function of the circular wall is not measured or simulated.
- D-06: the simulation said to match the dip is not shown.
- E-01: no bonded guide or finished WR3 device is shown.
- E-03: 140 nm is a scallop depth from two points, not a roughness.
- E-06: the 200 nm sputtered seed means Fig. 6b does not isolate what electroplating added.
- E-11: the smoothing comparison is qualitative and from different views. Removing about 0.9 µm of Si per wall shifts a 132 GHz cavity by about 0.08 GHz (calculation); allow for it in the mask.
- E-12: the 20 µm alignment has no measurement.
- Eq. 4 is misprinted (σ2 multiplies the bracket); the result, Eq. 7, is right.
- Questions: WR3 half-height is 432 µm but the cavities are 400 µm deep; the Fig. 1 caption says 8.5 K where the source says 8 K; refs [11] and [12] are one work; "0.59 mm" pin distance should say pitch or gap; say whether the Fig. 8 wafers were smoothed.

## 6. References

The WR3 pin-flange paper [13] (abstract only) and the SPT-3G+ detector paper [15] support their use. Nie et al. [9] and Koc et al. [10] are what the paper says they are. SPT-SLIM [6] supports dielectric-limited performance; DESHIMA 2.0 [4] supports the instrument's existence rather than a fundamental limit. Delabrouille et al. [12] supplies the plotted curves, not a SWISS gain. Whether Jung-Kubiak et al. [16] describes the oxidation smoothing could not be checked: only the abstract was reached.

## 7. Methods

- **Flange measurement:** a sound paired comparison with low noise; no S11, repeats, gap-zero uncertainty, tilt or offset.
- **Simulations:** settings not stated; flange simulation not shown.
- **Fabrication metrology:** single sections with few dimensions; no depth profile; WR6 sidewall thickness not given.
- **Assembly and test:** the E-plane split is a sound choice; no RF data; commercial contactless flanges are used, so this test will not exercise the SWISS flange.
- **Availability:** no data or code statement; no uncertainties.

## 8. What would settle the open questions

1. VNA measurement of the WR6 resonator with a through-guide reference: loaded Q, Qloss, efficiency (I-2, I-3).
2. Flange simulation overlaid on data, with a dimension sweep (D-06, D-07).
3. Flange S11 and S21 against offset and tilt, over repeated mounts (I-1).
4. Au and Nb sections at three depths, seed-only against plated (I-2).
5. A sensitivity estimate with stated inputs (I-3).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: gains in resolution, efficiency, coverage | established in part |
| A-04: novel compact design | established |
| B-01: front end and contactless transition as designed | established |
| B-02: out-of-plane, planar, scalable layout | established |
| B-03: choke prevents leakage with misalignment or gap | established in part |
| D-01: WR6 flange made and tested | established |
| E-08: fabrication approach feasible | established in part |
| E-09: WR6 one-resonator prototype fabricated | established |

Headline claims are those the abstract or conclusions carry, directly or through the design and fabrication statements they rest on. D-03 and E-07 are body sentences and are listed in Section 4.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gains over current spectrometers | 3 | Partially Supported | Major | Medium |
| A-02 | Planar designs fundamentally limited | 1 | Partially Supported | Minor | Medium |
| A-03 | Vacuum waveguide prototypes exist | 1 | Supported | | High |
| A-04 | Novel compact design | 2 | Supported | | Medium |
| A-05 | Order of magnitude in sensitivity | 3 | Unsupported | Major | High |
| B-01 | Front end and transition design | 1 | Supported | | Medium |
| B-02 | Out-of-plane scalable layout | 2 | Supported | | Medium |
| B-03 | Choke tolerates misalignment and gap | 2 | Partially Supported | Major | Medium |
| B-04 | Gap-waveguide stop condition | 1 | Supported | | Medium |
| B-05 | TE101 since b < a < d | 1 | Partially Supported | Minor | High |
| B-06 | KIDs like SPT-3G+ | 1 | Supported | | High |
| C-01 | Nb gives higher Q than Au | 2 | Partially Supported | Minor | Medium |
| C-02 | Roughness dependence of Q | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Ten-resonator simulation | 1 | Supported | | High |
| D-01 | Flange made and tested | 1 | Supported | | High |
| D-02 | Wall prevents reflections | 2 | Unsupported | Minor | Medium |
| D-03 | Improved across the band | 2 | Partially Supported | Minor | High |
| D-04 | Loss grows with gap | 1 | Supported | | High |
| D-05 | 0.1–2.5 dB dip at 160 GHz | 2 | Supported | | High |
| D-06 | Dip matches simulation | 2 | Unsupported | Minor | High |
| D-07 | Dip can be moved out of band | 2 | Unsupported | Minor | Medium |
| E-01 | WR3 and WR6 etched, coated, bonded | 1 | Partially Supported | Minor | High |
| E-02 | DRIE process values | 1 | Supported | | Medium |
| E-03 | 140 nm scallop or roughness | 1 | Partially Supported | Minor | High |
| E-04 | Au skin depth | 1 | Supported | | High |
| E-05 | Nb penetration and skin depths | 1 | Supported | | High |
| E-06 | Electroplating metallized sidewalls | 1 | Partially Supported | Minor | Medium |
| E-07 | Au exceeds minimum thickness | 2 | Contradicted | Minor | High |
| E-08 | Fabrication feasibility | 2 | Partially Supported | Major | High |
| E-09 | WR6 prototype fabricated | 1 | Supported | | High |
| E-10 | Scallops prevent full coverage | 1 | Supported | | Medium |
| E-11 | Smoothing reduces scallops | 2 | Partially Supported | Minor | Medium |
| E-12 | 20 µm alignment | 1 | Unsupported | Minor | Medium |
| E-13 | Nb thickness | 1 | Supported | | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-004 | Taniguchi et al., DESHIMA 2.0 | full_text (arXiv) | confirmed |
| C-006 | Karkare et al., SPT-SLIM | full_text (arXiv) | confirmed |
| C-007 | Cataldo et al., µ-Spec | abstract | confirmed |
| C-008 | Bryan et al., WSpec | full_text (arXiv) | confirmed |
| C-009 | Nie et al. | full_text | confirmed |
| C-010 | Koc et al. | full_text (arXiv) | confirmed |
| C-011 | Delabrouille et al. (2021), journal version | abstract | confirmed |
| C-012 | Delabrouille et al. (2019) | full_text (arXiv) | confirmed |
| C-013 | Rahiminejad et al. | abstract | confirmed |
| C-014 | Jung-Kubiak et al. | abstract | unverified |
| C-015 | Dibert et al. | full_text (arXiv) | confirmed |
| C-016 | Hammerstad and Jensen (1980) | metadata | unverified |

## Appendix C: Limits of this review

- Full texts of [13] and [16] were not reached: their repository hosts (Chalmers, NASA NTRS) are not allowed by this session's network settings.
- [4], [6], [10], [12], [15] were read as arXiv versions. Books [14], [17], [20] and refs [18], [19], [21]–[23] were not read; their records, where identifiable, were only checked.
- The Hammerstad–Jensen ceiling on the roughness factor [C-016] is recalled, not verified in this run; no verdict relies on it.
- Values from Figs. 3–5 were read from the embedded images; the pin pitch from a photograph.
- No data or simulation files are available; no supplementary material exists.
