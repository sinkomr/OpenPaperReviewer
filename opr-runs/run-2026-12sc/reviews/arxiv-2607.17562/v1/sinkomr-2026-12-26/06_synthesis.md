# Review of "Temporal Diffraction Grating for Engineered Superconducting Qubit Dissipation"

| | |
|---|---|
| Paper | arXiv:2607.17562v1 (Barge and Murch) |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper switches a flux-modulation-induced qubit–resonator exchange on and off and finds that the single loss dip of the continuous drive breaks into a comb of dips. That central observation stands: the fringes appear only with repeated pulses, move with the pulse timing, and their central spacing is 1/(2tc) as the simple phase argument predicts (B-01, B-03, E-05). The block-propagator algebra and the grating-like factorisation are correct (C-01, C-04, C-05). The one major point is that the model reproduces the central fringe positions but not the depths everywhere, with scaling and sequence parameters unstated (D-01). The curve labelled N = 3 in Fig. 3b matches the quoted parameters only with about six blocks, probably a labelling or input error (D-02). The explanation of the weaker outer dips is phenomenological and only approximate (D-05, D-06). No finding is Critical.

**In plain language.** The experiment makes a quantum bit lose energy through a channel that can be switched on and off very quickly. Switching it rhythmically makes the loss depend on frequency in a striped pattern, much as light through a row of slits does, and the data show this clearly. The computer model matches the stripe positions near the middle well, but not all the depths.

## 2. What the paper establishes

- A parametric drive opens a loss channel for the qubit through its readout resonator (A-01, A-04, B-02).
- Gating that channel produces interference fringes absent under continuous drive and for a single pulse, with central spacing 1/(2tc) and a weaker family at about twice that spacing (B-01, B-03, B-04, B-05).
- Pulse duration sets the fringe spacing and duty cycle sets contrast and envelope width (E-01, E-02, E-05).
- The analytic model is correct as algebra and gives the spacing and the sinc²-times-grating structure of the transfer probability (C-01, C-03, C-04, C-05). The maps follow the measured evolution (D-03).
- The method is demonstrated in a superconducting circuit (F-01).

Done well: the continuous-drive and N = 1 controls, two-parameter maps with side-by-side simulations, three duty cycles, and plotted curves in vector form that let a reader test them. The paper calls its switching-edge model phenomenological.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The model–data agreement is narrower than stated (D-01)

The abstract says the Chebyshev model "reproduces the measured spectra". The continuous-drive curve, the one- and two-block curves and the central dips of Fig. 3c agree closely. Elsewhere depths differ: for the curve labelled three blocks (Fig. 3b) the model reaches 0.13 and 0.31 where the data are near 0.23 and 0.44, and in Fig. 3d the simulation is visibly shallower than the data. The vertical scale, a frequency offset and, for most panels, the number of blocks are not reported. The outer dips need a separate phenomenological term, as Sec. III.C says.

Resolution: a parameter table and code for each panel, with residuals; or a restatement that the model reproduces fringe positions and approximate contrast.

## 4. Minor and cosmetic points

- D-02 (Minor): with the stated geff and κ, Eq. (3) reproduces the plotted one- and two-block curves but not the one labelled N = 3; that curve is reproduced with N = 6 (rms 0.009). The points are fitted better with N = 5 than with N = 3. A wrong label or input is likely; please state what was run.

![Fig. 3b third data set, the paper's model curve, and Eq. (3) with three and six blocks](figures/fig3b_N3.png)

*What to look at: at the stated coupling, three blocks (dashed) are much shallower than the plotted curve, while six blocks (green) lie on it. Data and purple curve replotted from the vector paths of Fig. 3b of Barge and Murch, arXiv:2607.17562v1; the dashed and green curves are this review's, with a fitted frequency offset, off-period detuning and vertical scale.*

- D-05 (Minor): that the outer dips come from edge sharpness is not tested. The piecewise-constant model already switches instantaneously, so calling it smooth switching is inaccurate [C-004]. Switch feed-through, flux-line distortion or leakage in the off window would also repeat once per cycle. The paper calls its added term phenomenological.
- D-06 (Minor): the outer model dips agree to 0.08 MHz on the positive side (one dip at 5.80 MHz aside) but drift to 0.28 MHz off on the negative side, because the data are spaced by 1.19 MHz and the model by 1.25 MHz.

![Outer dips of Fig. 3c: data against model](figures/fig3c_outer_dips.png)

*What to look at: dotted (data) and dashed (model) lines separate steadily towards the left. Redrawn from the vector paths of Fig. 3c of Barge and Murch, arXiv:2607.17562v1; negative side only, dip markers added.*

- A-03 (Minor, contradicted): at a flux sweet spot a flux tone at ωm modulates the qubit frequency at 2ωm, not ωm [C-002]. The resonance 2ωm = ωr − ωq,on is then a first-order sideband of the doubled frequency, not the n = 2 sideband with geff ≈ g0 J2(Am/ωm). The effective model and spacing are unaffected.
- A-05 (Minor): the 12 MHz shift is most plausibly flux rectification, not an AC Stark shift [C-002].
- A-06 (Minor): geff and κ are quoted as measured with no data or uncertainty.
- D-04 (Minor): the level of the dashed sinc² envelope is not defined (it is near 0.375/τon); weak fringes lie outside it.
- D-07 (Minor): suppression by smoother edges is asserted, not shown.
- E-04 (Minor): at fixed block time, duty cycle does not change the spacing.
- F-02 (Minor): that the listed many-body effects are inaccessible statically is not shown.
- C-02 (Cosmetic): δ = nωm − ωr − ωq should read nωm − ωr + ωq.
- E-03 (Cosmetic): the two (τon, τoff) pairs in the Fig. 4 caption are swapped.
- Not a claim verdict: the central idea of periodically switching a coupling to a continuum has earlier theory [C-004] and a cold-atom experiment [C-005]; citing them would place the work.

## 6. References

[51] supports the parametric technique it is cited for [C-001]; [39] likewise [C-003]. The other references were checked at record level only; [5] is cited through the DOI of the proceedings that hold the abstract, and [31] carries a published correction (background only; record checked, notice not opened) [C-006].

## 7. Methods

The design (continuous and single-pulse nulls, timing sweeps) is sound. Gaps: no calibration data or uncertainties for geff, κ and ωq,on; sequence length or N missing for most panels; fitted scales and offsets and the switching-model parameters unreported; readout baselines of 0.77 to 0.93 unexplained; no data or code statement.

## 8. What would settle the open questions

1. Parameters, block numbers and code for every simulated curve (I-1, and D-02). This is the smallest step that could resolve I-1.
2. Rise-time series and waveform trace, with the block period measured (D-05, D-06).
3. Calibration traces for geff, κ, ωq,on, and the flux bias point.
4. Corrections to the sign in δ, the Fig. 4 caption and the "spacing" sentence.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: sideband drive opens an on-demand Purcell channel | established |
| B-01: pulsing gives a structured interference pattern | established |
| B-03: central spacing 1/(2tc) | established |
| C-05: structural correspondence to N-slit diffraction | established |
| D-01: the Chebyshev model reproduces the measured spectra | established in part |
| E-05: control of spacing, contrast and envelope | established |
| F-01: a new control knob for engineered dissipation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Drive opens Purcell channel | 1 | Supported | none | High |
| A-02 | Parametric modulation is standard | 1 | Supported | none | High |
| A-03 | Frequency modulated at ωm | 1 | Contradicted | Minor | High |
| A-04 | No coupling without drive | 1 | Supported | none | High |
| A-05 | Shift is an AC Stark shift | 1 | Partially Supported | Minor | Medium |
| A-06 | Measured geff and κ | 1 | Partially Supported | Minor | Medium |
| B-01 | Interference pattern | 2 | Supported | none | High |
| B-02 | Single dip, continuous drive | 1 | Supported | none | High |
| B-03 | Central spacing 1/(2tc) | 2 | Supported | none | High |
| B-04 | Outer features at twice spacing | 2 | Supported | none | High |
| B-05 | Features move with τ | 2 | Supported | none | High |
| C-01 | Chebyshev expression | 1 | Supported | none | High |
| C-02 | Definition of sideband detuning | 1 | Contradicted | Cosmetic | High |
| C-03 | Spacing set by cycle time | 1 | Supported | none | High |
| C-04 | Two-factor transfer probability | 1 | Supported | none | High |
| C-05 | N-slit correspondence | 2 | Supported | none | High |
| D-01 | Model reproduces spectra | 2 | Partially Supported | Major | Medium |
| D-02 | Model reproduces growth with N | 2 | Partially Supported | Minor | Medium |
| D-03 | 2D maps capture evolution | 2 | Supported | none | High |
| D-04 | Fringes within envelope | 1 | Partially Supported | Minor | Medium |
| D-05 | Outer dips due to sharp edges | 2 | Unsupported | Minor | Medium |
| D-06 | Model reproduces dip positions | 2 | Partially Supported | Minor | Medium |
| D-07 | Smoother edges suppress dips | 2 | Unsupported | Minor | High |
| E-01 | Same spacing at both duty cycles | 2 | Supported | none | Medium |
| E-02 | Longer on-window narrows envelope | 1 | Supported | none | High |
| E-03 | Fig. 4 caption duty cycles | 1 | Contradicted | Cosmetic | High |
| E-04 | Duty cycle shapes spacing | 2 | Partially Supported | Minor | High |
| E-05 | Control of spacing, contrast, envelope | 2 | Supported | none | High |
| F-01 | New control knob | 2 | Supported | none | Medium |
| F-02 | Many-body outlook | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maurya et al., PRX Quantum 5, 020321 (2024) | full_text (arXiv) | confirmed |
| C-002 | Didier et al., Phys. Rev. A 97, 022330 (2018) | full_text (arXiv) | confirmed |
| C-003 | Beaudoin et al., Phys. Rev. A 86, 022305 (2012) | full_text (arXiv) | confirmed |
| C-004 | Kofman and Kurizki, Phys. Rev. Lett. 87, 270405 (2001) | full_text (arXiv) | confirmed |
| C-005 | Fischer et al., Phys. Rev. Lett. 87, 040402 (2001) | full_text (arXiv) | confirmed |
| C-006 | Author Correction to Ma et al., Nature 570, E52 (2019) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or code. Line-plot values come from the PDF's vector paths, map values from the embedded images through the colour bar.
- The refits are this review's own implementation; they assume Eqs. (1)–(3) as printed, with free vertical scale, off-period detuning and, where stated, frequency offset or N. Parameters the authors used may differ.
- The five outside sources behind findings were read as arXiv versions; published versions were not opened. The correction notice for [31] was confirmed at record level only; no statement about its content rests on it.
- Other references were checked at record level only; [14] and [47] were not checked.
- No search for later versions or publication of the paper beyond its arXiv page.
