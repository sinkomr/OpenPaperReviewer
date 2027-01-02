# Phase 5: Methods deep-dive

## Topic 1: Sample composition and preparation

**What the paper does.** ICVT growth at 1050 °C; EDS x = 0.07 to 0.30 (pp. 2–4). **Requires.** Full stoichiometry with uncertainty and a same-conditions x = 0 control, since Te-deficient ZrTe1.8 superconducts [C-001]. **Assessment.** Gap: no Zr:chalcogen ratio, no spread, no control, no number of crystals. **Claims affected.** A-04, B-01, B-02, F-03. **Would close it.** WDS or EDS table per measured crystal; x = 0 growth.

## Topic 2: Structure

**What the paper does.** One (00l) pattern and a rocking curve. **Requires.** Correct indices and c(x). **Assessment.** Sound: the crystals are c-axis oriented with a narrow (0.05°) mosaic. Gap: indices off by one order (A-02); no lattice parameters [C-005 gives c ≈ 6.61–6.63 Å for related crystals]. **Claims affected.** A-02, A-03, C-08. **Would close it.** c(x) from the existing scans; powder XRD.

## Topic 3: Transport

**What the paper does.** Four-probe ρ(T) in fields to 4000 Oe. **Requires.** One Tc criterion, several crystals. **Assessment.** Sound: zero resistance at three compositions and a systematic field shift. Gap: the stated 90 % criterion is not met by the 2.4 K entry; two x = 0.15 curves differ; one curve per x. **Claims affected.** B-02, B-03, B-04. **Would close it.** Repeat crystals; data below 2 K.

## Topic 4: Magnetization

**What the paper does.** Fig. 2c inset; not in the methods. **Requires.** Field, protocol, shielding fraction; the authors' earlier work gave one [C-005]. **Assessment.** Gap: fraction not given and, for H ≥ 1 Oe, at most a few per cent (D-01). **Claims affected.** D-01, D-02, F-03. **Would close it.** ZFC/FC with stated H and demagnetization factor.

## Topic 5: Specific heat and derived parameters

**What the paper does.** One relaxation-calorimetry curve; Debye fit; McMillan. **Requires.** Low-T view, fit window, uncertainties, table consistent with fits; a jump test [C-004]. **Assessment.** Gap: Fig. 4 and Table I disagree; no jump test possible; ZrTe2 baseline is calculated [C-001]. **Claims affected.** C-01 to C-07, D-04, D-05. **Would close it.** Cp/T for x = 0, 0.15, 0.30 near Tc with fits.

## Topic 6: Calculations

**What the paper does.** PBE supercells, virtual-crystal Wannier interpolation, slabs, Wilson loops, BdG with imposed pairing. **Requires.** Clear separation of assumed and computed quantities. **Assessment.** Sound: band comparison between supercell and interpolation at x = 0.125; Wilson loops on two planes; the authors note GGA's gap error and neglected disorder. Gap: pairing is an input, as the paper states (F-04); no invariant for the heterostructure (F-05). **Claims affected.** E-02, E-03, F-04, F-05. **Would close it.** Supercell invariants; Chern number.

## Topic 7: Data and code availability

**What the paper does.** A GitHub repository for computational data; experimental data on request; "Supp. Material" cited as a general tutorial. **Requires.** Archived data with identifier. **Assessment.** Gap for experimental data; the repository was not opened. **Claims affected.** none directly. **Would close it.** Deposit raw ρ, M, Cp.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties on values | departs | Topics 1, 5 |
| P-3 | Se-free control | departs | B-01; Topic 1 |
| P-4 | Ordinary alternatives tested | departs | B-01, D-01 |
| P-5 | Fits and thresholds as stated | departs | B-03, C-02 |
| P-6 | Evidence matches claim strength | departs | D-02, D-03, D-05 |
| P-7 | Figures, table, text agree | departs | C-03, A-02, E-04 |
| P-8 | Derived numbers recomputable | departs | C-03 |
| P-9 | Crystals per composition | not enough detail to tell | B-02; Topic 3 |
| P-10 | Volume fraction with known field | departs | D-01; Topic 4 |
| P-11 | Specific heat near Tc resolved | departs | D-04 |
| P-12 | Lattice parameters against x | departs | C-08; Topic 2 |
| P-13 | Topology limited to calculation | departs | D-03, F-04, F-05 |

## Effect on verdicts

No verdict changed.
