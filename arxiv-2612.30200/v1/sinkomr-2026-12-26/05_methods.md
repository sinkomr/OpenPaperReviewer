# Phase 5: Methods deep-dive

## Topic 1: field control during "zero-field" steps

**What the paper does.** Writes ±1 T at 200 K, sets the field to zero, cools, and reads at ±50 Oe in an MPMS3 (Methods p. 14; Fig. 1D). No remanence handling is described.

**What standard practice requires.** Below a few hundred Oe the set field is not the sample field: trapped flux of up to about 30 Oe, opposite to the last strong field, must be measured or removed [C-001].

**Assessment.** Gap, and the decisive one. The paper's own data show the offset (table below; Figs. 3C, S9: ±30 Oe loops in the paramagnet).

Calculation from Fig. S7, just above TN, assuming χ is field-independent and the sample sees H + H0, so that H0 = H(χ₊ − χ₋)/(χ₊ + χ₋):

| \|H\| (Oe) | χ(+H) | χ(−H) | H0 (Oe) |
|---|---|---|---|
| 100 | 1.08 | 1.50 | −16 |
| 200 | 1.16 | 1.36 | −16 |
| 500 | 1.22 | 1.29 | −14 |
| 1000 | 1.238 | 1.270 | −13 |
| 2000 | 1.250 | 1.265 | −12 |

χ in 10⁻⁶ µB/(Mn·Oe), reading error ±0.01 (±1 Oe at 100 Oe, ±6 Oe at 1 kOe). The protocol of Fig. S7 is not described, so this shows that the set field was off by more than 10 Oe in these runs; it does not by itself give the field during a particular write cycle. In Fig. S7 the zfc-FW curve lies below FC for both field signs, so those states must have been prepared separately for each sign.

**Claims affected.** C-01, C-02, C-03, C-05, C-07, D-06, E-02, E-03.

**What would close it.** Null or reset the magnet between write and cooling, verify with a Pd standard or fluxgate, and repeat for both write signs.

## Topic 2: magnetization scale and units

**What the paper does.** Reports M in µB/Mn in Figs. 1, 3C, S4–S9 and χ in Figs. 3A,B, S7.

**What standard practice requires.** One calibration; values that agree between panels.

**Assessment.** Gap. Fig. 3C slope 0.22×10⁻⁶ against Fig. 3A 1.25×10⁻⁶ µB/(Mn·Oe) at 90 K: factor 5.7 (same at 200 K). The Fig. 3B Curie slope (C ≈ 5.4 emu K/mol, µeff ≈ 6.6 µB) favours the Fig. 3A scale. Fig. 3A/S7 unit labels print 10⁶ where 10⁻⁶ is meant; Fig. S9 prints 10⁶ and 10³ likewise. Text remanence 3.9×10⁻⁵ against 6.7×10⁻⁶ in Fig. 3C.

**Claims affected.** B-03, B-04, B-05, D-07.

**What would close it.** Masses and raw moments per crystal; corrected axes.

## Topic 3: derived quantities (δm, H_EB, Curie–Weiss residual)

**What the paper does.** δm baseline and sign convention are not defined; H_EB is the loop centre; the Curie–Weiss fit is not stated.

**What standard practice requires.** Stated definitions; separation of linear background from any loop before reading a bias.

**Assessment.** Gap. H_EB equals δm/χ (D-09). δm shrinking in χ is read as δm vanishing (D-02).

**Claims affected.** D-02, D-03, D-09, E-03.

**What would close it.** Publish δm(T,H) in moment units and loops with χH subtracted.

## Topic 4: sample characterization

**What the paper does.** Synchrotron SCXRD (four temperatures), EDX, XAS, resistivity.

**Assessment.** Sound for phase and bulk structural quality; the refinement statistics are good. Gap for ppm-level origins and strain: the crystal for SCXRD is not a magnetometry crystal; no strain control (MnTe2 is piezomagnetic [C-002]). The resistivity ratio is inverted.

**Claims affected.** A-03, A-04, A-05, E-01.

**What would close it.** Strain-controlled magnetometry; impurity-sensitive probes on the measured crystals.

## Topic 5: replication and alternatives

**What the paper does.** Three crystals; several thermal cycles.

**Assessment.** Sound that the splitting reproduces in three crystals. Gap: the write step is shown in S4 and Fig. 1 only; all cycles share one magnet and protocol, so replication does not test the instrumental explanation. No control sample.

**Claims affected.** C-05, C-08.

**What would close it.** Writes on several crystals with a nulled magnet; a second instrument.

## Topic 6: XAS/XMCD

**What the paper does.** TEY XAS with multiplet calculation; XMCD in an applied field.

**Assessment.** Sound for Mn2+ high spin (XAS). Gap for XMCD: no field value or remanent measurement.

**Claims affected.** D-04.

**What would close it.** Field dependence or remanent XMCD.

## Topic 7: availability

CIFs are deposited; magnetometry and spectroscopy data and code are not mentioned. Gap, since the central results are magnetometry with a history dependence that only raw sequence files would show.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | same values and units | departs | Topic 2 |
| P-3 | derived numbers follow | departs | A-04, D-02, D-07 |
| P-4 | figures show text | departs | A-04, D-10 |
| P-5 | control where absent | departs | Topic 1 |
| P-6 | alternatives measured | departs | E-01 |
| P-7 | evidence proportionate | departs | C-01, E-01 |
| P-8 | conclusions match results | departs | C-07, F-01 |
| P-9 | processing described | departs | Topic 3 |
| P-10 | crystals and cycles | not enough detail to tell | Topic 5 |
| P-11 | uncertainties | departs | B-03, B-04 |
| P-12 | true field known | departs | Topic 1 |
| P-13 | paramagnetic reference | departs | D-06 |
| P-14 | strain moment considered | departs | E-01 |
| P-15 | shift versus offset | departs | D-09 |
| P-16 | XMCD field stated | departs | D-04 |

## Effect on verdicts

No verdict changed.
