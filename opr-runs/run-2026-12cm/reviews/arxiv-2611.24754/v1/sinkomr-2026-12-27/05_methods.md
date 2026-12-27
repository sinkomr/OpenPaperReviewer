# Phase 5: Methods deep-dive

## Topic 1: Band-edge determination and energy referencing

**What the paper does.** Takes edges from linear fits to log dI/dV crossing the noise floor (S13, one spectrum: 1.05 V); Note 2 gives 1.01 ± 0.02 V from several spectra. Spectra use setpoints from 10 pA to 1 nA.

**What standard practice requires.** A stated edge definition with systematic uncertainty and an estimate of tip-induced band bending, as in Schuler et al. [C-002].

**Assessment.** Gap. The fit is a reasonable convention, but the quoted ±0.02 V is scatter only, two values appear, and no voltage drop is estimated. The conclusions on "shallow" turn on 0.1 eV.

**Claims affected.** E-01, E-04, D-02, D-04, C-04.

**What would close it.** Tip-height series on a defect and pristine area; one tip and setpoint for edge and states; stated uncertainty.

## Topic 2: STS and dI/dV mapping

**What the paper does.** Point spectra, constant-height maps and line scans, with pristine references.

**What standard practice requires.** Reference spectra and spatial maps to confirm states (unverified judgement).

**Assessment.** Sound for identifying states: spectra, maps and line scans agree, and pristine references are shown. Negative differential conductance near the edge is not discussed.

**Claims affected.** B-03, B-08.

**What would close it.** Height-dependent spectra for the weak near-edge features.

## Topic 3: Manipulation and telegraph-noise analysis

**What the paper does.** Automated peak detection, Poisson fits, weighted fits of log R against log I (Note 2, S12).

**What standard practice requires.** A described detection rule, uncertainties and a justified energy-transfer model (unverified judgement).

**Assessment.** The analysis is described and the example is consistent (118 events, τ = 2.42 s). Gaps: the energy-transfer premise (C-04), no low-bias null (C-03), number of dimers and tips unstated. Note 2 writes the weight as 1/σ (S2) and then w = p (S4); w = p is the 1/σ² weight, so S2 is a typographical slip. The text writes R = I^N where R ∝ I^N is meant.

**Claims affected.** C-02, C-03, C-04, C-06.

**What would close it.** Low-bias trace; finer bias steps; stated N_dimers.

## Topic 4: DFT and optical calculations

**What the paper does.** PBE+D2, 10×10 cell, single-shot SOC, rigid shift to the measured LUDO; independent-particle dipoles; no substrate.

**What standard practice requires.** Stated alignment and limits; excitonic treatment for claims about brightness (unverified judgement).

**Assessment.** Sound for symmetry, level ordering and orbital maps. Gaps: residuals up to 0.2 eV not stated, Fig. 3c zero differs from Fig. 2b without note, optics without excitons.

**Claims affected.** B-01, B-04, B-05, D-03, D-05, D-06, E-03.

**What would close it.** Level tables with shifts; GW-BSE or a stated caveat.

## Topic 5: Sampling, replication and availability

**What the paper does.** Shows one example per configuration; Zenodo named without identifier.

**What standard practice requires.** Numbers of complexes and tips; a data identifier [C-010].

**Assessment.** Gap: no counts, no record number.

**Claims affected.** A-02, A-03, A-06.

**What would close it.** A table of complexes, tips and attempts; the DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code identifier | departs | A-06, Topic 5 |
| P-2 | uncertainties on energies | departs | E-04, Topic 1 |
| P-3 | uncertainty carried through | departs | C-04, E-04 |
| P-4 | reference measurements | complies (spectra); departs (low-bias null) | A-04, C-03 |
| P-5 | ordinary alternatives tested | departs | C-04, D-07 |
| P-6 | processing described | complies for noise; departs for DFT shift | B-01, Topic 4 |
| P-7 | evidence for optical claims | departs | E-03 |
| P-8 | conclusions traceable | departs | E-04 |
| P-9 | values agree across paper | departs | E-04 (two edge values), B-01 |
| P-10 | separate panels, separate data | complies on visual inspection | Figs. 2, 3, 5, S4-S21 |
| P-11 | numbers of complexes and attempts | departs | A-02, Topic 5 |
| P-12 | band-edge procedure | departs | Topic 1 |
| P-13 | setpoint and NDC effects | not enough detail to tell | B-03, B-08 |
| P-14 | energy per electron | departs | C-04 |
| P-15 | optical predictions qualified | departs | B-04, B-05, E-03 |

## Effect on verdicts

No verdict changed.
