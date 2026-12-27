# Phase 5: Methods deep-dive

## Topic 1: HHG yield measurement and noise floor

**What the paper does.** 3.6 µm, 50 fs, 100 kHz excitation; reflection; intensified spectrometer and CMOS (§II.A).
**What standard practice requires.** Stated intensity calibration, spot size, noise floor, repeats and uncertainties (reviewer judgement).
**Assessment.** Gap. No spot size, intensity uncertainty, error bars or background treatment. The dashed line in Fig. 4 is unlabelled. The c-Si reference at 210 GW/cm^2 is at or below it (Fig. 3a about 105 counts, Fig. 4a about 60 at 205). Sound: dose dependence spans three to four decades, far beyond any plausible drift.
**Claims affected.** B-01, B-02, C-01, C-06.
**What would close it.** Spot size by knife edge, intensity uncertainty, stated floor with spread, repeats on several spots.

## Topic 2: Exposure history of measured spots

**What the paper does.** Intensity is ramped to damage (Fig. 4); a fixed 210 GW/cm^2 is used for Fig. 3a; annealing onsets are about 205–345 GW/cm^2 (Fig. 3b, red stars).
**What standard practice requires.** Because exposure changes the sample irreversibly, each point's history must be stated (reviewer judgement).
**Assessment.** Gap. At low dose the probe intensity of Fig. 3a is at the annealing onset. The 1.8×10^13 point (about 900 counts) equals the post-annealing branch of Fig. 5a, not the first pass (about 3.8×10^3).
**Claims affected.** B-03, B-05 (little effect), F-01.
**What would close it.** Fresh spot per point, or exposure log; repeat Fig. 3a well below annealing onset.

## Topic 3: Evidence for annealing and recrystallisation

**What the paper does.** Infers it from yield, spectra and polarization (Figs. 5, 6).
**What standard practice requires.** An independent structural probe on irradiated spots; Raman and electron diffraction are used for laser-modified Si [C-002].
**Assessment.** Gap for the structural statement; sound for the optical observation: hysteresis, time dependence and polarization recovery are three consistent signatures.
**Claims affected.** D-03, D-07, D-08, D-09.
**What would close it.** Micro-Raman or TEM on annealed spots.

## Topic 4: Excitation regime and heating

**What the paper does.** Calls it tunnel ionization (§IV) without a number.
**What standard practice requires.** A Keldysh parameter; the companion work quotes about 1.3 [C-001].
**Assessment.** Gap. Calculation: γ = ω sqrt(m* Eg)/(e E). ω = 2πc/3.6 µm = 5.23×10^14 s^-1; m* = 0.3 m0 = 2.73×10^-31 kg; Eg = 1.75 eV = 2.80×10^-19 J; sqrt(m* Eg) = 2.77×10^-25 kg m/s. Air peak field E0 = sqrt(2I/(c ε0)); inside, E = 2E0/(1+n) with n = 3.45. At 440 GW/cm^2 (4.4×10^15 W/m^2): E0 = 1.82×10^9 V/m, E = 8.2×10^8 V/m, γ = 1.1. At 210: E = 5.7×10^8 V/m, γ = 1.6. γ scales as sqrt(m* Eg) n-factor / sqrt(I); m* from 0.2 to 0.5 changes it by ×0.8 to ×1.3. Heat accumulation at 100 kHz depends on spot radius r through r^2/(4D): for D = 0.8 cm^2/s (bulk c-Si, recalled), r = 10, 30, 100 µm give 0.3, 3, 31 µs against a 10 µs period. The spot size is not given, so it cannot be judged.
**Claims affected.** D-08, D-10.
**What would close it.** Spot size, and annealing onset against repetition rate.

## Topic 5: AFM, TEM and EDX

**What the paper does.** AFM step heights (Fig. 7); lamellae with a separating sputtered C layer; EDX maps (Figs. 2, 8).
**What standard practice requires.** Step uncertainty, AFM settings, density estimate against literature [C-007].
**Assessment.** Largely sound: the undamaged control lamella, the C separation layer against preparation Ga, and a density deficit (1.4–2 %) agreeing with 1.8 ± 0.1 % [C-007]. Gaps: no AFM settings or error bars; imaging mode of Fig. 8c not stated; one lamella per condition.
**Claims affected.** E-05, E-09, E-10.
**What would close it.** AFM procedure and uncertainties; more doses; stated imaging mode.

## Topic 6: Data availability

**What the paper does.** No statement; no code.
**What standard practice requires.** A repository or a stated reason (C-AVAILABILITY card).
**Assessment.** Gap.
**Claims affected.** none directly.
**What would close it.** Deposit of yields, spectra and AFM lineouts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code statement | departs | Topic 6 |
| P-2 | uncertainties on values | departs | Topics 1, 5 |
| P-3 | calibrations described | not enough detail to tell | Topic 1 |
| P-4 | untreated control measured alike | complies | B-01, B-04; c-Si in Figs. 3, 4 |
| P-5 | alternatives tested | departs | D-03, D-09 |
| P-6 | processing described | not enough detail to tell | Topic 1 |
| P-7 | second method per claim | departs | D-03; Topic 3 |
| P-8 | values agree across paper | departs | B-03, B-06, D-04 |
| P-9 | derived numbers recompute | departs | C-01 (departs), E-03 (agrees) |
| P-10 | repeats and samples stated | departs | Topic 1 |
| P-11 | scatter fits measurement | not enough detail to tell | C-01 |
| P-12 | noise floor stated | departs | Topic 1 |
| P-13 | exposure history controlled | not enough detail to tell | Topic 2 |
| P-14 | Keldysh parameter given | departs | Topic 4 |
| P-15 | structural probe after irradiation | departs for annealing; complies for damage | Topic 3; E-08 |
| P-16 | LIDT defined | departs | B-07 |
| P-17 | AFM to density conversion | complies | E-03 |

## Effect on verdicts

No verdict changed in Phase 5.
