# Review of "Reprogrammable spin-wave filtering via S-state/vortex switching in a YIG/CoFeB nanodisk magnonic crystal"

| | |
|---|---|
| Paper | arXiv:2612.04253v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that setting CoFeB nanodisks on a 63 nm YIG film into one of two magnetic states, at the same 36 mT bias, changes which spin-wave frequencies pass. That central effect holds: two independent measurements show it, and an 11 mT condition where both histories give the same state gives the same spectrum. Several quantitative and mechanistic statements are stronger than the evidence. The plotted curves give an amplitude contrast of about 4 to 5 at 2.73 GHz, not 8. The near-tenfold change in field applies to the out-of-plane component only. The band calculation is shown without mode profiles, so which modes hybridize is not established. The single most important point is the 2.73 GHz contrast, since it is one of the two numbers behind the "order of magnitude" headline.

**In plain language.** Tiny magnetic disks placed on a magnetic film can be left in one of two magnetic patterns, and the choice changes which signal frequencies get through the film. The experiment shows this convincingly. The size of the effect is smaller than stated at one of the two quoted frequencies. The explanation of exactly why it happens is only partly shown.

## 2. What the paper establishes

- Two history-dependent disk states exist at one field (A-01; the loop, Fig. 1(b)).
- The states give different spin-wave gap frequencies at 36 mT, seen in both VNA transmission and SNS-MOKE imaging (C-04, D-02, F-01, F-02). At 11 mT, where both histories give a vortex, the spectra agree (C-03), which is a useful null test.
- The two states are complementary in the sense that each has a stop window inside a transmitting range of the other (C-06), and the S state is the more strongly modulating one (B-02).
- At 2.84 GHz the vortex state transmits about ten times more amplitude than the S state (C-07); at 2.6 GHz the S state transmits about half as much as the vortex state (C-09); the stop window moves by about 0.1 GHz (C-10).
- The incident wavelengths in the two sets of maps are the same, so the film sits at the same field in both (D-03); transmitted waves stay coherent (D-05); 2.62 GHz passes in both states (D-01).
- The simulated out-of-plane field is about nine times larger in the S state (B-01), and the S-state field pattern is as described (B-04). The calculated S-state fundamental is shifted up by about 0.2 GHz (E-03), and the vortex-state anticrossing near 2.7 GHz is consistent with a second-order transverse mode (E-02).
- The gaps sit far from the zone boundary, so they are not first-order Bragg gaps (C-13).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The contrast at 2.73 GHz is smaller than stated (C-08, C-14)

The vector curves of Fig. 2(f) give an S to vortex amplitude ratio at 2.73 GHz of 4.6, 4.8 and 4.0 for averaging half-widths of 2, 6 and 12 MHz, or 5.6, 5.9 and 4.8 after subtracting the noise floor seen below 2.50 GHz. The quoted value of about 8 is reached only near 2.72 GHz, at single samples or with the floor subtracted. The summary says the order-of-magnitude contrast is confirmed by imaging and simulation too. That holds at 2.84 GHz (simulation about 12, images about 7). At 2.73 GHz the images give about 2.5; the simulated curves give about 2.6 there but far more than 10 at their own stop window near 2.744 GHz. The image estimate assumes a linear colour scale. The 2.84 GHz figure stands (C-07). Stating the frequency, averaging and baseline behind each ratio, with repeat sweeps, would resolve it.

![Measured and simulated spectra at 36 mT](figures/fig2f_crop.png)

*Compare the red (S) and blue (vortex) thin curves at 2.73 GHz with those at 2.84 GHz. From Fig. 2(f) of Hyun et al., arXiv:2612.04253v1; cropped.*

#### I-2: The order-of-magnitude change applies to one field component (B-03)

Mapping Fig. 1(c) and (e) onto their colour bar (about ±2 mT), the in-plane field spans 0.3-80 mT in the S state and 0.3-53 mT in the vortex state around a 36 mT bias. Peak-to-peak, the ratio is 1.5; peak enhancement, 2.6; rms deviation, 1.9. Only the out-of-plane component differs ninefold (89 against 10 mT). The in-plane component is along the bias and sets the local resonance to first order. Calling the vortex state weakly modulated is true relative to the S state (B-02, Fig. 4). Fourier amplitudes of each component for both states, at a stated depth, would settle this.

![In-plane effective field, S state and vortex state, on the same colour scale](figures/fig1ce_inplane.png)

*The vortex state (right) still varies strongly around the bias. From Fig. 1(c),(e) of Hyun et al., arXiv:2612.04253v1; embedded images placed side by side with their colour bar, labels added, arrows and outlines omitted.*

#### I-3: The band calculation does not show which modes hybridize (E-01)

The calculated stop windows sit where the measured ones do. But no mode profiles or decoupled branches show which modes hybridize, above all for the strongly non-collinear S state, and no coupling strength is extracted (E-04, E-05, both Minor). Mode profiles at the anticrossings would decide.

## 4. Minor and cosmetic points

- A-02: retention at constant field is asserted, not timed.
- A-06: the downward branch falls steadily from about 37 mT, so "nucleates at about 18 mT" describes the end of a range.
- A-08: disk thickness is 34 nm on p. 2 and 33 nm on p. 4 (cosmetic).
- C-06 (Supported, wording): the passbands of the two states overlap over much of 2.67-3.00 GHz and both transmit at 2.62 GHz; only the stop windows are complementary.
- E-04: the gap's mode label is not shown. S-state transmission below the calculated band edge (2.53-2.67 GHz) has no band in Fig. 4(a), though the finite-array simulation reproduces it.
- E-05: the static-field upshift also moves the gaps, not only coupling strength.
- B-05: one field arrow near the vortex core points against the bias.
- B-06, B-07: no calculation separates dynamic from static coupling, or topology from net moment.
- B-08: the data used to fit Aex = 4.2 pJ/m are not shown; an estimate shows the gap frequencies move by about 100 MHz between 3.7 and 4.2 pJ/m.
- B-09: Ref. 48 supports Aex = 16 pJ/m but uses µ0Ms = 1.7 T, not the 1.15 MA/m adopted; Ref. 47 was not read [C-003].
- C-05: the 21 mT mixed-population reading has no pure S-state endpoint to compare with.
- C-11: simulated stop windows are offset by tens of MHz and the S-state low window is wider.
- D-04: the map wavelengths imply a film resonance of 2.57 GHz, about 45 MHz above the value at 36 mT, equivalent to about 1 mT. The offset is common to both states and does not affect the S against vortex comparison.
- F-03: the statement that the earlier study's disks were always in the vortex state is contradicted by its preprint, whose field sweeps pass through the S state [C-001]. The published version has a correction that could not be read.
- F-05: only a single preparation per state is shown; no cycling, insertion loss or memory function.

## 6. References

Ref. 26 supports the hybridization mechanism for vortex disks, not the statement that its disks were always vortex; it was read as a preprint, and the text of its 2026 correction was not read [C-001]. Ref. 40 supports its use [C-002]. Ref. 48 supports the exchange constant only [C-003]. Ref. 33 (abstract) supports the related-concept use [C-004]. Ref. 52 supports the multi-lobe antenna picture [C-006]. Ref. 47 was not read.

## 7. Methods

Sound: a bare-film reference, an 11 mT null, two experimental techniques, experiment overlaid with simulation, and drive power in the linear regime. Gaps: no stated S21 processing, uncertainties or repeats; disk states not imaged; 5 nm transmission cells exceed the CoFeB exchange length of 4.4 nm, a length scale the MuMax3 paper asks cells to stay below [C-007]; excitation region and field depth differ or are unstated; no data or code statement.

## 8. What would settle the open questions

1. Release the S21 traces with the processing and the ratio definition, plus repeat sweeps (I-1).
2. Plot line cuts or Fourier amplitudes of each field component at a stated depth (I-2).
3. Image the disks at 36 mT on both branches, and show mode profiles at the anticrossings (I-3).
4. Cycle S, vortex, S repeatedly and report insertion loss.
5. Report the field calibration of the imaging set-up and the Aex fit.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Two textures at one field | established |
| B-01: Out-of-plane field ratio | established |
| B-02: Strong versus weak modulation | established |
| B-03: Order-of-magnitude field depth | established in part |
| C-04: Texture reconfigures the gaps | established |
| C-06: Complementary spectra | established |
| C-07: Contrast at 2.84 GHz | established |
| C-08: Contrast at 2.73 GHz | established in part |
| C-14: Order-of-magnitude contrast confirmed three ways | established in part |
| D-02: Imaging shows state-selective filtering | established |
| E-01: Bands explain the filtering | established in part |
| F-01: Texture as a control parameter | established |
| F-02: Degree of freedom established | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two textures at one field | 2 | Supported | none | High |
| A-02 | State retention | 1 | Partially Supported | Minor | Medium |
| A-03 | Spacer isolates exchange | 1 | Supported | none | Medium |
| A-04 | Geometry from AFM | 1 | Supported | none | High |
| A-05 | S state on the way down | 1 | Supported | none | Medium |
| A-06 | Nucleation field | 1 | Partially Supported | Minor | Medium |
| A-07 | Annihilation field | 1 | Supported | none | High |
| A-08 | Thinner disks lower the fields | 1 | Partially Supported | Cosmetic | High |
| B-01 | Out-of-plane field ratio | 2 | Supported | none | Medium |
| B-02 | Strong versus weak modulation | 2 | Supported | none | Medium |
| B-03 | Order-of-magnitude field depth | 2 | Partially Supported | Major | High |
| B-04 | S-state field landscape | 1 | Supported | none | High |
| B-05 | Vortex in-plane field stays aligned | 1 | Partially Supported | Minor | High |
| B-06 | Dynamic coupling is reconfigured | 2 | Unsupported | Minor | Medium |
| B-07 | Topology is the degree of freedom | 2 | Unsupported | Minor | Medium |
| B-08 | Fitted YIG exchange constant | 1 | Cannot Evaluate | Minor | High |
| B-09 | CoFeB parameters from literature | 1 | Partially Supported | Minor | Medium |
| C-01 | Gaps that follow the field | 1 | Supported | none | High |
| C-02 | Maps diverge at intermediate fields | 1 | Supported | none | High |
| C-03 | Spectra coincide at 11 mT | 1 | Supported | none | High |
| C-04 | Texture reconfigures the gaps | 2 | Supported | none | High |
| C-05 | Mixed population at 21 mT | 2 | Unsupported | Minor | Medium |
| C-06 | Complementary spectra | 2 | Supported | none | Medium |
| C-07 | Contrast at 2.84 GHz | 2 | Supported | none | High |
| C-08 | Contrast at 2.73 GHz | 2 | Partially Supported | Major | High |
| C-09 | Half transmission at 2.6 GHz | 1 | Supported | none | High |
| C-10 | Two-state filter with 110 MHz shift | 2 | Supported | none | Medium |
| C-11 | Simulations reproduce the bands | 2 | Partially Supported | Minor | High |
| C-12 | Antenna dip in the bare film | 1 | Supported | none | Medium |
| C-13 | Eight periods suffice | 1 | Supported | none | Medium |
| C-14 | Order-of-magnitude contrast confirmed three ways | 2 | Partially Supported | Major | Medium |
| D-01 | Both states transmit at 2.62 GHz | 1 | Supported | none | High |
| D-02 | Imaging shows state-selective filtering | 2 | Supported | none | High |
| D-03 | Texture is the only switching variable | 2 | Supported | none | Medium |
| D-04 | Imaging field | 1 | Partially Supported | Minor | Medium |
| D-05 | Coherence of transmitted waves | 1 | Supported | none | High |
| E-01 | Bands explain the filtering | 2 | Partially Supported | Major | Medium |
| E-02 | Vortex-state anticrossing | 2 | Supported | none | Medium |
| E-03 | S-state fundamental upshift | 2 | Supported | none | High |
| E-04 | S-state bands consistent with spectrum | 2 | Partially Supported | Minor | Medium |
| E-05 | Texture sets coupling strength | 2 | Partially Supported | Minor | Medium |
| F-01 | Texture as a control parameter | 2 | Supported | none | High |
| F-02 | Degree of freedom established | 2 | Supported | none | Medium |
| F-03 | Earlier work was always vortex | 1 | Contradicted | Minor | Medium |
| F-04 | Stripe phase shifter citation | 1 | Supported | none | High |
| F-05 | Towards filters, memory, neuromorphic | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hyun et al., Phys. Rev. Applied 26, 044042 (2026), read as arXiv:2605.04774v1 | full_text | confirmed |
| C-002 | Lutsenko et al., Appl. Phys. Lett. 126, 082406 (2025), preprint | full_text | confirmed |
| C-003 | Mouhoub et al., Phys. Rev. Materials 7, 044404 (2023), preprint | full_text | confirmed |
| C-004 | Szulc et al., ACS Nano 16, 14168 (2022) | abstract | confirmed |
| C-006 | Qin et al., Phys. Rev. B 98, 224422 (2018), preprint | full_text | confirmed |
| C-007 | Vansteenkiste et al., AIP Advances 4, 107133 (2014), preprint | full_text | confirmed |

For the preprint reads, the relevant passages were located by text search and read.

## Appendix C: Limits of this review

- Values from Figs. 1-3 were taken from vector paths and embedded images with scripts; the colour-map mappings assume a linear scale.
- The raw data are not available.
- Ref. 26 was read only as a preprint; its published version and correction could not be opened (publisher returned HTTP 403). F-03 rests on the preprint.
- Ref. 47 and the background references were not read.
- The dispersion and exchange estimates are lowest-order thin-film formulas that neglect anisotropy.
- No human has checked this review.
