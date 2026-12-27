# Phase 5: Methods deep-dive

## Topic 1: Differential planar Hall readout and its zero

**What the paper does.** ΔR = R(+5 mT) − R(−5 mT) is measured after each 10 ns write pulse with a 200 µA read current and a 200 ms integration (Eq. 1; Methods p. 18–19). The single-orientation responses are mapped against θH (Fig. 2e) and shown to add in two-orientation arrays (Fig. 3).

**What standard practice requires.** The method is established (refs. 36, 37; records, C-003 abstract, and C-004 record only). A claim about the size of ΔR in a state with a small signal needs the zero of the scale and the state-independent background (P-6, P-26). The probing field makes the readout invasive by 5 mT, which the paper keeps below the switching threshold (A-03).

**Assessment.** Sound for the relative levels and for the sublattice-resolved readout: the superposition check at four angle–sublattice combinations agrees within about 10% (C-04). Gap: no absolute zero (Phase 7 check: the compensated states ② and ⑤, which are the reverse of each other, differ by about 10 mΩ in the 90° panel of Fig. 4a, a difference that needs no zero; see D-06). Figs. 1f, 3, 4a and SI Fig. 7 are offset vertically without a statement (state ① reads 18.5 mΩ and −3 mΩ at the same θH = −60° in the top and middle panels of Fig. 4a); no reference channel without nanomagnets is shown; the observed triangular-array steps are 25 to 60% larger than the one-third scaling of the single-array values (a different device).

**Claims affected.** D-06, D-07, E-01, D-02.

**What would close it.** ΔR on an absolute scale for the eight states at several θH, with the zero set by a channel without nanomagnets; a statement of the offsets of the plotted curves.

## Topic 2: Number of devices, number of magnets and reproducibility of the switching windows

**What the paper does.** One array of each type is shown, about 4 µm × 4 µm. By the stated lattice (a = 700 nm) this holds about 110 magnets, about 35 to 40 per orientation (my estimate; the paper gives no count). Fig. 2d gives the range over which switching occurs. The gaps between the windows are 1.8 and 1.1 mA, each ±1 mA by reading (Fig. 2d); the protocol amplitudes of Fig. 4b–c (24, 35, 45 or 46 mA) lie 0.8 to 2.3 mA from a window edge. The MFM image of ⑤ has unintended reversals of 40° magnets "as a result of a slightly excessive pulse amplitude" (p. 11).

**What standard practice requires.** The number of independent devices and of repeated sweeps behind each result, the definition of the error bar, and an estimate of how the windows scale with the number of magnets (P-18, P-25). For a distribution of switching thresholds the tails widen as magnets are added (an extreme-value effect; judgement, not a sourced benchmark).

**Assessment.** Gap. The demonstration is real for the shown device; reproducibility, drift and scaling of a 1 to 2 mA margin are not shown.

**Claims affected.** C-02, D-01, D-02, D-04.

**What would close it.** Repeated sweeps of one array (for example 100 cycles of each protocol), two or more devices, and the switching-current distribution per sublattice from a count of magnets switched (for example by MFM) against the pulse amplitude.

## Topic 3: Alternatives to SOT: Oersted field and Joule heating (calculations)

**What the paper does.** An Oersted field of at most 3.5 mT at 48 mA (COMSOL, SI Note 1) is compared with a 6 mT coercive field (Fig. 1d). Heating is not mentioned.

**What standard practice requires.** A statement of the current at the device and an estimate or a measurement of the temperature rise for ns pulses at J ≈ 10^12 A/m² (P-22; no sourced benchmark was opened, so this item rests on judgement).

**Calculations (mine; inputs marked).**

(a) Current density: J = I/(w d) with w = 6 µm and d = 8.2 nm (Ta + W): 0.98 × 10^12 A/m² at 48 mA, 0.73 × 10^12 at 36 mA, 0.49 × 10^12 at 24 mA. The COMSOL map reads about 0.8 × 10^12 at the array at 48 mA (±0.15).

(b) Oersted field of a strip: μ0H = μ0I/(2w) = 5.0, 3.8 and 2.5 mT at 48, 36 and 24 mA (all current in the Ta/W strip; an upper bound of the straight-strip form).

(c) Field along y switching a Stoner–Wohlfarth particle: h_sw = (cos^(2/3)ψ + sin^(2/3)ψ)^(−3/2) with ψ the angle between the easy axis and y. The measured critical current is for comparison:

| θnm (°) | 90 | 80 | 50 | 40 | 20 | 10 |
|---|---|---|---|---|---|---|
| ψ = 90° − θnm (°) | 0 | 10 | 40 | 50 | 70 | 80 |
| Oersted-only prediction, h_sw / h_sw(90°) | 1.00 | 0.67 | 0.50 | 0.50 | 0.57 | 0.67 |
| Measured critical current / value at 90° (Fig. 2d, ±0.05) | 1.00 | 1.14 | 1.48 | 1.91 | 2.50 | 2.95 |

The Oersted-only prediction falls and then rises, the measurement rises monotonically; the sign of the trend between 90° and 50° is opposite. This depends on coherent rotation; real magnets reverse by nucleation, so it is a guide, but the opposite trend is clear. The demagnetizing factors of the paper (0.0155, 0.0025, 0.982) give an anisotropy field Ms(Nx − Ny) = 11.7 kA/m, μ0H_K = 14.7 mT (ellipsoid estimate for 350 × 100 × 2.3 nm: 0.0032, 0.0213, 0.9755, so the paper's factors are 20 to 25% lower, consistent with a stadium shape).

(d) Joule heating: ΔT = 2ρJ²d√(t/π)/e for a film of thickness d heated for t = 10 ns on a semi-infinite SiN substrate, effusivity e = √(κρc) ≈ 2.6 × 10³ W s^½ m⁻² K⁻¹ (κ = 3 W m⁻¹ K⁻¹, ρc = 2.2 × 10⁶ J m⁻³ K⁻¹; recalled values). The resistivity of the Ta/W bilayer is not given; 100 to 200 µΩ·cm is a recalled range for sputtered β-Ta and thin W, not a sourced one.

| I (mA) | ΔT, ρ = 100 µΩ·cm | 150 µΩ·cm | 200 µΩ·cm |
|---|---|---|---|
| 12 | 21 K | 32 K | 43 K |
| 24 | 86 K | 129 K | 171 K |
| 36 | 193 K | 289 K | 386 K |
| 48 | 343 K | 514 K | 686 K |

The scaling is ΔT ∝ ρ I² (four times for twice the current) and the results are most sensitive to ρ and e; the uncertainty is a factor of 2 to 3 (a thin SiN layer on Si would lower the result; a thermal boundary resistance would raise it). A SiN layer thinner than about 100 nm on Si would lower ΔT; the model holds while heat flow is one-dimensional (the 4 µm array is much wider than the 120 nm diffusion length in 10 ns).

**Assessment.** Gap for heating (no estimate, no measurement), partly sound for the Oersted field (FEM, plus the independent orientation trend of (c), which supports an SOT-type origin).

**Claims affected.** B-01, B-05, B-06, B-07.

**What would close it.** The pulse current and the channel temperature during the pulse (an oscilloscope trace at the device and the channel resistance versus temperature), and the same array on a non-SOT underlayer.

## Topic 4: Field during the write pulse and the measurement sequence

**What the paper does.** Each cycle is: write pulse; R_H at +5 mT; R_H at −5 mT (p. 19). Switching is described as "field-free".

**What standard practice requires.** A statement of the field during the pulse; with an electromagnet the remanent field of the yoke is of the order of mT (judgement).

**Assessment.** Gap in the description. The data in Figs. 3 and 4a show the same windows at five different θH, which indicates that the probing field angle does not matter at the resolution of the windows.

**Claims affected.** B-07.

**What would close it.** Loops with the field set to zero before each pulse.

## Topic 5: Micromagnetic and macrospin modelling

**What the paper does.** MuMax3 with Ms = 900 kA/m, Aex = 13 pJ/m, α = 1 (SI Note 2); CMTJ macrospin with θSH = 0.25 from ref. SI-4, α = 0.025 and a 4 ns pulse (SI Note 3).

**What standard practice requires.** Parameters taken from the same stack, a quantitative comparison and stated differences (P-23, P-29; C-001 compares simulation and experiment on the same quantity).

**Assessment.** Qualitatively sound; quantitatively loose. The simulated switching field (about 12 to 18 mT, SI Fig. 2, 3a) is 2 to 3 times the measured 6 mT; the macrospin curve for τFL/τDL = 0 lies 11 to 24% below the data from 20° to 60°; the spin Hall angle 0.25 is not the 0.32 of the cited source (C-002) and refers to a different underlayer. The text and the best-fit curve disagree on the existence of a Type X/Y boundary (B-04).

**Claims affected.** A-05, B-04, B-05.

**What would close it.** Simulations with stack-specific parameters, a fit of the critical current versus pulse width, and a statement of the disagreements.

## Topic 6: Magnetic force microscopy

**What the paper does.** Vacuum MFM with a Ta(2)/Co(7 nm) tip, amplitude 10 nm, 2 s per line (p. 19); two states imaged (④, ⑤); one annotated region per state (Fig. 4d); plaquettes coloured on an SEM image (Fig. 4e).

**What standard practice requires.** A count of correctly oriented magnets for each imaged state, a statement that the imaged array is the one measured, and a check of tip influence (P-28; ref. 42, record only, not opened).

**Assessment.** The instrument description is detailed (a strength: low-moment coating and vacuum operation to reduce tip influence). Gap: no count, no same-device statement, only two states.

**Claims affected.** D-04, D-08, D-09, D-10, D-02.

**What would close it.** Per-magnet orientation maps for each imaged state with the fraction correct, and MFM of ⑥, ⑦, ⑧.

## Topic 7: Data presentation and processing

**What the paper does.** ΔR is a difference of two readings (Eq. 1); no smoothing or fitting is described. Error bars in Fig. 2d are the range over which switching occurs, not a statistical uncertainty. Several figures are stacked with offsets (Figs. 1e–f, 3, 4a, SI Fig. 2, 7) and the captions do not say so. The text values "22 mA to 50 mA" (p. 7) are the ends of the ranges, not the centre values. Fig. 2d plots θnm as positive angles while the text and colours refer to −80° and −20°. In Fig. 4a (bottom) the sweep arrows seem to be reversed relative to the coloured segments.

**What standard practice requires.** Raw R(+5 mT), R(−5 mT) for the key loops, offsets stated, error bars defined (P-8, P-9).

**Assessment.** Sound processing (almost none); presentation gaps that matter mainly for absolute ΔR (Topic 1).

**Claims affected.** B-02, B-03, D-06, D-11.

**What would close it.** Captions that state offsets and arrows; the raw R_H readings in the data record.

## Topic 8: Availability of data and code

**What the paper does.** Data "openly available" at a Zenodo record (ref. 45, p. 20). The Zenodo host could not be reached from this session, so the record was not opened. No analysis scripts are named; simulation tools are named with their parameters.

**What standard practice requires.** A repository with the data of the main figures and the analysis (P-1, P-2).

**Assessment.** Likely sound, not checked.

**Claims affected.** none.

**What would close it.** Opening the record and checking that it holds the raw R_H readings and the loop data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | not enough detail to tell | Topic 8 |
| P-2 | Analysis and simulation detail | departs | SI Note 3; Topic 5; B-05 |
| P-3 | Uncertainties stated | departs | Fig. 2d; B-02; Topic 7 |
| P-4 | Uncertainty carried into derived values | departs | A-01; B-05 |
| P-5 | Calibration of pulse, field, angle | departs | A-03; A-04; Topic 3 |
| P-6 | Control comparison for ΔR zero | departs | D-06; Topic 1 |
| P-7 | Alternatives tested by measurement | departs | B-06; D-07; Topic 3 |
| P-8 | Processing steps and offsets described | departs | D-06; Topic 7 |
| P-9 | Unprocessed readings available | not enough detail to tell | D-06; Topic 7 |
| P-10 | Tier-3 evidence strength | departs | D-06; D-07 |
| P-11 | Independent lines of evidence | complies | D-05; D-08 (partial) |
| P-12 | Conclusions matched to results | departs | D-07; E-01; E-04; E-05 |
| P-13 | Values beyond established limits | complies | J ≈ 10^12 A/m² is typical of in-plane SOT work; Topic 3 |
| P-14 | Same values everywhere | departs | A-04; B-02; Topic 7 |
| P-15 | Numbers recomputable | departs | B-02; B-06; A-01 |
| P-16 | Figures show what text says | departs | D-02; D-11; Topic 7 |
| P-17 | Separate panels are separate data | complies | D-03 (top and middle panels differ) |
| P-18 | Number of devices and samples | departs | C-02; Topic 2 |
| P-19 | Effect sizes with uncertainties | complies | C-04; D-02 |
| P-20 | Selection and repeats disclosed | departs | C-02; D-01; Topic 2 |
| P-21 | Scatter fits the measurement | complies | Fig. 2c, 4a noise about 0.7 mΩ |
| P-22 | Pulse current and heating | departs | B-01; Topic 3 |
| P-23 | SOT origin characterized on this stack | departs | B-01; B-05 |
| P-24 | Field during pulse stated | departs | B-07; Topic 4 |
| P-25 | Reproducible selectivity window | not enough detail to tell | C-02; Topic 2 |
| P-26 | Zero reference for ΔR | departs | D-06; Topic 1 |
| P-27 | Superposition of sublattice weights | complies | C-04 (two sublattices); triangular array not tested |
| P-28 | MFM count and same device | departs | D-09; Topic 6 |
| P-29 | Quantitative model comparison | departs | A-05; B-05; Topic 5 |

## Effect on verdicts

No verdict changed in Phases 3 to 6. In Phase 7 the severity of D-06 was lowered from Major to Minor (see 07_verification.md).
