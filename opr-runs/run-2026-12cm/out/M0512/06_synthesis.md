# Review of "Porosification of the dielectric layer in alternating-current electroluminescence devices enables high-resolution tactile imaging"

| | |
|---|---|
| Paper | arXiv:2611.19384v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper stacks a compressible porous BaTiO3/PDMS layer on a ZnS:Cu electroluminescent film so that pressing on it makes it light up where it is pressed. The working demonstration holds: emission rises with load, and molded patterns are recognizable in the emitted light. The quantitative headline figures do not hold as written. The published 1697 kPa images give an intensity coefficient of variation (CV) of roughly 0.1–0.2 for both pore sizes, not 0.08 against 0.009. Lines of nominal 100 µm width appear about 0.5 mm wide, the same as 200 µm lines. The role of porosity is not isolated, and the thin laminated camera assembly has not been shown.

**In plain language.** The authors made a flexible sheet that glows where something presses on it, and a camera can read the pattern. That part works. It is much less clear that it can tell apart details as fine as 0.1 mm, or that smaller pores make it nine times more even. The thin, all-in-one version is still an idea.

## 2. What the paper establishes

- Pressure-dependent light from a pixel-less porous stack, with recognizable images of relief molds, without illumination or inverse reconstruction (A-01, E-02), with neighbouring strokes about 0.9 mm apart separated (E-03).
- A nonlinear rise of emission with series capacitance that shifts with drive voltage and frequency (B-01), measured directly with a variable capacitor.
- BaTiO3 loading raises the capacitance change from about 45 to 215 pF (B-03) and gives visibly stronger emission, detectable at 56 kPa for the 2:1 layer (C-01). The four-loading series is a sound internal control for the filler.

In narrower form: trends with curing ratio, thickness and cycling on single devices (C-03, C-04, C-05), fewer dark patches in the small-pore device shown (D-03), and camera readout of the emission from below (E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The ninefold uniformity figure does not match the images (D-04)

Fig. 3I gives CV of about 0.072 (large pores) and 0.008 (small) at 1697 kPa. Measured on the Fig. 3E, F images, standard deviation over mean of the grey level is 0.20, 0.16 and 0.11 (large) and 0.18, 0.13 and 0.10 (small) within 0.85, 0.65 and 0.40 of the disc radius. Block averaging changes this little. The ratio is about 1.1–1.25. Removing a smooth brightness trend from each disc, the most favourable processing tried, gives 0.15–0.09 (large) and 0.067–0.045 (small), a ratio of about 2, still far from 0.009 and ninefold. A CV of 0.009 would mean a scatter of about 1.3 grey levels on a mean of 140, while the small-pore disc shows a clear gradient.

The limit of this check: it uses compressed, possibly contrast-adjusted figure panels. The paper does not define the CV, its region or its input frames. Raw frames and code would settle it. If they reproduce 0.009 on a full-disc region, this finding is wrong.

![The two 1697 kPa discs with grey level along a horizontal line](figures/uniformity_1697kPa.png)

*The lines vary by tens of grey levels in both devices. From Fig. 3E, F of Gu et al., arXiv:2611.19384v1; cropped, with a sampling line and profile plots added.*

### 3.2 Major

#### I-2: 100 µm resolution is not shown (E-01)

Fig. 4D–F, measured on the published images with their 5 mm bars: stripes are about 0.5 mm wide for nominal 100 µm lines (pitch about 1 mm), 0.54 mm for 200 µm lines and about 0.9 mm for 500 µm lines. A narrow ridge can be detected however broad the blur, so this shows detection, not resolution. The stripe tests separate nothing closer than about 1 mm; the finest separated detail found, in the QR code of Fig. 4J, is about 0.6 mm. In Fig. 4I the labels 61–176 µm are widths of clipped flat tops; half-maximum widths are 0.35–0.5 mm, and the axis called height is light intensity. Line pairs with gaps down to 0.1 mm would settle it.

![Line profiles of the three stripe images](figures/line_profiles.png)

*Compare the peak widths for the 100 and 200 µm molds. From Fig. 4D–F of Gu et al., arXiv:2611.19384v1; cropped, with column-averaged grey-level profiles added.*

#### I-3: Porosity and pore size are not isolated (A-02, D-02, D-03)

There is no solid-layer device, so the title's attribution to porosification is untested, and earlier electroluminescent imagers work without it [C-001, C-002]. The large- and small-pore layers have no reported particle sizes, porosity, thickness or capacitance, and there is one device of each. The "SEM" images of Fig. 3C, D look like optical micrographs and have unlabelled scale bars. A solid control and matched, replicated pore-size series would resolve this.

#### I-4: The strain scale and the simulations (B-04, D-01)

The recipe implies a porosity of about 0.56 (assumed densities 6.0, 1.03 and 1.66 g/cm³ for BaTiO3, PDMS and citric acid), yet strains of 90–95 % are reported. Without densities: 95 % strain at constant or rising permittivity needs a capacitance ratio of at least 20, and Fig. 2B reaches about 12 (this assumes the measured electrode, whose area is not given, lay mostly under the indenter). The pore-size simulations use different colour scales and strain sets. The Fig. 2H overlay uses two free axes, takes its inputs from the experiment and implies a linear intensity–field law unlike the paper's own. The mechanism by capacitance rise is plausible but not tested against emissive-layer compression or interface air gaps.

#### I-5: Compact contact imaging is not shown (E-04)

No laminated device appears. §4 names a CMOS camera part "integrated underneath" with no optics or stand-off, and the imaged areas are 12–20 mm across. The paper words the point as an expectation and §3 says integrated devices remain to be evaluated, but thickness, field of view and resolution of a laminated, lensless assembly are all unmeasured. A 5 mm microlens tactile sensor exists [C-003], so "substantially thinner than conventional" needs qualification, although that research design may not count as conventional. A thin assembly remains a reasonable prospect.

## 4. Minor and cosmetic points

- §1 says existing approaches compromise spatial imaging fidelity (F-01, judged Contradicted). Ref. [11] reports above 1000 dpi from solution-coated films [C-001] (DC, not AC, electroluminescence) and ref. [12] 30 µm [C-002], both far finer than the images here. The sentence should be corrected; the difference in pressure range (1.7 MPa here, 180 kPa in [12]) is a fair distinction to draw. No conclusion rests on it.
- "Direct CMOS readout has been demonstrated" (E-05): camera readout from below is shown, but lens and stand-off are not described.
- The 95 % strain labels of Fig. 2E (B-05) conflict with the recipe (see I-4); the rise of emission with load does not depend on them.
- Fig. 4I plots light intensity as "Height (mm)", with clipped tops and micrometre labels that match the flat tops; the three peaks are nevertheless separated (E-03).
- Drive voltage and frequency for all pressure experiments are not stated; nor are camera exposure and gain.
- The capacitance window (B-02) depends on emitter area, which is not given; identical curves are shaded differently in Fig. 1E and F.
- Interconnected porosity is not demonstrated by one section (A-03).
- Grey values are said to follow spectral intensity, but no comparison is plotted (C-02).
- Factors from curing ratio and thickness rest on single devices; nominally identical devices differ by 1.7× (C-03, C-04).
- The cycling load is not stated; about 1300 cycles is short for "high robustness" (C-05).
- The simulation potential and material constants are not given (B-06).
- "Completing interest" should read "Competing interest".

## 6. References

[11] and [12] were read in full. [12] supports the mention of resistance modulation, and neither supports the statement that existing approaches lose imaging fidelity. The other references are background and were not checked.

## 7. Methods

Sound: the variable-capacitor measurement and the filler-loading series. Gaps: unstated drive and camera settings; undefined image processing, including intensity shown as "height"; no replicates; strain measurement not described; simulation not independent; no data or code deposit.

## 8. What would settle the open questions

1. Raw 1697 kPa frames and CV code (**resolves I-1**).
2. Line-pair or edge-response test, with camera resolution measured separately.
3. Solid-layer control; matched and replicated pore-size devices.
4. Thickness–load and porosity measurements.
5. Simulation on equal scales; a no-free-parameter prediction of intensity against pressure.
6. A photographed, sectioned, laminated prototype.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: self-emissive pixel-less porous ACEL imaging | established |
| A-02: porosification as the strategy | established in part |
| B-01: nonlinear capacitance window | established |
| D-03: pore-size engineering suppresses deficiencies | established in part |
| D-04: ninefold uniformity improvement | contradicted |
| E-01: faithful imaging down to 100 µm | established in part |
| E-02: complex patterns without reconstruction | established |
| E-04: < 5 mm assembly, thinner than conventional | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Here we introduce a self-emissive tactile imaging strategy b… | 2 | Supported | none | High |
| A-02 | This work establishes dielectric-layer porosification in ACE… | 2 | Partially Supported | Major | Medium |
| A-03 | Scanning electron microscopy (SEM) revealed interconnected p… | 1 | Partially Supported | Minor | Medium |
| B-01 | We identify a nonlinear capacitance-dependent emission windo… | 1 | Supported | none | High |
| B-02 | Under these conditions, the window extends approximately fro… | 1 | Partially Supported | Minor | High |
| B-03 | At a BaTiO3-to-PDMS ratio of 2:1, capacitance increased from… | 1 | Supported | none | High |
| B-04 | The simulated electric-field enhancement followed the experi… | 2 | Unsupported | Major | Medium |
| B-05 | Spectroscopic measurements of this composition revealed incr… | 1 | Partially Supported | Minor | Medium |
| B-06 | For electric-field analysis, the bottom electrode was ground… | 1 | Partially Supported | Minor | High |
| C-01 | The BaTiO3-free device remained weakly emissive even at 1.70… | 1 | Supported | none | High |
| C-02 | Grayscale signals extracted from CMOS images followed the sa… | 1 | Unsupported | Minor | High |
| C-03 | Increasing the PDMS base-to-curing-agent ratio from 5:1 to 2… | 1 | Partially Supported | Minor | Medium |
| C-04 | Reducing the dielectric thickness from 1447 to 575 μm increa… | 1 | Partially Supported | Minor | High |
| C-05 | The device also maintained reproducible periodic emission ov… | 1 | Partially Supported | Minor | High |
| D-01 | These results suggest that pore size governs not only the pr… | 2 | Partially Supported | Major | Medium |
| D-02 | To verify this prediction, porous dielectrics with distinct … | 1 | Partially Supported | Major | High |
| D-03 | Pore-size engineering further suppresses local emission defi… | 2 | Partially Supported | Major | Medium |
| D-04 | At approximately 1.70 MPa, the CV decreased from 0.08 for th… | 2 | Contradicted | Critical | Medium |
| E-01 | enabling faithful imaging of contact features down to 100 μm… | 2 | Partially Supported | Major | High |
| E-02 | The continuous electroluminescent interface also reproduces … | 1 | Supported | none | High |
| E-03 | Intensity profiles across representative features revealed t… | 1 | Supported | none | High |
| E-04 | Direct lamination of the ACEL device onto a complementary me… | 2 | Partially Supported | Major | Medium |
| E-05 | Although direct CMOS readout has been demonstrated, the imag… | 2 | Partially Supported | Minor | Medium |
| F-01 | Yet these approaches offer limited control over pressure-dep… | 2 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al., Nat. Commun. 11, 663 (2020) | full_text | confirmed |
| C-002 | Wu et al., Nat. Commun. 17, 6886 (2026) | full_text | confirmed |
| C-003 | Chen et al., arXiv:2204.08691 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data; widths and CV were measured on the figure panels of the PDF (compression and display adjustments unknown).
- Material densities used for porosity are recalled handbook values, not checked against a source in this run; the capacitance-ratio argument does not use them.
- The camera part's datasheet was not found.
- References other than [11], [12], [17] were not checked; prior-art search was brief, so novelty is not judged.
- No supplementary material exists for this version.
