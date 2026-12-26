# Review of "Magnetic Imaging with High Spatial Resolution Using a Single Niobium-Nitride-Based Three-Dimensional Nanobridge Junction"

| | |
|---|---|
| Paper | arXiv:2610.36856v1 |
| Notices on the paper | none found (arXiv page; Crossref record of doi:10.1021/acsnano.5c06397) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews the arXiv version; the published ACS Nano text was not opened.

## 1. Summary

The paper presents a single NbN three-dimensional nanobridge junction on a tip as a scanning magnetometer. Imaging of Abrikosov vortices in Nb is shown convincingly, with a narrowest Gaussian width of 0.53 µm (0.68 µm on the other axis), consistent with the sensor's height above the film. The claim of 80 nm spatial resolution is not established. It rests on one image of a wire array whose visible period is the 280 nm pitch; no edge or two-object response is measured. In the same image the field values average about −23 mT with −10 mT applied, and the modulation is hundreds of times what a thin-wire screening estimate gives, so the voltage-to-field conversion, and possibly the magnetic origin of the contrast, need to be shown. The stated transfer slope of 33 mV/T, which sets the quoted field noise, is also not what the cited plot shows.

**In plain language.** The authors built a very small magnetic sensor and used it to take pictures of tiny whirlpools of magnetic field in a superconductor. Those pictures are good at a scale of about half a micrometre. The paper also says the sensor can see details as small as 80 nanometres, but the picture offered shows a repeating pattern more than three times coarser than that. The numbers in that picture also do not match the magnetic field that was applied.

## 2. What the paper establishes

- A working single-junction probe: a field-dependent V(B) response and voltage-noise floors of 3.3 nV/Hz^1/2 (shielded) and 80 nV/Hz^1/2 (in the scanner), from the plotted spectra (A-07, in that narrower form).
- Vortex images that sharpen as the tip is lowered (B-01), with a y width of 0.53 µm (B-02) set largely by the junction standoff (B-04). Interferometric positioning makes a position-scale error an unlikely source of the x–y difference (B-09).
- Vortex spots appear to shrink as field rises, and at 1 mT overlap of unchanged profiles accounts for the line cut (B-12).
- The 3D-bank effect on the current-phase relation is supported by the cited Al and Nb work (A-03), and the prior lateral-junction work is described correctly (D-04).

## 3. Main problems

### 3.1 Critical

None. Each headline claim that fails as written survives in a narrower form.

### 3.2 Major

#### I-1: The 80 nm resolution is not demonstrated (C-01, C-02, D-02, D-01)

Fig. 4d shows stripes with a period of 276 ± 10 nm (reviewer's measurement), the wire pitch of 200 + 80 nm. Seeing this pattern tests the response at 280 nm, not at 80 nm; the dark bands are about half a period wide, not 80 nm. With hJ = 83 nm + ht, the standoff alone exceeds 80 nm, and the field of a 280 nm period source at z ≥ 122 nm (ht ≥ 39 nm assumed) is already damped to at most 0.065 of its surface value, its second harmonic far more. The comparison with SQUID-on-tip devices (about 50 nm [C-001]) therefore has no established value on the paper's side, and "ultra-high" resolution is shown only at the half-micrometre level by the vortex data. What the image supports: contrast at the 280 nm wire pitch, magnetic if the controls in section 8 bear it out. Resolution would be established by an isolated edge or two features 80 nm apart.

#### I-2: The field values do not check against the applied field (A-09, C-01)

Applied field in Fig. 4d is −10 mT; the colour scale runs from −30 to −17.5 mT and the panel mean is about −23 mT. The screening field of a periodic strip array averages to zero over a period, so for the array alone the mean should be −10 mT; flux focusing by nearby superconducting structures or a remanent field could shift it, but neither is measured. The column-averaged modulation has a 2.3 mT fundamental. For 6 nm NbN wires (assumed from a cited detector paper [C-005]; the imaged wires' thickness is not given) and λ = 200–500 nm (assumed), a thin-strip calculation gives about 0.0005–0.003 mT at 122 nm height. The V(B) curve of probe 1 has its minimum near −19 mT, inside the plotted range; probe 2's curve is not shown. In Fig. 3a, image backgrounds also do not follow the cooling field one to one. So absolute field measurement is contradicted by the plotted values, and the stripe amplitude is unexplained. Publishing both probes' V(B), the inversion, and a retracted-probe field sweep would settle it.

#### I-3: Ic(B) is not monotonic about zero field (A-01)

Fig. 1d has a central maximum with side lobes, and the Fig. 1e inset puts the extremum of V(B) near −19 mT. A single-valued read-out exists on one branch: fields above about −19 mT for probe 1. That covers the vortex data (0–7 mT) but leaves little margin, and Fig. 4 crosses it if probe 2 is similar. The claim holds as "monotonic on one branch".

#### I-4: The transfer slope behind the field noise is not what the inset shows (A-06, A-07)

The paper gives 33 mV/T at zero field and cites the Fig. 1e inset. The plotted curve has about 11–19 mV/T around zero and about 26 mV/T at its steepest (reviewer's reading of the curve pixels). The voltage noise floors stand, but the 100 nT/Hz^1/2 and 2.4 µT/Hz^1/2 field values divide them by 33 mV/T. With the inset slope they would be about 1.3 to 3 times higher. A finer sweep at the operating point, not shown, could settle this either way.

## 4. Minor and cosmetic points

- A-02: data reach 0.8 T, not 1 T.
- A-04: the Fraunhofer form has an offset I0 whose value is not given.
- A-05: one junction cannot show a crossover in width.
- A-10: field response to about 0.3 T is plotted at 2 K; no data near 9 K, and no imaging or noise at high field.
- A-08: in-system noise is 24 times the shielded floor, not about 10; the radio-frequency cause is not tested.
- A-11: no yield data for the batch-production statement.
- B-03: 520 nm in Introduction and Conclusion against 0.53 µm elsewhere.
- B-05: the slope of width against height (about 2.4) is steeper than a point source gives (1.53).
- B-06, B-08: ref. 33 models SQUID pickup loops; it does not treat a nanobridge's width and length.
- B-07: the x–y width difference is 120–155 nm (mean 140), not 160 nm.
- B-10: cooling in more field adds vortices, not pinning sites.
- B-11: merged patches follow from blur; clustering is not shown.
- B-13: two Gaussians of FWHM 0.82 µm 0.57 or 0.49 µm apart sum to no dip, so the dips in Fig. 3b do not show vortices resolved below the FWHM; a two-dimensional fit is needed.
- C-03: the sentence on probe 2 is missing a word and no data for probe 2 are shown.
- D-05: the advantage over NV magnetometry is not supported by any figure or source.
- D-03, D-06: cited sources were not opened; not judged.
- The 80 nm sentence on p. 6 is printed twice.

## 6. References

Refs 25, 27, 29, 31 and 28 support their use (read as arXiv versions). Ref. 1 supports the SQUID-on-tip value; it gives on-chip resolution as micrometre range rather than 500 nm. Ref. 33 supports only the general dependence on standoff. Ref. 34 is an SNSPD paper with a different wire geometry. Refs 35 and 36 could not be opened; refs 19, 22–24 and 39 were not opened.

## 7. Methods

- Voltage-to-field conversion: not described or verified, and the stated slope does not match the inset; the main gap.
- Spatial resolution: vortex widths are sound; the periodic-array test cannot give 80 nm.
- Signal magnitude: vortex peak is about 2.3 times a monopole estimate; the stripe modulation is hundreds of times a thin-wire estimate.
- Controls: none for the nanowire image.
- Processing and uncertainty: processing not described; pixel scatter in Fig. 4d (1.5 mT rms) is about 150 times what the in-system noise density implies for the assumed pixel time.
- Noise measurement: voltage spectra sound; field scale depends on the slope.

## 8. What would settle the open questions

Most decisive first. Items 1–3 are the smallest set for the Major findings on resolution, field values and slope; there are no Critical findings.

1. V(B) of both probes (including the sweep behind 33 mV/T), the operating point, the inversion, and a retracted-probe field sweep.
2. The same wire area at +10, 0, −10 mT and above Tc, with raw voltage maps.
3. An edge-spread or two-feature test at a stated height, with probe 2's vortex width.
4. A London-model forward calculation for the wires (thickness, λ) and a monopole fit for vortices.
5. A two-dimensional multi-vortex fit at 5 and 7 mT.
6. V(B), noise and an image at high field and near 9 K, or removal of that envelope.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Ic depends nearly monotonically on field | established in part |
| A-07: noise levels 100 nT and 2.4 µT per √Hz | established in part |
| B-02: vortex imaged with 0.53 µm FWHM | established |
| B-04: width set by junction-to-tip distance | established |
| C-01: 80 nm spacings resolved | established in part |
| C-02: resolution better than 80 nm | established in part |
| D-01: effective ultra-high-resolution probe | established in part |

For C-01 and C-02 the part established is only contrast at the 280 nm wire pitch, and that is conditional on the contrast being magnetic.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monotonic Ic(B) | 1 | Partially Supported | Major | Medium |
| A-02 | Superconducting up to 1 T | 2 | Partially Supported | Minor | High |
| A-03 | 3D structure and CPR nonlinearity | 1 | Supported | none | Medium |
| A-04 | Offset Fraunhofer fit | 1 | Partially Supported | Minor | High |
| A-05 | Approach to narrow-junction crossover | 2 | Unsupported | Minor | Medium |
| A-06 | Transfer coefficient 33 mV/T | 1 | Contradicted | Major | Medium |
| A-07 | Noise levels | 1 | Partially Supported | Major | Medium |
| A-08 | Extrinsic noise and its cause | 1 | Partially Supported | Minor | High |
| A-09 | Absolute field measurement | 2 | Contradicted | Major | Medium |
| A-10 | Operating envelope | 2 | Partially Supported | Minor | High |
| A-11 | Batch compatibility | 1 | Partially Supported | Minor | Medium |
| B-01 | Sharper image at lower height | 1 | Supported | none | High |
| B-02 | Vortex imaged at 0.53 µm | 2 | Supported | none | High |
| B-03 | 520 nm against 0.53 µm | 1 | Contradicted | Cosmetic | High |
| B-04 | Width set by junction-to-tip distance | 2 | Supported | none | Medium |
| B-05 | Inference from linearity | 2 | Partially Supported | Minor | Medium |
| B-06 | Agreement with Ref. 33 | 1 | Partially Supported | Minor | High |
| B-07 | x–y width difference | 1 | Partially Supported | Minor | High |
| B-08 | Cause of anisotropy | 2 | Unsupported | Minor | High |
| B-09 | Position artefact excluded | 1 | Supported | none | Medium |
| B-10 | Pinning sites rising with field | 1 | Unsupported | Cosmetic | High |
| B-11 | Energy-minimising clusters | 2 | Unsupported | Minor | High |
| B-12 | Apparent shrinking | 1 | Supported | none | Medium |
| B-13 | Resolving vortices closer than the FWHM | 2 | Unsupported | Minor | High |
| C-01 | 80 nm spacings resolved | 3 | Partially Supported | Major | Medium |
| C-02 | Resolution better than 80 nm | 3 | Partially Supported | Major | Medium |
| C-03 | Probe 2 behaves like probe 1 | 1 | Unsupported | Minor | High |
| D-01 | Single junction as imaging probe | 2 | Partially Supported | Major | High |
| D-02 | Comparison with SQUID probes | 3 | Unsupported | Major | High |
| D-03 | Spin coupling of single junctions | 2 | Cannot Evaluate | Minor | Low |
| D-04 | Prior lateral-junction work | 1 | Supported | none | High |
| D-05 | Advantage over NV magnetometry | 2 | Unsupported | Minor | Medium |
| D-06 | Flux-quanta origin and thermal limit | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Christensen et al., roadmap on magnetic microscopy (ref. 1) | full_text | confirmed |
| C-002 | Vijay et al., Appl. Phys. Lett. 96, 223112 (2010) (ref. 27) | full_text | confirmed |
| C-003 | Cuevas and Bergeret, Phys. Rev. Lett. 99, 217002 (2007) (ref. 31) | full_text | confirmed |
| C-004 | Kirtley et al., Supercond. Sci. Technol. 29, 124001 (2016) (ref. 33) | full_text | confirmed |
| C-005 | Hu et al., Opt. Express 28, 36884 (2020) (ref. 34) | full_text | confirmed |
| C-006 | Hovhannisyan et al., J. Phys. Chem. Lett. 12, 12196 (2021) (ref. 25) | full_text | confirmed |
| C-007 | Wang et al., ACS Nano 17, 15466 (2023) (ref. 29) | full_text | confirmed |
| C-008 | Chen et al., Nano Lett. 16, 7726 (2016) (ref. 28) | full_text | confirmed |
| C-009 | Zhang et al., Supercond. Sci. Technol. 35, 105008 (2022) (ref. 36) | metadata | unverified |
| C-010 | Zhang et al., Photonics Research 12, 1328 (2024) (ref. 35) | metadata | unverified |
| C-012 | Bouchiat, Supercond. Sci. Technol. 22, 064002 (2009) (ref. 22) | metadata | unverified |
| C-013 | Cleuziou et al., Nature Nanotechnology 1, 53 (2006) (ref. 23) | metadata | unverified |
| C-014 | Gimeno et al., ACS Nano 14, 8707 (2020) (ref. 24) | metadata | unverified |
| C-015 | Granata et al., Phys. Rev. B 84, 224516 (2011) (ref. 39) | metadata | unverified |
| C-016 | Clarke and Braginski, The SQUID Handbook, Wiley-VCH (2004) (ref. 19) | none | unverified |
| C-017 | Published version of this paper, ACS Nano 19, 33789 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- The published ACS Nano full text and any supporting information were not opened; only its abstract was read [C-017]. Findings may be answered there.
- Sources read on arXiv only: refs 1, 25, 27, 28, 29, 31, 33, 34.
- Not opened: refs 19, 22–24, 35, 36, 39.
- No raw data are available. Values from figures carry reading error; the Fig. 4d analysis maps JPEG colours back through the colour bar and assumes the panel height is 1.1 µm.
- λ for Nb (90 nm) and NbN (200–500 nm), the NbN wire thickness (6 nm), ht for Fig. 4 and the pixel time are assumptions of this review, not values from the paper.
