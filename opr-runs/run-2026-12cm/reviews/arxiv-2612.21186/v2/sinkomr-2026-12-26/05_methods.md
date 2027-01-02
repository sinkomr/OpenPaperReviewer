# Methods deep-dive

## Topic 1: bubble tracking and drive

**What the paper does.** Balances reservoir pressure, applies DC voltage, tracks bubble centres at 10 fps, fits x(t) (Sec. S1B, Fig. 1).

**What standard practice requires.** Repeats and uncertainties, and a current record for a model that rests on current conservation.

**Assessment.** Sound for direction and speed: odd response in voltage (Fig. 2a) argues against a pressure drift. Gap: no repeats, error bars or current.

**Claims affected.** A-04, C-06, C-07.

**What would close it.** Repeats with scatter, and I(V) with and without a bubble.

## Topic 2: zeta potentials

**What the paper does.** Colloid tracking in the capillary and under an AC field; ζ_B = ζ_C - Δζ (Sec. S4).

**What standard practice requires.** A stated field and a check of Smoluchowski validity at the Dukhin numbers concerned [C-003].

**Assessment.** The two-experiment design is a reasonable way to separate wall and particle. Gap: electrode spacing not stated; surface conduction not considered; the ±9 to ±21 mV errors exceed most Δζ.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Stated geometry, conduction correction, repeats.

## Topic 3: tensiometry and adsorption

**What the paper does.** Wilhelmy plate, Langmuir-Gibbs fit (Sec. S5).

**What standard practice requires.** For salt-free ionic surfactant, both ions in the Gibbs relation [C-002]; a purity check.

**Assessment.** Gap: factor of 2 and a surface-tension minimum.

**Claims affected.** B-03, B-04.

**What would close it.** Refit on purified SDS.

## Topic 4: lubrication model

**What the paper does.** Three zones in series, Bretherton film, force balance (Sec. S3).

**What standard practice requires.** Surface conduction [C-003, C-004], disjoining pressure and buoyancy estimated before being dropped [C-008].

**Assessment.** The force-balance algebra of Eqs. (S43)-(S47) and the cap integrals reproduce on rederivation, and the Bretherton prefactor is right [C-007]. The spherical calculation is checked against COMSOL (Fig. S2). Gaps: the three omitted effects; Eq. (S12) treats a parallel conduction path as an added resistance.

**Claims affected.** C-02, C-03, C-05, C-07, D-03, D-06, D-07.

**What would close it.** Add the parallel surface conductance and Π(h); measure the film.

## Topic 5: stall-force measurement

**What the paper does.** Raises one reservoir until the bubble stops (Fig. 3).

**What standard practice requires.** Height resolution and uncertainty; consistency of the model's state variables with the stalled state.

**Assessment.** A good idea that needs no fitted parameter. Gap: offsets up to 3.5 times and a moving-state film thickness used at stall.

**Claims affected.** D-01.

**What would close it.** Δz uncertainty; film measurement at stall.

## Topic 6: availability

**What the paper does.** No data or code statement; movies not attached to the preprint.

**What standard practice requires.** Data for the figures and the fitted parameters.

**Assessment.** Gap.

**Claims affected.** A-06, C-06.

**What would close it.** A data deposit with x(t), Δζ and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, fitted values | departs | Topic 6 |
| P-2 | Uncertainties and propagation | departs | B-02, D-01 |
| P-3 | Surfactant-free comparison | not enough detail to tell | A-03 |
| P-4 | Alternatives tested | departs | B-01, B-06 |
| P-5 | Processing described | not enough detail to tell | Topic 1 |
| P-6 | Conclusions match results | departs | E-02, E-03 |
| P-7 | Internal consistency | departs | B-01, D-06 |
| P-8 | Repeats stated | departs | Topic 1 |
| P-9 | Surface conduction estimated | departs | C-03 |
| P-10 | Disjoining pressure | departs | C-05 |
| P-11 | Buoyancy assessed | departs | C-05 |
| P-12 | Gibbs prefactor | departs | B-04 |
| P-13 | Surfactant purity | departs | B-04 |

## Effect on verdicts

No verdict changed.
