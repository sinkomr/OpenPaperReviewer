# Phase 5: Methods

## Topic 1: STS of the near-zero-bias peak

**What the paper does.** dI/dV at 4.2 K with several setpoints and lock-in amplitudes (Figs. 3, 4).

**What standard practice requires.** Reproducibility over positions and samples, with the field response mapped, as in C-001.

**Assessment.** Sound: the peak is seen over three bias ranges and both field polarities; the caption gives setpoints and amplitudes. Gap: two crystals are mentioned, but no positions, counts or repeats of the peak; s differs by about 2 mV between Fig. 3 and Fig. 4.

**Claims affected.** C-03, C-04, E-03.

**What would close it.** Line cuts or grids on both crystals, a second tip, and a stated energy reference.

## Topic 2: Data processing

**What the paper does.** Normalizes by the height of s; averages +0.5 to +2.5 mV for s*; marks the s maximum.

**What standard practice requires.** A stated peak-finding procedure with fit uncertainty (unverified judgement).

**Assessment.** The normalization and window are stated. The peak-position method is not; bars are the lock-in amplitude. No peak decomposition of overlapping s, h1, s* and h2 is given.

**Claims affected.** E-02, E-03, G-05.

**What would close it.** Multi-peak fits with a background, on unnormalized data, with the data released.

## Topic 3: Controls

**What the paper does.** In-plane field to 3 T; both signs of B⊥.

**What standard practice requires.** A condition where the effect should be absent (unverified judgement).

**Assessment.** Sound design: B∥ separates rotation out of plane from field magnitude in part, and ±B⊥ checks drift. Gap: the s* window rises with B∥ (E-01); no data above the reorientation field in plane beyond 3 T; no bilayer-termination or temperature comparison.

**Claims affected.** E-01, D-03.

**What would close it.** Bilayer-termination spectra, and B∥ at several azimuths with one setpoint.

## Topic 4: Calculations

**What the paper does.** Slab DFT with and without SOC; windowed surface spectral functions; a TB model.

**What standard practice requires.** Stated functional, slab thickness, k-mesh, broadening, E_F alignment and parameters (unverified judgement).

**Assessment.** Sound: surface and spin projections and the moment-direction comparison are informative. Gap: none of these settings is available (Appendix B absent); no field-dependent calculation; no interlayer-hopping test; windowed integration.

**Claims affected.** D-04, F-02, F-03, G-04, G-06.

**What would close it.** Methods appendix; full-zone surface DOS; DOS with −m·B and spin Zeeman.

## Topic 5: Consistency of presentation

- Fig. 6f plots |Ω|/Tr[g]; the text and caption give Tr[g]/|Ω|.
- Sec. II C cites Fig. 4(f) for |M⊥|, which is plotted in Fig. 4(g) and 4(i).
- Sec. III begins "why m∥(Fe) lifts the valley degeneracy"; m⊥(Fe) is meant.
- Momentum axes labelled nm⁻¹ correspond to k/2π.
- The Fig. 5 spectral function is written As in the text and Asurf in the figure.

None changes a conclusion.

## Topic 6: Availability

No data or code statement. Appendices A, B and the Supplemental Material are missing from v1. This limits every methods check.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Peak position uncertainty and method | departs | Topic 2; E-03 |
| P-3 | Null control | complies in part | Topic 3; E-01 |
| P-4 | Normalization and window | complies | Topic 2 |
| P-5 | Evidence in proportion | departs for some headlines | D-03, D-04, F-04, G-05 |
| P-6 | Internal consistency | departs | C-04; Topic 5 |
| P-7 | Numbers of samples and positions | departs | C-03 |
| P-8 | Spatial reproducibility | not enough detail to tell | C-03 |
| P-9 | Momentum-space test | departs | D-03, F-04 |
| P-10 | Spin and orbital decomposition | departs | G-05 |
| P-11 | DFT energy alignment | not enough detail to tell | F-02 |
| P-12 | DFT settings stated | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
