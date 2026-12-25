# Methods deep-dive

## Topic 1: Susceptibility imaging

**What the paper does.** 86 µA field-coil drive at 277.7 Hz, coil radii 3–6 µm, pickup 0.75–1.6 µm (S2); log and linear maps.

**What standard practice requires.** Interpretation at the resolution set by the sensor, especially near boundaries, as S2 itself says; quantitative use needs modelling [C-005].

**Assessment.** Sound for locating superconducting regions. Gap: the resolution of the DR is not stated as a number, and no check of drive-amplitude dependence near the transition is shown.

**Claims affected.** B-11, C-09, E-10.

**What would close it.** DR at two or three drive amplitudes at one bias point, with I_TES monitored during the scan.

## Topic 2: Flux imaging and current inversion

**What the paper does.** Regularised deconvolution with a measured PSF; fit and residual shown (S5, S7, S8).

**What standard practice requires.** The regularisation strength and height, and robustness to them.

**Assessment.** Sound at high signal: |j| scales with I_TES across bias (B-05), and main paths are visible in raw flux. Gap: σ and z are not given; residuals keep lead-shaped structure; current appears outside metal (Fig. 2k–l) and organised loops arise from an image called noise (S5h).

**Claims affected.** A-08, B-09, C-07.

**What would close it.** State σ and z; repeat at several σ; invert a zero-current image; constrain or mask non-conducting regions as a check.

## Topic 3: AC modulation

**What the paper does.** 50 µA and 250 µA at 23 Hz, lock-in on a second channel.

**What standard practice requires.** A modulation small compared with the scale of the I-V features.

**Assessment.** Gap. The shaded widths are twice the stated values (A-11). The meander 0 %Rn swing reaches the down-sweep return point, but hysteresis keeps the device superconducting (C-04). The temperature series uses 1 mA, which the paper says likely perturbs the state.

**Claims affected.** A-09, A-11, C-04.

**What would close it.** State the drive consistently in text and figures; show one point at smaller drive.

## Topic 4: Transport, bias points and samples

**What the paper does.** I-V by up and down sweeps; %Rn at each imaging point; one device per design.

**What standard practice requires.** Stated criteria for Tc and Rn; uncertainties where a comparison depends on them.

**Assessment.** %Rn values reproduce from the I-V curves. Tc is given without data. One device per design limits generality, which the claims mostly respect.

**Claims affected.** A-02, A-04, A-05, A-06.

**What would close it.** R(T) curves and a statement of how Rn was measured.

## Topic 5: London modelling

**What the paper does.** 2D square-device solution at four Pearl lengths (S7), declared qualitative.

**What standard practice requires.** A Pearl length tied to measurement and a like-for-like comparison with data.

**Assessment.** Sound as a qualitative illustration. Gap: Λ has no unit and is not estimated; meander not modelled.

**Claims affected.** B-07, D-02, D-03, E-07.

**What would close it.** Estimate Λ from δM; solve the meander outline.

## Topic 6: Consistency and availability

**What the paper does.** Data on request; no code statement.

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap. Also: S7 caption %Rn labels (A-10); refs. 1 and 2 duplicate; a broken figure reference in S5.

**Claims affected.** A-10.

**What would close it.** A repository with flux images and inversion code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | A-02; Topic 4 |
| P-3 | Controls and nulls | not enough detail to tell | A-08; temperature series S9–S10 |
| P-4 | Alternatives tested | departs | D-02, D-03, B-09 |
| P-5 | Processing and robustness | departs | Topic 2 |
| P-6 | Conclusions matched to results | complies | E-02, E-03 |
| P-7 | Internal consistency | departs | A-10, A-11, B-05 |
| P-8 | Devices and repeats | departs | Topic 4; one device per design |
| P-9 | Current integrates and stays in metal | departs | Topic 2 |
| P-10 | DR resolution | complies | Topic 1; S2 states it qualitatively |
| P-11 | Excitation leaves state unperturbed | not enough detail to tell | Topics 1, 3 |
| P-12 | Model tied to independent Λ | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
