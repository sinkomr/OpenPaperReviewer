# Phase 5: Methods deep-dive

## Topic 1: ARPES with in situ K dosing

**What the paper does.** Maps along Γ-Y-Γ at 81 eV over six 60 s dosing cycles, K 3p core levels, one anneal (pp. 4, 6, 13). Resolution 30 meV and 0.2°, E_F from Au.

**What standard practice requires.** Sample, temperature and beamline identified per panel; dose monitored; energy-resolved gap per dose (the reviewer's own standard).

**Assessment.** Sound: core-level monitoring of K, a pristine reference, Au reference. Gap: three facilities and two temperatures are listed without assignment to panels; no EDC or gap value per dose; dose steps are coarse at the critical point.

**Claims affected.** C-01, C-04, D-03.

**What would close it.** A table of samples and conditions per panel and EDCs at Y for each dose.

## Topic 2: Processing, momentum scale and band edges

**What the paper does.** MDC peak extraction and linear fits (Fig. 4), MDC comparison of Y positions (Figs. S7, S8).

**What standard practice requires.** Labelled momentum axes, stated fit procedure and uncertainties, momentum conversion using the appropriate kinetic energy [C-008], and EDC analysis near band edges.

**Assessment.** Gap: no k_y tick labels in Fig. 4(a-e), no momentum scale in S7(c)/S8(c), no fit uncertainties. The dosed and pristine maps of Fig. 3(a), 3(f) (as replotted in Fig. S7) show mirrored noise about Y, indicating symmetrization that is not stated; the annealed panel S9(c) does not. The S8 reference features sit close to Γ and are insensitive to a scale change. Inversion is read from extrapolated MDC vertices.

**Claims affected.** C-06, C-08, D-03, E-05.

**What would close it.** Unsymmetrized data, calibrated axes, EDC fits at Y, and a momentum reference at large |k|.

## Topic 3: DFT slab and topology

**What the paper does.** PBE slab with K on both faces, relaxed; two counterfactual models (Fig. S5); monolayer cut for Wannier charge centres and edge states (pp. 5, 14-17).

**What standard practice requires.** Spin-orbit coupling stated for Z2 and gaps, the gap size, and charge-centre flow that can be followed (the reviewer's own standard; the Z2 method is that of [C-009]).

**Assessment.** Sound: termination comparison, layer projections, and the pair of counterfactual slabs, which is a direct way to separate charge from relaxation within the model. Gap: spin-orbit coupling, Gd 4f treatment and any dipole or dispersion correction are not stated ([30] states U = 7 eV and spin-orbit coupling for bulk GdPS [C-006]); no gap value; one K coverage; cell period fixed.

**Claims affected.** E-06, F-01, F-02, F-03, F-04.

**What would close it.** Full input settings and structure files, and a gap and Z2 computed with spin-orbit coupling.

## Topic 4: Controls, replication and sample selection

**What the paper does.** States that dosing was repeated "across many samples" and that one with suppressed flat-band intensity was chosen for Fig. 4 (p. 4).

**What standard practice requires.** Number of samples and what varied between them (the reviewer's own standard).

**Assessment.** Gap: no count, no second data set shown, one anneal cycle.

**Claims affected.** C-04, G-02.

**What would close it.** Replicate dosing series in the supplement.

## Topic 5: Availability

**What the paper does.** No data or code availability statement; supplement supplied without structure files.

**What standard practice requires.** Data for the main results, input files and structures in a repository.

**Assessment.** Gap.

**Claims affected.** A-03.

**What would close it.** Deposit raw spectra, XRD refinement and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Analysis repeatable as described | departs | Topic 2 |
| P-3 | Uncertainties and calibration | departs | Topic 2; B-04 |
| P-4 | Controls and nulls | departs | E-02, E-05 |
| P-5 | Alternatives tested by measurement | departs | E-03, D-03 |
| P-6 | Evidence matches claim size | departs | E-03, F-03 |
| P-7 | Abstract and conclusion matched | departs | C-08, H-03 |
| P-8 | Processing steps shown | departs | Topic 2 |
| P-9 | Values agree across sections | departs | B-05, E-06 |
| P-10 | Axes and labels | departs | Topic 2 |
| P-11 | Separate panels, separate data | complies | repeats are declared in S7-S9 captions |
| P-12 | Samples and replication | departs | Topic 4 |
| P-13 | Band edges by energy analysis | departs | D-03 |
| P-14 | Selection-rule geometry | departs | D-02 |
| P-15 | Surface versus 2D bulk | departs | C-05 |
| P-16 | Momentum scale across dosing | departs | E-05 |
| P-17 | SOC, 4f and gap for topology | departs | Topic 3; F-01 to F-03 |

## Effect on verdicts

No verdict changed.
