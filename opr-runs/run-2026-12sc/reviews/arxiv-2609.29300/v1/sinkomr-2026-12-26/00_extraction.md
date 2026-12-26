# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A low-temperature entropy source for on-chip true random number generation: universal robustness beyond device quality
- **Authors (as printed):** Y. Q. Chai, M. Y. Wang, X. N. Feng, L. F. Wei
- **Venue:** arXiv preprint, quant-ph (cross-list physics.app-ph). Paper dated September 25, 2026; v1 submitted 24 September 2026. Licence: arXiv non-exclusive distribution 1.0.
- **Identifier:** arXiv:2609.29300v1. Publicly available: yes.
- **Notices:** the abstract page https://arxiv.org/abs/2609.29300v1 shows one version, no withdrawal or correction notice, no journal reference and no ancillary files.

## 2. Abstract (verbatim, line breaks removed)

"True random number generation is a critical capability for fault-tolerant quantum computing at millikelvin temperatures. Yet existing Josephson-junction-based TRNGs all rest on a widely accepted but untested assumption: that reliable entropy extraction requires precisely controlled device parameters. Here we show that this assumption does not always hold. We demonstrate a counterintuitive finding: a single current-biased Josephson junction, regardless of its parameter quality, can serve as a cryptographic-grade true random number generator. To establish the universality of this conclusion, we deliberately selected the most extremely deviated devices from fabrication, with critical currents three orders of magnitude away from theoretical predictions and IcR products an order of magnitude above conventional values, as the ultimate stress test. Even under these extreme conditions, the raw Shannon entropy reaches 0.9981 bit (99.8% of the theoretical maximum), with a min-entropy of 0.9271 bit. Using a square-wave pulsed-bias scheme, we tune the switching probability to P ≈ 0.5. After SHA-256 post-processing, the bitstreams pass all 15 NIST SP 800-22 tests under a conservative m = 3 criterion that is more demanding than the standard recommendation, and this certification holds across the entire 100-700 mK operating window of a dilution refrigerator."

## 3. Figures, tables, equations

- **Fig. 1(a), p. 2:** I–V curve. Ic = 0.672 mA, R = 91.5 Ω as printed. Voltage after switching ≈ 63 ± 3 mV at I ≈ 0.69 mA. Return branch has several steps (near 0.45 and 0.28 mA); |V| < about 6 mV below about 0.45 mA. Caption: "significant underdamped hysteresis".
- **Fig. 1(b), p. 2:** histogram of switching current, 10,000 sweeps. Peak ≈ 0.643 ± 0.005 mA, full width at half maximum ≈ 0.035 ± 0.005 mA, tail to ≈ 0.45 mA, isolated spike at ≈ 0.532 mA. Temperature not stated. No theory curve.
- **Fig. 2, p. 3:** schematic of pulse scheme; voltage state labelled IcR.
- **Fig. 3(a), p. 3:** P against pulse amplitude, 100 mK, 1 kHz. P ≈ 0.03 at 0.34 mA, ≈ 0.33 at 0.35 mA, ≈ 0.97 at 0.36 mA (reading ± 0.02 in P).
- **Fig. 3(b), p. 3:** 50 ms trace. Current pulses of amplitude ≈ 0.68 ± 0.02 mA; voltage pulses ≈ 57.5 ± 1 mV. Caption says "at optimal pulse amplitude".
- **Fig. 4(a,b), p. 3:** S-curves at 100–700 mK, 0.5 and 1 kHz; tp = 0.5 ms (caption). Transitions span about 0.01–0.02 mA; gaps and jumps in several curves (500 mK, 1 kHz jumps from P ≈ 0.62 to ≈ 0.95 near 0.32 mA).
- **Table I, p. 3:** optimal Ipulse (mA) and P. 100 mK: 0.3520/0.4910 (0.5 kHz), 0.3512/0.5033 (1 kHz). 700 mK: 0.2776/0.5017, 0.2760/0.5063. 500 mK 1 kHz: 0.3152/0.4980.
- **Fig. 5, p. 4:** first 100 raw bits, 100 mK, 1 kHz.
- **Table II, p. 5:** raw and extracted statistics, 14 conditions. P(1) from 0.4053 to 0.7153; ρ(1) from −0.0272 to 0.3195; N from 3,603,706 to 7,199,860. 100 mK 0.5 kHz P(1) = 0.4053; 500 mK 1 kHz P(1) = 0.7153, H = 0.8618, Hmin = 0.4834.
- **Table III, p. 5:** seven 1 kHz conditions, 3,599,872 bits each, "All Pass". No P-values.
- **Table IV, p. 6:** comparison of schemes; this work "∼1 kbit/s".
- **Eqs. (1)–(3), p. 6:** RCSJ equation; thermal rate (ωp/2π) at exp(−ΔU/kBT); quantum rate (ωp/2π) aq exp(−ΔU/ħωp).
- **Eqs. (4)–(6), p. 7:** Shannon entropy and min-entropy of single-bit probability; lag-1 autocorrelation.
- **Fig. 6, p. 6:** fabrication schematic. **Fig. 7, p. 7:** measurement circuit (RL 1 kΩ–1 MΩ; room-temperature instruments). **Fig. 8, p. 8:** schematic of a system with FPGA and host computer.

## 4. Methods as stated

- **Samples:** Al/AlOx/Al junctions on sapphire, Dolan double-angle evaporation; area "approximately 1 µm2"; 1 Pa O2, 30 min (p. 6). Sample lists: abstract "the most extremely deviated devices from fabrication" (plural); intro "Junctions spanning substantial variations in critical current, parasitic capacitance, and resistance" (p. 1–2); results "the devices with the most pronounced fabrication-induced deviations" (p. 2); Fig. 1, III: "A deliberately flawed junction" (p. 5). Data are shown for one junction (R = 91.5 Ω, Ic = 0.672 mA).
- **Instruments:** dilution refrigerator, 100–700 mK; bias through series resistor; room-temperature amplifier; oscilloscope (p. 7).
- **Sweeps:** 0.168 A/s triangular, threshold 50 mV, 10,000 repeats.
- **Pulses:** tp = 0.5 ms, 50 % duty, at "1 kHz" and "0.5 kHz"; coarse then 0.1 µA fine scan.
- **Data:** 2 h raw bits per condition; SHA-256 on 512-bit blocks to 256 bits; NIST SP 800-22 with α = 0.01, m = 3 sequences of 10^6 bits.
- **Not stated:** capacitance; how pulse current is set and calibrated; RL value used; line filtering; temperature of Fig. 1; number of junctions measured; individual NIST P-values; NIST software version; raw data for the 0.5 kHz tests; time between calibration and acquisition; duty cycle at 0.5 kHz consistent with tp = 0.5 ms; how τc ≈ 0.4 ms was estimated.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. (Abstract) Single junction "regardless of its parameter quality" is a cryptographic-grade TRNG. Tier 3.
2. (Abstract) Ic three orders from prediction; IcR an order above conventional. Tier 2.
3. (Abstract) Raw H = 0.9981, Hmin = 0.9271. Tier 2.
4. (Abstract) Pulsed bias tunes P ≈ 0.5. Tier 1.
5. (Abstract) Hashed output passes all 15 NIST tests. Tier 2.
6. (Abstract) The m = 3 criterion is more demanding than standard. Tier 2.
7. (Abstract) Certification across 100–700 mK. Tier 2.
8. (p. 1–2, III) Entropy source is phase escape. Tier 2.
9. (p. 1–2) Junctions spanning parameter variations perform comparably. Tier 3.
10. (p. 5) Entropy quality saturated; optimized junction cannot do better. Tier 3.
11. (p. 5) Screening, trimming and tight process control unnecessary. Tier 3.

## 8. Open questions

- Q-1 (p. 2): Is 0.672 mA / 3.09 µA three orders of magnitude?
- Q-2 (p. 2): Can an Al junction have IcR = 61 mV, and is 61.25 mV equal to 0.672 mA × 91.5 Ω?
- Q-3 (p. 3): Why are the current pulses in Fig. 3(b) ≈ 0.68 mA when the quoted optimum is 0.3512 mA?
- Q-4 (p. 2–3): How does 0.35 mA × 91.5 Ω exceed the 50 mV threshold?
- Q-5 (p. 2–3): How can a 0.5 ms pulse at 0.35 mA switch half the time when sweeps almost never switch below 0.45 mA?
- Q-6 (p. 3): Is the temperature shift of the optimum consistent with Kramers theory for the stated Ic?
- Q-7 (p. 2): Is the transition width 0.1 µA?
- Q-8 (p. 5): Why does P(1) differ between Table I and Table II?
- Q-9 (p. 5): What is the entropy per bit once ρ(1) is included?
- Q-10 (p. 4): What sets a 0.4 ms memory?
- Q-11 (p. 7): How is 0.5 kHz with tp = 0.5 ms a 50 % duty cycle?
- Q-12 (p. 5): Why does N at 0.5 kHz exceed 3.6 × 10^6 (2 h × 500 Hz)?
- Q-13 (p. 1–2): Where are the data for other junctions?
- Q-14 (p. 6): Is Eq. (3) the standard tunneling exponent?
- Q-15 (p. 9): Are references [5] and "Eq. (II A)" garbled?
