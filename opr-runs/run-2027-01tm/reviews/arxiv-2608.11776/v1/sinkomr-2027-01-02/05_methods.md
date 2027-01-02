# Phase 5: Methods deep-dive

## Topic 1: Polarization analysis and the two-wave-vector decomposition

**What the paper does.** Three spin-flip channels at (1,0,0) and (1,0,2), flipping ratio about 12, six equations for M_a, M_b, M_c, two backgrounds and an intensity ratio r fitted as a constant per temperature (pp. 24–26, Extended Data Figs. 9, 10).

**What standard practice requires.** Polarization-independent background removed by channel differences; the inter-Q scale fixed and its error carried into the derived components [C-014, C-001].

**Assessment.** Sound in design: channel differences remove nuclear and background terms, and M_b and M_c follow directly from (1,0,0). Gap: M_a rests on cos²θ = 0.41 at (1,0,2) and on r, whose fitted values span 0.70–0.82 (YbMnBi2) and 0.48–0.75 (CaMnBi2), although r should depend on geometry and form factor only. No statement that δr enters the M_a errors; M_a scatters by several hundred units between neighbouring energies (Fig. 3j, 3l). The equations on p. 25 write f²(Q2) where Q3 data are used.

**Claims affected.** C-01, C-04, C-05, C-08.

**What would close it.** A third wave vector, r fixed from sample illumination or a common nuclear or paramagnetic reference, and full error propagation.

## Topic 2: Null results and their sensitivity

**What the paper does.** Bounds on canting and ferrimagnetism from Bragg differences (Fig. 2, p. 24); isotropy in CaMnBi2 (Fig. 5).

**What standard practice requires.** A limit with counting statistics, systematic floor and confidence level.

**Assessment.** Gap. Differences that should vanish reach −220 counts/min at (1,0,0) (σ_x−σ_z) and −80 at (2,0,0) (σ_x−σ_y), both unphysical in sign, so a systematic floor of several per cent exists and is not discussed. The moment limits do not follow from the quoted intensities (B-03). CaMnBi2 has no stated limit.

**Claims affected.** B-01, B-03, B-04, B-05, C-08.

**What would close it.** Integrated intensities with errors, counting times, and an upper limit per compound.

## Topic 3: Hall data processing

**What the paper does.** Symmetrization, background subtraction "at higher fields" (p. 22); Extended Data Fig. 3 uses a low-field linear extrapolation; Fig. 1c,d show the subtracted result.

**What standard practice requires.** One stated model, ρ_H = R0 B + anomalous part [C-015], with the field window, applied uniformly.

**Assessment.** Gap. Fig. 1c does not follow from Extended Data Fig. 2d by a high-field linear subtraction (E-05). The amplitudes of Fig. 1f are plausible against the raw step. Raw curves are shown, which is what makes this checkable. Transport sample counts are not stated, and YbMnBi2 and CaMnBi2 were measured on different set-ups.

**Claims affected.** E-01, E-02, E-05, E-06, G-04.

**What would close it.** Release of ρ_cb(B), the subtracted terms, and a two-band analysis.

## Topic 4: Yb valence and crystal field

**What the paper does.** XPS with Ar sputtering; ARCS crystal-field spectroscopy; five-parameter Stevens fit (pp. 28–40).

**What standard practice requires.** Constrained doublet fits with quoted uncertainties; agreement of the crystal-field model with susceptibility.

**Assessment.** The crystal-field excitations are a sound bulk observation and the quoted parameters reproduce levels, intensity ratios and g factors on recalculation. Gap: the XPS fit lacks the stronger Yb2+ 4d5/2 partner, no fraction with error is given, and the model is not compared quantitatively with M(T).

**Claims affected.** F-01, F-03, F-04, G-03.

**What would close it.** L3-edge XANES or HAXPES; a susceptibility fit.

## Topic 5: Symmetry analysis

**What the paper does.** Irreducible-representation classification and a Landau free energy (pp. 18–20).

**What standard practice requires.** Momentum conservation in couplings, consistent signs, and an observable computed from the order parameter.

**Assessment.** The allowed B–χ–ψ term is sound. Gap: no uniform Hall response follows from finite-Q order; the sign of α conflicts with T_S > T_N ordering; no ρ_AHE is computed.

**Claims affected.** G-01, G-02, G-03.

**What would close it.** An explicit calculation of ρ_AHE(B, T).

## Topic 6: Samples, controls and availability

**What the paper does.** Laue, TOPAZ refinements, EDX named (no values shown); Ca as the non-magnetic control; data on request.

**Assessment.** Structural characterization is thorough. The Ca control differs from Yb in more than 4f magnetism (assembly of about 20 crystals, lattice, T_N, transport set-up). Data are not public. EDX results are not reported.

**Claims affected.** C-03, C-08, E-03.

**What would close it.** Substitution series; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement available | departs | data on request only; Topic 6 |
| P-2 | Uncertainties include analysis parameters | departs | C-01, B-03; Topics 1, 2 |
| P-3 | Nulls and controls | not enough detail to tell | C-03, C-08; Topic 6 |
| P-4 | Processing reproduces plots | departs | E-05, D-03; Topic 3 |
| P-5 | Evidence in proportion to claims | departs | C-02, G-03 |
| P-6 | Text and figures agree | departs | C-04, E-01, G-04, A-03 |
| P-7 | Counting statistics and sample numbers | departs | B-03; counting times unstated |
| P-8 | Anisotropy tested against symmetry-allowed SOC effect | departs | C-02, C-10 |
| P-9 | Stability against inter-Q ratio | not enough detail to tell | C-01; Topic 1 |
| P-10 | Anomalous and ordinary Hall separated by a model | departs | E-05, E-06 |
| P-11 | XPS partners and magnetization consistency | departs | F-01, F-04 |
| P-12 | Free energy gives a uniform Hall response | departs | G-02 |

## Effect on verdicts

No verdict changed.
