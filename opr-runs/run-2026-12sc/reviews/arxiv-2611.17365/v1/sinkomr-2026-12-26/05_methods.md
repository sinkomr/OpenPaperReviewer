# Phase 5: Methods deep-dive

## Topic 1: Photon calibration in the dry and wet states

**What the paper does.** Calibrates the dry detector on resolved photon peaks, then assumes identical laser settings deliver the same mean energy in the film and bulk states (III B).

**What standard practice requires.** A calibration that holds in the state being measured, or a check that the source flux is unchanged [C-004].

**Assessment.** Dry: sound, with resolved peaks. Wet: a reasonable transfer with no independent check. Optics make a large change in absorbed photons unlikely.

**Claims affected.** C-01, C-02, G-04.

**What would close it.** A flux monitor, a non-wetted witness sensor, or an X-ray line.

## Topic 2: Mean-variance (Poisson) calibration

**What the paper does.** Fits variance against mean for several laser intensities (App. C).

**What standard practice requires.** The intercept equals the noise variance in the same processing, and position dependence is assessed [C-004].

**Assessment.** Gap. The intercepts are 1.4-1.6 times smaller than the variances behind the laser-off widths; the eV axes of Fig. 8 differ from the printed slopes by about 9 %; position dependence is inferred, not measured.

**Claims affected.** G-01 to G-05.

**What would close it.** Laser-off traces interleaved with the Fig. 8 data and processed identically.

## Topic 3: Electrothermal characterization and thermal fits

**What the paper does.** I-V scans, complex admittance, dP/dI, bias power against silicon temperature (III A, App. A, B).

**What standard practice requires.** Fits with stated uncertainties and a model that separates the hypotheses.

**Assessment.** Largely sound, with statistical and systematic errors separated and the correlation of systematics stated. Gaps: the fits are not used to test the constant-load hypothesis quantitatively; −2 ln L of 0.42 and 0.61 for three-parameter fits to about 8-9 points suggests the per-point errors are larger than the scatter.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** A joint fit with a shared Tc and a load term.

## Topic 4: Pulse processing and deconvolution

**What the paper does.** Optimal filter at synchronized times; average pulses; dP/dI applied to get arrival times (III B).

**What standard practice requires.** Templates and data cuts stated.

**Assessment.** Sound in outline; cuts, trace counts and fit windows are not given.

**Claims affected.** C-03, C-04, D-03.

**What would close it.** Selection criteria and event numbers.

## Topic 5: Controls and replication

**What the paper does.** One device, dry then film then bulk, in one cooldown.

**What standard practice requires.** A baseline without the effect and, ideally, a return to it.

**Assessment.** The dry baseline and two separate fills are good controls. No return to dry and no second device or coverage.

**Claims affected.** C-02, F-01.

**What would close it.** A device with different metal coverage in the same cell.

## Topic 6: Relation to prior phonon-transmission work

**What the paper does.** Cites Kapitza-resistance and He-side quasiparticle studies and states that nothing above 1.49 meV has been probed (I, IV B).

**What standard practice requires.** Engagement with heat-pulse studies and the surface-condition dependence of transmission [C-016][C-012].

**Assessment.** Gap. Heat-pulse transmission experiments are not discussed, including one whose heater spectrum reaches above 1.49 meV [C-001][C-002].

**Claims affected.** E-01, E-02, D-01.

**What would close it.** A comparison with that literature.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data for the main results or a reason they are not shared.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** A deposit of pulse amplitudes, I-V data and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 7 |
| P-2 | Analysis reproducible from text | not enough detail to tell | Topic 4; B-05 |
| P-3 | Uncertainties with systematics | departs | C-01, G-03 |
| P-4 | Calibration assumptions carried | departs | G-03, Topic 1 |
| P-5 | Comparison without the effect | complies | B-02, C-02 |
| P-6 | Alternatives tested by measurement | departs | D-01, D-02 |
| P-7 | Processing steps described | not enough detail to tell | Topic 4 |
| P-8 | Conclusions match results | departs | F-01, F-03 |
| P-9 | Independent methods agree | departs | G-04, Topic 1 |
| P-10 | Values consistent | complies | B-01, A-05 |
| P-11 | Numbers recomputable | complies | C-02, G-01 |
| P-12 | Figures match text | departs | G-01 (Fig. 8 axes) |
| P-13 | Devices and traces stated | departs | Topics 4, 5 |
| P-14 | Scatter matches errors | departs | Topic 3 |
| P-15 | Photon flux verified when wet | departs | Topic 1 |
| P-16 | Poisson calibration checked | departs | Topic 2 |
| P-17 | Prior He transmission work addressed | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
