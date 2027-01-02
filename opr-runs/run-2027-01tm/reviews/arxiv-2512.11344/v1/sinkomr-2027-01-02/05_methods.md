# Methods deep-dive

## Topic 1: Magnetometry background (holder, grease)

**What the paper does.** States that holder plus grease is isotropic, linear, diamagnetic and below 10% of the CrSb signal, citing ref. 37 (Sec. II). No data, no subtraction.

**What standard practice requires.** An empty-mount measurement under the same conditions, in absolute units, when the sample signal is tens of µemu.

**Assessment.** Gap. Ref. 37 does not contain the stated test [C-002]. A holder reading by the group on the same magnetometer model, −100 µemu at 10 kOe for a 5 mg MnTe mounting [C-003], exceeds the whole CrSb signal. Their GeTe data, by contrast, bound the mount of a small flake at roughly 12 µemu at 15 kOe [C-002]; only a measurement of this mount can decide.

**Claims affected.** A-02, B-03, B-08, B-16, D-02, D-04, D-06, D-07, D-08.

**What would close it.** Empty-mount M(H) and M(α) at each temperature, same grease mass, and remounting of the same crystal.

## Topic 2: Offset and remanent field

**What the paper does.** Shows raw curves. All zero-field angle sweeps sit near −3.5 µemu and all loops are displaced by about −2.7 µemu (extracted).

**What standard practice requires.** Zeroing or subtraction of the instrumental offset; a check that major loops are odd in field.

**Assessment.** Gap. The offset is read as part of a sample property ("negative in low fields"); only a residual of about 1 µemu at 180 K survives its removal (B-13).

**Claims affected.** B-13, B-14, B-12.

**What would close it.** Zero reading without a sample; degauss the magnet or calibrate its remanent field.

## Topic 3: Angle-dependent measurements

**What the paper does.** Rotates the holder with fixed coils, two mount faces, two crystals.

**Assessment.** Sound as a way to get relative angular variation: noise is about 1.5 µemu on 60 µemu and the 2α term is clean. Gap: crystal orientation relative to the rotation axis and α = 0 is not given, so M(α) cannot be compared with χ∥ and χ⊥. The 2α amplitude (28–33 µemu) is nearly the same for both mounts, both crystals and all temperatures; the paper does not discuss why it does not scale with mass. One sweep carries two mount labels (B-05).

**Claims affected.** B-01, B-04, B-05, D-03.

**What would close it.** Laue orientation on the holder; rotation about c as a null test.

## Topic 4: Absolute scale against published CrSb

**What the paper does.** Reports moments in µemu; no susceptibility per mass and no comparison.

**Assessment.** Gap. With χ⊥ ≈ 2.2–6×10⁻⁴ and χ∥ ≈ 4×10⁻⁵ emu/mol/Oe [C-005][C-006], 1.39 mg at 15 kOe should give between about +5 and +73 µemu depending on orientation, never negative. The 2.75 mg data fit this range; the 1.39 mg data need an extra negative term of about 40 µemu. Conversion: 1.39 mg / 173.76 g/mol = 8.0×10⁻⁶ mol; 8.0×10⁻⁶ × 1.5×10⁴ Oe = 0.120 mol·Oe; × χ gives the moment.

**Claims affected.** D-02, D-03, B-06.

**What would close it.** Report background-corrected χ in emu/mol against literature.

## Topic 5: Hall measurement

**What the paper does.** Shows Rxy for two configurations on one flake at 1.2 K; details deferred.

**What standard practice requires.** Device description, field direction, field antisymmetrization, reciprocity [C-005] (which antisymmetrized its Hall data).

**Assessment.** Gap.

**Claims affected.** C-01, C-02.

**What would close it.** Documented device and antisymmetrized, reciprocity-checked data.

## Topic 6: Samples, statistics and availability

**What the paper does.** Two crystals for magnetometry, one flake for transport; XRD on a crushed crystal; no uncertainties; no data statement.

**Assessment.** Gap for any scaling claim (two points); composition not established. Sound: as-grown crystals, no substrate, a defined magnetic history (zero-field cool, 15 kOe), full loops shown, and vector figures that allow the traces to be re-read.

**Claims affected.** A-01, D-07.

**What would close it.** A size series from one piece; composition analysis; deposited raw files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 2, 4 |
| P-3 | Null or empty-mount control | departs | Topic 1; A-02 |
| P-4 | Alternatives tested by measurement | departs | D-01 to D-08 |
| P-5 | Processing steps described | not enough detail to tell | Topics 2, 5 |
| P-6 | Evidence fits tier-3 claims | departs | D-02 to D-06 |
| P-7 | Consistent samples, separate data | departs | B-05 |
| P-8 | Text matches figures | departs | B-03, B-09, B-14 |
| P-9 | Number of samples | departs | D-07 |
| P-10 | Holder signal measured | departs | Topic 1 |
| P-11 | Offsets checked | departs | Topic 2; B-13 |
| P-12 | Absolute comparison with literature | departs | Topic 4 |
| P-13 | Orientation and symmetry | departs | Topic 3; B-02 |
| P-14 | Hall processing and geometry | departs | Topic 5; C-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed B-13 and D-03 (see 07_verification.md).
