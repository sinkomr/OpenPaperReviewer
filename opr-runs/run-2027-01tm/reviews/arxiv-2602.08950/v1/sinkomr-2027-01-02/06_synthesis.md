# Review of "Tailoring Ultrathin Magnetic Multilayers at Terraced Topologically Insulating Interfaces for Perpendicularly Magnetized Domains"

| | |
|---|---|
| Paper | arXiv:2602.08950v1 |
| Notices on the paper | none found (arXiv abstract page; Crossref record of the linked journal DOI 10.1103/hp66-tldh) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews v1; a journal version (Phys. Rev. Materials 10, 064413, 2026) exists and was not opened, so points here may already be changed there.

## 1. Summary

The paper grows [Pt/CoB/Ru]×6 multilayers on epitaxial Bi2Se3 and asks what buffer and what terrace width give perpendicular magnetic domains. The central practical result holds: without a buffer a bottom layer is magnetized in plane, about 1.5 nm Ta or 0.9 nm Mo restores perpendicular behaviour comparable to a Si reference in PMA fraction, and wide-terrace films show maze domains. Several quantitative and interpretive statements do not hold as written. The 39.88° "Pt(111)" peak is far too sharp for this stack and sits where tungsten L radiation diffracts from the sapphire substrate. The anisotropy energy Keff is 2-3 times too large for the paper's own HK and Ms, HK itself is not borne out by the plotted loops, and that Keff feeds the simulations. The quoted domain widths are about three times those implied by the images and their scale bar. Neutron fits support out-of-plane layers in the buffered films better than "uniform" anisotropy. Suitability for spin-orbit-torque manipulation is not tested by any measurement.

**In plain language.** The authors put a thin magnetic film stack on a topological insulator and show that a very thin metal spacer is needed for all its magnetic layers to point up or down. That part is convincing. Some numbers (an energy value, the size of the magnetic patterns) and one structural identification look wrong. Whether the patterns can be moved with electric current was not tried.

## 2. What the paper establishes

- A buffer is needed for every layer to be perpendicular: the unbuffered control shows a large in-plane remanence at the bottom layer (C-03, C-08), and buffered films show none at 10 mT (C-01).
- About 1.5 nm Ta or 0.9 nm Mo is sufficient; the thickness series with a no-buffer point and a Si/SiO2 reference shows it (B-05, B-07, B-11).
- The multilayer follows the Bi2Se3 terraces, and in the imaged buffered lamella stays layered across a step (A-03, A-11). In-vacuum growth, co-fitted XRR/PNR, STEM and the two terrace recipes are shown (A-01, A-02, A-13).
- Wide-terrace Bi2Se3 with either buffer gives labyrinthine domains (D-02).
- The Ta spin diffusion length is cited correctly (F-03, with background F-04), and the XAS spectrum supports unoxidised Co under the imaging cap (E-07).
- Methods done well: an unbuffered control, a Si reference series, a trilayer moment calibration, depth-sensitive neutrons with posterior plots and model comparison, and deposited ISIS raw data.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The 39.88° peak is not Pt(111) ordering (A-07)

Its FWHM (about 0.09°) gives a Scherrer length near 90 nm, while each Pt layer is 0.8 nm and the metal stack is under 20 nm. Calibrated on the Al2O3(0006) reflection, W Lα1, W Lα2 and Cu Kβ [C-001] fall at 39.88°, 40.19° and 37.52°, matching the main spike and two weaker ones in the Ta scan. The Mo scan lacks the spikes, so their origin is probable rather than proven; the width alone rules out Pt(111) ordering in the multilayer. The inference of Pt texture on Ta but not Mo (and the hypothesis built on it, B-10) does not stand. A monochromated or substrate-detuned scan would settle it.

![Crop of the Ta-buffer XRD trace showing narrow spikes near 37.5, 39.9 and 40.2 degrees](figures/fig3g_substrate_lines.png)

*What to look at: the narrow spikes left of the substrate peak and on Bi2Se3(0012). From Fig. 3(g) of Brereton et al., arXiv:2602.08950v1; cropped.*

#### I-2: Domain widths disagree with the images (D-03)

With the 2 µm scale bar the field is about 4.7 µm, and the panels themselves have half-periods of about 0.20 µm (Ta) and 0.32 µm (Mo), found by a radial FFT done for this review and by stripe widths. The plotted FFTs give 0.6 and 1.1 µm. One calibration is wrong by about a factor of 3; the paper does not allow telling which. The ratio between the buffers is less affected.

![Fig. 8 panels a, b, d, e with the 2 micrometre scale bar and the radial FFT plots](figures/fig8_scale_vs_fft.png)

*What to look at: about a dozen stripe periods cross panel (a), whose 2 µm bar spans under half its width. From Fig. 8 of Brereton et al., arXiv:2602.08950v1; cropped to panels a, b, d, e.*

#### I-3: Anisotropy values do not follow from the paper's loops and Ms (B-08)

HK = 2Keff/µ0Ms with µ0HK = 0.80 T and Ms = 600 kA/m gives 0.24 MJ/m³, not 0.66 MJ/m³; the right axis of Fig. 5b has the same factor. In addition, the areas between the plotted loops of four Bi2Se3 films (Figs. 5d,e, 7c,d) give µ0HK of about 0.1-0.3 T, 2.4-3 times below Fig. 5b (read from the figures). The micromagnetic KU = 1.00 MJ/m³ contains the 0.66. Recompute HK and Keff from the raw loops.

#### I-4: Uniform anisotropy is not shown, especially for Mo (C-02, C-06)

The supplement's Mo posteriors make the two bottom layers far harder than the other four (a = 3.3, 3.9 against 8-14), yet Fig. 7h shows the layers nearly equal. The Mo neutron moment falls 20-30 % below SQUID at 50-200 mT. Neutron magnetic contrast reaches Q of about 0.11-0.2 Å⁻¹ against a multilayer Bragg position of 0.33 Å⁻¹, and the supplement itself says individual layers are likely not fully resolvable. What stands: buffered films have no resolvable in-plane remanence, and Ta inner layers are similar within the model.

#### I-5: Moment deficit and "same quality as on Si" (B-01, B-02, E-04)

The Bi2Se3/Ta moment in Fig. 5c is 209 ± 20 µemu/cm² against 262-264 expected from the paper's calibration, and the Ta PNR fit removes 48 % of the top layer. So "consistent" Ms and "no substantial dead layers" are shown for Mo but not Ta. HK on Bi2Se3 is 10-19 % below the Si value at usable buffer thickness; parity is in PMA fraction.

#### I-6: Terrace-edge breakdown rests on one edge (A-10)

One lamella per condition. A step that is not parallel to the beam would project two heights about half a period apart and wash out contrast. Chemical maps of several edges would decide.

#### I-7: Terrace width against buffer is confounded (D-06)

The stated comparison is Mo 1.0 nm on wide terraces against Ta 1.5 nm on narrow ones. Ta 2.0 against Ta 1.5 nm is closer to like for like (their magnetometry nearly coincides, Fig. 5a,b), but it is one image each and no narrow-terrace Mo film was imaged. A same-buffer PEEM pair for both buffers is needed.

#### I-8: No spin-torque measurement (E-01)

PEEM cannot show suitability for current-driven manipulation. Harmonic Hall or current-induced wall motion would test it.

## 4. Minor and cosmetic points

- The unbuffered fit has a much softer third layer (µ0HK about 0.2 T) that the text does not mention; all upper layers still have positive anisotropy (C-09).
- The micromagnetic runs use a forced DMI and 10-30 nm domains, as the supplement says, and a doubtful KU; they give little support for depth-uniform domains (D-08).
- The stated trade-off between pinning and spin transparency has neither quantity measured (E-03).
- The Mo optimum near 0.9 nm stands, but its HK value and the PNR-to-SQUID HK comparison depend on values the loops do not bear out (B-09, C-07).
- XRR on Bi2Se3 is fitted only below the superlattice peak; no roughness uncertainties (A-04, A-08). The coherence-length explanation is not supported (A-05).
- Laue fringes show bulk Bi2Se3 survives, not that the interface is undamaged; HAADF cannot exclude Se vacancies (A-06, A-09).
- The heating explanation for thickness drift is untested and cites Fig. 4f for 4g (A-12).
- The 0.65 T "plateau" is exceeded at 10 nm (B-06); no 1/6 step is visible in plane (B-04); the Pt proximity intercept is weakly constrained (B-03).
- Top-layer loss is fitted at about half the layer for Ta, not "slight" (C-05); fitted saturation SLD and thicknesses needed to check layer Ms are not given (C-04).
- Pinning readings from loop shape, domain images and FFT width are untested (D-01, D-04, D-05); the comparison with Si overlaps within errors and the supplement gives about 600 nm rather than 400 nm (D-07).
- Ta ordering better than Mo rests on one image each (E-02); the Bi2X3 outlook is untested (E-05).
- The repository DOI is "TBD" (E-06).
- Refs. [27], [36]-[38] concern spin transport, not PMA against Pt thickness (F-01); refs. [25], [26] do not clearly report the null result cited (F-02).
- Cosmetic: Fig. 7c,d units (values of about 2 are mA, not µemu/cm²); "Fig. 5(f)", "Fig. 3(d)" and the caption's "Fig. 1(b)" point to the wrong panels; α lacks the factor 10⁻⁶ [C-010]; "J/m²" for exchange stiffness in S Fig. 9; Fig. 8g legend "Ta(2 nm)" against caption "Ta(5.0 nm)".

## 6. References

[28] supports the Ta spin diffusion length [C-002]. [27] and [36] (preprints, full text) and [37], [38] (abstracts) do not support the Pt-thickness PMA statement [C-005 to C-008]; [22] (abstract) reports a related trend above 1 nm [C-009]. [25] (abstract) supports use of an insertion layer [C-004]; for [26] only the preprint was read and it could not settle the point [C-003]. [41] supports the conversion factor [C-010].

## 7. Methods

Growth, controls and the thickness series are sound, and the neutron analysis is supplied in unusual detail. The gaps are in calibration and consistency: XRD source lines, XRR fit range, derived anisotropy values, layer resolution and posterior-to-figure mapping in PNR, PEEM length calibration, simulation inputs, and a missing repository.

## 8. What would settle the open questions

1. State the PEEM field of view and recompute Fig. 8d,e.
2. Repeat the XRD scan with a monochromator or a detuned substrate.
3. Recompute HK, Keff and KU from the raw loops; rerun the simulations at the observed domain period.
4. Publish layer parameters and the a to HK rule; refit Mo constrained to SQUID; refit the unbuffered film with layers 2-6 tied.
5. Moments and EELS for repeated Bi2Se3/Ta samples.
6. PEEM of one buffer on narrow and wide terraces; chemical maps of several step edges.
7. Harmonic Hall or current-driven wall motion.

There are no Critical findings to resolve; items 1-4 address the Major findings that change numbers.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-10: Breakdown at terrace edges without buffer | established in part |
| A-11: Buffered edge stays layered | established |
| B-11: Sufficient buffer thicknesses | established |
| C-02: Uniform anisotropy | established in part |
| C-03: Buffer required | established |
| C-08: First layer loses PMA | established |
| D-02: Labyrinth domains | established |
| D-06: Terraces matter more than buffer | established in part |
| E-01: Domains suitable for SOT | established in part |
| E-04: Quality as on Si | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In-vacuum transfer | 1 | Supported | none | Medium |
| A-02 | Terrace radii | 1 | Supported | none | Medium |
| A-03 | Terrace imprint | 1 | Supported | none | High |
| A-04 | Roughness from XRR | 2 | Partially Supported | Minor | Medium |
| A-05 | Coherence-length explanation | 2 | Unsupported | Minor | Medium |
| A-06 | TI damage | 2 | Partially Supported | Minor | Medium |
| A-07 | The 39.88° peak is not Pt(111) | 2 | Contradicted | Major | High |
| A-08 | Sharper interfaces on Ta | 2 | Unsupported | Minor | Medium |
| A-09 | No Se vacancies | 2 | Unsupported | Minor | Medium |
| A-10 | Breakdown at terrace edges without buffer | 2 | Partially Supported | Major | Medium |
| A-11 | Buffered edge stays layered | 2 | Supported | none | Medium |
| A-12 | Thickness drift | 1 | Unsupported | Minor | Medium |
| A-13 | Structural methods | 1 | Supported | none | High |
| B-01 | Moment against calibration | 2 | Partially Supported | Major | Medium |
| B-02 | No dead layers | 2 | Unsupported | Major | Medium |
| B-03 | Pt proximity moment | 1 | Partially Supported | Minor | Low |
| B-04 | 5/6 and 1/6 fractions | 2 | Partially Supported | Minor | Medium |
| B-05 | Ta recovery of PMA fraction | 1 | Supported | none | High |
| B-06 | Ta anisotropy plateau | 1 | Partially Supported | Minor | High |
| B-07 | Thicker Ta needed to match Si | 1 | Supported | none | High |
| B-08 | Keff arithmetic | 2 | Contradicted | Major | High |
| B-09 | Mo optimum | 2 | Partially Supported | Minor | Medium |
| B-10 | Intermixing hypothesis for Mo | 2 | Unsupported | Minor | High |
| B-11 | Sufficient buffer thicknesses | 2 | Supported | none | Medium |
| C-01 | No in-plane remanence | 2 | Supported | none | High |
| C-02 | Uniform anisotropy | 2 | Partially Supported | Major | Medium |
| C-03 | Buffer required | 2 | Supported | none | High |
| C-04 | Layer Ms in the fit | 2 | Cannot Evaluate | Minor | Low |
| C-05 | Top-layer oxidation | 2 | Partially Supported | Minor | Medium |
| C-06 | PNR moment against SQUID | 2 | Partially Supported | Major | High |
| C-07 | Mean layer anisotropy | 2 | Partially Supported | Minor | Low |
| C-08 | First layer loses PMA | 2 | Supported | none | Medium |
| C-09 | Only one layer affected | 2 | Partially Supported | Minor | Medium |
| D-01 | Loop shape and terraces | 2 | Partially Supported | Minor | Medium |
| D-02 | Labyrinth domains | 1 | Supported | none | High |
| D-03 | Domain widths | 2 | Contradicted | Major | High |
| D-04 | Narrow-terrace domains | 2 | Partially Supported | Minor | Medium |
| D-05 | Distribution width and pinning | 2 | Unsupported | Minor | Medium |
| D-06 | Terraces matter more than buffer | 2 | Partially Supported | Major | Medium |
| D-07 | Terraces change domains relative to Si | 2 | Unsupported | Minor | Medium |
| D-08 | Micromagnetic support | 2 | Unsupported | Minor | High |
| E-01 | Domains suitable for SOT | 2 | Partially Supported | Major | High |
| E-02 | Ta orders better than Mo | 2 | Partially Supported | Minor | Medium |
| E-03 | Pinning and spin-transparency trade-off | 2 | Unsupported | Minor | High |
| E-04 | Quality as on Si | 2 | Partially Supported | Major | High |
| E-05 | SOT outlook | 2 | Unsupported | Minor | High |
| E-06 | Data availability | 1 | Contradicted | Minor | High |
| E-07 | No oxidation from XAS | 1 | Supported | none | Medium |
| F-01 | Pt thickness citation | 1 | Unsupported | Minor | High |
| F-02 | Prior films without PMA | 1 | Partially Supported | Minor | Medium |
| F-03 | Ta spin diffusion length | 1 | Supported | none | High |
| F-04 | Background | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | XrayDB emission-line tables (Elam et al. 2002) | full_text | confirmed |
| C-002 | Zahnd et al., Phys. Rev. B 98, 174414 (2018) | full_text | confirmed |
| C-003 | DC et al., Nat. Mater. 17, 800 (2018) | full_text | confirmed |
| C-004 | Pan et al., Adv. Electron. Mater. 8, 2200003 (2022) | abstract | confirmed |
| C-005 | Rojas-Sánchez et al., Phys. Rev. Lett. 112, 106602 (2014) | full_text | confirmed |
| C-006 | Nguyen et al., Phys. Rev. Lett. 116, 126601 (2016) | full_text | confirmed |
| C-007 | Nakayama et al., Phys. Rev. B 85, 144408 (2012) | abstract | confirmed |
| C-008 | Zhang et al., Appl. Phys. Lett. 103, 242414 (2013) | abstract | confirmed |
| C-009 | Bersweiler et al., J. Phys.: Condens. Matter 28, 336005 (2016) | abstract | confirmed |
| C-010 | Maranville et al., J. Appl. Cryst. 49, 1121 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- Only v1 and its built-in supplement were read. The journal version was not opened.
- No raw data or models: the repository identifier is "TBD", and ISIS data were not downloaded.
- Values read from figures carry the stated reading uncertainties; the FFT of Fig. 8 was done on the rendered PDF panels, not the original images.
- The W-line identification rests on positions and widths read from a log-scale plot; the instrument configuration (filter, monochromator) is not stated.
- The loop areas behind I-3 were estimated from the plotted loops, not from data.
- [26] read only as a preprint; [22], [25], [37], [38] only as abstracts. The HAL copy of [22] was refused by the network settings.
- Background references were record-checked but not read.
