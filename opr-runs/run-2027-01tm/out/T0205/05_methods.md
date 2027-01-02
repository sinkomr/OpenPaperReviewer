# Phase 5: Methods deep-dive

## Topic 1: Tunneling spectroscopy and the second-harmonic trace

**What the paper does.** Constant-height STS with a lock-in, dI/dV and a second harmonic (Methods; Fig. 5d-f). Maxima of the dotted curves are assigned to van Hove singularities.

**What standard practice requires.** A two-dimensional van Hove singularity gives a peak in dI/dV [C-001]; modulation amplitude, setpoint, positions and the number of spectra are reported.

**Assessment.** Gap. The dotted curves are inconsistent with the derivative of the spectra plotted with them, the dI/dV has no peak or shoulder at the claimed energies, and no lock-in settings, statistics, temperature or termination are given for Fig. 5.

**Claims affected.** E-01, E-02, E-03, F-03.

**What would close it.** Raw simultaneous first and second harmonics with settings, from several identified terraces.

## Topic 2: ARPES band extraction and fitting

**What the paper does.** Points extracted along Γ-M-K near M with parabolic fits (Fig. 5a-c).

**What standard practice requires.** EDC or MDC stacks, a stated extraction method, one fit window, and uncertainties (judgement).

**Assessment.** Gap. Spectra are taken on a stated termination with photon energies chosen from a photon-energy scan, which is sound. The extraction method is not described; how the point at M was obtained is not stated; the K-side fit windows differ between compounds; a straight line fits the K side better than the vertex-at-M parabola for all three.

**Claims affected.** C-04, C-05, D-01, D-02, D-03.

**What would close it.** Line cuts through M, a common fit window and residuals.

## Topic 3: Structure (powder XRD)

**What the paper does.** Indexes long-period phases from Cu Kα patterns (Fig. 1b).

**What standard practice requires.** Full patterns, refined parameters and residuals.

**Assessment.** Gap, limited. The (00l) positions agree with c = 17.6, 63.9 and 75.5 Å; the (0114) label does not, and the refinement is not shown.

**Claims affected.** A-01, A-02.

**What would close it.** Refinement plots and corrected indices.

## Topic 4: scGW calculation

**What the paper does.** scGW for the n = 2 cell, single-zeta basis, 6×6×6 mesh, Nevanlinna continuation, 0.6 eV rigid shift.

**What standard practice requires.** Convergence in basis and mesh and a statement on spin-orbit coupling, on which Sb2Te3 extrema depend [C-003].

**Assessment.** Gap. Using self-consistent GW and publishing the orbital decomposition and S1 peak positions makes the result checkable. Spin-orbit coupling is not mentioned, no convergence is shown, only n = 2 was computed, the shift removes the energy test, and the "DOS" is a path sum. The computed Fermi map has six-fold symmetry imposed (SI Sec. I B).

**Claims affected.** B-04, B-06, C-02, C-06, C-07, F-01.

**What would close it.** Spin-orbit-coupled, converged calculations for all n with a zone-integrated DOS.

## Topic 5: Consistency of text, figures and references

**What the paper does.** Combines the above in the text and supplement.

**What standard practice requires.** One consistent account.

**Assessment.** Small slips: the acknowledgments name the Advanced Light Source while the methods name SSRL; the Fig. S5 legend labels both colours "Sb2Te3 Termination"; SI Sec. I B refers to FIG. 4(g) for the map in Fig. 3(g); the Fig. 5 caption says "(d)-(e)" for panels d-f; reference 10 ends "an optional note"; Fig. S6's caption title omits n = 2.

**Claims affected.** None.

**What would close it.** Corrections in a revised version.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Shows one representative data set per compound. Error bars in Fig. 5g are unexplained. No data or code statement.

**What standard practice requires.** Numbers of crystals and spectra, error origins, and deposited data.

**Assessment.** Gap.

**Claims affected.** B-03, D-01, E-02.

**What would close it.** A replication table, an error budget and deposited raw spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Repeatable description | departs | Topics 2, 4 |
| P-3 | Consistent names and values | departs | Topic 5 |
| P-4 | Numbers recompute | departs | D-02, D-03, A-01 |
| P-5 | Figures show the text | departs | C-02, C-06, B-06 |
| P-6 | Separate panels differ | complies | Fig. 2a and 5d-f show the same kind of spectra and are not presented as independent |
| P-7 | Controls or nulls | departs | B-04, F-01 |
| P-8 | Alternatives excluded | departs | B-04, C-07, F-01 |
| P-9 | Independent evidence | departs | E-01, F-03 |
| P-10 | Conclusions match results | departs | F-01, F-03, F-04 |
| P-11 | Processing described | departs | Topics 1, 2 |
| P-12 | Robust to fit choices | departs | D-02, D-03 |
| P-13 | Sample numbers stated | departs | Topic 6 |
| P-14 | Uncertainties and calibration | departs | D-01, E-02 |
| P-15 | dI/dV shows singularity | departs | E-01 |
| P-16 | Line cuts and single band | departs | C-04, C-05 |
| P-17 | Same termination in STS and ARPES | not enough detail to tell | E-02 |
| P-18 | Indices match peaks | departs | A-01 |
| P-19 | SOC and convergence | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
