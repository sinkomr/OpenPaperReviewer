# Review of "Wide-field two-colour magneto-optical microscopy of altermagnetic domains in α-MnTe"

| | |
|---|---|
| Paper | arXiv:2612.23394v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images α-MnTe films with two wavelength bands placed on opposite peaks of a measured polar Kerr spectrum. The field-reversible (Kerr) result holds well: patterned gratings show light and dark time-reversed domains that become uniform and reverse under ±80 mT field cooling. The weaker points are what lies outside that field-odd signal. The field-even image is not shown to be a Voigt (axis-sensitive) signal, unpatterned regions carry a texture that repeats under all three cooling conditions, and no number supports high throughput. The most important reason for narrowing the conclusions is that no null measurement separates non-magnetic contrast from the field-even magnetic signal.

**In plain language.** The authors built a camera-based way to see magnetic regions in a material with no net magnetisation. Seeing regions flip between two opposite states is convincing. Seeing which of three directions the magnetism lies along is not yet convincing. How fast the method is has not been measured.

## 2. What the paper establishes

- A polar Kerr spectrum with extrema of about −42 mdeg at 2.15 eV and +50 mdeg at 2.31 eV at 70 K, and none at 310 K (B-01), in line with the calculated resonances (A-02).
- Two-band differential imaging over a field about 250 µm wide, using those extrema (B-02).
- 180° domains in gratings, uniform over about 100 µm after field cooling and reversed by opposite field (D-01, D-02, D-06). The odd combination of images is a well-designed way to remove static contrast.
- Patterning pins the axis, as earlier work showed (A-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Texture outside the field-reversible signal is not shown to be magnetic domain contrast (B-05, C-01)

In unpatterned regions of Fig. 2a (zero field), 2b (+80 mT) and 2c (−80 mT) the fine texture is the same. The pixel correlation between panels is about 0.4-0.8, against 0.2 or less when offset by 9 pixels (measured in this review from the embedded figure). Contrast that followed the cooling field would not repeat like this. Reference-frame noise, topography, temperature-dependent optics or pinned domains could each produce it, and the paper tests none. A shared reference frame would explain the repeat, but its noise is not magnetic contrast either. So the statement that normalisation "cleanly isolates" magnetic contrast needs narrowing, and the unpatterned texture of Fig. 1e cannot yet be called domains. Fig. 1e may show a different area, so for it this is indirect evidence. A 310 K/310 K null and repeat cool-downs with independent references would settle it.

![The same unpatterned strip in Fig. 2a, 2b and 2c](figures/fig2_bare_texture.png)

*What to look at: the light and dark speckle recurs in all three. From Fig. 2 of Amin et al., arXiv:2612.23394v1; cropped from panels a, b, c, enlarged, and relabelled.*

#### I-2: The Néel-axis (Voigt) reading of the even image is not established (B-07, D-05, D-07)

Fig. 2f shows about −0.05 %, −1.9 % and +4.1 % for the three grating directions. The zero and the two signs fit a sin 2φ Voigt term. The magnitudes do not: for axes 60° apart the three values must sum to zero, but they sum to about +1.7 to +2.1 %, depending on the box. Uneven gain may explain part of this (the lower grating also reads 1.25 to 1.4 times higher in Fig. 2e), not all of it on that estimate. Unequal alignment of the axis between gratings is another possible cause that the paper does not discuss. The even combination also collects every non-magnetic change between low and high temperature, including grating form birefringence or strain, which has the same directional dependence. No image shows orientational domains whose axis was not imposed by lithography. Rotating the polarisation and repeating above TN would decide it.

#### I-3: High-throughput, multi-state platform is not quantified (F-01)

No exposure, frame count, acquisition time or noise level is given. Each image needs a reference above TN, and the Kerr/Voigt separation needs two field cools (three cycles with the zero-field image). Wide-field capture is shown; speed is not. Multi-state imaging rests on I-2.

## 4. Minor and cosmetic points

- C-02: the films of ref. 25 are 30 nm thick, not identical to the 50 nm film here; p. 7 also puts their domain sizes near 500 nm, not "micrometre-scale".
- C-03: a grey unpatterned Kerr image is equally compatible with no signal.
- D-03: the third grating reads 1.3 to 1.5 % against about 1.05 % in Fig. 2e.
- B-03, B-04: no like-for-like broadband or single-band comparison; grey scales missing.
- E-02 to E-05: 180 K is a fit detection limit; heating points lie above cooling points; no error bars; the electronic-structure explanation is untested.
- F-02 to F-04: real-time use, sub-micron characterisation and device imaging are prospects, not results.
- Wording (p. 2): "below the α-MnTe of ≈1.3eV" lacks "band gap" and a source.

## 6. References

All 41 records resolve. Refs. 10, 19, 27, 28, 30, 29 and 41 support their use (refs. 19 and 41 read as preprints; the loss temperatures of about 225-270 K are far above the 180 K onset). Ref. 25 supports the pinning, mixed-domain and XMCD statements but not "identical films". Refs. 24, 36 and 40 support narrower statements.

## 7. Methods

Sound: antisymmetrised spectroscopy with an above-TN null; band choice from a measured spectrum; field-parity imaging. Gaps: no null image, unstated reference and acquisition protocol, missing grey scales, one polarisation angle, no fit uncertainties, no replicate count, no data statement.

## 8. What would settle the open questions

1. Fig. 2f at several polarisation angles and above TN (I-2).
2. A T>TN / T>TN null and repeat cool-downs with independent references (I-1).
3. Acquisition time and noise-equivalent rotation (I-3).
4. Fit uncertainties or variance against temperature, with intermediate-temperature spectra.
5. Raw frames.

There are no Critical findings; items 1 to 3 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: images orientational and time-reversed domains | established in part |
| B-02: opposite-extrema illumination gives differential snapshots | established |
| D-02: large regions prepared and switched by field cooling | established |
| D-06: odd part isolates Kerr and gives the sign | established |
| D-07: even part is Voigt and gives the Néel orientation | established in part |
| F-01: platform for high-throughput multi-state imaging | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Kerr response and in-plane axis | 1 | Supported |  | High |
| A-02 | Predicted spectrum | 1 | Supported |  | High |
| A-03 | Bulk Sagnac imaging | 1 | Supported |  | High |
| A-04 | Existing probes are slow or facility based | 1 | Supported |  | Medium |
| A-05 | Large Voigt angle reported | 1 | Supported |  | Medium |
| A-06 | Lithography pins the axis | 1 | Supported |  | High |
| B-01 | Measured Kerr spectrum | 2 | Supported |  | High |
| B-02 | Two-colour differential snapshots | 2 | Supported |  | Medium |
| B-03 | Broadband gives no contrast | 2 | Partially Supported | Minor | Medium |
| B-04 | Common-mode suppression | 2 | Partially Supported | Minor | Medium |
| B-05 | Normalisation isolates magnetic contrast | 2 | Partially Supported | Major | Medium |
| B-06 | Spatial resolution | 1 | Supported |  | Medium |
| B-07 | Images orientational and time-reversed domains | 2 | Partially Supported | Major | Medium |
| C-01 | Domains in unpatterned film | 2 | Unsupported | Major | Medium |
| C-02 | Sizes agree with PEEM on identical films | 2 | Contradicted | Minor | High |
| C-03 | Grey unpatterned regions and mixed domains | 2 | Partially Supported | Minor | Medium |
| D-01 | Time-reversed domains in ZFC gratings | 2 | Supported |  | High |
| D-02 | Large uniform regions switched by field cooling | 2 | Supported |  | Medium |
| D-03 | Kerr intensity independent of orientation | 2 | Partially Supported | Minor | Medium |
| D-04 | Formula for the ZFC Kerr image | 1 | Supported |  | High |
| D-05 | Even component signals the axis | 2 | Partially Supported | Major | Medium |
| D-06 | Odd component gives Kerr and sign | 2 | Supported |  | High |
| D-07 | Even component gives the orientation | 2 | Partially Supported | Major | Medium |
| E-01 | No contrast from 300 to 235 K | 1 | Supported |  | Medium |
| E-02 | Onset at 180 K | 2 | Partially Supported | Minor | Medium |
| E-03 | Linear rise of peak separation | 2 | Partially Supported | Minor | Medium |
| E-04 | Heating follows cooling | 1 | Partially Supported | Minor | Medium |
| E-05 | Electronic structure as cause of the low onset | 2 | Unsupported | Minor | Medium |
| E-06 | Other probes vanish below TN | 2 | Supported |  | Medium |
| F-01 | Platform for high-throughput multi-state imaging | 2 | Partially Supported | Major | Medium |
| F-02 | Pathway to real-time dynamics | 2 | Unsupported | Minor | Medium |
| F-03 | Sub-micron characterisation | 2 | Partially Supported | Minor | Medium |
| F-04 | In-situ formation and switching in devices | 2 | Partially Supported | Minor | Medium |
| F-05 | No point scanning needed | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Amin et al. 2024 (ref. 25) | full_text | confirmed |
| C-002 | Gonzalez Betancourt et al. 2023 (ref. 19) | full_text | confirmed |
| C-003 | Hajlaoui et al. 2024 (ref. 41) | full_text | confirmed |
| C-004 | Watanabe et al. 2026 (ref. 27) | full_text | corrected |
| C-005 | Mazin 2023 (ref. 10) | full_text | confirmed |
| C-006 | Yang et al. 2026 (ref. 24) | full_text | confirmed |
| C-007 | Liebman-Peláez et al. 2026 (ref. 28) | full_text | confirmed |
| C-008 | Soldatov and Schäfer 2017 (ref. 36) | full_text | confirmed |
| C-009 | Mead et al. 2026 (ref. 30) | full_text | confirmed |
| C-010 | Yang et al. 2026 (ref. 29) | full_text | confirmed |
| C-011 | Sun et al. 2025 (ref. 40) | abstract | confirmed |

## Appendix C: Limits of this review

- Image values were read from the compressed figures embedded in the PDF, with box means and, for Fig. 2f, its colour bar. They are not the raw data; absolute values carry perhaps ±0.2 % and no statistical error bar.
- Panels a-c of Fig. 2 have no grey scale, so the correlation test uses relative values.
- Refs. 10, 19, 24, 29, 36, 40, 41 were read as arXiv versions, not as published.
- No raw data or supplementary material exists for this version.
