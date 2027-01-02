# Phase 5: Methods

## Topic 1: Transverse conductivity from an anisotropic crystal

**What the paper does.** αzx = σzz·Szx + σzx·Szz with σzz measured along c (p. 7).

**What standard practice requires.** Full tensor inversion with the conductivity along the voltage direction [C-003].

**Assessment.** Gap: as written, the wrong diagonal component for the Nernst term in an anisotropic crystal [C-001], [C-002]. The plotted values suggest in-plane data may have been used, which are not shown (E-01).

**Claims affected.** E-01 to E-05.

**What would close it.** Show the a-axis ρ(T,B) on crystals of the same batch and state that it was used.

## Topic 2: Thermopower and Nernst measurement

**What the paper does.** One-heater, two-thermocouple, high vacuum, field reversal with symmetrization (Sec. 4).

**What standard practice requires.** The same, plus dimensions, ΔT, field calibration of thermometry and geometry uncertainty.

**Assessment.** Sound in design: field reversal removes the even and odd admixtures, and the Nernst traces go through zero. Gap: no dimensions, no ΔT, no calibration, no sample count, error bars only on a few points of Fig. 3 with no definition.

**Claims affected.** B-04, E-02.

**What would close it.** A table of dimensions and uncertainties, and a second sample.

## Topic 3: Separating anomalous from ordinary Nernst

**What the paper does.** Subtracts a high-field line (Fig. 3b).

**What standard practice requires.** A stated fit window and a test against multiband forms, or a zero-field or hysteretic signal.

**Assessment.** Gap. No window, no multiband fit; the authors' earlier Hall data leave a two-band origin open [C-001].

**Claims affected.** D-05, D-06, E-02, F-02, F-04.

**What would close it.** Joint multiband fit of ρ, ρzx, Szz, Szx; higher fields.

## Topic 4: Internal numerical consistency

**What the paper does.** Presents αzx(B) (3d), αA (3e) and components (3f).

**What standard practice requires.** The panels follow from the same inputs.

**Assessment.** Gap: at 20 K the values are −14.7, −14 and −12.8, and the formula with the stated c-axis inputs gives about −21 against −14.7 in Fig. 3d. Text value of SAzx (1.2) differs from figures (1.0).

**Claims affected.** E-01, E-07, D-03, B-07.

**What would close it.** Release of σ(B), S(B) data and the analysis script.

## Topic 5: Ratios that cross zero

**What the paper does.** Reports ΔSzz/Szz(0) up to 10⁴ % (Fig. 2b).

**What standard practice requires.** Absolute changes where the reference passes through zero; one definition across materials [C-007].

**Assessment.** Gap. The field effect itself is well measured.

**Claims affected.** B-04, B-05, B-06.

**What would close it.** Report ΔS in µV/K with uncertainty.

## Topic 6: Thermal conductivity

**What the paper does.** Reads Δκzz as a canted-AFM magneto-thermal effect.

**What standard practice requires.** Estimate the electronic part first.

**Assessment.** Gap: the paper's own ρzz gives κe changes of about the observed size.

**Claims affected.** C-02, C-03.

**What would close it.** A Wiedemann–Franz subtraction at both fields.

## Topic 7: Theory

**What the paper does.** DFT and Kubo calculation for selected canted structures at 20 K.

**What standard practice requires.** Same tensor component, comparable Fermi level, agreement in size.

**Assessment.** Gap: 0–1 A/K·m against 15 (or about 9–15, see E-02). Details are in unavailable supplementary figures. The treatment of the CDW superstructure is not described.

**Claims affected.** F-01, F-02.

**What would close it.** CDW-supercell calculation of α_xz for the measured field-canted structure.

## Topic 8: Availability

**What the paper does.** No data or code statement; supplementary figures not in the arXiv record.

**What standard practice requires.** Data and supplementary material accessible.

**Assessment.** Gap.

**Claims affected.** B-10, F-01.

**What would close it.** Deposit data and supplementary file.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Transition features shown | complies | A-01 |
| P-2 | Text values match figures | departs | D-03, B-07; Topic 4 |
| P-3 | Nernst decomposition testable | departs | D-05; Topic 3 |
| P-4 | Correct tensor components | departs | E-01; Topic 1 |
| P-5 | α panels consistent | departs | E-07; Topic 4 |
| P-6 | Geometry and thermometry uncertainty | not enough detail to tell | Topic 2 |
| P-7 | Figure-of-merit inputs | departs | G-01 |
| P-8 | Data and supplement available | departs | Topic 8 |
| P-9 | Electronic thermal conductivity | departs | C-02; Topic 6 |
| P-10 | Theory matches measurement | departs | F-02; Topic 7 |
| P-11 | Alternatives measured | departs | D-05, F-04; Topic 3 |
| P-12 | Like-for-like comparison | departs | B-05, E-03; Topic 5 |
| P-13 | Samples and reproducibility | departs | Topic 2 |

## Effect on verdicts

No verdict changed.
