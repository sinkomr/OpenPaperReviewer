# Phase 5: Methods deep-dive

## Topic 1: THz-pump / X-ray-diffraction-probe measurement and reciprocal-space mapping

**What the paper does.** 10-keV, 10-fs XFEL pulses at 30 Hz, a 39-µm spot on a z-cut crystal, an MPCCD detector, shot-by-shot arrival-time correction with a stated ≈ 20-fs uncertainty (Methods p. 15); rocking scans converted to 3D maps (Methods p. 16, Fig. 2d–f); delay scans at a fixed rocking angle (Fig. 3a).

**What standard practice requires.** A pump–probe diffraction measurement states the delay and the pump state for each rocking scan, the number of shots per point, and an uncertainty on peak parameters; time-resolved X-ray work on ferroelectrics shows rocking curves at several delays and fields (C-002).

**Assessment.** Sound in its instrument description (timing, spot size ≪ THz spot, reciprocal-space conversion equations given). Gap: the delay of the rocking-curve data of Fig. 2, the way the opposite-polarity data were obtained, the shots per point and any uncertainty are not stated (Q-1, Q-3).

**Claims affected.** B-01, B-04, B-05, B-07, B-08.

**What would close it.** A table of delay, polarity, shots and fit uncertainties for each rocking curve.

## Topic 2: THz field characterization and the field inside the crystal

**What the paper does.** The free-space waveform is measured by EO sampling in GaP at the sample position, with a peak of 0.42 MV/cm (Methods p. 14; Fig. 3a). All coefficients (d33, r33, Q33) are defined with this amplitude. The z-cut crystal sees p-polarized THz at 58.6° from the normal (Supp. Note 5); the x-cut crystal sees THz polarized along c in the plane (Methods p. 15–16).

**What standard practice requires.** A coefficient relates a response to the field in the medium; for a high-permittivity crystal, the boundary conditions for the normal component of D and the tangential component of E change the field by factors of several to tens (standard electrodynamics; **unverified judgement**, no source opened).

**Assessment.** Gap, and the most consequential one. The paper's own ε33 ≈ 30 gives |E_z,in|/E ≈ 0.044 for the z-cut geometry and a tangential transmission t ≈ 0.31 for the x-cut one (calculation; assumptions in B-05 and E-04). The effect on the three headline coefficients is 20× (d33) and ≈ 7× (the Q33 ratio).

**Claims affected.** B-05, B-06, D-04, D-05, E-04, E-05, F-01.

**What would close it.** The interface calculation, or a reference crystal of known response in the same geometry.

## Topic 3: Rocking-curve analysis: strain, tilt and the even response

**What the paper does.** Pseudo-Voigt fits; I_Odd = I(+E) − I(−E) described as a shift −2Δφ0 dI/dφ; strain from Δc/c = −cot φ Δφ0; tilt from lobe separation in a map (Supp. Note 1); even response by a two-parameter curve (Supp. Note 2).

**What standard practice requires.** Peak positions fitted separately for each state, with uncertainties; strain and tilt separated by two or more reflections or a map-based fit; a field scan.

**Assessment.** The longitudinal strain order of magnitude is supported (B-03; two independent readings). Gaps: Δφ0 mixes strain and any tilt about the scan axis, and the transverse "displacement" is read from lobe separation (B-07), which does not measure a displacement; the Δc/c uses φ0 = 31.3724° while 10 keV and c ≈ 13.87 Å would give ≈ 32.4° (Q-8, C-013 unverified).

**Claims affected.** B-03, B-05, B-07, B-08, C-07.

**What would close it.** Separate fits of the + and − peaks in three dimensions, with uncertainties, and the photon-energy/angle calibration.

## Topic 4: Time-domain decomposition and the 1.7 THz component

**What the paper does.** Eq. (1) with a E + b E² + a damped sinusoid (8 free parameters), the free-space waveform as input, FFT of the residual over an 8-ps window (Fig. 3a,b); a reversed-polarity check (Fig. S2).

**What standard practice requires.** A coherent mode assigned from data in which its frequency is independent of the drive, an amplitude-versus-field series, and fit uncertainties; for a driven response, the transfer function between the measured drive and the field in the sample (C-001 shows the analogous optical-probe case with the detected frequency fixed by the probe geometry).

**Assessment.** The residual exists at the level of the data (Fig. 3b). Gap: the model subtracts the prompt response with a frequency-independent a, b and the free-space field, and the drive rings at ≈ 0.6-ps spacing for its first ≈ 3 ps (weaker structure after), so a residual at 1.7 THz is expected from an imperfect subtraction as well as from a mode (C-02, C-04). No unsubtracted-but-differently-modelled version, no uncertainties, and no drive variation are shown.

**Claims affected.** C-02, C-03, C-04, C-07, C-08, D-07, F-01, F-02.

**What would close it.** Variation of the drive spectrum, field scan of the oscillation, fits with uncertainties and with the internal-field transfer function.

## Topic 5: Dielectric-function modelling and the polariton dispersion

**What the paper does.** Far-IR reflectivity from SPring-8 BL43IR, Kramers–Kronig, and a seven-oscillator fit with four oscillators set to polariton frequencies from the literature (Supp. Note 4, Table S1); dispersion from Eq. (S4).

**What standard practice requires.** Oscillator parameters constrained by the measured spectrum in the range in which they are used; polariton frequencies from ISRS data are points of the dispersion at one wavevector, not oscillators of the dielectric function.

**Assessment.** Sound for the measured range (the strong bands at 5.6–7.4 THz and the reststrahlen band are fitted well by the green curve in Fig. S3). Gap below ≈ 5 THz, where the data end (Fig. S3 reading ± 0.3 THz) and the oscillators are borrowed; the model gives ε2 ≈ 5.6 and an intensity absorption length of ≈ 27 µm at 1.7 THz, and k = 1.9 × 10³ cm⁻¹, against the 1.5 × 10³ cm⁻¹ quoted in Supp. Note 5.

**Claims affected.** C-04, C-05, D-05, D-07, D-08.

**What would close it.** Data below 4 THz (THz-TDS) and a fit without borrowed oscillators.

## Topic 6: THz-pump / optical-transmission analysis

**What the paper does.** 800 nm and 400 nm intensity transmission through the 0.5-mm x-cut crystal, converted to Δn/n by the two-interface Fresnel relation and to r33 with the free-space field (Supp. Notes 6, 8).

**What standard practice requires.** Propagation of the THz and probe through the thickness (velocity mismatch, absorption) and the field at the position of the probe enter the conversion; an analyser or interferometer separates index from loss (P-25). C-003 stresses phase matching for THz-phonon-polariton nonlinearity.

**Assessment.** The measurement shows a clear, reversible, field-linear signal (Fig. 4c, S4). Gap: with THz index ≈ 5.3 and probe group index ≈ 2.3 the walk-off is ≈ 5 ps in 0.5 mm; the paper's own dielectric model gives a THz field decay length of ≈ 54 µm; neither enters the conversion. The relation in the paper applied to the stated inputs reproduces the quoted r33 only to 9–13% (D-04).

**Claims affected.** D-03, D-04, D-05, D-06, D-07.

**What would close it.** Thinner crystals (a thickness series), an analyser-based measurement, and a reference crystal.

## Topic 7: THz-induced second-harmonic generation

**What the paper does.** 800-nm probe, SH detected in transmission through the x-cut crystal (Methods p. 15–16; Fig. 4g–i); power dependence (Fig. S6); polarization dependence and a 3m symmetry model (Fig. S7, Eqs. S5–S12).

**What standard practice requires.** The signal of the SH light is compared with changes of the linear transmission at the fundamental and SH wavelengths measured in the same geometry (P-26).

**Assessment.** The symmetry analysis of Supp. Note 9 is sound as a description of a field-linear modulation of a χ(2) response. Gap: the paper itself reports linear-transmission changes at 400 nm (−3.5%) and 800 nm (−3%) of the same size and time profile as the SH change (−3%), and the phase mismatch for a 0.5-mm crystal is Δk L ≈ 1.2 × 10³ rad (from the paper's indices), so the detection is not a bulk polarization measurement (E-02). Fig. S6 and S7 are expected from either origin.

**Claims affected.** E-01, E-02, E-03, E-04, E-05.

**What would close it.** Linear transmission measured in the same shots; a thin (≲ 50 µm) sample.

## Topic 8: Consistency between techniques: field, units and geometry

**What the paper does.** Combines Δc/c from a z-cut crystal and ΔI_SH from an x-cut crystal into Q33 at the same nominal free-space field, and compares the result with a static value built from d33 and ε33.

**What standard practice requires.** A quantity built from two experiments refers both to the same field in the same medium (P-15, P-22).

**Assessment.** Gap. Q33_paper = 2.03 × 10⁻³ and static = 1.65 × 10⁻²; the ratio is 8.1, the field-in-crystal ratio between the two geometries is 6.8–7.4 (E-04). Other cross-technique numbers are consistent: the 0.6-mÅ amplitude is the prompt strain scaled to 0.42 MV/cm (C-07); the SHG ΔP/P_S estimate agrees with the linear-dielectric value to 36% (E-05).

**Claims affected.** B-05, E-04, E-05, E-06, F-01.

**What would close it.** Both responses in one crystal and geometry.

## Topic 9: Uncertainty, statistics and replication

**What the paper does.** Reports central values with 1–3 significant digits and no uncertainty on Δφ0, d33, ω, τ, r33, Q33; states no numbers of shots, scans or crystals; one z-cut and one x-cut crystal.

**What standard practice requires.** An uncertainty on each headline quantity, the unit of replication, and the origin of the scatter (C-STATISTICS and C-UNCERTAINTY cards; the JCGM guide is the benchmark in the cards, **not opened here**).

**Assessment.** Gap. The scatter that can be read is modest for the odd rocking-curve response (≈ ± 0.05 against ± 0.3) and large for the field-even response (Fig. S1a), the oscillation residual (Fig. 3a, purple), and the 400-nm field series (Fig. 4f, ± 25%).

**Claims affected.** B-02, B-05, B-08, C-02, C-07, D-04.

**What would close it.** Fit uncertainties, repeat scans, and a stated number of shots.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** A 54-page document with ten Supplementary Notes, seven figures and Table S1; no data or code availability statement; the supplementary address is blank (p. 18).

**What standard practice requires.** Data for the main results in an archive with an identifier, or a stated reason; analysis described precisely enough to repeat (FAIR principles and the reproducibility manifesto named in the card; not opened here).

**Assessment.** Partial. The supplement is unusually complete about derivations and the numbers used in each conversion. Gap: no data, no code, and several processing steps (field-odd/even decomposition, subtraction, FFT windowing, reciprocal-space fitting) are described in words.

**Claims affected.** all; chiefly C-02.

**What would close it.** Deposit of the shot-resolved diffraction and the waveforms.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 10 |
| P-2 | Code or repeatable analysis detail | not enough detail to tell | Topics 3, 4, 10 |
| P-3 | Uncertainty on headline quantities | departs | Topic 9; B-02, B-05, C-02 |
| P-4 | Uncertainty and assumptions propagated | departs | Topics 2, 6, 8; B-05, D-04, E-04 |
| P-5 | Calibrations described | not enough detail to tell | Topics 1, 2, 3; A-01, B-03 |
| P-6 | A control where the effect should be absent | departs | Topic 6; C-04, D-05 |
| P-7 | Alternatives tested by measurement | departs | C-02, C-04, D-05, E-02 |
| P-8 | Every processing step described | not enough detail to tell | Topic 4; C-02 |
| P-9 | Unprocessed data shown beside processed | departs | C-02; Topic 4 |
| P-10 | Robustness to processing choices | departs | C-02; Topic 4 |
| P-11 | Evidence in proportion to tier-3 claims | departs | C-04, D-05, D-07, E-04, F-01 |
| P-12 | Independent lines of evidence | departs | C-04, D-07, F-01 |
| P-13 | Conclusions matched to results | departs | F-01, F-02, C-04 |
| P-14 | Values beyond established limits accounted for | departs | D-05, D-07 |
| P-15 | Same values everywhere | departs | Topic 8; E-04; B-03 (angle and c), D-04 |
| P-16 | Derived numbers can be recomputed | complies (mostly) | B-03, B-05, E-04, E-06 agree; D-04 differs by 9–13%, C-05 k differs 25% |
| P-17 | Figures show what the text says | departs | B-07 (lobes), C-07 (Fig. 2a vs 3a), Fig. 2 delay |
| P-18 | Separate panels show separate data | complies | D-02; Fig. 4e vs 4h are different measurements with a similar shape (E-02) |
| P-19 | Sample size and replication | not enough detail to tell | Topic 9 |
| P-20 | Analysis choices disclosed | departs | Topics 1, 4; B-01 |
| P-21 | Scatter fits the measurement | complies (as far as read) | A-04, C-01, E-01 |
| P-22 | Field referenced to the field in the crystal | departs | Topic 2; B-05, E-04 |
| P-23 | Several fields and delays; strain separated from tilt | departs | Topic 3; B-02, B-05 |
| P-24 | Mode frequency independent of the drive | departs | C-02, C-04 |
| P-25 | Propagation and absorption in transmission | departs | Topic 6; D-05 |
| P-26 | SH separated from linear optics | departs | Topic 7; E-02 |
| P-27 | Oscillators constrained by measured data | departs | Topic 5; C-05 |

## Effect on verdicts

No verdict changed.
