# Phase 0: Extraction

## 1. Bibliographic header

- Title: Magnon–Phonon–Polariton Optomechanics in a van der Waals Magnet
- Authors as printed: Jens-Christian Drawer, Vladislav Yu. Shishkov, Bo Han, Vita Solovyeva, Iva Plutnarová, Zdeněk Sofer, Christian Schneider, Anton V. Zasedatelev, Martin Esmann
- Server: arXiv:2611.21869v1 [cond-mat.mes-hall], submitted 16 Nov 2026 (dated 18 Nov 2026 in the PDF). Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2611.21869v1) as read in this run; one version; no journal reference, no ancillary files listed.
- Length: 19 pages (main text 11 with references, Supporting Information 8).

## 2. Abstract (verbatim)

"The layered anti-ferromagnet CrSBr hosts self-hybridized exciton–polaritons that couple parametrically to coherent magnons and phonons. In this work, we explore the tripartite optomechanical interaction between these quasiparticles in suspended CrSBr membranes supporting high-Q breathing-type acoustic phonon modes. Using resonant pump–probe spectroscopy on the polariton state, we resolve the coupled dynamics in the ≃ 20 GHz range while sweeping the magnon mode across the phonon resonance with an external magnetic field. We observe an attractive magnon–phonon interaction of strength V /2π = −43 MHz, which primarily leads to phonon amplification. At the magnon-phonon resonance, we find predominantly unidirectional energy flow from magnons to phonons while the possible back-action is limited by kinetic losses of coherent magnons. Our study enables direct interfacing of collective magnetic excitations with sound and light in layered van der Waals materials, paving the way for quantum-coherent transduction in the GHz range with optical readout."

The arXiv listing carries the same text (TeX markup aside).

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) coupling scheme; (b) micrograph of slab over a 10 µm hole; (c) reflectivity against field, polariton resonances red-shift by up to 17 meV, Bsat ≈ 1.6 T; (d) transfer-matrix reflectivity at B = 0, pump and probe on the two flanks of resonance P2.
- Fig. 2 (p. 4): (a–c) supported part: field-tunable magnon, 25 GHz at low field to 0 at saturation, weak second harmonic ≈ 40 GHz near 1 T; (d–f) suspended part at B = 0: trace and spectrum, lines at 43, 128, 210 GHz; Q = 215.8(21) for 43 GHz (text).
- Fig. 3 (p. 5): line scan across a drum: 45, 43, 50 GHz regions; heights 25.5, 26.3, 23.0 nm (text); speed of sound 2.3 km/s.
- Eqs. (1)–(3) (p. 6–7): free Hamiltonian, parametric couplings gP, gM, beam-splitter coupling V.
- Fig. 4 (p. 6): (a) trace at 1.3 T, five stages, ×15 after 1.9 ns; (b–d) measured ASD against field (1–1.5 T) for windows 0.1–1.9, 1.9–3.8, 3.8–11.3 ns; colour maxima ≈ 700, 25, 40 µV/GHz; (e–g) model.
- Fig. 5 (p. 7): (a) gM/gP from ≈ 28 (detuning −2.5 GHz, 1.5 T) to ≈ 10 (+3.4 GHz, 1.0 T); (b) measured phonon ASD against detuning: peak ≈ 41 ± 1 at +0.1 GHz, ≈ 31 ± 1 at +1 GHz, ≈ 7 ± 1 at −1 GHz, dip ≈ 3 at +2.1 GHz, second peak ≈ 23 at +2.7 GHz; (c) model (arbitrary units): −43 MHz: peak ≈ 38, ≈ 15 at +1 GHz, ≈ 7.5 at −1 GHz, second peak ≈ 15 at +2.4 GHz; V = 0 flat ≈ 6.5; +43 MHz mirrored. (Read from a 600 dpi crop.)
- Fig. S1 (SI p. 1): setup.
- Fig. S2 (SI p. 7): fitted parameters, 1.0–1.5 T. Read values (±0.3 GHz in frequency, ±15 % in linewidth): fMH 20.2→14.3, fML 18.0→11.9, fP 16.8 GHz; γMH/2π 0.40→0.92, γML/2π 0.30→2.35, γP/2π 0.06 GHz; |V|/2π 0.043 GHz; α 0.2 → 0.29 (1.15 T) → 0.03; gM/gP 10→28.
- Fig. S3 (SI p. 8): windowed FFT at 1.1 T (3 ns window): 19.5 GHz early signal, 16.8 GHz line, faint line at 18.6–19 GHz from ≈ 6 ns.
- Eqs. (S9)–(S11): equations of motion with damping γ/2. (S31)–(S35): first-order solution, vq = iV / [i(ωM − ωP) + (γM − γP)/2], valid for V < |γM − γP|. (S43): two-delta magnon density of states. (S45)–(S47): signal and its windowed Fourier transform.

## 4. Methods

- Samples: (i) the slab of Fig. 1(b), "up to 75 nm thick", suspended over a 10 µm hole, 1 µm deep, FIB-milled in Si/SiO2, used for Figs. 1, 2; (ii) a stepped slab of 23–26 nm for Fig. 3; (iii) "a sample which we specifically built" for Fig. 4 and 5 (thickness not stated). The abstract and conclusion say "suspended CrSBr membranes".
- Optics: 4 K closed-cycle cryostat; NA 0.6 objective; Ti:sapphire 140 fs, 80 MHz, 905 nm; spectrally filtered pump and probe, effective 400 fs; ≈ 1 µm spot; pump 1 mW, probe 0.1 mW; AOM at 1 MHz; lock-in; 12 ns delay line.
- Field: out of plane (c axis).
- Processing: spline background subtraction (parameters not given), Fourier transform, first derivative where stated.
- Model fit: three steps (SI II.B): magnon parameters from window b; phonon frequency, linewidth and gP at 1 T from window d; V from window d over all fields.
- Not stated: thickness and reflectivity of the Fig. 4 sample; which physical slab gave the 43 GHz data; field step and number of traces; uncertainties of the fit parameters and of V; fit algorithm and residuals; spline parameters; number of samples measured; laser heating estimate; how the α(B), gM(B) curves were parametrised.

## 5. Supplementary material

Supporting Information is part of the PDF and was read. No item referred to is missing.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Polaritons couple parametrically to coherent magnons and phonons | Abstract | 1 |
| H2 | Suspended membranes support high-Q, thickness-tunable breathing modes | Abstract, Sec. III | 2 |
| H3 | Phonon signal is enhanced when the magnon is tuned to it | Abstract, p. 5 | 2 |
| H4 | The enhancement originates from magnon–phonon coupling | p. 8 | 2 |
| H5 | V/2π = −43 MHz: magnitude | Abstract, Sec. III | 2 |
| H6 | The interaction is attractive (V < 0) | Abstract, Sec. III | 2 |
| H7 | Energy flow is predominantly unidirectional, magnon to phonon | Abstract, Sec. III | 2 |
| H8 | Back-action is limited by kinetic magnon losses | Abstract | 2 |
| H9 | Direct interfacing of magnetic excitations with sound and light | Abstract | 2 |

## 8. Open questions

- Q-1 (p. 8): does the simulated phonon amplitude of Fig. 5(c) match Fig. 5(b) away from the peak (at +1 GHz)?
- Q-2 (p. 2, 6): the polariton shifts by up to 17 meV with field while the lasers are fixed; how does this affect the field dependence of the phonon signal?
- Q-3 (p. 7): what is the uncertainty of V and of gM/gP?
- Q-4 (p. 7): is the sign of V meaningful without an independent sign of gP and gM?
- Q-5 (p. 5–6): is an ASD ratio of 40 between windows really larger than a single 1 ns decay predicts?
- Q-6 (p. 7): where are the momentum-dependent dissipation rates in the SI model?
- Q-7 (p. 9): is the exceptional-point condition |γM − γP|/2 correct for eqs. (S10)–(S11)?
- Q-8 (p. 8): does ref. [57] give "several km/s" for a film of this thickness?
- Q-9 (p. 8): does gM/gP vary by "a factor of two"?
- Q-10 (p. 1–2): do refs. [34] and [35] support what they are cited for?
- Q-11 (p. 4): which sample gave the 43 GHz data, and what is the thickness of the Fig. 4 sample?
- Q-12 (p. 6): what are the lines near 37 and 43 GHz at low field in Fig. 4(d)?

No text addressed to a reviewer or an AI system was found.
