# Phase 5: Methods deep-dive

## Topic 1: Differential SQUID-on-tip magnetometry under gate modulation

**What the paper does.** Measures Bz_ac at 1.32 kHz under top, bottom, pure-n or pure-D modulation (pp. 4, 7, 19).

**What standard practice requires.** Amplitude in the physical variable, and for step-like features a width and height checked against amplitude (lock-in theory; no outside source).

**Assessment.** Sound in design: separating n and D modulation is an effective test of which variable a feature depends on, and the Streda tracking ties the signal to the C = ±5 state. Gap: D_ac is not given in V/nm, no amplitude series is shown, and transport peak areas do not match the stated voltages (D-04).

**Claims affected.** D-02, D-04, C-02, E-04.

**What would close it.** D_ac and n_ac at the sample; width and height against amplitude.

## Topic 2: Reconstruction and gap extraction

**What the paper does.** Untrained physics-informed network, loss on Bz mismatch, 400 epochs (pp. 30-31); δM converted to Δ (p. 7).

**What standard practice requires.** Tests on synthetic data with noise, as in the method's source [C-009].

**Assessment.** Gap: only forward reproduction is shown, which the loss enforces; harmonic-to-step conversion, noise sensitivity and uncertainty are absent; Figs. 3b,c are clipped.

**Claims affected.** C-01, C-02, C-03, E-04.

**What would close it.** Phantom reconstruction, stated conversion, unclipped histogram.

## Topic 3: Establishing the order of a transition

**What the paper does.** Differential peaks, field expansion, hysteresis, mean-field and one non-interacting comparison (pp. 7-11, 23-24).

**What standard practice requires.** A discontinuity resolved below instrumental width, or hysteresis shown independent of sweep rate; coexistence identified [C-003 for the expected signatures].

**Assessment.** Gap: widths not tested against amplitude; hysteresis small, at one boundary, not at base temperature, no rate test; the field-independence argument for continuous transitions is wrong; measured boundaries adjoin metallic regions.

**Claims affected.** D-02, D-03, D-09, D-10, D-14, F-02.

**What would close it.** Amplitude and rate series; compressibility across LAF-M1-QAH-M2-LPI.

## Topic 4: Transport and sample

**What the paper does.** One Hall bar; maps, fan diagrams, temperature-dependent loops (pp. 2-4, 19).

**What standard practice requires.** Statement of device number and reproducibility.

**Assessment.** Sound for identifying the QAH state (quantization, hysteresis, Streda). Gap: one device, and no statement on others or on thermal cycles. The metallic regions M1 and M2 are shown plainly but then labelled LAF and LPI in Fig. 4c.

**Claims affected.** D-03, F-03.

**What would close it.** A second device; consistent labels.

## Topic 5: Uncertainty, statistics and availability

**What the paper does.** No uncertainties on Δ, δn, Dc, D_QAH; data and scHF code on request (p. 18).

**What standard practice requires.** Uncertainties on headline numbers; deposited data and code.

**Assessment.** Gap: neither is provided; reconstruction code is not mentioned.

**Claims affected.** C-02, C-04, B-06, D-13.

**What would close it.** Error budgets; repository deposit of maps, transport data and reconstruction code.

## Topic 6: Mean-field modelling

**What the paper does.** Two-band scHF with gate-screened interactions; εr, gate distance, αVI chosen to match experiment (pp. 24-28).

**What standard practice requires.** Disclosure of fitted parameters (done) and sensitivity to them.

**Assessment.** Sound as an illustration of level crossings; gap: no sensitivity study, no U-D conversion, no metallic phase at n = 0 though the device shows two.

**Claims affected.** D-12, D-13, D-14, E-05.

**What would close it.** Parameter sweep, stated U(D), ansatz allowing metallic or mixed states.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposited | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | C-02, D-04; Topic 5 |
| P-3 | Amplitude, rate, null controls | departs | D-04, D-10 |
| P-4 | Alternatives to first order | departs | D-02, D-14, E-05 |
| P-5 | Processing steps described | departs | C-02, D-06 |
| P-6 | Colour scales readable | departs | C-03, D-01 |
| P-7 | Labels and values agree | departs | D-03, D-05, D-10 |
| P-8 | Evidence for tier-3 claims | departs | D-02, D-03, F-02 |
| P-9 | Device number, image selection | not enough detail to tell | Topic 4 |
| P-10 | Peak width against amplitude | departs | D-04 |
| P-11 | Discontinuity and rate-independent hysteresis | departs | D-02, D-10 |
| P-12 | Inversion tested beyond forward fit | departs | C-01 |
| P-13 | Lock-in to δM conversion | departs | C-02 |
| P-14 | Resolution against tip and height | departs | Topic 7 |

## Topic 7: Spatial resolution

**What the paper does.** States ~100 nm resolution (p. 13) with a ~200 nm tip at ~200 nm height (p. 19).

**What standard practice requires.** Resolution of stray-field imaging is set by the larger of sensor size and height, about 200 nm here (unverified judgement).

**Assessment.** Gap: the 100 nm figure is not derived; it does not change any verdict, since domains discussed are 1-2 µm.

**Claims affected.** none.

**What would close it.** State how the figure was obtained.

## Effect on verdicts

No verdict changed.
