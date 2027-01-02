# Phase 5: Methods deep-dive

## Topic 1: YSR spectroscopy and deconvolution

**What the paper does.** V-coated tip, 1.1 K, 15 µV modulation, numerical deconvolution of the tip density of states, multi-Gaussian fit (S3 B, Figs. 2d, 3b, S4).

**What standard practice requires.** A reconvolution check and visible peaks in the raw data.

**Assessment.** Sound. Reconvolution reproduces the data; the tip-position test gives σ = 3 µeV. Gap: no per-site fit uncertainty, no stated rule for assigning peaks to α-δ.

**Claims affected.** B-04, B-05, C-02, C-05.

**What would close it.** Deposit raw spectra and fit code; report per-site fit errors.

## Topic 2: LDOS from constant-current dI/dV images

**What the paper does.** dI/dV recorded during constant-current imaging with the setpoint bias equal to the lock-in bias (Fig. 3d: 5 mV, 1 nA; Fig. S8: ±5 to ±25 mV), then Bragg filtering and 150 pm averaging (S4).

**What standard practice requires.** A measurement whose normalization does not depend on the quantity sought: constant height, or a normal-state zero-bias map [C-002], [C-003].

**Assessment.** Gap, and the most consequential one. The signal is proportional to ρ(r,V) divided by the integral of ρ(r,E) from 0 to eV, so an energy-independent local change of ρ cancels. Bragg filtering does not undo this.

**Phase 7 addition: what the topograph says (reviewer's reading).** Fig. 3a was recorded at 5 mV and 1 nA, so its height follows the integrated LDOS up to 5 meV [C-004] as well as the structure. Grey levels inside the site circles (600 dpi render; bar -60 to +20 pm taken as linear; 13 px radius; sites more than 1 nm from the vacancy on the Fig. 3a bar, labelled sites excluded) give a site-height standard deviation of 2.6 pm, or 1.3 pm after removing a linear tilt, and nearest-neighbor differences of 1.6 pm rms. With 2κ ≈ 2.05 Å⁻¹ (assumed 4 eV barrier), 1.6 pm is about 3% in integrated LDOS (exp(0.0205 × 1.6) - 1 = 0.033), which by Eq. (1) (about 0.0037 meV per 1%) is 0.012 meV. The observed neighbor differences in ε are 0.061 meV rms; producing them would need about 17%, or 7.6 pm. So a density-of-states cause of the site-to-site differences looks unlikely. Limits: a figure reading, image processing unknown, height changes could compensate, and the tip need not see the ρ0 that the Fe orbitals couple to. The correlation of height with ε is weak and depends on the radius cut (r = -0.22 beyond 1 nm, -0.12 beyond 1.5 nm).

**Claims affected.** D-02, D-03, D-06, E-01, E-02, E-05.

**What would close it.** Constant-height E_F maps of the same area above Tc or in field, correlated point by point with ε_γ; as a first step, the measured site heights of Fig. 3a against ε_γ.

## Topic 3: spatial statistics of the ε_γ map (reviewer's re-analysis)

**What the paper does.** Shows ε_γ as colored dots (Fig. 3c) and sorted by value (Fig. 4a); no spatial statistics.

**Procedure used here.** Fig. 3c was rendered at 600 dpi. Dot centers were read from an enlarged crop (222 dots read; the text says 225). Each dot's median color on a ring was matched to the color bar (median color mismatch 4 RGB units, a few larger). The digitised range is 0.107-0.479 meV, matching 0.10-0.49. Distances use the Fig. 3d scale bar; in units of the site spacing a, 1 nm on that bar is 2.5a.

**Results.**

| Distance from vacancy (panel nm) | Sites | Mean (meV) | Standard deviation (meV) |
|---|---|---|---|
| 0-0.6 | 9 | 0.280 | 0.126 |
| 0.6-1 | 16 | 0.368 | 0.083 |
| 1-2 | 55 | 0.357 | 0.049 |
| 2-3 | 57 | 0.355 | 0.049 |
| 3-4 | 33 | 0.365 | 0.031 |
| beyond 4 | 52 | 0.364 | 0.032 |

For the 197 sites more than 1 nm from the vacancy, the pair correlation of ε is about -0.12 at separation a, -0.12 at about 1.7a, +0.51 at about 2a, and near zero beyond 2.3a. The nearest-neighbor correlation is -0.12 when only well-matched colors are used. A periodogram on the measured positions has its largest peak near the zone boundary of the site lattice (|q| = 0.60 cycles per a, about 30°), power 27 against a maximum of 14 in 200 random shufflings; a single such sinusoid (amplitude 17 µeV) explains about 15% of the far-field variance.

**Check.** A second, separate reading of the same panel in Phase 7 (dot positions taken from the Fig. 3a circles) reproduced the pattern: r = -0.12 at a, 0.43-0.47 at 2a.

**Assessment.** The far field is not a smooth function of position. The short-period part could be structural, electronic or an artifact of the order in which sites were measured; the paper does not give that order. This is a reading from a figure, to be confirmed on the authors' numbers.

**Claims affected.** E-02, E-03, C-03.

**What would close it.** The authors' ε(r) table, its spatial autocorrelation and Fourier transform, the acquisition order, and repeats of a sublattice in a different order.

## Topic 4: controls and replication

**What the paper does.** One area with one visible vacancy; one Fe binding-site type; tip-position test on one atom.

**What standard practice requires.** Repeatability after moving the atom away and back; a defect-free area; more than one defect.

**Assessment.** Gap. The number of crystals, atoms and tips behind Fig. 3 is not stated.

**Claims affected.** C-03, E-03.

**What would close it.** Return-to-site repeats; a second area without the vacancy; a second vacancy.

## Topic 5: calibration and internal consistency

**What the paper does.** Scale bars on images; tip gap 0.74-0.75 meV.

**What standard practice requires.** Scale consistent with the lattice constant [C-009].

**Assessment.** Gap. Scale bars in Fig. 3a and 3d disagree (about 82 and 72 px for 1 nm) and imply site spacings of about 0.35 and 0.39 nm against 0.333 nm; only the second is well outside calibration tolerance. Site labels 1-5 differ by one site between Fig. 3a and 3c. Also: text says eight energies from -20 to 20 mV, S4 and Fig. S8 have ten from -25 to 25 mV; S2 caption repeats "-200 mV"; "Section S2 A" should be S4.

**Claims affected.** C-01.

**What would close it.** Calibration statement and corrections.

## Topic 6: CDW search and availability

**What the paper does.** FFTs at ±200 mV (Fig. S2); data "will be publicly available at Zenodo".

**What standard practice requires.** A search under the conditions where a CDW was reported [C-001]; a deposit with identifier.

**Assessment.** Gap on both.

**Claims affected.** A-02, F-01.

**What would close it.** Low-current, multi-bias topography; a Zenodo DOI with code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited with identifier | departs | Topic 6 |
| P-2 | Analysis repeatable from text | not enough detail to tell | Topic 1 |
| P-3 | Uncertainties on derived values | departs | Topic 1; claim A-03 |
| P-4 | Length and energy calibration | departs | Topic 5; claim C-01 |
| P-5 | Region without the effect | departs | Topic 4 |
| P-6 | Alternatives tested by measurement | departs | claims A-02, D-04 |
| P-7 | Processing described and robust | not enough detail to tell | Topic 2 |
| P-8 | Evidence matches tier-3 claims | departs | claims E-01, E-02 |
| P-9 | Second line of evidence | departs | claims D-06, E-01 |
| P-10 | Abstract and conclusions match results | departs | claims E-01, F-02 |
| P-11 | Internal agreement | departs | Topic 5 |
| P-12 | Number of independent units | departs | Topic 4 |
| P-13 | Null statements quantified | departs | claims D-03, D-04 |
| P-14 | LDOS maps respond to LDOS | departs | Topic 2 |
| P-15 | Return-to-site reproducibility | departs | Topic 4 |
| P-16 | J, ρ0, K, Δ separated | departs | claim D-06 |
| P-17 | CDW tested under reported conditions | departs | claim A-02 |

## Effect on verdicts

No verdict changed.
