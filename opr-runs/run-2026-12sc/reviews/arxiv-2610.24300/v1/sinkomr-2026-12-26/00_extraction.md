# Phase 0: Extraction

## 1. Bibliographic header

- Title: Development of microwave multiplexed readout for athermal phonon TES-based detectors
- Authors as printed: Tran Tsan, Douglas A. Bennett, Daniel T. Becker, Rebecca Carney, Johnathon D. Gard, John A.B. Mates, Joel N. Ullom, Michael R. Williams, John C. Groh
- Venue: arXiv preprint (physics.ins-det), comment "submitted to the ASC 2026 Special Issue of the IEEE Transactions on Applied Superconductivity"
- Identifier and version: arXiv:2610.24300v1, submitted 16 October 2026; 5 pages, 5 figures
- Publicly available: yes. Landing page https://arxiv.org/abs/2610.24300v1: no correction, withdrawal or retraction notice seen.

## 2. Abstract (listing, verbatim)

Continued advancements in sub-eV calorimetric measurements are being enabled through the athermal phonon detection channel, with applications spanning a diverse array of fields, including low-mass dark matter searches, coherent elastic neutrino-nucleus scattering, and quantum information science. While Transition Edge Sensors (TESs) have achieved the lowest thresholds to date, they face significant scalability bottlenecks due to the inherent constraints of conventional SQUID readout architectures. To address this limitation, we present an update on R&D to develop practical, highly multiplexed, microwave readout for athermal phonon TESs, which can enable a dramatic increase in both sensor count and target mass, with a focus on sub-GeV dark matter searches as a target application. This work leverages advances from highly scaled mm-wave, x-ray, and gamma-ray TES systems, adapting them to the unique needs of low-threshold rare event measurements. We quantify the basic readout functionality and noise level in our dilution refrigerator testbed and demonstrate operation of a variety of TES devices with saturation powers significantly lower than mm-wave and x-ray devices. We demonstrate proof-of-concept multiplexed readout of background event pulses, bound the readout's contribution to the parasitic TES background load to <1 fW, and discuss a cryogenic inline RF filtering scheme. These results demonstrate practical solutions to several of the key challenges that must be solved before a next-generation athermal phonon detector at scale is realized.

The abstract in the PDF has the same wording (the listing adds a comma after "athermal phonon TESs").

## 3. Figures and tables

- Fig. 1 (p. 2): schematic and photographs. Separate µmux and TES boxes, twisted pair with micro-D connectors, on-chip 1-pole filter, "Optional Filter Here".
- Fig. 2 (p. 3): LTCC filter |S21|. Left, 10 mK, unshielded: passband about -2 dB at 2 GHz; stop-band (4-8 GHz) maxima reach about -21 to -25 dB (±2 dB) between 6.7 and 8 GHz. Right, 300 K, shielded and unshielded: about -22 dB at 2 GHz and -70 to -80 dB in 4-8 GHz. The filter model of the right panel is not stated.
- Fig. 3 (p. 3): left, Qi histograms at 10 and 100 mK, all entries above 1e5, range about 1.0e5 to 5.0e5. Right, input-current noise of five traces, white level about 30-37 pA/√Hz (±2), 0.5 Hz to about 3 kHz.
- Fig. 4 (p. 3): left, R_TES against bias power for six devices; normal resistance about 590-690 mΩ; transitions at about 10, 15, 45, 100 and 435 fW (±5); one curve (green) shows no transition down to about 1 fW. Right, one coincident pulse pair: ch 0 rises by about 3.8 µA with a flat top; ch 1 (offset) by about 8 µA above its baseline (±0.3); baseline fluctuations about ±0.5 µA.
- Fig. 5 (p. 4): left, ΔI_TES against added attenuation, in transition and normal; both fall to about -0.128 µA at 20 dB. Right, ΔP_TES against tone power (read, fW): -95 dBm 0.15 ± 0.69; -90: 0.25 ± 0.26; -85: 0.04 ± 0.24; -80: 0.18 ± 0.41; -75: 0.20 ± 0.55 (reading ±0.05). The confidence level of the bars is not stated.
- No tables and no numbered equations. One inline relation: dI/dP = -1/(I(R - Rp - Rsh)) (p. 4).

## 4. Methods

Stated: µmux chips from the Simons Observatory design (p. 2); RFSoC readout with external LO (Keysight PNA-X), flux ramp from a Keysight 33509B; 40 dB input attenuation, about 40 dB output gain; about -75 dBm probe tone; Rsh = 5 mΩ; twisted pair about 10 cm (p. 4); mixing chamber about 10 mK; flux ramp 2Φ0 amplitude, one oscillation discarded, 7.1 kHz; TES biased at R = 0.1 RN for the loading test; MiniCircuits RCDAT-8000-60 attenuator, 0-20 dB.

Sample lists:
- Sec. II: "a collection of tungsten “bare” TESs and quasiparticle-trap-assisted electrothermal-feedback TESs (QETs)", Tc about 48 mK, anticipated Psat about 10-800 fW; "we wired up six detector channels, including two QET channels on the same detector chip"; two 1 cm x 1 cm chips.
- Sec. II: "Two multiplexer chips were used": about 4.8-5 GHz for Sec. III, about 4.5-4.7 GHz for Sec. IV.
- Sec. IV: "six TES devices tested"; "all devices but one exhibit clear superconducting transitions".
- Sec. V: "a single multiplexer chip with resonators spanning a 150 MHz band to read out only 6 TESs".
- Abstract: "a variety of TES devices".

Unstated: which curve in Fig. 4 is which device; bias point, current and resistance of the pulse data and of the loading test; number of resonators and channels in Fig. 3; noise averaging time; length of the data streams behind Fig. 5; meaning of the error bars; treatment of pulses in the baseline estimate; the design saturation powers; data behind the antenna and pulse-tube tests, the 4 mΩ filter resistance and the LFCN-2850D+ rejection.

## 5. Supplementary material

None supplied and none referred to. The listing shows no ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Basic readout functionality and noise level quantified (abstract; Sec. III) - tier 1.
2. 34 pA/√Hz median white noise (Sec. III) - tier 1.
3. Operation of a variety of TESs with low saturation power (abstract; Sec. IV) - tier 2.
4. Proof-of-concept multiplexed readout of background pulses (abstract; Sec. IV) - tier 2.
5. Readout contribution to parasitic load below 1 fW (abstract; Sec. IV) - tier 2.
6. Basic compatibility with ≳fW Psat TESs (Sec. V) - tier 2.
7. Direct scaling to ≳1000 TESs per coaxial cable (Sec. V) - tier 2.
8. Practical solutions to several key challenges (abstract) - tier 2.

## 8. Open questions

- Q-1 Which confidence level does "<1 fW" correspond to, and on how many channels was it measured? (pp. 1, 4)
- Q-2 Do the ΔI amplitudes in Fig. 4 right fit within the bias current of a device biased at tens of fW? (p. 3)
- Q-3 Why do the two panels of Fig. 2 differ by tens of dB in passband and stop band? (p. 3)
- Q-4 The caption gives stop-band rejection ≳30 dB; do the plotted data meet it? (p. 3)
- Q-5 TES resistance is O(0.1) Ω in Sec. II and O(1) Ω in Sec. III; which is meant? (pp. 2-3)
- Q-6 Chip band: 200 MHz in Sec. II, 150 MHz in Sec. V? (pp. 2, 4)
- Q-7 Is 1000 channels compatible with the 3-10 times wider resonators proposed for higher sampling rate? (p. 4)
- Q-8 Against which noise is the 15% NEP increase computed, and at which frequency? (p. 4)
- Q-9 What is the sign convention of ΔP relative to the stated dI/dP? (p. 4)
- Q-10 What data support the 7 kHz noise minimum, the 100 Hz event rate, the background load and the vibration/EMI attribution? (pp. 3-4)
- Q-11 Spelling: "Johnathon"/"Jonathan" Gard; "noies"; "responsitivity". (pp. 1, 4)

No text addressed to a reviewer or an AI system was found. The acknowledgments state that AI tools were used for proofreading, editing and software execution.
