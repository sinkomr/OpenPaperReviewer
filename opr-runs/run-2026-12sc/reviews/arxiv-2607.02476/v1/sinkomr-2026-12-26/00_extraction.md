# Phase 0: Extraction

## 1. Bibliographic header

- Title: Cryogenic RF characterization of the MAGO cavity for high-frequency gravitational-wave detection
- Authors as printed: Can Dokuyucu, Bianca Giaccone, Tom Krokotsch, Giovanni Marconato, Krisztian Peters, Marc Wenskat, Julien Branlard, Vijay Chouhan, Ivan Gonin, Anna Grassellino, Wolfgang Hillert, Timergali Khabiboulline, Oleksandr Melnychuk, Gudrid Moortgat-Pick, Alexandr Netepenko, Sam Posen
- Server: arXiv (physics.ins-det; physics.acc-ph). Identifier: arXiv:2607.02476, version v1 (submitted 2 Jul 2026), 11 pages. Licence CC BY 4.0. Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2607.02476v1), opened in this run, shows no withdrawal, correction or ancillary files. Listing abstract matches the paper's.

## 2. Abstract (verbatim)

"Superconducting radio-frequency (SRF) cavities are promising resonant sensors for gravitational-wave detection in the kHz-MHz frequency range. We report the cryogenic RF characterization of a prototype superconducting niobium cavity with an unconventional geometry designed for narrow electromagnetic mode separation. Following an adapted surface preparation procedure, cryogenic tests were performed at Fermilab and DESY at temperatures down to 2 K. Mechanical tuning at room temperature achieved a mode splitting of approximately 11 kHz at cryogenic temperature. High electromagnetic quality factors consistent with previous prototype cavities were measured. The measurements further revealed phase transfer characteristics relevant for stable low-level RF control as well as indications of mode coupling potentially caused by one-point multipacting. In addition, first cryogenic measurements of the mechanical eigenmodes yielded mechanical quality factors significantly below commonly assumed theoretical values. These results demonstrate the successful application of established SRF preparation and characterization techniques to a non-standard resonator geometry and provide important experimental input for the development of future SRF-based gravitational-wave detectors."

## 3. Figures, tables, equations

No tables.

- Fig. 1 (p. 2): boroscope schematic and four inner-surface images (scratches, rolling marks).
- Fig. 2 (p. 3): BCP set-up; cavity prepared for 600 °C treatment.
- Fig. 3 (p. 3): HPR geometry drawing.
- Fig. 4 (p. 4): S21 (Fermilab, DESY) and S31 (DESY) magnitude at 2 K vs Δf from π-mode. Read at 300 dpi: lower peak at −11.28 ± 0.03 kHz (Fermilab), −10.82 ± 0.03 kHz (DESY). Text (p. 3): "revealing a mode splitting of 11 kHz".
- Fig. 5 (p. 4): DESY 2 K phase of S21 (a) and unwrapped S31 (b). 0-mode ≈ 2.099742 GHz, π-mode ≈ 2.099753 GHz (± 0.0000005): π is the upper mode. S21 steps between ≈ +77° and ≈ −103° at both modes and at the anti-resonance.
- Fig. 6 (p. 6): 0-mode Q0 vs stored energy, 2 K, both labs, 10 % error bars. Fermilab: ≈ 1.00e10 low field, maximum ≈ 1.053e10 at ≈ 0.5 J, ≈ 1.041e10 at 0.62 J, ≈ 0.975e10 at 1.29 J. DESY: ≈ 0.95–0.975e10, ends ≈ 0.96e10 at 1.17 J. Readings ± 0.005e10. G = 823 Ω, so Rs ≈ 78–87 nΩ. Text (p. 4): quench "around 1.3 J (hard quench)"; p. 8: "at 1.2 J".
- Fig. 7 (p. 6): Δf vs pressure, 12 h at 4 K, slope 42.8 Hz/mbar; data ≈ 115–780 Hz over ≈ 1058.8–1074.4 mbar. Text (p. 5): "around 18 mbar peak-to-peak", "up to 700 Hz peak-to-peak".
- Fig. 8 (p. 7): (a) four piezos on one cell; (b) spectrum, antenna 3: 0-mode, f0 + f_piezo peak (≈ 9.8 kHz above 0-mode), π-mode.
- Fig. 9 (p. 7): Qm vs mechanical frequency, five points: ≈ (0.2 kHz, 230), (0.88, 1130), (1.0, 930), (3.75, 3900), (4.8, 5400), ± 5 %. Inset: ring-up and switch-off of RF sideband power, fit to Eq. (1); switch-off at t − ton ≈ 2.55 s. Caption names grey points; none are visible.
- Fig. 10 (p. 8): (a) simulated electron impact points at 0.74 J; (b) 0.2 J, decaying; (c) 0.74 J, exponential growth; 50 ns window.
- Eq. (1) (p. 5): P(t) = P0 |1 − exp(i(ωm − ωd)t) exp(−ωm t / 2Qm)|². Eqs. (A.1)–(A.9) (pp. 9–10): perturbation-theory derivation; (A.6) neglect of back-action assuming Cm ≲ 0.1.

## 4. Methods as stated

- Sample: one cavity, PACO-2GHz-variable, two spherical Nb cells with a tunable coupling cell (pp. 1–2). One sample is named everywhere (abstract, methods, results, conclusion); all data figures show it.
- Preparation (pp. 2–3): boroscope inspection; flash BCP "aiming for a removal of 4–6 µm" at Argonne, not rotated; 600 °C, 24 h; HPR.
- Antennas (p. 3): three hook antennas; Qext1 = 1.6e10 (input, cell 1); Qext2,3 = 2–3e12 (probes).
- Tests (p. 3): Fermilab 2 K; DESY 4 K and 2 K.
- Mechanical (pp. 5–6): four XFEL piezos in liquid He, 10 V peak-to-peak, swept 0.1–10 kHz, 0-mode driven; "long pulse of about 10 s"; spectrum analyser zero-span; ton chosen by hand; fit of P0, ωm, Qm; statistical 0.3–0.4 %, systematic ≈ 6 %.
- Simulation (p. 7): time-domain multipacting on ideal geometry; onset detected by exponential fit.
- Uncertainty: 10 % on Q0 assumed.
- Unstated: actual material removed; vacuum level; residual magnetic field and cooldown conditions; which mode was driven in the simulations; simulation code, SEY curve, initial electron number, mesh; input power and stored energy in π-mode tests and in mechanical measurements; loaded bandwidth in Fig. 4 sweeps; sweep times; analyser resolution bandwidth; uncertainty of df/dp and of the mode splitting; mechanical mode shapes; number of repeat ring-ups.

## 5. Supplementary material

None supplied, none referenced, no ancillary files. The "future dedicated publication" on noise (p. 5) and the "preliminary simulations" of frame influence (p. 9) are not available.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Adapted surface preparation was successfully applied (abstract; §V p. 8). Tier 1.
2. Mode splitting of approximately 11 kHz at cryogenic temperature (abstract; p. 3; p. 8). Tier 1.
3. Tuned splitting unchanged by transport (p. 3; p. 8). Tier 1.
4. High Q0 consistent with previous prototypes (abstract; p. 4; p. 8). Tier 1.
5. Phase-transfer behaviour: cell-1 ambiguity, cell-2 stable locking (abstract; p. 8). Tier 1.
6. Mode coupling potentially caused by one-point multipacting; simulations support this (abstract; p. 8). Tier 2.
7. df/dp = 42.8 Hz/mbar, comparable to conventional cavities (p. 5; p. 9). Tier 1.
8. Qm ~ 1e3, far below assumed theoretical values (abstract; p. 6; p. 9). Tier 2.
9. These are first cryogenic measurements of the mechanical eigenmodes (abstract). Tier 1.

## 8. Open questions

- Q-1: Does Fig. 4 (splitting differing by ≈ 0.46 kHz) agree with "no measurable change" after transport? (pp. 3–4, 8)
- Q-2: Is the quench at 1.3 J or 1.2 J? (pp. 4, 8)
- Q-3: Simulations find no multipacting at ≤ 0.6 J; how do they support a very-low-energy cause? (pp. 5, 7, 8)
- Q-4: Could a three-mode opto-mechanical (parametric) instability explain 0-mode growth when the upper π-mode is pumped? (p. 5)
- Q-5: Are field emission and multipacting plausible for a TE011 mode, whose ideal surface electric field vanishes? (p. 5)
- Q-6: Does the switch-off decay in the Fig. 9 inset agree with the fitted Qm? (p. 7)
- Q-7: Pulse "about 10 s" vs ≈ 2.55 s in the inset? (pp. 5, 7)
- Q-8: 18 mbar and 700 Hz vs the plotted range and 42.8 Hz/mbar? (pp. 5–6)
- Q-9: Where are the grey points of Fig. 9? (p. 7)
- Q-10: What did refs [1], [3], [11] report for Q0, quench energy and Qm? (pp. 4, 6, 8)
- Q-11: Does a 1 % decline in Q0 at 0.6 J with 10 % bars indicate multipacting onset? (p. 8)
- Q-12: What baseline shows the surface chemistry was effective? (p. 8)
