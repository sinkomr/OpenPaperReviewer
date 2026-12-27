# Methods deep-dive

## Topic 1: STS barrier extraction

**What the paper does.** dI/dV at 300 K, 300 pA; gap edges from linear fits (Methods, p. 24; Fig. 4a).

**What standard practice requires.** A stated edge criterion and setpoint, repeated spectra and an uncertainty; for comparison, a monolayer MoS2 gap has been quoted as 2.15 ± 0.06 eV at 77 K [C-011].

**Assessment.** Gap. No setpoint bias, modulation, number of spectra, spread or uncertainty. Values are given to 0.001 eV. kT at 300 K is 0.026 eV. Calibration of the tip on Au(111) and of the system on HOPG is a sound step.

**Claims affected.** C-02, C-03, C-05, C-07, C-08.

**What would close it.** All spectra with the fit windows, edge positions with spread across spots and samples, and a low-temperature check.

## Topic 2: Photoemission (eWF, WF, core levels)

**What the paper does.** UPS cutoff at -5 V bias, XPS with Al K-alpha, referencing to an Au Fermi edge (p. 23-24).

**What standard practice requires.** Cutoff spectra shown, sample history stated (judgement, not verified against a source).

**Assessment.** Gap. Referencing and bias are stated, which is sound. No UPS spectra; the bare-metal WF measurement is not described; XPS and UPS are swapped in one sentence. Core-level positions in Fig. S4 are an independent measure of the Fermi level that the paper does not use: relative to Bi they follow the Pd and Pt barriers on MoS2 within about 0.15 eV but miss Au by 0.35 eV, and miss by more on WSe2 (derivation: equal W 4f positions for Au and Bi imply equal Fermi-level positions if screening and chemical shifts are equal; STS differs by 0.94 eV).

**Claims affected.** C-01, C-04, C-05.

**What would close it.** Cutoff spectra, and a core-level against STS comparison for every metal.

## Topic 3: Samples and transfer

**What the paper does.** Evaporated metal on CVD TMD on sapphire, then transfer with Ag glue so the TMD is on top (p. 8-9).

**What standard practice requires.** Characterisation of the transferred monolayer (continuity, defects, residues) (judgement).

**Assessment.** Gap. The geometry is well suited to probing the buried contact from the TMD side. Delamination method, air exposure and defect density are not stated; STM images appear only for two defect examples (Fig. S5).

**Claims affected.** C-01, D-01, D-05.

**What would close it.** Raman, PL and STM statistics before and after transfer.

## Topic 4: Statistics of the pinning-factor fits

**What the paper does.** Straight-line fits to four metals per TMD (Fig. 4b); quotes a "correlation coefficient" (the values match r^2) for eWF only.

**What standard practice requires.** Slope uncertainties and the same goodness-of-fit for both descriptors.

**Assessment.** Gap. Refit: MoS2 1.19 ± 0.32 (eWF), 0.53 ± 0.15 (WF); WSe2 1.22 ± 0.98 (eWF), 0.84 ± 0.11 (WF). With two degrees of freedom the 95% half-width is 4.3 standard errors.

**Claims affected.** C-02, C-03, C-04, C-07.

**What would close it.** More metals, spread across the WF range, with replicates.

## Topic 5: DFT set-up

**What the paper does.** VASP PAW, three dispersion treatments, four-layer slabs, supercells with metal strain (p. 24-25).

**What standard practice requires.** A dipole correction or symmetric slab when the two surfaces differ [C-001 applies one]; potentials compatible with the code.

**Assessment.** Mixed. Sound: structures and supercells tabulated, two dispersion schemes give the same slope. Gaps: no dipole correction stated, although Fig. 2c,d shows unequal vacuum levels; "PseudoDojo library" is cited for VASP PAW runs, while PseudoDojo's table as published is norm-conserving [C-002], so which potentials were used is unclear; strain reaches 4%; no SOC and a single 2.0 eV gap for hole barriers.

**Claims affected.** A-05, A-06, E-07.

**What would close it.** Input files and the potential identifiers.

## Topic 6: Consistency between figures, tables and text

**What the paper does.** Repeats barrier and eWF values across Tables 1, 3, 4, Figs. 4-6 and the text.

**What standard practice requires.** One value per quantity.

**Assessment.** Gap. Fig. 4d plots WS2 values as WSe2; Pt eWFs in the text are Pd's; Au/MoS2 eWF 4.69 vs 4.88; Au WF 5.46 vs about 5.30; Fig. 5b Pt defect level 0.40 vs 0.53; SI caption names Pt for the XPS doublet.

**Claims affected.** A-04, A-07, C-02, C-08, D-03.

**What would close it.** A corrected set of figures and tables.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results in a repository or a stated reason (card C-AVAILABILITY).

**Assessment.** Gap: no spectra or structure files.

**Claims affected.** none.

**What would close it.** Deposit spectra and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties and calibration | departs | Topics 1, 2 |
| P-2 | Effect sizes with uncertainties | departs | Topic 4; C-04 |
| P-3 | Sample and spectrum counts | departs | Topics 1, 3 |
| P-4 | STS edge determination | not enough detail to tell | Topic 1 |
| P-5 | Independent Fermi-level check | departs | Topic 2; C-05 |
| P-6 | UPS spectra and reference | departs | Topic 2; C-01 |
| P-7 | Defect assignment support | departs | D-01 |
| P-8 | Prior work represented | departs | F-01, F-02, F-03 |
| P-9 | Conclusions match results | departs | C-06, B-05 |
| P-10 | Numbers agree and recompute | departs | Topic 6 |
| P-11 | Alternatives tested | departs | B-05, D-05 |
| P-12 | DFT limits respected | departs | A-05 |
| P-13 | Slab calculation essentials | not enough detail to tell | Topic 5 |
| P-14 | Data and code available | departs | Topic 7 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed C-04, D-04 and D-05 (see 07_verification.md).
