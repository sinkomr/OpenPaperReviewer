# Phase 5: Methods deep-dive

## Topic 1: Samples and zero-field resistivity

**What the paper does.** Sn-flux crystals; recipe by reference to [21]; SC-XRD and EDS reported in the SM (Sec. II, III).

**What standard practice requires.** Identification of the crystals used for each measurement, with sizes and contact geometry.

**Assessment.** Gap. No crystal is identified and no number of crystals is given. Fig. 1(f) drops by about 70% below 5 K [paper], far more than the weak Sn-flux downturn reported in TbV6Sn6 [C-017], and the 2 K MR does not reflect it.

**Claims affected.** A-04, A-05, D-03, D-07.

**What would close it.** One table linking crystal, measurement and ρ(T) at 0 and 0.1 T.

## Topic 2: Magnetometry

**What the paper does.** ZFC M(T) at 0.01 T and M(H) to 6 T along ab and c (Fig. 2).

**What standard practice requires.** Demagnetization considered when comparing directions.

**Assessment.** Sound. The anisotropy and TC are clear and agree with independent work [C-001, C-002]. Demagnetization is not discussed, but the reviewer's estimate (B-02) shows it cannot explain the anisotropy. No uncertainties or sample masses.

**Claims affected.** B-01 to B-04.

**What would close it.** Mass, shape and a demagnetization statement.

## Topic 3: XAS and XMCD sum rules

**What the paper does.** TEY, normal incidence, H∥c, 253 and 300 K, up to 1.1 T, about 0.7 circular polarization, linear background between chosen points, nh = 5, C = 1.4 (Sec. II, V).

**What standard practice requires.** A surface shown to be representative; surface Mn layers can give MnO-like multiplets [C-015]. Sum rules were validated on in-situ films in transmission [C-022]; jj mixing needs correction for Mn [C-018].

**Assessment.** Gap. No surface preparation, no polarization correction stated, mT not separated, no uncertainty, and the moments are about a third of bulk M at matching T and H.

**Claims affected.** C-01 to C-05, G-03.

**What would close it.** Cleaved-surface spectra with both field directions, polarization-corrected values with error bars, and an M(H) comparison.

## Topic 4: Magnetotransport and angle dependence

**What the paper does.** Four-probe, symmetrized MR to 12 T, rotation at 12 T, cosine-series fit (Sec. II, VI).

**What standard practice requires.** Defined rotation plane and zero, a stated ADMR definition, agreement between sweeps and rotation, a symmetry analysis for the actual geometry, and carrier information before a linear-MR mechanism is named [C-012].

**Assessment.** Sound: symmetrization is stated; the 12 T values of Fig. 3 and Fig. 4(b) agree; anisotropy appears in two independent kinds of scan. Gap: rotation axis wrong as written; Fig. 4(c) amplitude disagrees with Fig. 4(b); ADMR undefined; fourfold symmetry argument incorrect; no Hall analysis, mobility or Kohler test.

**Claims affected.** D-01 to D-10, E-01 to E-09, G-01, G-02.

**What would close it.** Raw ρ(θ) and ρ(H) from one mounting, Hall data, several crystals.

## Topic 5: ARPES

**What the paper does.** p-polarized 150 eV maps and cuts at 15 K, about 20 meV and 0.1° nominal resolution; 120 eV data in the SM (Sec. II, VII, VIII).

**What standard practice requires.** k⊥ determination for comparison with bulk bands [C-023]; dispersions extracted from MDCs or EDCs.

**Assessment.** Gap. Features are far broader than the quoted resolution; no kz, no extracted dispersion, no overlay. The paper does state that band assignment is not possible (Sec. VIII, Conclusion). A stray line near −0.85 eV appears in Fig. 6(a,b).

**Claims affected.** F-03 to F-07, G-02.

**What would close it.** Photon-energy scan, second-derivative or MDC analysis, kz-resolved overlay.

## Topic 6: DFT

**What the paper does.** VASP, PBE with SOC, FM moments along y, Wannier tight binding (Sec. II).

**What standard practice requires.** Calculated moment, convergence, and identification of the named features.

**Assessment.** Settings are stated. Gap: no calculated moment to compare with 2.3 µB/Mn, no saddle-point identification, no kz for contours.

**Claims affected.** F-01, F-02, F-04.

**What would close it.** DOS, orbital-projected bands, calculated moment.

## Topic 7: Availability and uncertainties

**What the paper does.** Data on request; no code statement; no uncertainties on any derived number.

**What standard practice requires.** Deposited data and stated uncertainties.

**Assessment.** Gap.

**Claims affected.** C-02, E-03.

**What would close it.** Deposit the raw ρ(H), ρ(θ), XAS and ARPES files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis detail | departs | claim E-07; Topic 7 |
| P-3 | same values everywhere | departs | claims E-03, G-05 |
| P-4 | recomputable numbers | departs | claims C-02, E-03 |
| P-5 | figures match text | departs | claims A-04, B-04 |
| P-6 | separate data distinct | complies | half-turns of Fig. 4(c) agree within reading accuracy; not decisive |
| P-7 | controls | departs | claim A-05 |
| P-8 | alternatives measured | departs | claims C-01, D-07 |
| P-9 | evidence in proportion | departs | claims D-08, G-02 |
| P-10 | independent support | not enough detail to tell | TC complies (B-01); G-02 departs |
| P-11 | conclusions matched | departs | claims D-01, G-02 |
| P-12 | values beyond limits | complies | none found |
| P-13 | processing described | departs | Topics 3, 5 |
| P-14 | raw data shown | departs | claim F-03 |
| P-15 | robust to processing | not enough detail to tell | claim C-03 |
| P-16 | sample numbers | departs | Topic 1 |
| P-17 | choices disclosed | not enough detail to tell | Topic 3 |
| P-18 | scatter fits noise | not enough detail to tell | claim E-02 |
| P-19 | uncertainties | departs | Topic 7 |
| P-20 | propagation | departs | claim C-02 |
| P-21 | calibration | departs | Topic 3 |
| P-22 | XMCD surface | departs | claim C-01 |
| P-23 | sum-rule corrections | departs | claim C-02 |
| P-24 | XMCD vs bulk M | departs | claim C-04 |
| P-25 | linear-MR test | departs | claim D-08 |
| P-26 | rotation geometry | departs | claims E-01, E-03 |
| P-27 | k⊥ | departs | claim F-07 |
| P-28 | dispersion extraction | departs | claim F-05 |

## Effect on verdicts

No verdict changed.
