# Methods deep-dive

## Topic 1: One-port S11 measurement and reflectionless points

**What the paper does.** VNA S11 versus field and frequency; dips, zero contours, Argand loci, phase and one winding loop (Fig. 2).

**What standard practice requires.** A reflectionless state is a zero of the scattering coefficient at real frequency [C-002]; showing it from complex data is the right approach. A stated calibration, reference plane and noise floor are needed to interpret depths near -60 dB.

**Assessment.** Sound in approach: using both quadratures, the phase reversal and a winding number is stronger than dip depth alone. Gap: no calibration, noise floor, frequency step, IF bandwidth or repeat is reported, and no uncertainty on any minimum.

**Claims affected.** C-01, C-02, C-10.

**What would close it.** State the calibration and noise floor and show a repeated sweep.

## Topic 2: Baseline and controls

**What the paper does.** Compares 330 Oe with -500 Oe (Fig. 4a). The bare trace already dips to -38 dB.

**What standard practice requires.** A comparison where the effect is absent, discussed quantitatively.

**Assessment.** The control exists but is not used to say how much the magnetic film adds: near critical coupling is a property of the resonator, and the magnons move the zero by a small amount across the axis. No off-resonance phase trace is shown.

**Claims affected.** C-01, D-02.

**What would close it.** Complex S11 at -500 Oe and at 0 Oe beside the four field traces.

## Topic 3: Coupled-mode model and fits

**What the paper does.** Eq. (2); fits in S7; no parameter table or data-model overlay in the main text.

**What standard practice requires.** Overlays, parameters, uncertainties and correlations.

**Assessment.** Gap. This review inferred the parameters: g(0) = |km - kp|/2 = 11.1 MHz and mean Im lambda = (km + kp)/2 = 37.7 MHz give km = 48.8, kp = 26.6 MHz (taking km > kp; the other order cannot give the plotted thresholds). g(-1) = |kp - gamma/2 - km|/2 = 24.4 and g(+1) = |kp + gamma/2 - km|/2 = 2.2 give gamma/2 = 26.6 MHz. Then at wm = wp, with g = 14.3 MHz:

S11 = -[(i km - x)(i(kp - gamma/2) - x) - g^2] / [(i km - x)(i(kp + gamma/2) - x) - g^2], x = w - wp.

At x = 0 and kp - gamma/2 = 0: |S11| = g^2 / (km (kp + gamma/2) + g^2) = 204 / (48.8 x 53.2 + 204) = 0.073 = -22.7 dB.

What agrees: with kp - gamma/2 = -1.6 MHz the zero reaches the real axis at detunings of -62 and +62 MHz (Fig. 3a has wm/wp = 0.985 and 1.015), at 4.1604 and 4.1564 GHz; Fig. 2d has 4.1605 and 4.1561 GHz.

What does not: Eq. (2) as printed gives -27 to -20 dB at resonance for kp - gamma/2 from -1.6 to +1.6 MHz, against -34 dB measured, and a bare resonance at most about 3 MHz wide at -30 dB against about 7.5 MHz in Fig. 4a. A single amplitude factor of about 0.45 with kp - gamma/2 = -1.6 MHz gives a bare minimum of -37 dB (measured -38), width 6.5 MHz, and a resonance minimum of -34 dB (measured -34). So the depth mismatch is not evidence against the model if such a factor, not in Eq. (2) or stated, was fitted. The 0.9 MHz double minimum remains: a numerical search over detuning (±500 MHz) at g = 14.3 MHz finds one minimum only. With the same damping at all angles the 0 and 5 deg depths should be nearly equal; they are -34 and -41 dB. A complex background or per-angle damping could account for these.

Sensitivity: the inference relies on reading Fig. 4d to about 0.2 MHz and on the thresholds being those of the fit. Depth near a zero is very sensitive to kp - gamma/2.

**Claims affected.** B-03, E-02, E-06, E-07, E-08, E-10.

**What would close it.** S7 with overlays of complex data.

## Topic 4: Exceptional-point identification

**What the paper does.** Fits g at five angles, compares with a constant threshold, plots reconstructed eigenvalues.

**What standard practice requires.** Parameters resolved relative to their uncertainties on both sides of the degeneracy, and a measured signature tied to the fit (unverified judgement; no single benchmark).

**Assessment.** Gap. Eigenvalues are model outputs; linewidths (tens of MHz) exceed the splittings; no point near the degeneracy; Re and Im panels imply different thresholds (12.5 and 11 MHz).

**Claims affected.** E-07, E-08, E-09, E-10, F-01.

**What would close it.** Finer angle steps between 10 and 15 deg with field-swept complex fits and uncertainties.

## Topic 5: Field-to-magnon-frequency mapping

**What the paper does.** Draws a near-linear magnon line (Figs. 2c, 4c) of 0.45-0.6 MHz/Oe.

**What standard practice requires.** A measured or stated FMR relation. For a saturated in-plane film, f = gamma' sqrt((H+Ha)(H+Ha+Hd)), so df/dH = gamma' (2H+2Ha+Hd) / (2 sqrt((H+Ha)(H+Ha+Hd))) >= gamma' (about 2.8 MHz/Oe for g = 2). This is a derivation by this review, assuming a uniform-mode form and g near 2.

**Assessment.** Gap: the drawn slope is about 4.7 to 6 times below this bound. The measured frequency pulling of about 2 MHz at the dips needs, with the parameters of Topic 3, a detuning of roughly 30 to 80 MHz, consistent with the drawn line and not with the hundreds of MHz the bound implies. Either the film is not saturated and uniform, which the paper assumes without data, or the near-resonance picture needs revision.

**Claims affected.** C-09, D-02, D-04.

**What would close it.** Magnetization loop and broadband FMR of the film.

## Topic 6: Data, code and supplement

**What the paper does.** Cites a supplement (S1-S7) that is not with the preprint; no data or code statement.

**What standard practice requires.** The supplement and the data behind the fits.

**Assessment.** Gap.

**Claims affected.** B-02, C-11, E-07.

**What would close it.** Post the supplement and complex S11 files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and supplement available | departs | Topic 6 |
| P-2 | fit uncertainties | departs | E-07; Topic 4 |
| P-3 | VNA calibration | not enough detail to tell | Topic 1 |
| P-4 | off-resonance comparison | complies | Topic 2; E-01 |
| P-5 | alternatives tested | departs | E-05; F-01 |
| P-6 | processing described | not enough detail to tell | C-05, C-08 |
| P-7 | consistency of numbers | departs | C-02, C-03, E-08 |
| P-8 | conclusions match results | departs | E-10, F-02 |
| P-9 | devices and repeats | not enough detail to tell | Topic 1 |
| P-10 | complex-data evidence of RL | complies | C-05, C-06, C-10 |
| P-11 | model overlaid on data | departs | B-03; Topic 3 |
| P-12 | EP resolved against linewidth | departs | E-10; Topic 4 |
| P-13 | g(theta) against driving field | departs | E-05 |
| P-14 | magnon dispersion | departs | Topic 5 |

## Effect on verdicts

No verdict changed at Phase 5. Changes made in verification are logged in 07_verification.md.
