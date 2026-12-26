# Methods

## Topic 1: Noise calibration

**What the paper does.** Gain-sweep SNR improvement, anchored on N_rest from a Y-factor measurement with a variable-temperature 50 Ω source and a line-loss correction (p. 4; supplement III).

**What standard practice requires.** A calibrated source at, or a well-characterised path to, the device input, with systematic uncertainty; a shot-noise tunnel junction is one route [C-010].

**Assessment.** Gap. The extrapolation to the SPA plane is only partly described (split of measured and modelled loss; which plane), and no N_rest or uncertainty values are given. The intercept algebra itself is sound, and treating the Hoff loss bath as at the input temperature is a stated assumption.

**Claims affected.** E-01, E-02, E-03, E-05, F-03.

**What would close it.** Publish N_rest(f) with its loss budget; or calibrate with a switch or tunnel junction at the SPA input.

## Topic 2: Gain, bandwidth and model fitting

**What the paper does.** Pump-off-normalised traces; three-parameter NDPA fit with κ_s fixed from spectroscopy; bandwidth rescaled to 20 dB (pp. 2–3; supplement I).

**What standard practice requires.** Independent inputs for a model test; fit quality over the data set.

**Assessment.** Sound: the model, its finite-gain correction and the normalisation are written out, and the high-gain factor checks. Gap: κ_i is fitted from the compared traces; κ, α_s and H_off are not reported.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Spectroscopy of the idler modes and a parameter table.

## Topic 3: Compression measurement and Kerr calculation

**What the paper does.** Input-referred power from VNA power, background and chain gain; midpoint of the step; multimode second-order Kerr with a perturbative cutoff (supplement II).

**What standard practice requires.** A budget for absolute power; quantified model-data disagreement.

**Assessment.** The procedure and its exclusions are stated, which is good practice. Gap: the excluded systematic terms are not estimated; compression traces are not shown. The |V/Δ| > 0.1 cutoff discards the transitions that would shift the Kerr coefficients most, and the number discarded is not given; the three-distinct-mode processes are also omitted (stated).

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Example gain-versus-power traces; a budget; Kerr values with and without the cutoff.

## Topic 4: Selection and averaging

**What the paper does.** Averages over 20–22 GHz (7–3) and 22–25 GHz (8–2); quotes the best P1dB.

**What standard practice requires.** State why the windows were chosen and give full-range figures.

**Assessment.** Gap, small: the windows leave out higher-noise points of both branches; all are plotted.

**Claims affected.** E-01, E-02, D-01.

**What would close it.** Full-band median and range in the abstract.

## Topic 5: Reproducibility and availability

**What the paper does.** Data on request; no code; no fabrication, wiring or setup description.

**What standard practice requires.** Fabrication and setup details sufficient to repeat the measurement.

**Assessment.** Gap: fabrication, junction parameters, cryostat wiring, HEMT, circulator and temperatures are absent.

**Claims affected.** B-02, E-03.

**What would close it.** A setup diagram and fabrication section; deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | consistent values and definitions | departs | E-03; Topic 1; Fig. 1(d) caption vs text (B-02) |
| P-2 | uncertainties incl. systematics | departs | E-01, D-02, B-02 |
| P-3 | calibration documented | departs | E-03; Topic 1 |
| P-4 | controls and nulls | not enough detail to tell | only pump-off reference shown; C-01 |
| P-5 | processing steps stated | complies | supplement I; Topic 2 |
| P-6 | evidence proportionate | departs | F-02, F-03 |
| P-7 | windows and averaging | departs | Topic 4 |
| P-8 | data and code availability | departs | on request, no code; Topic 5 |
| P-9 | independent model test | departs | C-05 |
| P-10 | input-referred gain | departs | C-01, C-06 |
| P-11 | noise source at device plane | departs | E-03 |
| P-12 | P1dB gain and power uncertainty | not enough detail to tell | D-01, D-02 |

## Effect on verdicts

No verdict changed.
