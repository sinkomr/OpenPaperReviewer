# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and replication

**What the paper does.** Bridgman-like growth from a Bi2Te3 melt and iodine CVT (p.8), one crystal per method in the quantitative comparisons.

**What standard practice requires.** Stated number of independent crystals behind each value.

**Assessment.** Growth conditions are described in useful detail (sound). Replication is absent (gap), and the two routes differ in temperature, cooling and composition at once.

**Claims affected.** A-07, A-10, D-11, E-10.

**What would close it.** Several crystals per route; a one-parameter series.

## Topic 2: Single-crystal refinement

**What the paper does.** Mo Kα, multi-scan absorption correction, Jana2006; full tables in the supplement (sound).

**What standard practice requires.** Goodness of fit near 1 and reasonable R_int, or an explanation; propagated uncertainties.

**Assessment.** Gap: R_int ≈ 0.25, S ≈ 6.5; α uncertainties understated and the CVT value rounded down. The methods name a PhotonJet-S "detector" (an X-ray source name) and Table 1S a HyPix detector. Occupancy contrast is large, so the qualitative mixing holds.

**Claims affected.** A-03, A-07, A-08.

**What would close it.** Better data on a small crystal; checkCIF report and deposited CIF.

## Topic 3: Disorder model and DFT set-up

**What the paper does.** PAW, PBE, Quantum ESPRESSO, Wannier90, WannierTools, 100 Ry cutoff, 5×5 supercell mesh (p.9).

**What standard practice requires.** For a disordered alloy, the model (virtual crystal, supercell, quasirandom structure), structures and relaxation per composition; van der Waals treatment for layered solids (reviewer's judgement, unverified against a source).

**Assessment.** Gap, the largest one: how α was built is not stated anywhere, nor whether lattice and positions changed with α, nor any vdW correction or bulk k mesh. Fig. 4 shows a 9-atom cell with inversion-symmetric bands, which suggests an averaged-atom model (speculation). Ge and Bi differ in valence configuration, so an averaged atom, if used, would need validation against supercells.

**Claims affected.** D-04, D-07, D-08, E-01, E-05, E-06, E-09.

**What would close it.** State the model; release input files; repeat key α values with supercells.

## Topic 4: ARPES

**What the paper does.** 19 eV spectra, photon-energy scans 15–24 eV, Fermi map, 45 meV and 0.75° resolution (sound: kz dependence was actually measured).

**What standard practice requires.** Stated temperature, inner potential, alignment and peak-extraction procedure.

**Assessment.** Gap: temperature, inner potential, overlay shift and the extraction of band positions (including extrapolation of the a band) are not stated; TPP-2M is applied below 50 eV [C-002].

**Claims affected.** C-05, D-02, D-03.

**What would close it.** Fitted peak positions and the alignment rule.

## Topic 5: Consistency between figures and between calculations

**What the paper does.** Bulk band plots (Figs. 4, 5), surface spectra (Fig. 3), metrics (Figs. 5g, 2S).

**Assessment.** Gap: Fig. 5g labels interchanged; Fig. 2S values do not follow their definitions; the surface-projected gap at α = 0 in Fig. 3a (about 0.1 eV, read ±0.03) is smaller than Δ_full = 0.35 eV, although a projection over all k can only show the true global gap or a larger one, so Δ_full may not be a global gap or the two calculations differ; Fig. 3 is called "left panel" for α = 1 and "Fig. 3d,e" for overlays in c,d; Fig. 4 panels e and f are interchanged against the caption.

**Claims affected.** D-03, D-05, D-06, D-08.

**What would close it.** Corrected figures and a table of gaps with the k point of each extremum.

## Topic 6: Transport

**What the paper does.** Four-probe Hall bar, geometry uncertainties estimated (sound); values reproduce from the plots.

**Assessment.** Table II lacks temperature and uncertainties; the Bloch–Grüneisen reading ignores the measured p(T).

**Claims affected.** B-01, B-04.

**What would close it.** p(T), µ(T) with uncertainties.

## Topic 7: Data and code availability

**Assessment.** Gap: no statement; no data, CIF, inputs or code.

**Claims affected.** All calculated claims.

**What would close it.** A repository with CIFs, DFT inputs and ARPES spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topics 3, 7 |
| P-2 | Uncertainties stated, propagated | departs | A-08; Topic 6 |
| P-3 | Calibration, fit quality | departs | Topics 2, 4 |
| P-4 | Comparison without effect | departs | A-10, E-10 |
| P-5 | Alternatives tested | departs | D-11, E-06 |
| P-6 | Processing steps stated | departs | D-02; Topic 4 |
| P-7 | Robust to model choices | departs | D-07, E-09 |
| P-8 | Independent lines of evidence | departs | A-09, E-06, E-09 |
| P-9 | Abstract matches results | departs | E-09, E-10 |
| P-10 | Values agree across paper | departs | B-01, B-02, D-06 |
| P-11 | Derived numbers recompute | departs | A-08, D-03 |
| P-12 | Figures match text | departs | D-05, D-06; Topic 5 |
| P-13 | Number of samples stated | departs | Topic 1 |
| P-14 | Refinement statistics | departs | A-03; Topic 2 |
| P-15 | Mean-free-path range | departs | C-05 |
| P-16 | TRIM for space group | departs | E-03 |
| P-17 | Parity or Wannier results shown | departs | E-01, E-05 |
| P-18 | Disorder model stated | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
