# Blind severity check

There are 14 objections to claims in eight papers. For each one, look at the paper as far as you need and give one score:

| Score | Meaning |
|---|---|
| 3 | The objection is right, and no version of the claim survives, not even a narrower one |
| 2 | The objection is right, but a narrower or weaker version of the claim survives |
| 1 | The claim stands with a caveat or small correction |
| 0 | The objection is wrong |
| ? | Can't tell |

Score the claim as quoted, not the paper as a whole. The evidence and objections are summarized from AI reviews and were not checked against the papers, so a wrong number is a good reason for a 0. The items are grouped by paper, and the order means nothing.

Reply in chat with the numbers, for example `1: 2, 2: 3, 3: ?`. Comments are welcome but not needed.

## Symmetry-Dependent Polarity Reversal of Bulk Spin-Orbit Torque in Single-Layer MnCoGa

[PDF, arXiv:2610.12031v1](https://arxiv.org/pdf/2610.12031v1)

### 1

> The calculated gradient is positive for the 3 nm film but becomes negative for thicker films, indicating a reversal of the structural asymmetry across the film thickness.

- **Where:** p. 11, Eqs. (3)–(5)
- **Evidence the paper offers:** The slope of a fitted depth profile of the lattice parameter c, evaluated for each film thickness.
- **Objection:** In the same profile, c is larger at the free surface than at the substrate for every thickness, and the top half is the more distorted half at 3, 6 and 10 nm. Only the local slope at the free surface changes sign.
- **Your score:**

## Crystal Field-Phonon Coupling in ErFeO₃ Single Crystal Via Inelastic Neutron Scattering

[PDF, arXiv:2610.23015v1](https://arxiv.org/pdf/2610.23015v1)

### 2

> Such behaviour strongly suggests a transfer of spectral weight from the phonon branch to the CF excitations through mode hybridization.

- **Where:** Sec. III.C, p. 10; restated in the conclusion
- **Evidence the paper offers:** CF peaks at q = 0.3 to 0.5 look stronger at 650 and 750 K.
- **Objection:** The fitted CF intensities there (Fig. 2b) are roughly 0.3 to 0.7 of their 300 K values, at or below what thermal population alone allows. The peaks are taller only because they are narrower. No loss of phonon intensity is shown.
- **Your score:**

### 3

> Thus, the second CF excitation and the TA phonon undergo strong hybridization in this specific q region, resulting in pronounced modifications of both the CF and phonon excitations.

- **Where:** Sec. III.A, p. 6
- **Evidence the paper offers:** The measured positions of the second crystal-field (CF) excitation and the transverse acoustic (TA) phonon against q, and a paragraph describing an avoided crossing.
- **Objection:** The avoided-crossing paragraph is conditional ("If the observed branches exhibit…") and the condition is not shown to be met. No mode repulsion, coupling constant or uncoupled model is given, and no change in the phonon is reported.
- **Your score:**

### 4

> The overall experimental and theoretical results therefore provide compelling evidence for strong CF-phonon coupling in ErFeO3.

- **Where:** Conclusion, p. 11
- **Evidence the paper offers:** q-dependent narrowing and energy shifts of the CF peaks at 650 and 750 K, and DFT phonon calculations that place acoustic branches near the CF energies.
- **Objection:** No anticrossing, coupling constant or control is shown. The fitted CF intensities do not exceed what thermal population predicts, and the DFT contains no CF–phonon coupling.
- **Your score:**

## Field-induced magnetic quantum phase transitions in a bilayer triangular lattice antiferromagnet K₂Co₂(HPO₃)₂(C₂O₄)(H₂O)₂

[PDF, arXiv:2611.13532v1](https://arxiv.org/pdf/2611.13532v1)

### 5

> Quantitatively, the magnetization reaches approximately 1/3 MS around 10 T, where a pronounced peak in dM/dH is also observed, indicating a field-induced stabilization of a fractional magnetization state.

- **Where:** Sec. VI, p. 5; Fig. 8
- **Evidence the paper offers:** The NMR line shift, taken as proportional to the magnetization M, and its field derivative.
- **Objection:** A plateau is a field range where M is nearly constant, so dM/dH should have a minimum there. In Fig. 8, dM/dH is at its maximum at 10 T.
- **Your score:**

## Detecting a large magneto-optical shift in Py/NiO bilayers

[PDF, arXiv:2609.27106v1](https://arxiv.org/pdf/2609.27106v1)

### 6

> Owing to the large NiO thickness, the observed effect originates from magnons intrinsic to the antiferromagnetic NiO layer rather than from spin currents injected by the Py underlayer.

- **Where:** Abstract; p. 8
- **Evidence the paper offers:** The NiO is 200 nm thick, and spin current is expected to decay exponentially through it.
- **Objection:** The thickness argument only addresses spin current from the Py. The laser also reaches the Py layer, and no sample without Py, or with another NiO thickness, was measured.
- **Your score:**

### 7

> The application of the magnetic field induces a clear shift in the Raman spectrum, revealing a pronounced magneto-optical response of the Py/NiO bilayer system.

- **Where:** p. 8, Fig. 4b
- **Evidence the paper offers:** One Raman spectrum at zero field and one at about 5 kOe. The two-magnon band differs by about 74 to 80 cm⁻¹ and the phonon bands do not move.
- **Objection:** The shift is more than 150 times the Zeeman energy at that field. There is no repeat, field reversal, field series or temperature check, so heating or a change of measurement spot is not excluded.
- **Your score:**

## Pronounced Site Preference in Cr-Doped Mn-Based M-Type Hexaferrites and Its Chemical Origins

[PDF, arXiv:2609.37720v1](https://arxiv.org/pdf/2609.37720v1)

### 8

> an AC-frequency-driven peak shift towards high-temperature region for the peak at ~11 K was seen for x = 25%, suggesting the emergence of a doping-induced spin-glass state

- **Where:** p. 12, Fig. 4e, Fig. S4; repeated in the abstract and conclusion
- **Evidence the paper offers:** AC susceptibility at x = 25 %. Read from Fig. 4e, the maximum moves from about 12.2 K to 12.6 K between 100 Hz and 10 kHz.
- **Objection:** The shift is about the spacing of the data points (0.3 to 0.4 K), and no freezing temperature is fitted. No out-of-phase susceptibility, memory or ageing test is shown. The entropy at 25 % Cr, cited as support, is not the lowest in the series.
- **Your score:**

## Electrolyte Dependent Structure Transport Relationships in Electrodeposited Prussian Blue Analogue Thin Films

[PDF, arXiv:2609.26008v1](https://arxiv.org/pdf/2609.26008v1)

### 9

> Raman spectroscopy reveals that increasing structural disorder broadens the distribution of local coordination environments, which is accompanied by increasingly dispersed electrochemical behavior.

- **Where:** Abstract
- **Evidence the paper offers:** Raman widths, b-values, constant-phase-element (CPE) exponents and impedance for three films grown in KCl (Fe, Co and Ni). Impedance rises with Raman width across the three.
- **Objection:** The NiHCF b-value and CPE exponent, which set the trends, do not agree with the paper's own curves. The three films also differ in metal, and films grown in the other electrolytes had no scan-rate or impedance measurements.
- **Your score:**

### 10

> NiHCF exhibits a markedly lower apparent exponent (b ≈ 0.29)

- **Where:** Sec. 3.4.1, p. 9; Figs. 6c and 7
- **Evidence the paper offers:** A log–log plot of peak current against scan rate (Fig. 7).
- **Objection:** In the voltammograms (Fig. 6c), the anodic peaks grow about fourfold from 10 to 50 mV/s, which gives b of about 0.9. The NiHCF currents plotted in Fig. 7 do not match Fig. 6c.
- **Your score:**

## Anharmonic Lattice Dynamics and Anisotropic Electron-Phonon Coupling in Quasi-1-Dimensional Charge Density Wave Ta2NiSe7

[PDF, arXiv:2609.05129v1](https://arxiv.org/pdf/2609.05129v1)

### 11

> Raman spectroscopy reveals pronounced in-plane anisotropy, with e–ph coupling strength along intrachain b-axis exceeding five times than along interchain c-axis

- **Where:** Abstract; p. 10 says "nearly five-fold"
- **Evidence the paper offers:** Fitted coupling constants λ for two Raman modes in two orientations (Tables S2 and S3).
- **Objection:** The tabulated ratios are 4.2 ± 0.6 (mode N3) and 2.9 ± 0.7 (mode N6), not more than five.
- **Your score:**

### 12

> First-principles calculations identify Ta(2)–Se octahedral vibrations and Ta–Se electronic states near Fermi level as dominant channels mediating the anisotropic e–ph interaction.

- **Where:** Abstract; conclusion, p. 11
- **Evidence the paper offers:** DFT phonon modes dominated by Ta(2), and Ta–Se electronic states near the Fermi level.
- **Objection:** No electron–phonon (e–ph) coupling was calculated, and nothing calculated depends on direction.
- **Your score:**

### 13

> whereas lattice anharmonicity is enhanced by threefold along c-axis

- **Where:** Abstract; p. 10
- **Evidence the paper offers:** Fitted anharmonicity constants δ in two orientations (Tables S2 and S3).
- **Objection:** The ratio is 3.0 ± 1.4 for mode N3 only. It is 0.64 for N6 and 1.2 to 1.3 for N14, N16 and N19.
- **Your score:**

## Observing oscillations using the non-magnetic and magnetic spin Hall effect in a non-collinear antiferromagnet

[PDF, arXiv:2611.02804v1](https://arxiv.org/pdf/2611.02804v1)

### 14

> The intensity of the oscillations is found to scale with the applied DC current.

- **Where:** Conclusion, p. 14–15
- **Evidence the paper offers:** A resistance ripple at 0.1 mA (Fig. 6). No ripple is visible at 0.05 mA (Fig. 4e).
- **Objection:** The two currents appear to be on different samples or contacts (about 510 and 570 Ω), and the axis of Fig. 4e is too coarse to show a ripple of this size. Page 14 says a systematic current-dependent study would still be required.
- **Your score:**
