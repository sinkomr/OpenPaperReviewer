# Phase 5: Methods deep-dive

## Topic 1: Spectroscopy and tip condition

**What the paper does.** dI/dV at 350 mK (p. 3) and 4.2 K (Fig. 4d). The main text gives no tip material, modulation, setpoint or calibration; methods are in the Supplemental Material, not obtained.

**What standard practice requires.** A stated tip state and a reference measurement on a known surface [C-002]; a gap extracted by fitting with stated broadening [C-001].

**Assessment.** Gap. The meV-scale results all depend on whether the tip is normal or superconducting. Scale: thermal broadening 3.5 k_B T = 3.5 × 0.0862 meV/K × 0.35 K = 0.11 meV, well below the observed peak widths of roughly 1 mV.

**Claims affected.** A-04, A-05, B-05, C-04, C-05, D-09.

**What would close it.** Tip description, a spectrum with the same tip on graphene far from any NbSe2 island (graphene near such islands can show a proximity gap [C-011]), and a broadened-BCS (or SIS convolution) fit.

## Topic 2: Controls and tests of superconducting origin

**What the paper does.** Compares H and T points within each junction (Figs. 2f, 3f).

**What standard practice requires.** Temperature or field dependence [C-001]; a place where the effect should be absent.

**Assessment.** Gap. No isolated T island, no far-field T point, no graphene reference, no T or B dependence in the main text.

**Claims affected.** A-04, B-05, B-09, C-04.

**What would close it.** Those four measurements.

## Topic 3: Spatial sampling and replication

**What the paper does.** One junction of each type, four points per line cut.

**What standard practice requires.** Number of junctions and spectra, and line cuts reaching the end of the effect.

**Assessment.** Gap. The type-1 T points reach about 1.7 nm; type-2 about 1.4 nm, with the in-gap features strongest at the last point.

**Claims affected.** B-04, C-05, C-06, C-07.

**What would close it.** Dense line cuts and maps on several junctions.

## Topic 4: Sample construction

**What the paper does.** Tip pushing (Fig. 2) and tip pulses (Fig. 3) with before and after images.

**What standard practice requires.** Before and after topography, which is given [C-010].

**Assessment.** Sound. This is the clearest part of the work. One parameter disagrees (20 ms in the text, 50 ms in the caption).

**Claims affected.** B-01, C-01, C-02.

**What would close it.** Correcting the duration.

## Topic 5: Identification of moments and YSR states

**What the paper does.** Zero-bias peaks on a T-on-H stack (Fig. 4d) stand for moments; sub-gap bumps on a lateral junction (Fig. 3f) are read as YSR-like.

**What standard practice requires.** Temperature or field behaviour for Kondo [C-006]; transmissivity, field or spatial behaviour for YSR [C-008].

**Assessment.** Gap. The moment measurement is on a different geometry and shows no Kondo peak within about 1.7 nm of the edge.

**Claims affected.** D-02, D-04, D-05, D-08, D-09, D-10.

**What would close it.** Moment and bound-state measurements at the same type-2 points.

## Topic 6: Data processing and availability

**What the paper does.** Spectra are offset for clarity; "Source Data ... are available" and raw data on request.

**What standard practice requires.** Stated normalisation and smoothing; data in a repository.

**Assessment.** Gap. No processing is described in the main text and no repository is named.

**Claims affected.** C-05.

**What would close it.** Deposit raw dI/dV curves with processing steps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in a repository | departs | Topic 6 |
| P-2 | Uncertainties and extraction rule | departs | A-05, B-03 |
| P-3 | Negative controls | departs | Topic 2 |
| P-4 | Alternatives tested | departs | B-07, C-07, D-09 |
| P-5 | Processing described | not enough detail to tell | Topic 6 |
| P-6 | Conclusions match results | departs | D-10, E-02 |
| P-7 | Independent lines of evidence | departs | B-04, D-05 |
| P-8 | Consistent values | departs | B-03, C-02, A-05 |
| P-9 | Values far from established | departs | A-05 |
| P-10 | Number of junctions stated | departs | Topic 3 |
| P-11 | Tip characterised | not enough detail to tell | Topic 1 |
| P-12 | Gap fitted | departs | A-05 |
| P-13 | T or B dependence | departs | Topic 2 |
| P-14 | YSR diagnostics | departs | Topic 5 |
| P-15 | Kondo diagnostics | departs | Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed several; see `07_verification.md`.
