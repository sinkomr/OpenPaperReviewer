# Review of "Sliding-ferroelectric control of dipolar and quadrupolar excitons in R-stacked WSe2"

| | |
|---|---|
| Paper | arXiv:2611.26158v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports gate-field photoluminescence of one R-stacked WSe2 device with 2-, 3- and 4-layer terraces and argues that sliding ferroelectricity switches the dipole of its interlayer excitons. The optical core holds: hysteretic jumps in the bilayer Stark shift, the quadratic (quadrupole-like) shift in 3L and 4L, and abrupt changes between polarisation states are visible in the raw maps. Three statements go further than the data. The "on/off switching" of exciton transport is a 12-14 % step in an imaged area, and two states that should be equivalent differ between the sweep directions by as much. The trilayer zero-polarisation state said to be stable at zero field appears only in narrow windows away from zero. Cumulative polarisation is supported by the fully aligned states but not by the intermediate 4L state, whose offset is about half, not a third, of the aligned one. All 20 supplementary notes are unavailable.

**In plain language.** Sliding one atomic sheet over another flips a built-in voltage in this material, and the paper shows that the colour of its light emission records the flip. That part is convincing. The claims that this turns exciton motion on and off, and that a particular middle state can be kept with no applied voltage, are not shown. The measured change in spreading is small.

## 2. What the paper establishes

- Hysteretic switching in the bilayer, seen in emission and in reflectance and repeated at a second spot (B-05, B-02, B-12, C-09). An independent, concurrent preprint on the same system agrees [C-002].
- A dipole length of about 0.3 nm for the bilayer exciton (B-01), and numbers derived from it that recompute (B-11).
- Micrometre-scale domains whose wall moves with the training field (C-01), and an abrupt change of the imaged emission area and intensity at the coercive fields (C-04, C-08).
- A curved, turning-over Stark shift in 3L and 4L with further jumps at coercive fields, so the dipole can be changed both continuously and in steps (D-01, D-03, D-05, D-06).
- Control of the exciton dipole configuration by ferroelectric history in 2L-4L (E-01).

The raw field maps are shown for both sweep directions for every thickness, which lets a reader check the switching directly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "On/off" switching of transport is a small step on an unreproducible baseline (C-05)

Fig. 3d gives 3.39 → 2.97 µm² and Fig. 3e 2.94 → 2.54 µm² (read ±0.03 µm²): 12-14 %, or 7 % in equivalent radius. The text itself states "8-15%" (p. 10), but the abstract calls this pronounced on/off switching. The "off" area of one sweep matches the "on" area of the other. By mirror symmetry the two "on" states would be expected to match; they differ by 0.45 µm². The integrated intensity jumps 40-55 % at the same field. A uniform brightening cancels in a threshold set relative to the image maximum, but a change of profile shape or a fixed background would move the area without a change in transport. Only a nominal ~1 µm laser focus is given, with no measured spot profile, power, radial profiles or diffusion length, and the lifetime evidence is in the absent supplement (C-06). What stands is an abrupt change of the above-1/e emission area at switching.

![Effective diffusion area versus field for both sweeps](figures/fig3de_area.png)

*Compare the vertical scales: the lower plateau on the left (about 2.95 µm²) is the upper plateau on the right. From Fig. 3d-g of Ottesen et al., arXiv:2611.26158v1; CC BY 4.0; cropped and enlarged.*

#### I-2: Intermediate-state magnitudes do not confirm cumulative polarisation (D-12, D-11)

Turning fields digitised from Fig. 4b,f (±0.005 V/nm): 3L -0.108 and +0.100; 4L -0.104 and +0.098; 4L "-1P" -0.055 V/nm. The nearly equal values for fully aligned 3L and 4L states mean the potential adds with each interface (about 66-68 mV per interface with 0.65 nm spacing; the bilayer value on the same spacing is 75 mV), which supports the claim for those states. For -1P the same reading gives about 1.6 P; a proportional law predicts a turning field near 0.035 V/nm. The internal potential of a mixed stack is not linear, so the offset need not measure net polarisation, but then the intermediate magnitude confirms nothing. The label -1P itself follows from the order of the offsets (D-11, Minor). The values themselves are only in Supplementary Note 19. The +3P turning point also falls in a gap with no plotted points. Resolution: predicted Stark curves for each configuration, and the tabulated potentials with uncertainties.

![Stark shift fits for 3L and 4L](figures/fig4bf_offsets.png)

*The turning point of the green (-1P) curve lies near -0.055 V/nm, about half that of the purple (-3P) curve. From Fig. 4b,f of Ottesen et al., arXiv:2611.26158v1; CC BY 4.0; cropped and enlarged.*

#### I-3: No zero-field zero-polarisation state is shown (D-07)

The 3L 0P state is seen only between 0.072 and 0.08 V/nm and between -0.057 and -0.047 V/nm. At zero field both sweeps show ±2P; the zero-field part of the 0P curve is the fitted extrapolation. The proposal for switching exciton interactions without a held field depends on it (D-08). A minor loop returning to zero from inside the window would settle it.

## 4. Minor and cosmetic points

- "mV/nm" should be V/nm (p. 8 and Fig. 2 caption); P = 69 mV has no uncertainty and uses 0.6 nm, where 0.65 nm gives 75 mV (B-10).
- RC switches near 0.060 V/nm forward, PL at 0.068 (B-07).
- 2^(n-1) counts interface arrangements, not distinct net polarisations (A-04).
- Emission intensity falling with thickness is cited to normalised spectra (A-09).
- Fig. 3a shows about half of the flake switching; "most of the flake" rests on the supplement (C-02). Repeated room-temperature cycles are not shown, and the map temperature is worth confirming (C-03).
- "Lifetime linearly proportional to the field" has no basis given (C-07).
- "Negligible coupling" is bounded only by the linewidth (B-04).
- The fit formula lacks its offsets; d0 and t0 are correlated, more so for 4L (D-04, D-09); the rise of t0 from 3L to 4L is not explained by a wider wavefunction (D-10).
- "0.6 to -0.2 nm" uses the noisiest end points and exceeds the fitted 4L asymptote (D-14).
- "Unprecedented" should be narrowed to the multilayer quadrupolar result (E-02); "tune interlayer coupling" is shown only as tuning of layer weight (E-03).
- ΓΛ assignment and calculations: spin-orbit coupling and finite-momentum treatment are not stated (A-05, D-02).
- Claims resting only on the absent supplement: A-02, A-03, A-05, B-09, B-13, C-02, C-06, D-15; the +1P explanation is untested (D-13).
- Cosmetic: Fig. 3 caption panel letters (c, e, f) do not match the panels; the lowest tick of Fig. 3e reads "8"; Fig. 1d draws a +1P step that p. 12 says is not resolved; Supplementary Note 3 is given for both KPFM and DFT; refs 38 and 40 are the same article; data DOI reads "XXXXXX".

## 6. References

Refs 50, 9 and 34 support their use; refs 27 and 24 support it in part (different material or system); ref 31 supports the multi-interface picture. All were read as preprints. Two concurrent preprints are not cited: one on switching in R-stacked bilayer WSe2 (arXiv:2611.16475) and one on sliding control of a high-energy interlayer exciton in a 3L/3L WSe2 stack (arXiv:2611.13264). The built-in potential of the first (59.2 mV), and ref 50's (66.3 mV), are close to the paper's 69 mV. Most other references were checked only as records or not at all.

## 7. Methods

The two-probe, two-direction field sweeps are sound for showing switching (topic 1). The diffusion imaging lacks a measured spot profile and power control (topic 2). The quadrupolar fits describe the data but are under-specified (topic 3). The multi-state assignment is solid for aligned states only (topic 4). The calculations omit two statements a reader needs (topic 5). One device, no supplement, placeholder data DOI (topic 6).

## 8. What would settle the open questions

The first three address the Major issues; there are no Critical findings.

1. Emission profiles in both polarisation states against the laser profile, at several powers, with repeated sweeps (C-05).
2. A minor loop holding the trilayer 0P state back to zero field (D-07).
3. Per-configuration Stark predictions and the polarisation values for 4L intermediate states (D-11, D-12).
4. Posting Supplementary Notes 1-20 and the data.
5. The gate-to-field conversion with uncertainties.
6. Fit function with covariance, and the derivative filter.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: sliding ferroelectricity controls the exciton dipole configuration | established |
| B-05: hysteretic bilayer switching | established |
| C-05: on/off switching of diffusive transport | established in part |
| D-06: gradual and abrupt quadrupolar dipole tuning | established |
| D-12: magnitudes confirm cumulative polarisation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device geometry | 1 | Supported |  | Medium |
| A-02 | Independent field and doping control | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | KPFM domains | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Number of configurations | 1 | Partially Supported | Minor | High |
| A-05 | KΛ to ΓΛ crossover | 2 | Cannot Evaluate | Minor | Medium |
| A-06 | Bilayer hIX character | 1 | Supported |  | Medium |
| A-07 | Trilayer delocalisation | 2 | Supported |  | Low |
| A-08 | Layer-dependent red shift | 1 | Supported |  | High |
| A-09 | Intensity falls with thickness | 1 | Unsupported | Minor | High |
| B-01 | Bilayer dipole length | 1 | Supported |  | Medium |
| B-02 | VBM crossover | 1 | Supported |  | High |
| B-03 | Crossover attributed to layer VBM | 1 | Supported |  | Medium |
| B-04 | Negligible coupling at resonance | 1 | Partially Supported | Minor | Medium |
| B-05 | Hysteretic switching in the bilayer | 2 | Supported |  | High |
| B-06 | Intralayer splitting | 1 | Supported |  | High |
| B-07 | Reflectance switches at same fields | 1 | Partially Supported | Minor | Medium |
| B-08 | Intralayer-interlayer anticrossing | 1 | Supported |  | Medium |
| B-09 | Doping reflectance confirms KΛ | 1 | Cannot Evaluate | Minor | Medium |
| B-10 | Interlayer potential P | 2 | Partially Supported | Minor | High |
| B-11 | Valence band splitting | 1 | Supported |  | Medium |
| B-12 | Four dipole-polarisation combinations | 1 | Supported |  | High |
| B-13 | Zero-field intensity changes are doping | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Large domains and wall motion | 2 | Supported |  | High |
| C-02 | Flip across most of the flake | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | Reversibility over repeated cycles | 2 | Unsupported | Minor | Medium |
| C-04 | Step in diffusion area at coercive field | 2 | Supported |  | High |
| C-05 | On/off switching of transport | 2 | Partially Supported | Major | High |
| C-06 | Lifetime explanation | 2 | Cannot Evaluate | Minor | Medium |
| C-07 | Lifetime linear in field | 2 | Unsupported | Minor | Medium |
| C-08 | PL jumps at coercive fields | 1 | Supported |  | High |
| C-09 | Dipole aligns then anti-aligns | 1 | Supported |  | High |
| D-01 | Quadratic Stark shift in 3L and 4L | 1 | Supported |  | High |
| D-02 | Quadrupolar exciton of ΓΛ origin | 2 | Partially Supported | Minor | Medium |
| D-03 | Three polarisation regimes in 3L | 2 | Supported |  | Medium |
| D-04 | 3L fit parameters | 2 | Partially Supported | Minor | Medium |
| D-05 | Hyperbolic model fits | 1 | Supported |  | High |
| D-06 | Gradual and abrupt dipole tuning | 2 | Supported |  | High |
| D-07 | Zero-field stable 0P state | 2 | Unsupported | Major | High |
| D-08 | Zero-field switching of interactions | 2 | Unsupported | Minor | High |
| D-09 | 4L fit parameters | 2 | Partially Supported | Minor | Low |
| D-10 | Why d0 and t0 grow | 2 | Partially Supported | Minor | Medium |
| D-11 | Assignment of three 4L states | 2 | Partially Supported | Minor | Medium |
| D-12 | Magnitudes confirm cumulative polarisation | 2 | Partially Supported | Major | Medium |
| D-13 | Missing +1P offset explained | 2 | Cannot Evaluate | Minor | Medium |
| D-14 | Tuning range 0.6 to -0.2 nm | 2 | Partially Supported | Minor | Medium |
| D-15 | Natural 2H control | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Control of dipole configuration | 2 | Supported |  | High |
| E-02 | Unprecedented control | 2 | Partially Supported | Minor | Medium |
| E-03 | Tuning interlayer coupling | 2 | Partially Supported | Minor | Medium |
| E-04 | Step toward devices | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., arXiv:2509.02886 | full_text | confirmed |
| C-002 | Zhong et al., arXiv:2611.16475 | full_text | confirmed |
| C-003 | Tagarelli et al., Nat. Photonics 17, 615 (preprint read) | full_text | confirmed |
| C-004 | Liang et al., Phys. Rev. X 12, 041005 (preprint read) | full_text | corrected |
| C-005 | Li et al., Nat. Mater. 22, 1478 (preprint read) | full_text | confirmed |
| C-006 | Deb et al., Nature 612, 465 (preprint read) | full_text | confirmed |
| C-007 | Liang et al., Nat. Nanotechnol. 20, 500 (preprint read) | full_text | confirmed |
| C-008 | Yeo et al., arXiv:2611.13264 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Notes 1-20 and Figures S4, S24 were not available.
- Sources were read as preprints, and not all of each was read line by line; published versions were not opened.
- All sources in Appendix B were opened (C-008 only in part). Remarks on spin-orbit splitting in WSe2 and on how tunnel coupling varies with separation are recollection and reasoning, with no source (A-05, D-10).
- The checklist benchmarks printed on the method's core cards were not re-opened.
- Values digitised from figures carry the stated reading uncertainties; the hyperbolic refits use pixel data and are indicative only.
- Data are not available; no raw spectra were reanalysed.
