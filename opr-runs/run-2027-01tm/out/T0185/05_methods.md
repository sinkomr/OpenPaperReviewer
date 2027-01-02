# Phase 5: Methods deep-dive

## Topic 1: INS measurement and sample assembly
**What the paper does.** SEQUOIA, Ei = 30 meV, 0.7 g coaligned crystals, 3.82 deg rocking width (Sec. II, Fig. 1).
**What standard practice requires.** Mosaic and resolution stated and their effect on sharp features assessed [C-005].
**Assessment.** Sound: the assembly, counting time and resolutions are stated and the maps have good statistics. Gap: no resolution convolution.
**Claims affected.** B-03, C-10.
**What would close it.** Resolution- and mosaic-convolved model.

## Topic 2: Integration and processing
**What the paper does.** Integrates the full L range; varies the perpendicular Q window in Fig. 2(b) only.
**What standard practice requires.** State all windows and backgrounds; show robustness [C-005].
**Assessment.** Gap: energy windows of Fig. 2(c-g), Q windows of Figs. 3-4 and backgrounds are not given. Integrating all L mixes an interlayer bandwidth that ref. 17 reports as up to about 1.7 meV (0.4 to 2.1 meV along [0,0,L]) [C-002], which broadens peaks; its size at K and (-0.5,0.5) was not worked out here. Showing the Q-window test is a strength.
**Claims affected.** B-02, D-03.
**What would close it.** Listed windows, L-resolved cuts, fitted widths.

## Topic 3: Winding analysis, and what it can show (derivation)
**What the paper does.** Maps at 14, 12, 10 meV; ring intensities with cosine fits (Fig. 2).
**What standard practice requires.** Compare with 1 +/- cos(theta) with a stated origin [C-004].
**Assessment.** Sound for the sign reversal; gaps in labelling (C-03), angle definition (C-06) and axis units (C-01, C-04).

Derivation (two-level model near K): H(q) = v(qx sx + qy sy) + D sz, with q in A^-1, v in meV A, D in meV. Eigenvalues relative to the crossing: s E, s = +/-1, E = sqrt(v^2 q^2 + D^2) (meV). The eigenvector satisfies <sx> = s v q cos(phi)/E and <sy> = s v q sin(phi)/E (dimensionless). Neutron intensity adds the two sublattice amplitudes with a fixed relative phase phi0: I ∝ |psi_A + e^(i phi0) psi_B|^2 = 1 + <sx> cos(phi0') + <sy> sin(phi0') = 1 + s (v q/E) cos(phi - phi0'). D enters only through E, so its sign, and whether it differs between K and K', cannot be read from this intensity (at K' the chirality reverses, qx sx -> -qx sx; a topological mass then has opposite signs at K and K', a staggered trivial mass the same sign). As D -> 0 it gives 1 + s cos(phi - phi0'), the form in [C-004]; as q -> 0 the modulation vanishes.

**Claims affected.** C-05, C-07, C-09, C-11.
**What would close it.** Corrected labels and angle; a statement of what the winding does and does not test.

## Topic 4: Temperature fits
**What the paper does.** E = a + bT^alpha at three points in Q and energy (Fig. 4).
**What standard practice requires.** Show extracted energies and widths with errors and the fit range [C-007].
**Assessment.** Gap: only the 8 meV spectra are shown. Refit here of those (digitised): alpha 2.3; 1.5 to 3 fit nearly as well. With an anisotropy gap of 0.37 meV [C-010] the expected local exponent of T^2 exp(-4.3 K/T) [C-008] is 2 + 4.3/T, 2.1-2.4 between 50 and 10 K, consistent with the data but not resolvable by them.
**Claims affected.** D-04, D-05, D-06.
**What would close it.** E(T), widths, window test.

## Topic 5: Controls
**What the paper does.** Strain on/off overlay; integration-width variation; energies on both sides of the crossing.
**What standard practice requires.** A control where the effect reverses or vanishes; verified manipulated variable.
**Assessment.** The two-sided energy comparison is a good internal control. The strain control is unverified.
**Claims affected.** A-06, B-04.
**What would close it.** Measured lattice change.

## Topic 6: Data and code availability
**What the paper does.** No statement; only the proposal number IPTS-34835.1.
**What standard practice requires.** Reduced data and analysis scripts identified.
**Assessment.** Gap: ring extraction and fits cannot be reproduced from the paper.
**Claims affected.** C-06, D-04.
**What would close it.** Deposit reduced slices, cuts and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties on quantities | departs | B-02, D-04 |
| P-3 | reversal and null controls | complies | Topic 5; B-04 |
| P-4 | alternatives tested | departs | C-09, D-05 |
| P-5 | processing described, robust | departs | Topic 2 |
| P-6 | conclusions match results | departs | C-09, C-10, D-05 |
| P-7 | text, captions, axes agree | departs | C-01, C-02, C-04, A-05 |
| P-8 | panels match labels | departs | C-03 |
| P-9 | scatter against errors | departs | C-05 |
| P-10 | gap against broadening | not enough detail to tell | B-02, B-03 |
| P-11 | winding against theory | departs | C-05, C-06 |
| P-12 | temperature fit shown | departs | D-04, D-05 |

## Effect on verdicts
No verdict changed.
