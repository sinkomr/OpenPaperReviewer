# Methods deep-dive

## Topic 1: Thermal Hall measurement at small signals

**What the paper does.** One heater, three Cernox thermometers, field cooling at each point, graphite field calibration, antisymmetrization (p.8).

**What standard practice requires.** Repeatability and error bars for transverse signals far below the longitudinal one; a statement of the (anti)symmetrization; separation of electronic and phonon contributions, as done in [C-010].

**Assessment.** Sound: field cooling, with κxx checked against a sweep (Fig. S6); normal-state κxy/(µ0Hκxx) lands on the electrical Hall value (Fig. 3). Gap: no heat current, ΔT, error bar or repeat; at 0.7 K the low-field κxy is about 0.1 mW/K m against κxx ≈ 0.12–0.16 W/K m. At fixed heater power ΔT changes about 20-fold between 0.4 and 6 kOe; temperature stability is quoted only below 1 kOe.

**Claims affected.** B-05, C-01, E-01.

**What would close it.** Error bars from repeated field cooling, raw ±H data, ΔT at each point.

## Topic 2: Zero-field decomposition and phonon law

**What the paper does.** κe = κn f(Δ) weighted by Table I; κp = αT³ below 2 K; κp neglected above 5 K (p.4).

**What standard practice requires.** A tested phonon law; in deformed Nb dislocation scattering contributes, and after strong deformation changes the power law [C-008].

**Assessment.** Gap: the T³ law is assumed. My fits to the extracted points: paper model rms 1.0 % (free exponent returns 3.05); phonon series model 13 % when the boundary path is limited to the 83 µm thickness (3 % with an added linear term; 2.4 % only with an unphysical path of about 1 mm). Sound: the paper's fit reproduces exactly from its figure, and the electron weight is fixed independently, not tuned.

**Claims affected.** D-02, D-05, D-06, E-02.

**What would close it.** Data below 0.3 K; an annealed piece of the same sheet.

## Topic 3: Two-band magnetotransport

**What the paper does.** Fits σxx, σxy at 2 K (Fig. 1d).

**What standard practice requires.** Uncertainties; comparison with the known Fermi surface [C-005], [C-006].

**Assessment.** Fit reproduces the data; parameters lack uncertainties and the "electron" term is not tied to a sheet.

**Claims affected.** A-03, A-04, C-03, E-02.

**What would close it.** Higher fields or a purer sample; band-structure assignment.

## Topic 4: Phonon control (Sample 2)

**What the paper does.** A [110] crystal with about ten times the phonon κ (Fig. S4).

**What standard practice requires.** A quantitative scaling of κxy between samples; phonon Hall angles for scale [C-013].

**Assessment.** A useful control, but it is presented only as κxy/κxx over ±0.4 kOe, stops near 0.35 kOe, short of Sample 1's negative window, and the SM sentence on its sign holds only at 1.5 K. Sample 2 has RRR 19.8, lower than Sample 1's 36.6, so it differs in more than phonons.

**Claims affected.** E-03, E-04, E-05.

**What would close it.** κxy of both samples on an absolute scale at matched T and H.

## Topic 5: Consistency of text, figures and SM

**Assessment.** Gaps: p.2 says phonons dominate at 0.7 K (Fig. 4a: electrons); p.3 says opposite sign up to 3 kOe (Figs. 2h, 3a: only above 0.5 kOe); the SM sentence that Sample 2 shows no opposite response holds at 1.5 K but not at 1.04 and 0.81 K (Fig. S4d); Fig. 3b,c legends list "0.12kOe" for what matches 1.2 kOe data; Δ2 is 0.22 from this sample and 0.076 from Anderson's data; Fig. S7 caption says solid line where a dashed one is drawn.

**Claims affected.** B-02, B-05, E-05, E-06.

**What would close it.** Correcting text and legends.

## Topic 6: Availability

**Assessment.** Data on request only; no code. The fits could be re-run from vector figure coordinates, which is not a substitute for deposited data.

**Claims affected.** none.

**What would close it.** Deposit κ, κxy and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | agreement across sections | departs | Topic 5 |
| P-3 | recomputable numbers | departs | C-03, A-04; Topic 2 |
| P-4 | null controls | not enough detail to tell | F-04, E-04 |
| P-5 | alternatives tested | departs | C-02, D-02 |
| P-6 | processing described | departs | Topic 1 |
| P-7 | evidence against claim size | departs | E-02, F-02 |
| P-8 | repeats and scatter | not enough detail to tell | Topic 1 |
| P-9 | uncertainties | departs | Topics 1–3 |
| P-10 | phonon law | departs | Topic 2 |
| P-11 | origin of κxy sign | departs | C-02, E-04 |
| P-12 | Fermi-surface match | departs | Topic 3 |
| P-13 | thin-plate flux entry | departs | D-04 |

## Effect on verdicts

No verdict changed.
