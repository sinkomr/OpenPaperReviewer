# Phase 0: Extraction

Page numbers are the PDF page numbers of the 43-page file (main text pp. 1–28, references pp. 29–33, Supporting Information pp. 34–43). Values read off plots were read from panels cropped and enlarged at 300–400 dpi; the reading uncertainty is given where a value is read.

## 1. Bibliographic header

- **Title:** A Solution-Processed Ti/Pt/NiOx/Ag RRAM Device with Multiple Forming-Free Non-Volatile Intermediate States
- **Authors as printed:** Abhrajit Roy, Chopali Chanchal Sahu, Rudraksh Sangore, Raman Hissariya, Poulomi Chakrabarty, Harsh Roniyar, Merlyne De Souza, Debanjan Bhowmik
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (cross-list physics.app-ph); no journal reference given
- **Identifier:** arXiv:2610.14322v1, submitted 9 Oct 2026; DOI 10.48550/arXiv.2610.14322
- **Version reviewed:** v1 (the only version). Publicly available.
- **Landing page (opened 2026-12-19):** no correction, expression of concern, retraction or withdrawal notice. No ancillary files listed. The abstract's comment line says "43 pages including main article and supporting information, 6 figures and 3 tables in main article, 4 figures and 4 tables in supporting information".

## 2. Abstract (verbatim)

> Artificial neural networks (ANN) implemented on crossbar arrays of non-volatile synaptic devices are known to consume much less energy compared to that implemented on conventional computing units. Solution-processed resistive random-access memory (RRAM) devices based on transition-metal oxides are suitable as such synaptic devices because of their cheap and easy fabrication method, stability, and suitable memristive properties. Here, in NiO-based RRAM devices with Ti/Pt as the bottom electrode and Ag as the top electrode (NiO layer deposited through solution processing), we experimentally report forming-free binary switching between a high resistance state (HRS) and a low resistance state (LRS) as well as forming-free pulse-driven modulation (long-term potentiation (LTP), long-term depression (LTD)) through 30 intermediate synaptic states between HRS and LRS (~ 5-bit synaptic weight resolution). Many of these states are measured to be stable at least up to 10^3 seconds confirming their non-volatility and their utility in storage of synaptic weights for ANN crossbar arrays. On the contrary, most prior experimental reports (including reports both on solution-processing-based and sputtering-based RRAM devices) require forming to exhibit non-volatility. Avoiding forming reduces variability, eliminates the need for high voltage pulses, and makes the crossbar array design simpler. Further, we confirm the presence of oxygen vacancies in our materials stack using X-ray photo-electron spectroscopy (XPS). Finally, we show successful data classification on MNIST and CIFAR-10 data sets using a multi-layer perceptron (MLP) model and a convolution neural network (CNN) model respectively, where the synaptic weight updates of these ANN models are calibrated against the experimentally measured LTP-LTD characteristics of the NiO RRAM devices.

The arXiv listing abstract is identical in wording (checked against the listing text).

## 3. Figures, tables and equations

**Table 1 (p. 4–6): literature comparison of I–V characteristics** (HRS, LRS, set, reset, minimum retention, forming required?). "This work" row: HRS ≈ 2.5 mS, LRS 70 mS, set ≈ 0.5 V, reset ≈ −0.5 V, retention 10^4 s, "Forming free". Rows as printed that look inconsistent: Kanan et al. [16] listed "ITO/ NiO (23 nm)/ Ag" (Table 2 and ST1/ST2 give ITO/NiO (70 nm)/Al (120 nm) for Kannan; 23 nm and Ag are the Park et al. [20] stack); Ahn et al. [19] "HRS ∼60 mS, LRS ∼40 mS"; Ma et al. [10] "HRS ∼50 mS, LRS ∼10 nS" (the HRS and LRS columns look interchanged in both); the same Table 1 caption is printed twice.

**Table 2 (p. 7–8): literature comparison of intermediate states.** "This work": forming free, "±0.3 V pulses of 200 ns duration each", 30 states, conductance range "≈ 3 mS to 30 mS", "Non-volatile (retention: 10^3 s or more)". Prior work: 3–4 non-volatile states after forming, set by varying reset voltage or compliance current; volatile 25–100 states before forming. Mondal et al. is cited as [12] here but as [8] in ST3.

**Figure 1 (p. 11): thin-film characterization (film before Ag deposition).**
- (b) XRD, 2θ 10–64°. Labelled peaks: Ni(OH)2 (100), NiO (111), Pt (111), NiO (200), NiO (220). Text (p. 13) gives NiO reflections at "2θ = 37.23°, 43.28°, and 62.84°" and Ni(OH)2 (100) at "≈ 33.1°". Read off the plot (axis ticks 10° apart, ±0.3°): Ni(OH)2 (100) ≈ 33.0°; NiO (111) ≈ 35.5°; Pt (111) clipped, spanning ≈ 38.7–40.5°; NiO (200) ≈ 44.5°; NiO (220) ≈ 61.6°, a narrow, strong line cut off at the top of the frame.
- (c) XRR, measured vs calculated, plotted to 2θ = 8° (methods p. 36 say 0.3–5.0°). Fit: NiOx ≈ 17 nm, density 5.14 g/cm3, roughness ≈ 0.1 nm (p. 13).
- (d) XPS survey (Ni 2p, O 1s, C 1s).
- (e) Ni 2p fit: text p. 14 gives Ni2+ 2p3/2 ≈ 853.8 eV, Ni3+ ≈ 855.5 eV, Ni(OH)2 ≈ 856.7 eV, satellites ≈ 860.6 and 863.8 eV.
- (f) O 1s fit: ≈ 529.1 eV (lattice O, Ni2+), ≈ 529.5 eV (Ni3+), ≈ 530.5 eV (Vo), ≈ 531.1 eV (Ni(OH)2), ≈ 532.2 eV (O–C=O).

**Table 3 (p. 14): O 1s peak areas.** Ni2+ 24.71 %, Ni3+ 37.40 %, Vo 8.02 %, O–C=O 8.23 %. These four sum to 78.36 %; the Ni(OH)2 component drawn in Fig. 1f is not listed (implied remainder ≈ 21.6 %). Text: Vo/Ni2+ = 0.325, Vo/Ni3+ = 0.215 (recomputed: 0.3246, 0.2144).

**Figure 2 (p. 16): binary switching, device with 50 µm Ag top electrode.**
- (b) I–V, cycles 1, 16, 30, 47, 63, 87, 105, 137, 151, 200; ±1 V sweep; no compliance plateau visible, LRS current at +1 V ≈ 3×10^-2 to 4.5×10^-2 A (read from log axis, ±20 %); set transitions at ≈ 0.45–0.8 V among the plotted cycles; HRS current at 0.5 V ≈ 10^-3 A.
- (c) Set/reset voltage histograms, 1000 cycles. Reset: σ = 0.0747, μ = −0.4926 V, σ/μ = 0.1517. Set: σ = 0.0981, μ = 0.4398 V, σ/μ = 0.223. Bin width 0.1 V.
- (d) HRS conductance at 0.2 V, 1000 cycles: μ = 0.00257 S, σ = 8.8765×10^-4 S, σ/μ = 0.3453. Histogram range ≈ 0.001–0.006 S.
- (e) LRS conductance at 0.2 V, 1000 cycles: μ = 0.0669 S, σ = 0.01248 S, σ/μ = 0.1865. Text p. 17 says LRS "≈ 0.07 S … (≈ 23 times higher than mean HRS)"; recomputed 0.0669/0.00257 = 26.
- (f) Retention at 0.2 V read, 0–10^4 s: Gmax (LRS) ≈ 0.09 S, Gmin (HRS) ≈ 0.007–0.008 S (log axis, ±15 %); ratio ≈ 10–12. Text p. 18: "Gmax/Gmin ≈ 10X". The HRS value is above the entire HRS histogram of panel (d). The caption's panel label sequence goes (f) then (h); the text calls the last panel (g).
- (g) 15 devices: Gmax μ = 0.03267 S, σ = 0.01909 S, σ/μ = 0.58452; Gmin μ = 0.00172 S, σ = 8.54677×10^-4 S, σ/μ = 0.496.

**Figure 3 (p. 19): conduction analysis.** (a, b) log I–log V with regime slopes: I ≈ 1.06 (set) / 1; II ≈ 1.2; III ≈ 3 (set) / 2.8 (reset); IV ≈ 1. Regime III sits on the abrupt current jump of the set and reset events (log V ≈ −0.3 to −0.1). (c) ln I vs V^1/2 for regime II, V^1/2 ≈ 0.35–0.62 (V ≈ 0.12–0.38 V), ln I from ≈ −9.1 to −7.4; line slope ≈ 6.3 V^-1/2 (±0.5). (d, e) slopes vs cycle number for 9–10 cycles up to cycle 200; regime III slope ranges from ≈ 1.9 to 4.0 (set) and ≈ 2.3 to 3.3 (reset).

**Figure 4 (p. 21): pulse-driven LTP/LTD, "the same device in Figure 2(a)" (p. 21).**
- (a) 30 pulses +0.3 V, 200 ns, then 30 pulses −0.3 V, 200 ns, 8 cycles. Mean G: pulse 1 ≈ 3 mS (min ≈ 1.1 mS, max ≈ 4.5 mS), pulse 5 ≈ 14 mS, pulse 10 ≈ 20 mS, pulse 30 ≈ 27 mS (all ±15 %, log axis). Over pulses 10–30 the mean rises ≈ 0.35 mS per pulse while the min–max band at a given pulse is ≈ ±20 % (≈ 8 mS wide at 20 mS). LTD: pulse 31 ≈ 19 mS, pulse 32 ≈ 8 mS, then a slow fall to ≈ 2.3 mS at pulse 60. Inset: eight individual cycles, G between ≈ 2 mS and ≈ 30 mS.
- (b) Cycle 8 normalized, fits: Ap = 0.3499, αp = 3.3725, Ad = 0.1413, αd = 5.6910. LTD drops from 1.0 to ≈ 0.3 in one pulse, then to ≈ 0.05.
- (c) Heat map of 8 cycles; peak conductance at pulse 30 differs between cycles (colour scale 0.0011–0.0317 S).
- (d) Retention of 15 states "selected from 30", 0–1000 s, 3D plot with perspective; drift cannot be read from it. Conductance axis 0.001–0.1 S.

**Equations (1) and (2) (p. 22):** NeuroSim exponential LTP/LTD fit forms with Ap, Ad, pmax = 30; Ap, Ad mapped to αp, αd through a table in NeuroSim [31, 32].

**Figure 5 (p. 24):** MLP (two hidden layers) and CNN (four conv blocks) schematics.

**Figure 6 (p. 26): on-chip-inference accuracy heat maps vs αp (0.05–3.95, step 0.3) and bits (2–5).**
- (a) MNIST: 5-bit: 98.3 % (αp = 0.05) … 93.6 % (αp = 3.35); 4-bit: 96.5 % … 89.1 % (3.35); 3-bit 76.4 % (3.35); 2-bit 10.3 % (3.35).
- (b) CIFAR-10: 5-bit: 90.1 % (0.05) … 83.1 % (3.35); 4-bit: 85.6 % … 67.9 % (3.35); 3-bit 33.3 %.
- Text p. 25–27: training accuracy MLP 99.16 % (60,000 samples), CNN 92.23 % (50,000 samples); test sets of 10,000 samples; software test accuracy before mapping is not stated.

**Supporting Information:** Fig. S1, S2 (process schematics, p. 35–36); Table ST1 (electrodes, p. 37), ST2 (solution processing, p. 38–39), ST3 (sputtered NiO, p. 40–41); Fig. S3 (3D I–V plot, cycles 1, 51, … 401, p. 41); Fig. S4 and Table ST4 (LTP/LTD for other pulse conditions, p. 41–42). Table ST4: ±0.3 V, 500 ns: Ap 0.2771, αp 3.9305, Ad 0.1990, αd 4.7812; ±0.4 V, 500 ns: Ap 0.3683, αp 3.2548, Ad 0.3098, αd 3.6583. Fig. S4a also plots a ±0.2 V, 200 ns condition that is not in Table ST4 (the legend of S4b lists only the two 500 ns conditions). Text p. 38 says "In Fig. 3 of the main text, we have reported the LTP-LTD characteristics" (it is Fig. 4).

## 4. Methods (as stated)

- **Substrate and bottom electrode (p. 9):** Si, thermal SiO2 200 nm; Ti 20 nm / Pt 80 nm, high-vacuum DC sputtering (AJA Orion, p. 35).
- **NiOx precursor (p. 9):** 290.8 mg Ni(NO3)2·6H2O in 5 mL deionized water, 85 °C, 1 h; 100 µL NH4OH dropwise; stirred 20 h at room temperature; Ni(OH)2 precipitate washed by centrifugation to a green gel.
- **Film (p. 9–10):** oxygen-plasma treatment, spin coating (2500 rpm per ST2), 10 min bake at 120 °C in air, cycle repeated five times; anneal 350 °C, 60 min, air. Thickness ≈ 17 nm by XRR.
- **Top electrode (p. 10, 35):** Ag 100 nm, 50 µm diameter circles, photolithography lift-off (MicroWriter ML3, S1813) and DC sputtering.
- **Film characterization (p. 10, 36):** Rigaku SmartLab HRXRD (continuous scan 2°/min, step 0.02°; XRR 0.3–5.0°, 0.05°/min, step 0.005°); XRR fitted with GlobalFit [38]; XPS PHI 5000 VersaProbe II, monochromatic Al Kα, 100 µm beam, 25 W, 15 kV, pass energy 58.7 eV, resolution 0.125 eV, "on the same thin film" before Ag deposition.
- **Electrical (p. 12, 36–37):** Keysight B1500A with WGFMU; room temperature, ambient, probe station; DC sweeps with top electrode biased and bottom grounded, "varied slowly"; read voltage 0.2 V in Fig. 2d–f; pulses by WGFMU.
- **Sample sizes:** DC cycling: one device, 1000 cycles (Fig. 2c–e; Fig. 3 analysis uses ≈ 10 cycles up to cycle 200; Fig. S3 shows cycles up to 401); device-to-device: 15 devices (Fig. 2g); LTP–LTD: one device ("the same device in Figure 2(a)"), 8 cycles; retention of intermediate states: 15 of 30 states, one device; XRD/XRR/XPS: one film.
- **Simulation (p. 12, 23–27):** Keras MLP and CNN trained at 32-bit float on a GPU; αp from NeuroSim fit; weights mapped to limited fixed-point precision (2–5 bits) with LTP non-linearity αp; inference accuracy on the test sets. LTD not used for the simulation.

**Left unstated:** compliance current (if any) for DC sweeps; sweep rate and step; the order in which the DC cycling, LTP–LTD and retention measurements were done on the device; whether any virgin (never-biased) device was measured and what its first sweep shows; read voltage, read timing and read delay for the pulse measurements (Fig. 4) and for the retention data in Fig. 4d; how each of the 30 states in Fig. 4 was programmed for retention (fresh sequence per state or a single sequence); series resistance of the bottom-electrode contact and probe; how Fig. 2g devices were measured (cycle count, read voltage, selection); XRD/XPS energy calibration and charge-referencing (C 1s reference), peak-fit constraints (FWHM, line shape, background), uncertainty on peak areas; XRD radiation and calibration; film thickness uniformity across devices; film resistivity; temperature dependence; how weights, including negative weights, are mapped onto conductances and the on/off ratio used in the NeuroSim mapping; software baseline test accuracy; number of simulation runs per heat-map cell; whether device-to-device or cycle-to-cycle variation, read noise or retention drift enter the simulation; random seeds; code and data location.

## 5. Supplementary material

Supplied: the Supporting Information (pp. 34–43), appended to the arXiv PDF. Items the main text refers to: Fig. S1–S4 and Tables ST1–ST4, all present; the C 1s scan "discussed in Section S3 of Supporting Information" (p. 14) is **not** in the Supporting Information (Section S3 is about pulse magnitude and duration and has no C 1s data). No ancillary files and no published version exist.

## 6. Data and code availability

No data-availability or code-availability statement is given; the Acknowledgment section lists only funding.

## 7. Headline claims

1. Forming-free binary (HRS/LRS) non-volatile bipolar switching in solution-processed Ti/Pt/NiOx/Ag devices (abstract; p. 3, 28). Tier 2.
2. Forming-free pulse-driven LTP/LTD through 30 intermediate states, "~5-bit synaptic weight resolution" (abstract; p. 4, 28). Tier 2.
3. Many of these states are stable for at least 10^3 s, "confirming their non-volatility" (abstract; p. 23). Tier 2.
4. Low cycle-to-cycle and device-to-device variation in binary switching (p. 3–4, 17–18, 28). Tier 2.
5. "Most prior experimental reports … require forming to exhibit non-volatility", and this is one of few forming-free reports (abstract; p. 3, 6, 28; Tables 1–2). Tier 2.
6. "Avoiding forming reduces variability, eliminates the need for high voltage pulses, and makes the crossbar array design simpler" (abstract). Tier 2.
7. XPS confirms oxygen vacancies, and "filaments of oxygen vacancies do contribute to this memristive behaviour" (abstract; p. 4, 15). Tier 2.
8. Conduction regimes identified as Ohmic, Schottky emission and T-SCLC (p. 4, 19–20). Tier 1.
9. Successful MNIST and CIFAR-10 classification with synaptic weights calibrated to the measured LTP characteristic; "a 4-bit device is sufficient" for MNIST and "at least a 5-bit device" gives above 80 % on CIFAR-10 (abstract; p. 27). Tier 2.
10. Identical-pulse programming and "0.5 V … suitable for low voltage and low energy operation" simplify peripheral circuitry and power (p. 6, 17, 28). Tier 2.

## 8. Open questions

- Q-1 (p. 21): Fig. 4 is "the same device in Figure 2(a)", (Fig. 2a is only the schematic) which is presumably the device cycled 1000 times by DC sweeps to ±1 V; was the LTP/LTD measured before any DC sweep, or after? If after, how does it show forming-free pulse operation?
- Q-2 (p. 16–17): Is the first I–V sweep (Fig. 2b "1th cycle") from a virgin device, and what compliance current and sweep rate were used? No compliance is mentioned and the LRS current reaches ≈ 40 mA.
- Q-3 (p. 4, 16): Table 1 and the text give HRS ≈ 2.5 mS (≈ 400 Ω) and LRS ≈ 70 mS (≈ 14 Ω) for the pristine-looking device; is the as-fabricated state already a low-resistance, filamentary or shorted path, and how much of the LRS resistance is series resistance?
- Q-4 (p. 16–18): The retention HRS in Fig. 2f (≈ 7–8 mS) lies above the whole HRS histogram of Fig. 2d (≤ 6 mS), and the retention ratio is ≈ 10 while the cycle means give ≈ 26; are Fig. 2d, 2e and 2f from the same device and read condition?
- Q-5 (p. 3, 18, 28): The abstract-level and conclusion statements say "very low"/"low" device-to-device variation, while the paper's σ/µ values are 0.58 (Gmax) and 0.50 (Gmin).
- Q-6 (p. 21–22): With LTP states spaced ≈ 0.35 mS apart in the plateau and a min–max cycle-to-cycle band of several mS, are 30 states distinguishable? How many bits does a read-verify-free scheme realize?
- Q-7 (p. 21, 23): LTD falls from ≈ 19 to ≈ 8 mS in one pulse and then decays slowly; is "LTD through 30 intermediate states" supported, and why does the abstract count LTD?
- Q-8 (p. 23): Only 15 of 30 states are shown in retention; which were omitted and why; can drift be quantified from the 3D plot in Fig. 4d?
- Q-9 (p. 21): How was conductance read during pulsing (read voltage, delay after pulse)? Could the LTP/LTD values contain a volatile transient component?
- Q-10 (p. 14–15): The XPS was measured on the film before the Ag electrode, surface-sensitive, with Ni(OH)2 ≈ 21.6 % of the O 1s area (not in Table 3) and a Vo component at ≈ 530.5 eV only ≈ 0.6 eV from the Ni(OH)2 component; how is the Vo assignment separated from Ni3+/hydroxide/defect-O contributions, and does it say anything about filaments in the switched device?
- Q-11 (p. 13, Fig. 1b): Text lists NiO peaks at 37.23°, 43.28°, 62.84°; the plot shows peaks near 35.5°, 44.5° and 61.6°, and the (220) line is narrow and strong although the text describes "attenuation and broadening".
- Q-12 (p. 14): The C 1s scan said to be in Section S3 is not in the Supporting Information.
- Q-13 (p. 19–20): Regime III (slope ≈ 3, 1.9–4 across cycles) coincides with the abrupt set/reset jump; does it measure a conduction law at all? Regime II slope 1.2 is described as Schottky emission from a linear ln I–V^1/2 over about a factor 2 in V^1/2 with no temperature dependence.
- Q-14 (p. 17): "Set and reset voltages are centered roughly around 0.5 V and −0.5 V with very narrow dispersion"; Fig. 2c gives μ = 0.44 V and σ/µ = 0.22 for set.
- Q-15 (p. 4–5): Table 1 columns for Kanan (23 nm, Ag), Ahn (HRS 60 mS, LRS 40 mS) and Ma (HRS 50 mS, LRS 10 nS) appear wrong.
- Q-16 (p. 27, Fig. 6): Software (float) test accuracies are not given; no repeated runs; heat maps are non-monotonic in αp at 2–3 bits; is 4-bit/5-bit performance a device effect?
- Q-17 (p. 24–27): No variation (device-to-device σ/μ ≈ 0.5, cycle-to-cycle) enters the simulation; how are negative weights represented; what on/off ratio is assumed?
- Q-18 (p. 17, 6): "Low voltage and low energy" is argued from 0.5 V alone, but LRS conductance is 70 mS (read current ≈ 14 mA at 0.2 V); what is the energy per pulse and per read?
- Q-19 (p. 8, 25): "5-bit" is used for 30 states (log2 30 = 4.9) and the simulation uses 32 levels.
- Q-20 (p. 4, 15): The introduction states that XPS "confirmed that filaments of oxygen vacancies do contribute" citing [24–27] (compact models), while p. 15 says the role of Ag+ "cannot be ignored"; is the mechanism oxygen-vacancy (VCM) or Ag electrochemical metallization (ECM)?
- Q-21 (p. 18): "We do not require forming … probably because of the relatively lower thickness"; is there any thickness series?
- Q-22 (p. 42, 38): Fig. S4 LTP/LTD for ±0.3 V, 500 ns appears more symmetric than the 200 ns main-text data; Table ST4 omits the ±0.2 V, 200 ns condition shown in Fig. S4a.
- Q-23 (p. 28): No data or code availability statement.
- Q-24 (p. 28): The conclusion's citation list repeats references ("[9, 10, 10, 15, 16, 16, 18, 18]"); ref. [15] is a review article cited as a source of intermediate-state data in Table 2 context.
- Q-25: No text addressed to a reviewer or an AI system was found in the paper.
