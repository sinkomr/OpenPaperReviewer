# Phase 5: Methods

## Topic 1: Fringe-phase extraction and drift removal

**What the paper does.** FFT along Vcav, argument at one frequency per map, unwrapping along VDR, a line fitted on the low-VDR side subtracted (p. 4).

**What standard practice requires.** The same background removal on a related cut is used in the companion paper [C-001]; a quantitative total needs the background shown to be linear and known.

**Assessment.** Gap. The data and code allow the pipeline to be reproduced, which is a strength [C-008]. Re-implementation: the result is stable to the FFT bin (±10%) and, for c–f, to the number of fitted points (10–25) within about 0.5π; a and b move by up to 0.3π. It is not stable to the side fitted (up to 1.6π).

**Claims affected.** C-01, C-02, C-03, C-06, D-01.

**What would close it.** An independent drift measurement per configuration.

## Topic 2: Asymmetry calibration

**What the paper does.** Inverts G/Gmax along the valley (Fig. 1f).

**What standard practice requires.** Propagated uncertainty, particularly where the inversion is singular.

**Assessment.** Gap near symmetry: ±2% in G/Gmax spans 0.73 to 1.41 for the configurations labelled 0.9 and 1.2. Sound away from symmetry.

**Claims affected.** A-06, D-01.

**What would close it.** A second determination of ΓL and ΓR, or Coulomb-peak fits, with errors.

## Topic 3: Fringe amplitude as a check on the identification

**What the paper does.** Uses the phase only.

**What standard practice requires.** The amplitude of a Fabry–Pérot fringe from the dot reflection is proportional to |t|²|r|, with |r| = |1−r|/(1+r) at mid-valley (r = ΓR/ΓL); the companion paper notes fringes almost disappear at symmetry [C-001].

**Assessment.** Gap. Expected relative values for the six ratios: 0.33, 0.38, 0.17, 0.05, 0.09, 0.38. Observed FFT amplitude within ±4 mV of centre: 1.39, 1.91, 1.27, 0.90, 0.57, 0.75 (noise floor about 0.02–0.04). Relative to the second configuration, the fourth is observed at 0.47 against 0.14 expected, and the sixth at 0.39 against 0.99. The estimate assumes a configuration-independent mirror reflectivity and coherence, which may not hold, so it indicates that other fringe sources or other ratios are involved, without identifying which.

**Claims affected.** A-06, D-01.

**What would close it.** Fringe visibility against gate voltage compared with the model, per configuration.

## Topic 4: Regime, model parameters and TK

**What the paper does.** Width-based TK, Γ from Eq. S1, comparison with a T = 0 model (Figs. 2, 4).

**What standard practice requires.** Comparison at the device's U/Γ; the line-shape relation used in the Kondo regime [C-007].

**Assessment.** Gap: U/Γ ≈ 1; model parameters in Fig. 4 differ between panels and from the caption [C-008]; Fig. 2 uses U/Γ = 6.

**Claims affected.** A-04, A-07, C-05, D-05, D-06.

**What would close it.** A finite-U calculation at measured parameters.

## Topic 5: Data and code

**What the paper does.** Deposits database and notebook.

**What standard practice requires.** Exactly this, plus computed (not typed) derived values.

**Assessment.** Sound, with one gap: Fig. 4a values are typed in [C-008].

**Claims affected.** A-08, C-07.

**What would close it.** Code that computes Fig. 4a.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | complies | A-08; Topic 5 |
| P-2 | uncertainties stated | departs | A-06, D-01; Topics 1, 2 |
| P-3 | null configuration | departs (depends on drift fit) | C-02 |
| P-4 | processing stated, robust | departs | C-01, C-07; Topic 1 |
| P-5 | strength of tier-3 evidence | departs | C-06, D-01, D-06 |
| P-6 | internal consistency | departs | C-07, D-03, D-05 |
| P-7 | replication stated | not enough detail to tell (one map per configuration) | C-06 |
| P-8 | drift measured both sides | departs | C-01 |
| P-9 | fringe visibility | departs | D-01; Topic 3 |
| P-10 | ambiguous jumps flagged | departs | C-04, D-04 |
| P-11 | local-moment regime | departs | A-07; Topic 4 |
| P-12 | TK extraction validity | not enough detail to tell | A-04 |

## Effect on verdicts

No verdict changed.
