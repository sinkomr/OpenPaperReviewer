# Phase 5: Methods deep-dive

## Topic 1: Growth and structural characterization

**What the paper does.** MBE SrTiO3 on Si, ex situ BHF and O2 anneal, Fe at room temperature then 250 °C; RHEED, AFM, TEM, EDX (p.3-5, 14, 21-22).

**What standard practice requires.** Layer identification and thickness by at least one quantitative method.

**Assessment.** Sound for epitaxy and continuity. Gaps: thickness known to about 25 % (A-03); the 8.5 nm SiO2 layer is reported but its electrical role is not discussed; Methods give an Al cap, Sec. 2.1 a Au cap.

**Claims affected.** A-01, A-02, A-03, D-02, D-09.

**What would close it.** XRR thickness; cap stated per sample.

## Topic 2: Magnetometry, FMR and anisotropy analysis

**What the paper does.** Area method on SQUID-VSM loops, Gradmann fit, Kittel fit (p.5-6, 23-24).

**What standard practice requires.** Separation of interface and magnetostatic terms [C-010]; error bars with an absolute term.

**Assessment.** Sound: two independent methods agree on Kint near 1.3-1.4 mJ/m², and the slope matches shape anisotropy. Gaps: Eq. 6 gives vanishing error where Keff vanishes; main text writes WIP - WOOP = 2Keff while S2 writes Keff = WOOP - WIP (S2 matches the plotted signs).

**Claims affected.** B-01 to B-07.

**What would close it.** Fit covariance; correct the formula.

## Topic 3: DFT

**What the paper does.** Spin-orbit energy difference for 2-4 Fe monolayers and under field with frozen ions (p.15, 24).

**What standard practice requires.** Add the magnetostatic term before comparing with a measured Keff [C-010].

**Assessment.** Gap. Shape term omitted in the comparison (B-05). Quoted field coefficients are ten times the plotted slopes (D-05). Scatter of about 0.002 mJ/m² on a change of 0.008.

**Claims affected.** B-05, D-04, D-05, D-06.

**What would close it.** Release energies and fields; convergence study for the field dependence.

## Topic 4: Gate dielectric and electrostatics

**What the paper does.** Takes E = Vg/100 nm (Fig. 3c top axis, Eq. 4).

**What standard practice requires.** The field in the dielectric at the ferromagnet, from the measured stack [C-005].

**Assessment.** Gap. No capacitance measurement; 8.5 nm SiO2 in series. Calculation: fraction of Vg across SrTiO3 = (100/εSTO)/(100/εSTO + 8.5/3.9). The DC division may instead be set by leakage resistances, which are also not reported.

| εSTO | 100 | 300 | 1000 | 2700 |
|---|---|---|---|---|
| fraction across SrTiO3 | 31 % | 13 % | 4.4 % | 1.7 % |

**Claims affected.** D-02, D-04, D-09.

**What would close it.** C-V at 6 K on the measured device.

## Topic 5: Magnetotransport

**What the paper does.** Rxx, Rxy at 6 K, five gate voltages (p.7-8, 25).

**What standard practice requires.** Repeat and order-randomized gate sweeps, leakage data, shunting considered for AHE.

**Assessment.** The peak shift is clear (C-03). Gaps: one device, sweep order unstated, Rp change within the leakage bound (C-04), AHE argument ignores shunting (C-02), Rxy unit, and Fig. 4b labels the Rxx curves ±10 V although Fig. 3 uses ±7.5 V with apparently the same peak positions.

**Claims affected.** C-01 to C-04, C-08.

**What would close it.** Repeated sweeps, a second device, angle-dependent MR.

## Topic 6: Kerr microscopy

**What the paper does.** Ten loops per voltage; Fe minus bare-SrTiO3 reference; zero-field polar images (p.10-12, 15-16).

**What standard practice requires.** Separation of electro-optic from magnetic voltage dependence [C-006].

**Assessment.** Longitudinal loop rescaling is a sound observation (F-01). Gap for polar data: the reference has no electrode and so no gate field, while the film is reported electro-optic [C-001]. Text and Fig. 5c disagree at +10 V (F-03). Kerr units are arbitrary and image processing is not stated.

**Claims affected.** F-01 to F-06.

**What would close it.** Non-magnetic electrode control; saturation-reversal test.

## Topic 7: MFM analysis and micromagnetics

**What the paper does.** RGB-variance of exported images; MuMax3 with Gaussian thickness disorder, Ku2 ≈ 0.9 Ku1, halved intergrain exchange (p.15-16, 25).

**What standard practice requires.** Analysis of raw phase data; parameters tied to measurement.

**Assessment.** Gap: see C-05, E-01, E-02. The disorder parameters (30 % thickness spread, 8 nm grains, exchange reduction, Ku2 ratio) are chosen, with no sensitivity study.

**Claims affected.** C-05, C-07, E-01, E-02, E-03.

**What would close it.** Phase-data analysis; parameter sweep.

## Topic 8: Consistency, statistics and availability

**What the paper does.** No data or code statement; no device counts.

**What standard practice requires.** Stated replication and accessible data.

**Assessment.** Gap. Supplementary figure numbers in the text (S1-S9) do not match the PDF (7-15). μ0δHp has sign -12 mT in the main text and 12 mT in S4.2. Ms appears as 1700, 1770 and 1660 kA/m for different purposes.

**Claims affected.** All quantitative claims.

**What would close it.** A data deposit and a device table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 8 |
| P-2 | uncertainties carried through | departs | B-02, D-02 |
| P-3 | control without the effect | departs | D-07, F-05 |
| P-4 | alternatives tested | departs | D-07, C-04, F-05 |
| P-5 | image processing described | departs | C-05, F-04 |
| P-6 | conclusions match results | departs | G-01, G-02, D-03 |
| P-7 | independent techniques agree | complies for gate sensitivity; departs for domains | B-03, G-01 |
| P-8 | same values everywhere | departs | Topic 5, 8 |
| P-9 | derived numbers recomputable | departs | D-05, B-02 |
| P-10 | figures show what text says | departs | F-03, C-05, E-02 |
| P-11 | devices and repeats stated | departs for transport; partly for MOKE | C-03 |
| P-12 | gate field established | departs | Topic 4 |
| P-13 | ξ from measured anisotropy | departs | D-01, D-02 |
| P-14 | electro-optic term separated | departs | Topic 6 |
| P-15 | like-for-like anisotropy | departs | B-05 |
| P-16 | simulation tied to measurement | departs | E-01, E-02 |
| P-17 | shunting considered | departs | C-02 |

## Effect on verdicts

No verdict changed.
