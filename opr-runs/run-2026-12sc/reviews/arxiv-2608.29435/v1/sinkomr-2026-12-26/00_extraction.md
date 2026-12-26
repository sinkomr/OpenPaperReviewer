# Extraction

## 1. Bibliographic header

- Title: Parametric amplification in a Kerr Oscillator based on Ne FIB Nanobridges
- Authors as printed: Parth Bhandari, Laith Meti, Gemma Chapman, Edward Romans, John Gallop, Ling Hao
- Server: arXiv:2608.29435v1 [quant-ph] (also cond-mat.supr-con), submitted 29 Aug 2026; 10 pages. Public.
- Notices: the abstract page (https://arxiv.org/abs/2608.29435v1, fetched 2026-12-26) shows v1 only and no withdrawal or correction comment. No ancillary files listed.

## 2. Abstract (verbatim)

"Superconducting circuits play a crucial role in the advancement of quantum computing and quantum sensing. Typically such circuits require the presence of a non-linear element, where the engineered anharmonicity (Kerr factor) and resonant linewidth determine the potential applications of the circuit. In this work we have fabricated Nb-based CPW resonators embedded with a DC SQUID incorporating Nb nanobridges as the weak links. We use two-tone spectroscopy to study the non-linear behaviour of the device at 15 mK up to a field of 2.48 mT. Under the application of a blue-detuned pump, the device shows a decrease in the resonant frequency which is used to estimate the Kerr factor. We further apply a red-detuned pump to go beyond the bifurcation threshold and observe the appearance of an additional idler mode with net gain. The gain of the device was maximized by further decreasing the pump frequency, showing a maximum amplification of 15 dB. Finally, we show agreement between the Kerr non-linear oscillator model and the measured transmission spectrum, and highlight further design modifications to improve the gain and bandwidth of such devices."

The listing abstract is the same.

## 3. Figures, tables, equations

Values read from embedded figure images (native resolution) or 400 dpi crops.

- Fig. 1 (p. 3): (a) optical image; (b) SEM of the SQUID, 200 nm bar; (c) measurement chain (3 × −20 dB, two 30 dB amplifiers; Lg/2 and LJ per arm); (d) S21 at Ppr = −105 dBm with circle fit: f0 = 5.6268 GHz, Qint = 7.4 × 10^4, Qext = 4.5 × 10^4 (so κint/2π ≈ 76 kHz, κext/2π ≈ 125 kHz).
- Eq. 1–5 (pp. 1, 3, 4): Kerr Hamiltonian, equation of motion, steady-state cubic, linearised matrix, signal/idler eigenfrequencies. Eq. 6 (p. 5): S21 from the matrix. Eqs. 7–11 (p. 8): appendix derivation.
- Fig. 2 (p. 4): (a) S21 vs pump power −80 to −65 dBm; pump line at 5.62685 ± 0.00001 GHz; dip from ≈ 5.62678 to ≈ 5.62663 GHz. (b) Δ/2π vs nc: 0 mT fit K = −2.14e-03 Hz (nc to 3.1e7, Δ to −101 kHz); 1.24 mT −2.28e-03 Hz; 2.48 mT −5.96e-03 Hz (nc to 1.8e7, Δ to −142 kHz). Low-nc points lie at 0 to +11 kHz.
- Text p. 5: lumped-element estimate K = −(e²p³)/(2ħC), p = 2LJ/(L+LJ), Ic = 330 µA [31], gives −2.13 mHz/photon. L and C values not given.
- Fig. 3 (p. 6): (a) S21 vs pump power −79 to −40 dBm, pump ≈ 5.62645 GHz, probe −115 dBm; jump near −58 ± 1 dBm; lower dip from 5.6260 to 5.6245 GHz. (b) Cut at −55 dBm: dip ≈ 5.62591 GHz, side peak ≈ 5.6269 GHz at ≈ −2 dB on a −5 dB baseline. (c) Spectrum-analyser map, pump −68 dBm; y axis fs 5.626569–5.626575 GHz; x tick labels all "5.62657"; the signal and idler lines cross on the pump line at fs = 5.626573 ± 0.0000002 GHz. Text p. 5 gives the pump frequency of this experiment as 5.62645 GHz.
- Fig. 4 (p. 7): (a) S21 vs pump frequency (6 kHz steps), jump at pump ≈ 5.62586 GHz; (b) cut at maximum gain: peak 10.0 ± 0.5 dB, baseline −5.0 ± 0.5 dB, −3 dB width ≈ 316 ± 30 kHz, signal dip ≈ 5.62545 GHz reaching −15 to −20 dB; (c) model map for ω0/2π = 5.62675 GHz, κint = 38 kHz, κext = 120 kHz, Pp = −60 dBm, K = −2.14 mHz/photon, offset −5 dB; the model signal dip fades near the jump.

## 4. Methods

- Sample: one quarter-wave CPW resonator (of six on the chip) terminated by a DC nanoSQUID with two Nb nanobridges; 150 nm Nb on Si; EBL + RIE, then Ne FIB (p. 2). Sample lists: abstract "CPW resonators embedded with a DC SQUID"; Sec. 2 "one of these resonators"; Sec. 4 "a Nb nanobridge DC SQUID embedded in a CPW resonator". All data are from that one resonator.
- Instruments: Bluefors LD fridge, 15 mK, 2 T magnet; R&S VNA; Keysight generator; Windfreak synthesiser and spectrum analyser for Fig. 3(c); 60 dB input attenuation, 60 dB output gain (pp. 2–5).
- Procedures: circle fit [32]; two-tone blue-detuned sweep (Ppr −125 dBm, pump "50 kHz away"); iterative fit of Eqs. 3 and 5 with initial nc = Q²Pp/(πħf0²Qext) [33]; red-detuned power sweep; spectrum-analyser mixing; pump-frequency sweep.
- Statistics: none; no uncertainty on any value.
- Not stated: cable and component losses and how on-chip power was calibrated; Z0, resonator length, L, C, loop inductance; probe power for Fig. 4; field history (field cooled or applied cold); field at which the red-detuned and gain data were taken; VNA IF bandwidth and averaging; pump-off reference trace for gain; noise and saturation measurements.

## 5. Supplementary material

None supplied and none referred to. The appendix is in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Resonance decreases under blue-detuned pump, used to estimate K | Abstract | 1 |
| H2 | Non-linear response studied up to 2.48 mT | Abstract, Sec. 1, Sec. 4 | 2 |
| H3 | Idler mode with net gain beyond bifurcation | Abstract | 2 |
| H4 | Maximum amplification 15 dB | Abstract, Sec. 4 | 2 |
| H5 | Operates as a four-wave-mixing parametric amplifier | Sec. 4 | 2 |
| H6 | Agreement between Kerr model and measured spectrum | Abstract | 2 |
| H7 | Amplification from a Kerr oscillator based on Ne FIB nanobridges | Title | 2 |

## 8. Open questions

- Q-1 How was on-chip power calibrated, and what uncertainty does it put on nc and K? (p. 4)
- Q-2 Which L and C give −2.13 mHz from the printed formula? (p. 5)
- Q-3 Why is the Fig. 3(c) pump line at 5.626573 GHz when the text says 5.62645 GHz? (pp. 5, 6)
- Q-4 Why is κint at −105 dBm (76 kHz) twice the value used at −125 dBm (38 kHz)? (pp. 3, 7)
- Q-5 Can a Josephson nonlinearity of this size carry the frequency shifts and photon numbers reached at the gain point? (pp. 5–7)
- Q-6 What is the probe power and applied field in Fig. 4? (p. 7)
- Q-7 Does the model reproduce the depth of the signal dip and the gain bandwidth of Fig. 4(b)? (p. 7)
- Q-8 Is the ∼50 nm bridge short compared with the coherence length? (p. 2)
- Q-9 Is f0 versus field measured? (p. 4)
- Q-10 Should nc's initial formula have h rather than ħ? (p. 5)
- Q-11 "applied magnetic field at 15 mT" (p. 2): should it be 15 mK?

No text addressed to a reviewer or an AI system was found.
