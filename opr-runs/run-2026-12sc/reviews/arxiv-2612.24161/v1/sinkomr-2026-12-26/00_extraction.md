# Phase 0: Extraction

## 1. Header
- Title: Cryogenic Amplification, Sensing, and Frequency Mixing Using a Shunted Superconducting Heater Nanocryotron
- Authors (as printed): Roald Jacobus Hendrik van der Kolk, Mischa Mikhailov, Jasper van der Boom, Behnoosh Babaghorbani, Hui Wang, Bruno Lopez-Rodriguez, Thomas Scholte, Thomas Deschamps, Val Zwiller, Mazhar N. Ali, Iman Esmaeil Zadeh
- Server: arXiv:2612.24161v1, submitted 15 December 2026; publicly available; 9 pages, 4 figures (figure 1-4).
- Notices: none found on the arXiv abstract page (opened in this run). No ancillary files; the arXiv source is the PDF only.

## 2. Abstract (verbatim from the PDF)
"Superconducting circuits offer a promising platform for high speed, low power cryogenic signal processing and computation. This study demonstrates a Josephson junction-free superconducting device architecture based on a thermally coupled, resistively shunted nanowire that enables multifunctional cryogenic signal processing. The architecture in this work can be harnessed for amplification, mixing, and sensitive readout of weak signals. We experimentally demonstrate current gain up to 18.4×, tuneable voltage controlled oscillatory (VCO) regimes with gain (K) of 19.93 MHz/μA with integral non-linearity (INL) of 0.45%, and detection of weak signals down to 1.8 microvolt RMS with 92 nV/√Hz voltage noise or 0.12 nanoampere RMS with 0.63 pA/√Hz current noise. The interaction between Joule heated switching dynamics and the shunt resistor gives rise to stable, voltage-controlled oscillations. In addition, the same device operates as a signal mixer enabling frequency multiplication, illustrating its versatility as a unified platform. By avoiding Josephson junctions the architecture relaxes fabrication constraints while achieving all demonstrated functionality at 3K, providing a compact and tolerant platform for integrated cryogenic electronics."

## 3. Figures, tables, equations
- Fig. 1 (p. 2): (a) switching cartoon; (b) false-colour SEM, scale bars 5 µm and 300 nm; (c) stack Ti / SiO2 / NbTiN. No wire or heater dimensions are printed.
- Fig. 2 (p. 3): (a) amplifier setup. (b) measured traces. Left: heater pulse ≈3.2 ± 0.2 µA from ≈0 to ≈22 ns; output rises at ≈72 ns, peak ≈24.5 ± 0.5 µA, baseline ≈ −0.6 µA. Right: heater pulse ≈3.4 µA, ≈0-97 ns; two output pulses at ≈59 and ≈131 ns. (c) simulations: first two panels bias 50 µA, Ic 65 µA, pulses to 10 and 20 ns; third panel bias ≈63 µA, about 8 cycles of ≈3 ns.
- Fig. 3 (p. 5): (a) theoretical map, measured map (nanowire 15-33 µA, heater 7-13.6 µA), and frequency vs heater current; maximum ≈68 MHz on the 33 µA curve; low points at 33-45 MHz near heater 13.2-13.6 µA. (b) sensing setup; inset "Counts vs Time", ≈30 000-33 000 counts per bin over a time axis "0-5 µs". (c) FFT spectra, 9991-9995 Hz: 1.8 µV trace, peak ≈1.25e-3 at 9993 Hz, further peaks ≈7e-4 (≈9992.4 Hz) and ≈6e-4 (≈9994.35 Hz); 1.1 µV trace, value at 9993 Hz ≈5.0e-4, neighbouring noise peaks ≈4.5-4.9e-4; DC reference. Box: 92 nV/√Hz, 0.63 pA/√Hz, R = 14.6 kΩ, integration time 250 s.
- Fig. 4 (p. 6): (a) mixing setup with two shunt resistors. (b) reference sine, period ≈200 ns (maxima ≈178, 378, 578 ns), amplitude ≈60 µA; square wave, period ≈100 ns, low ≈25 ns of each period; measured current repeats every ≈200 ns. (c) FFT: peaks at 10, 30, 50, 70, 90 MHz (±2 MHz), measured heights ≈14.8, 8.6, 7.6, 3.4, 1.2; theory ≈14.8, 12.8, 9.1, 5.2, 3.1; labelled |fs−f□|, |fs+f□|, |fs−3f□|, |fs+3f□|, |fs−5f□|.
- Equations (p. 6, unnumbered): Vout(t) = Vin(t)·Vswitch(t); fout = |fs ± nodd·f□|.

## 4. Methods
- Sample: NbTiN 10 nm film (co-sputtered); Ti/Au 5/40 nm contacts; RIE (SF6/O2); 40 nm SiO2 (ICPCVD); 80 nm Ti heater; Ti/Au 5/160 nm (p. 3). Number of devices: not stated. Which device gave each figure: not stated.
- Amplifier: 58 dB (Single Quantum ATLAS driver); pulse generator Siglent SDG6052X; 50 Ω external shunt; LeCroy oscilloscope (p. 4).
- VCO/sensing: Swabian pulse counter; signal from SDG6052X attenuated −60 dB at room temperature plus DC bias (p. 5).
- Model: 0D two-temperature model after refs [10], [42]; parameters in "Supplementary code material"; thermal boundary conductance fitted (pp. 4-5).
- Temperature: "3 K" (abstract, p. 2, conclusion).
- Unstated: device dimensions; Tc, Ic, retrapping current, kinetic inductance; heater resistance; shunt value in Figs. 3 and 4; cable lengths; meaning of R = 14.6 kΩ; definition of current gain, K fit range, INL range; noise-density and FFT normalisation; drive frequencies of Fig. 4; calibration of the attenuated signal amplitude; thermometry.

## 5. Supplementary material
Not supplied, not on arXiv, no published version found. Referred to: Supplementary section 2 (18.4× pulse), 3 (single-photon detection), 4 (LNA1000 noise), 5 (K and INL), "Supplementary code Material" (model, parameters, Stekly adjustment).

## 6. Data and code availability
"available from the corresponding author upon reasonable request" (p. 7); code referred to as supplementary material, not supplied.

## 7. Headline claims
JJ-free architecture (abstract; tier 2); relaxed fabrication/tolerant platform (abstract, conclusion; 2); all functions at 3 K (abstract; 1); current gain 18.4× (abstract; 2); usable for amplification (abstract, conclusion; 2); stable voltage-controlled oscillations (abstract, conclusion; 2); K = 19.93 MHz/µA (abstract; 2); INL 0.45% (abstract; 2); detection to 1.8 µV / 0.12 nA (abstract; 2); noise densities (abstract; 2); mixer and frequency multiplication (abstract, conclusion; 2).

## 8. Open questions
- Q-1: Does 92 nV/√Hz divided by 14.6 kΩ give 0.63 pA/√Hz? (p. 5)
- Q-2: Is the noise density consistent with the signal-to-noise seen in Fig. 3c? (p. 5)
- Q-3: Do the frequencies of Fig. 4c follow from the periods in Fig. 4b? (p. 6)
- Q-4: The square wave in Fig. 4b is not 50 % duty; why only odd harmonics? (p. 6)
- Q-5: What current ratio do the shown traces give, against 18.4×? (pp. 3-4)
- Q-6: Is the counted rate a periodic oscillation? No time trace of it is shown. (p. 5)
- Q-7: Which range and curve give K and INL? (p. 5)
- Q-8: How is 2Δ at Tc = 10 K equal to 1.5 meV? (p. 6)
- Q-9: What is the time unit of the Fig. 3b inset? (p. 5)
- Q-10: The text says 1.1 µV "can be measured"; does Fig. 3c show it above noise? (p. 5)
- Q-11: The conflicts-of-interest paragraph names possible financial gain for two authors and then says "The authors have no conflicts to disclose"; which is meant? (p. 7)
- No text addressed to a reviewer or AI system was found.
