# Phase 5: Methods

## Topic 1: Receive channelizer without a polyphase filter

**What the paper does.** 2048-point FFT, per-bin DDC, 1024-sample boxcar, tones snapped to 488.28125 Hz (Sec. 3.3).

**What standard practice requires.** Leakage and scalloping of a plain FFT bin are quantified for tones at any offset [C-004]; polyphase filtering is the usual remedy [C-003].

**Assessment.** Gap. The nulls, the scalar gain correction and the software-only cost are sound. Pairs with equal bin-centre offset are not rejected (amplitude |d/(p+d)|), and offset-dependent SNR loss of up to 3.9 dB is not discussed.

**Claims affected.** B-01, B-03, B-05, F-03, F-04.

**What would close it.** Predicted and measured pairwise leakage for a real tone schedule; noise floor against offset.

## Topic 2: Loopback comparison

**What the paper does.** Identical 1000-tone comb through both generations, 60 s each (Sec. 5.1).

**What standard practice requires.** A test able to reveal the artefact of interest; noise levels quoted as densities.

**Assessment.** Using one comb for both generations is sound. Gap: aliases of a grid-snapped comb fall on the carrier or on nulls, so the test cannot see the former; levels are read by eye.

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** Modulation of selected partner tones; tabulated per-channel noise densities.

## Topic 3: On/off-resonance noise

**What the paper does.** PSD of arg(I+jQ) on resonance and 1 MHz off, median ratio, 3 dB threshold (Sec. 5.2).

**What standard practice requires.** Compare absolute noise power or resonator quadratures [C-001].

**Assessment.** Gap. The ratio includes the resonance dip depth. Taking both states on the same chips and showing all channels is sound. Tone powers, quality factors, temperature, the averaging band and excluded channels are not given.

**Claims affected.** E-03, E-04, E-05, E-06.

**What would close it.** Summed I/Q or tangent-projected PSDs from the existing timestreams.

## Topic 4: Crosstalk measurement

**What the paper does.** Nine adjacent bins, one energized, DC power after PCA (Sec. 5.3).

**What standard practice requires.** Stated offsets including the predicted worst case, averaging, and processing that cannot remove the signal sought.

**Assessment.** Gap. The zero-tone reference is a good control. Offsets are unstated, each value is one point, PCA may remove correlated leakage, and the figure puts the maximum at channels 3 and 7.

**Claims affected.** F-01, F-02, F-05, B-06.

**What would close it.** Unfiltered, averaged data against offset and bin distance, with a channel table.

## Topic 5: Resource, power and capacity

**What the paper does.** Vivado utilization, wall power by stage (Sec. 4).

**What standard practice requires.** Demonstration at the quoted capacity.

**Assessment.** The tables are clear and recompute. Gap: no run above 1024 tones per chain; faults at full load are reported.

**Claims affected.** A-02, C-03, C-05.

**What would close it.** A 2048-tone run on all chains.

## Topic 6: Availability

**What the paper does.** Links gateware (footnote, not opened in this review).

**What standard practice requires.** Data and analysis code for main results.

**Assessment.** Gap: no timestreams, analysis scripts or tone lists are offered.

**Claims affected.** E-04, F-01, D-03.

**What would close it.** Archive of the Fig. 6, 8 and 9 timestreams and tone frequencies.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | A-06, D-01, F-05 |
| P-3 | Controls and nulls | complies | Topics 3, 4 |
| P-4 | Alternatives tested | departs | E-04, B-06 |
| P-5 | Processing described and robust | departs | D-03, F-02 |
| P-6 | Evidence matches conclusion | departs | A-03, E-04 |
| P-7 | Internal consistency | departs | B-03, F-01, C-05 |
| P-8 | Sample sizes and exclusions | not enough detail to tell | E-02, Topic 3 |
| P-9 | On/off in comparable units | departs | E-04 |
| P-10 | FFT-bin response quantified | departs | B-01, B-05 |
| P-11 | Crosstalk at worst case | departs | F-03, F-05 |
| P-12 | Loopback able to reveal aliases | departs | D-02 |
| P-13 | Capacity demonstrated | departs | A-02 |

## Effect on verdicts

No verdict changed.
