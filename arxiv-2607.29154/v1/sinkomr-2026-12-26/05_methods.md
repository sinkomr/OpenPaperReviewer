# 05 Methods

Reanalysis note: the deposit [C-011] (fit tables, notebook, simulation tables) was refitted in this run with independent least-squares code (Eq. 3 plus a constant; Eq. 4 with arguments as printed and as coded). Raw VNA traces were not refitted.

## Topic 1: Resonator loss extraction

**What the paper does.** Notch fit (Eq. 1), two coupling designs for some substrates (p6–7).

**What standard practice requires.** Qi/Qc near unity, or a stated systematic uncertainty [C-010].

**Assessment.** Sound for the SOI substrates (Qi/Qc between 0.2 and 7). Gap for HR bulk at high power (Qi/Qc ≈ 40–60); the Fig. 3 caption says so, Table II does not.

**Claims affected.** B-03.

**What would close it.** A second coupling for HR bulk.

## Topic 2: Power calibration

**What the paper does.** Eq. 2.

**What standard practice requires.** The standard input–output relation and a stated attenuation chain.

**Assessment.** Gap: factor of 2 in Eq. 2 (derivation in A-05); attenuation not given.

**Claims affected.** A-05.

**What would close it.** Correct the formula; list attenuators and their uncertainty.

## Topic 3: Model fitting

**What the paper does.** TLS (Eq. 3), quasiparticles (Eq. 4), empirical exponential.

**What standard practice requires.** All terms of a fitted model in its predictions; rejected models shown [C-010].

**Assessment.** Table II fits reproduce. Gaps: trap-rich curves in Fig. 3 omit Qi,other; the HR bulk temperature fit refits Qi,sat without saying so; the code's K0 and sinh argument differs from Eq. 4 (effect on Δ0: 94.5 to 92.5 GHz); two statements that a model cannot fit (B-07, C-07) do not hold for the forms tried here.

**Claims affected.** B-07, C-02, C-03, C-07, C-08.

**What would close it.** A corrected notebook and the attempted fits.

## Topic 4: Simulations

**What the paper does.** 1D Poisson–Schrödinger at 300 and 20 K; Sonnet EM for Qi and ρ_eff (p15–17).

**What standard practice requires.** Inputs, participation ratios and sensitivity of inferred quantities.

**Assessment.** The thresholds agree with a depletion-charge estimate (D-02). Gaps: EM inputs not given; inferred Q_ox is fixed by the model thresholds (D-05); caption misstates the averaging (D-03); the simulated HR handle is 4800 Ω·cm against 2000 Ω·cm for the wafer (Table I) and the standard one 15 against 10 Ω·cm.

**Claims affected.** D-03, D-05, E-04.

**What would close it.** Publish EM inputs; measure BOX charge.

## Topic 5: Controls and replication

**What the paper does.** HR bulk reference; trap-rich against HR SOI; two couplings for trap-rich.

**What standard practice requires.** Replicate devices; controls for each assigned channel.

**Assessment.** The HR bulk and trap-rich comparisons are good controls. Gaps: one device per substrate and coupling; no standard-resistivity bulk; no participation variation.

**Claims affected.** E-04, E-05, E-06.

**What would close it.** Bulk 10 Ω·cm Si resonators; gap-width series on trap-rich SOI.

## Topic 6: Data and code availability

**What the paper does.** Zenodo deposit with raw databases, fit tables, notebook and simulation tables.

**What standard practice requires.** Data and code for the main results.

**Assessment.** Sound; it made most checks in this review possible. The EM simulation files were not identified in the file list.

**Claims affected.** None.

**What would close it.** Add the EM model.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | complies | Topic 6 |
| P-2 | analysis repeatable | departs (EM inputs) | Topic 4 |
| P-3 | uncertainties carried | departs | B-03, C-08, D-05 |
| P-4 | power calibration | departs | Topic 2 |
| P-5 | controls | departs in part | Topic 5 |
| P-6 | alternatives tested | departs | E-04, E-05 |
| P-7 | fit robustness | departs in part | Topic 3 |
| P-8 | conclusions match results | departs | E-05, E-11 |
| P-9 | independent evidence | departs | E-04 |
| P-10 | internal consistency | departs in part | A-04, C-09, E-09 |
| P-11 | device count stated | departs | Topic 5 |
| P-12 | Qi extraction | departs for HR bulk | Topic 1 |
| P-13 | participation variation | departs | E-04 |
| P-14 | temperature consistency | departs in part | C-02, C-03 |

## Effect on verdicts

No verdict changed.
