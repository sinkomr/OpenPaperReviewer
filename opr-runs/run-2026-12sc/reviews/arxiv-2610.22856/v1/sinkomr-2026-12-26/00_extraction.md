# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Improved aluminum film transport properties and enhanced TES response in athermal phonon detectors: implications for quasiparticle dynamics
- **Authors (as printed):** M. Mirzakhani, K. Hunter, R. Mahapatra, M. Platt
- **Server and identifier:** arXiv:2610.22856v1 [physics.ins-det], submitted 16 Oct 2026. 8 pages.
- **Public:** yes. Landing page https://arxiv.org/abs/2610.22856v1: no withdrawal, correction or comment notice seen; one version.

## 2. Abstract (verbatim)

"Our detectors for Dark Matter and Coherent Elastic Neutrino–Nucleus Scattering (CEνNS) use photolithographically patterned superconducting athermal phonon sensors that are coupled to kg-scale absorbers of different materials (germanium, silicon, sapphire). Following a particle interaction, athermal phonons from the bulk absorber break Cooper pairs in a superconducting aluminum film that surrounds a tungsten Transition Edge Sensor (TES) in equilibrium through electrothermal feedback. This sensor design is called Quasiparticle-trap-assisted Electro-thermal-feedback Transition-edge-sensor (QET). The QET aluminum film that absorbs the athermal phonons is patterned into fins with lengths limited by the quasiparticle diffusion length in aluminum. Improving the quasiparticle diffusion length in the superconducting aluminum is an area of vigorous research to improve phonon collection efficiency and increase the signal strength for lower-threshold searches. We report significantly improved aluminum films that show systematically larger grain sizes and residual-resistivity ratio (RRR) compared to detectors we have fabricated in the past. The improved RRR and grain sizes were expected to improve the collected signal for a given energy. We report higher signal strength achieved in a detector in comparison to another detector in which all other fabrication parameters were kept identical except for the aluminum film deposition."

## 3. Figures, tables, equations

- Table 1 (p. 2): nominal geometry. 1 mm x 76 mm Si; 840 TES per channel; 40% Al coverage.
- Fig. 1 (p. 2): QET layout from GDS. Fig. 2 (p. 2): detector photograph and channel sketch.
- Fig. 3 (p. 3): process flow; caption says it was made with an AI image-generation tool; AJA branch includes "Air transfer to AJA".
- Table 2 (p. 3): AJA/SEGI Al: base pressure 7e-8 / 3e-7 Torr; 350 W / 1 kW; 150 / 21 C; 40 / 45 min; RRR about 18 / 9.
- Table 3 (p. 3): lithography. Eq. 1 (p. 3): RRR = R(Troom)/R(10 K).
- Fig. 4 (p. 4): 3D AFM, SEGI top, AJA bottom, 20 x 20 um; no vertical-scale labels. AJA shows micrometre-scale mounds.
- Table 4 (p. 4), Eqs. 2-3: Rq 132 / 9.54 nm; Ra 112 / 5.60 nm (AJA / SEGI).
- Fig. 5 (p. 5): cryostat photograph; drawn labels read AJA (upper box) and SEGI (lower box); caption says the reverse.
- Fig. 6 (p. 5): normalized templates, -2 to 8 ms. Digitized: one third of peak at about 1.6 ms (AJA), 1.1 ms (SEGI), +/- 0.1 ms; area 0-8 ms about 1.86 and 1.28 ms.
- Fig. 7 (p. 6): optimal-filter amplitude histograms, log counts. Upper edges about 3.8e-8 (AJA) and 2.1e-8 a.u. (SEGI, few to 2.8e-8). Digitized: 6496 and 4815 entries, medians 3.06e-8 and 0.02e-8 a.u. (+/- one bin, 0.04e-8).
- Fig. 8 (p. 6): 6 ms pulse integrals. Digitized: 6748 and 6747 entries.
- Eq. 4 (p. 6): tau_qp,eff = L_diff^2 / D.
- Values in text: Tc 29 / 37 mK, bath 15 mK, thermometer accuracy 5 mK (p. 5); switching currents 16.1 / 32 uA (p. 5); medians 3.454e-8 / 1.639e-8, ratio 2.108, 95% interval [2.060, 2.156] (p. 6).

## 4. Methods

- **Samples:** abstract: "a detector in comparison to another detector". Sec. 2.1: "Two silicon substrates, each 1 mm thick". Sec. 3.1: "Aluminum witness samples with an area of approximately 1 cm2"; Sec. 7: "three samples per deposition process". Sec. 3.2: "separate, nominally 300 nm-thick aluminum characterization films" (one per recipe shown). Conclusion: "Two silicon phonon detectors". Figs. 6-8 show channel C of each detector only.
- **Deposition:** W by SEGI, DC 1.4 kW, 21 mTorr; Ar etch; Al by AJA or SEGI (Table 2).
- **Cryogenics and readout:** copper tower, 1 cm copper plate between detectors, Bluefors MXC about 15 mK, SQUIDs on channels B and C; PicoScope 4824; 10 ms records, 2 ms pretrigger, 30 mV threshold, 12 bit; external 22Na source.
- **Analysis:** templates from channel C; optimal filter; 6 ms integrals; median ratio with "paired-bootstrap" interval.
- **Left unstated:** trigger channel; live time; event selection; meaning of "paired"; noise spectrum and filter details; SQUID gain and shunt resistance; TES R(T), IV, resistance fraction; source position and activity; witness thickness; AFM processing.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

A-01 (tier 2, abstract), A-02 (2, abstract), A-03 (2, abstract), C-02 (2, Fig. 7 / conclusion), D-01 (2, abstract), D-02 (2, conclusion), D-04 (2, Secs. 6.2 and 9; title), D-05 (2, conclusion), E-02 (2, conclusion).

## 8. Open questions

- Q-1 (p. 5): Which way round are the detectors in Fig. 5?
- Q-2 (p. 6): What selection gives the quoted medians?
- Q-3 (p. 5): Which channel triggered, and are the records shared?
- Q-4 (p. 5): How do the bias settings affect current per unit energy?
- Q-5 (p. 7): Is the Tc difference small for the thermal time constant?
- Q-6 (p. 7): Does area scale with the square of lifetime, given Eq. 4?
- Q-7 (p. 1): Where are the designed-study data on RRR and grain size?
- Q-8 (p. 4): Is roughness being read as grain size?
- Q-9 (p. 7): Onset of resistance or steepest part of the transition?
- Q-10 (p. 5): Where is the shorter-window comparison for Fig. 8?

No text addressed to a reviewer or AI system was found.
