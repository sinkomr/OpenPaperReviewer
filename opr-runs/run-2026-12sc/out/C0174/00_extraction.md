# Extraction

## 1. Bibliographic header

- Title: A 4–20 GHz Superconducting 90° Hybrid Using Capacitively Loaded Coupled Lines for 2SB Heterodyne Receivers
- Authors: François Joint, Max Behrens, Denis Meledin, Cristian Lopez, Magnus Strandberg, Sven-Erik Ferm, Mathias Fredrixon, Leif Helldner, Alexei Pavolotsky, Erik Sundin, Igor Lapkin, Victor Belitsky, Vincent Desmaris
- Server: arXiv (astro-ph.IM; physics.ins-det), arXiv:2610.24859v1, submitted 2026-10-17; 9 pages. Publicly available.
- Landing page https://arxiv.org/abs/2610.24859v1 opened 2026-12-26: no correction, withdrawal or retraction notice; only an IEEE copyright comment; no ancillary files; v1 only.

## 2. Abstract (verbatim, from the PDF)

"We report the design and cryogenic characterisation of a broadband superconducting 90◦ intermediate-frequency (IF) hybrid covering 4–20 GHz for sideband-separating (2SB) heterodyne receivers. The hybrid is implemented in thin-film niobium using capacitively loaded edge coupled transmission lines, avoiding the air-bridge interconnections required in Lange-coupler layouts while retaining a compact superconducting implementation with low loss and good quadrature balance. Cryogenic measurements using Vector Network Analyser (VNA) show amplitude and phase imbalance better than 0.6 dB and 6◦, respectively, across the full band. When used in a 2SB receiver, this level of IF balance is consistent with the observed image-rejection performance in the 10–20 dB range, for the full receiver. The design supports the development of wide-instantaneous-bandwidth 2SB receivers for millimeter and submillimeter observatories, improving spectral grasp for broadband line surveys and high-redshift line searches."

The listing abstract is the same apart from plain-text notation.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): IRR against amplitude imbalance from Eq. 1.
- Eq. 1 (p. 2): IRR = (1+g²+2g cos φ)/(1+g²−2g cos φ). Text: 1.25 dB and 8° give about 20 dB; 0.5 dB and 5° about 26 dB.
- Fig. 2 (p. 2): 2SB schematic.
- Fig. 3 (p. 3): layout; five λ/4 sections; centre inset labelled 15 µm width, 2 µm gap, 2.2 mm, capacitors C1 C2 C3 C2 C1.
- Table I (p. 3): Ze/Zo: 54.73/45.68, 70.45/35.49, 205.10/12.19 Ω. f0 = 12 GHz.
- Table II (p. 4): bare subsection Z0 205.7/31.415 Ω; L′ 1656.0/232.7 "nH/mm"; C′ 39.2/235.6 "pF/mm".
- Eqs. 2–13 (pp. 3–4): synthesis and transmission-matrix model.
- Fig. 4 (p. 4): bare and loaded modal response; inset cross-section: 400 nm SiO2 (ε 3.9) on 10 mil ε 9.6. Panel c, loaded odd mode: about 11 Ω at 5 GHz, 10 Ω at 10 GHz, 9 Ω at 12 GHz, about 2 Ω at 16.7 GHz, about 13 Ω at 20 GHz (±2 Ω, read from the crop). Text: optimised Z0e = 207.0 Ω, Z0o = 10.3 Ω; C1 28.35, C2 153.44, C3 543.90 fF.
- Fig. 5 (p. 6): photograph, micrograph, SEM.
- Eqs. 14–15 (p. 5): ΔA = 20 log10|S21/S31|; Δφ = ∠S21 − ∠S31 − 90°.
- Fig. 6 (p. 6): |S31|, |S41| measured and simulated; amplitude imbalance and phase, 3–21 GHz. Digitised from the embedded image (2365×2591 px): largest amplitude imbalance in 4–20 GHz 0.62 ± 0.01 dB at 13.1 GHz; about 0.55 dB at 4 GHz; measured phase 86.8° (8.7 GHz) to 97.1 ± 0.3° (16.3 GHz); above 96° in parts of 16–19 GHz; error bars about ±4° and up to about ±0.2 dB. |S31| ≈ −3.8 dB and |S41| ≈ −4.3 dB near 18.5 GHz (±0.05 dB). Simulated phase reaches about 96°; simulated amplitude imbalance at most about 0.3 dB.
- Fig. 7 (p. 6): isolation |S21|, |S43| and reflections, 4–20 GHz; peaks of about −13 to −16 dB.
- Eqs. 16–17 (p. 7): Kerr-method IRR expressions.
- Fig. 8 (p. 8): Trec, IRR, M_DSB against IF, plotted from 3.5 to 19.5 GHz. USB minimum inside 4–19.5 GHz about 9.8 ± 0.3 dB at 18.1 GHz; LSB minima about 11–12 dB. M_DSB 0.77 to about 1.58 (±0.02) over 4–19.5 GHz.
- Table III (p. 7): comparison; this work "> 10 (18.5/21.9 avg.)".

## 4. Methods

- Device: Nb microstrip, 254 µm alumina (εr 9.6), 300 nm Nb base, SiO2 planarisation, 350 nm SiO2 interlayer, second Nb by lift-off, Pd pads; chip 16.8 × 6 mm²; copper carrier; K connectors, glass beads (p. 5).
- Simulation: FEM of subsection and of full hybrid; tan δ = 1×10⁻³ for SiO2 (p. 4).
- VNA: room-temperature UOSM four-port calibration; four-port short fixture measured at 4 K used for fixture compensation; DUT measured at 4 K (p. 5).
- Receiver: RF hybrid, two SIS mixers, 20-to-50 Ω transformer, this hybrid, Yebes HEMT, two LNF amplifiers, about 60 dB gain; fLO 320 GHz; CW tone and 295/77 K loads; Kerr method; IRR every 50 MHz (pp. 6–7).
- Samples: the paper speaks of one device in the abstract, results and conclusion ("the hybrid"); "The samples were diced" (p. 5) without a number.
- Not stated: number of chips or cooldowns measured; VNA model, power, IF bandwidth; coupled-line subsection lengths; Nb film properties (Tc, kinetic inductance); how Fig. 8 noise temperature was corrected; how IRR error bars were computed in detail.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A 4–20 GHz superconducting 90° IF hybrid was designed, made and measured cryogenically (abstract, conclusion). Tier 2.
2. Amplitude and phase imbalance better than 0.6 dB and 6° across 4–20 GHz (abstract, §IV-A, §V). Tier 2.
3. Low loss and compact superconducting implementation without air bridges (abstract, §V). Tier 2.
4. Receiver IRR above 10 dB over the full 4–20 GHz IF band (§I, Table III, §V). Tier 2.
5. IF balance consistent with the receiver IRR; the hybrid does not dominate it (abstract, §V). Tier 2.
6. A practical building block for future wide-IF 2SB receivers (abstract, §V). Tier 2.

## 8. Open questions

- Q-1 (p. 5–6): Does the plotted phase stay within ±6° given that it reaches about 97°?
- Q-2 (p. 6): Does the amplitude imbalance stay under 0.6 dB near 13 GHz?
- Q-3 (p. 5–6): Eqs. 14–15 use S21/S31 while Fig. 6 plots S31 and S41 and Fig. 7 calls S21 isolation: which ports?
- Q-4 (p. 7): Do Eqs. 16–17 give positive, independent R1 and R2?
- Q-5 (p. 8): Fig. 8 stops near 19.5 GHz: what supports "full 4–20 GHz"?
- Q-6 (p. 1, 7): Abstract says 10–20 dB; text gives averages 18.5 and 21.9 dB.
- Q-7 (p. 4): Are the units nH/mm and pF/mm right?
- Q-8 (p. 4): Z0e 207.0 Ω optimised against 205.7 Ω for a section the capacitors do not affect.
- Q-9 (p. 4, 5): SiO2 400 nm (Fig. 4) or 350 nm (text)?
- Q-10 (p. 5): Can the residual of the short standard used for compensation validate the calibration?
- Q-11 (p. 6): What insertion loss does Fig. 6 imply?
- Q-12 (p. 3–4): Can the loaded-section model be reproduced, with what subsection length?
- Q-13 (p. 7): M_DSB "0.85 and 1.05 over most of the band" against Fig. 8c.
- No text addressed to a reviewer or an AI system was found.
