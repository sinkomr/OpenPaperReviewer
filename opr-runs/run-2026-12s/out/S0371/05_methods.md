# Methods deep-dive

## Topic 1: S-parameter spectroscopy and field calibration

**What the paper does.** VNA, 0 dBm, IF 500 Hz; field axis calibrated from the magnon frequency with an assumed γ (p.9).

**What standard practice requires.** Stated reference planes or calibration, and uncertainties [checklist C-UNCERTAINTY].

**Assessment.** Gap: no VNA calibration or port-2 condition is stated. The γ-based field axis is adequate for couplings (frequency differences) but μ0H0 is not an independent measurement.

**Claims affected.** A-03, C-07, D-01.

**What would close it.** State the calibration and what terminated each port.

## Topic 2: Extracting J, ring frequencies and couplings

**What the paper does.** Bare rings by complex fits [C-005]; J from dip splitting, then dip/peak positions; mode couplings quoted with no procedure.

**What standard practice requires.** A fit of a model that includes mode overlap, with uncertainties.

**Assessment.** Gap. Dip positions are not eigenfrequencies for overlapping modes, the in-situ ring detuning is assumed to equal the bare one although the loaded spectra show the opposite ordering, and Fig. 1(b) and 1(c) disagree at 4 mm.

**Claims affected.** A-01, A-02, A-03, A-06, C-02, C-03, C-05.

**What would close it.** One global complex fit per d of S11, S21, S22 over frequency and field.

## Topic 3: Coupling regime

**What the paper does.** Quotes g0, κl, κm, C ≈ 2 and uses "polaritons" and "avoided crossing".

**What standard practice requires.** The regime from g against both linewidths [C-001].

**Assessment.** Gap in wording and interpretation: κm < g < κl is induced transparency. The values themselves are reported openly, which is what allows the check. My colour-map dip fits give smaller half-widths for some spectra (35-60 MHz) without changing g < κ.

**Claims affected.** B-03, D-04, F-01.

## Topic 4: Model and simulation

**What the paper does.** Clear input-output derivation (Eqs. 1-6, Notes A-C); COMSOL for field, g(θ), J(d).

**What standard practice requires.** Overlay with one parameter set and a residual.

**Assessment.** Sound in structure: Eqs. (5) and (6) were re-derived numerically and behave as described. Gap in validation: parameters differ between main text and supplement, and no quantitative overlay is shown. Eq. (S19) appears to have S11 and S22 exchanged relative to Eq. (S36) (cosmetic).

**Claims affected.** A-04, D-02, E-01, E-02.

## Topic 5: Processing of modulation and delay

**What the paper does.** Magnon-free reference subtraction and phase derivative (Fig. 4).

**What standard practice requires.** Stated reference, derivative window and smoothing.

**Assessment.** Gap in description; the text values agree with the figure.

**Claims affected.** D-01, D-03, D-05.

## Topic 6: Controls, replication and availability

**What the paper does.** A θ sweep that moves the sphere to the field node, several separations, a two-arm ring for backscattering.

**What standard practice requires.** A remote-readout null and repeats.

**Assessment.** The θ sweep is a good built-in null for the single ring. No null for the remote configuration, one assembly, no uncertainties anywhere, data DOI is a placeholder.

**Claims affected.** C-01, B-02, F-04.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | F-04 |
| P-2 | Fitting described | departs | Topic 2 |
| P-3 | Uncertainties | departs | Topic 2; B-02 |
| P-4 | VNA and field calibration | departs | Topic 1 |
| P-5 | Remote-readout control | departs | C-01; Topic 6 |
| P-6 | Reference and derivative processing | departs | Topic 5 |
| P-7 | Conclusions tied to results | departs | D-03, D-07, F-01 |
| P-8 | Values agree across sections | departs | A-01, C-02, E-02 |
| P-9 | Derived numbers recompute | departs | A-01, D-04, D-06 |
| P-10 | Figures and captions match text | departs | Minor points: S4, S7, S8 captions |
| P-11 | Repeats and assemblies | not enough detail to tell | Topic 6 |
| P-12 | Coupling regime | departs | B-03; Topic 3 |
| P-13 | Frequencies from model fits | departs | A-03; Topic 2 |
| P-14 | Model reproduces spectra | departs | E-01, D-02 |
| P-15 | Simulation compared quantitatively | departs | A-04 |

## Effect on verdicts

No verdict changed.
