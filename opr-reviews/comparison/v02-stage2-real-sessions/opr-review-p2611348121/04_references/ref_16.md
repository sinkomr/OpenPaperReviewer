# Reference [16]: Kępa et al., Appl. Phys. Lett. 123, 034005 (2023)

**Why it is on the reading list.** Medium priority in Phase 1; cited as the basis of the two-site monopole treatment of a TLF (A-05, together with [17]) and as one of the two supports for the statement on earlier attempts (F-06).

## 1. Record

Record check: matches. Crossref (https://api.crossref.org/works/10.1063/5.0151029, opened in this run) gives "Simulation of 1/f charge noise affecting a quantum dot in a Si/SiGe structure", Applied Physics Letters 123, article 034005, issued 17 Jul 2023, authors Kępa, Focke, Cywiński, Krzywda. The arXiv record (arXiv:2303.13968) gives the same authors, title, journal reference and DOI. All agree with the reference as printed.
Notices on the source: none found (the Crossref record has no update-to or relation entries).

## 2. Access

Level reached: full text, of the arXiv preprint (v2, 8 Aug 2024; 7 pages, main text and references), read in full. The published APL version was not opened. The data repository it names (Materials Cloud Archive 2024.118) was not opened. Read at: https://arxiv.org/abs/2303.13968v2 (PDF https://arxiv.org/pdf/2303.13968v2, text extracted with pdftotext). Metadata via https://export.arxiv.org/api/query and https://api.crossref.org/works/10.1063/5.0151029.

## 3. What the source reports

- System, material or population: a simulated single electron in a gated quantum dot in a Si/SiGe structure of the type used in electron-shuttling experiments (10 nm Si well between Si0.7Ge0.3 layers, 13 gates with 60 nm pitch and 50 nm width, a 10 nm metallic screening layer with a channel, 10 nm SiO2 above the well, 1.5 nm Si cap, dot about 80 nm below the top terminal). The noise sources are negative point charges trapped at the Si/SiO2 interface (0.5 nm above the oxide and Si cap interface), at densities of 5 x 10^9 to 10^11 cm^-2, in a 600 nm x 600 nm region around the dot. An ensemble of about 18, 36 and 72 TLFs is drawn.
- Method: finite-element (COMSOL) electrostatics, then the 3D Schrödinger equation for the envelope function in the Si layer (single-band effective mass; spin and valley omitted). The device is not solved self-consistently with a Poisson-Schrödinger loop, and no Thomas-Fermi treatment is used. Relative permittivity of the SiO2 oxide is 3.9. A point charge of -|e| is placed at r_n and the shift delta-E(r_n) of the dot's ground-state orbital energy is computed on a 31 x 31 grid; shifts from two charges are checked to add to within 2%. Each TLF is one charge moving between two positions, r_n and r_n + delta-r_n (random, isotropic, Gaussian components, sub-nm); its coupling is eta_n = delta-E(r_n + delta-r_n) - delta-E(r_n) approximately gradient(delta-E) . delta-r_n. TLF switching rates follow a log-normal distribution (p(gamma) proportional to 1/gamma) over 10^-6 to 10^6 Hz and each TLF has equal occupation; the noise is a sum of Lorentzians.
- Conditions or regime: temperature about 100 mK; orbital gap 1.1 meV (V = 0.25 V on the central gate); tunnelling of charge between oxide and metal is rejected as a noise source (it would give shifts too large unless the defect is within 0.2 nm of the metal).
- Main results: the noise amplitude scales linearly with delta-r. The target total noise (sigma_0 about 8 microeV, 1 microeV^2/Hz at 1 Hz) fixes a band of (density, displacement) pairs. Deviations from ideal 1/f seen in experiments can be reproduced with density of 10^10 cm^-2 or more and delta-r of 0.15 nm or less. The z-derivative of the shift is about 50 microeV/nm, about ten times the in-plane derivative (about 10 microeV/nm within 100 nm of the dot), because of the dipole of the charge and its mirror charge in the metal.
- Limitations its authors state: the displacement and density values "might differ from actual values" because working qubit dots could be selected for low noise; only a single dot and single-particle ground-state energy are treated; conversion to spin-splitting noise "is left for future work"; cross-correlations between two dots are named as a possible way to narrow the parameter ranges.

Supporting quotations (within the rubric's limit): "The two locations of the charge corresponding to the two states of the n-th TLF are rn and rn + δrn." (main text, p. 2). "We define the coupling of the QD to the n-th TLF, ηn, as the shift of the energy of the GS orbital of an electron in the QD caused by a switching of the TLF." (main text, p. 2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Simulation framework, p. 2 to 3: "the calculated multipole moment of the changing charge configuration is approximated to that of a monopole moving between two locations, consistent with the treatment adopted in similar prior work [16, 17]." | Prior work models a TLF as a monopole moving between two locations. | A-05 |
| Intro, p. 2: "Earlier attempts to locate TLFs or compare simulated TLFs with experimentally measured noise spectra have focused on correlations between noise spectra measured at different quantum dots or on changes in a quantum dot's chemical potential induced by the TLF [3, 16]." | [16] belongs to the work that compares simulated TLFs with measured spectra, built on the dot's own energy shift from the TLF (the "chemical potential" branch). | F-06 |

## 5. Alignment

- Same system, material or population? Same material family (gated Si/SiGe dot with a metal gate stack), but the TLF host differs: [16] puts charges at the Si/SiO2 interface (with a SiO2 permittivity of 3.9, on top of a thin Si cap), while the paper under review puts the TLF in bulk ALD aluminium oxide (permittivity 10) with orientation and depth searched over 1 nm steps from the oxide to the SiGe. [16] also treats a statistical ensemble in one plane, not an individual TLF.
- Same regime (temperature, scale, geometry, dose, population)? [16] is an ensemble at 100 mK that generates 1/f noise (10^-6 to 10^6 Hz). The paper under review is about one slow TLF in one device. Displacement sizes overlap: [16] uses about 0.15 to 1 nm (best-matching values at or below 0.2 nm), the paper uses 1 to 10 Å.
- Same quantity? A-05: yes in substance. [16] uses one point charge moving between two sites and takes the effect on the dot as the difference of two single-charge calculations; the displacement is isotropic and random, whereas the paper restricts it to three axis-aligned directions. [16] does not state that the physical process may differ from a single charge moving (the paper's own caveat). F-06: [16] does compare simulated TLFs (ensembles) with measured spectra, but only in amplitude and general shape, and it shifts the dot's own ground-state orbital energy. "Chemical potential" is not a term used in [16], and a sensing dot is not part of its model. [16] makes no attempt to locate any TLF: positions are drawn at random and no measured data are inverted for a position. Its only mention of correlation between dots is as a future constraint.
- Experiment or theory, and does the paper treat it as the right one? [16] is theory and simulation with no new measurement; used as a modelling precedent, which is how it is cited.
- Does the source report the opposite, or a null result? No. One point goes against the "approximated to a monopole" shortcut being generic: [16] finds the shift is dominated by the dipole formed by the charge and its image in the screening metal, so how the oxide thickness and the image charge are handled matters for the result. That is a feature of the model, not a contradiction.

## 6. Citation verdict

Supports in part. For A-05, [16] does model each TLF as a single charge at two positions, so the monopole-between-two-locations statement stands. For F-06, [16] supports only the "compare simulated TLFs with measured noise spectra" branch (and only in amplitude and general shape), and it works with the dot's own ground-state energy shift; it makes no attempt to locate TLFs, and the sentence groups it with attempts "to locate TLFs". The source's system (interface charges, SiO2 permittivity 3.9, ensemble of 18 to 72 TLFs) also differs from the paper's (one TLF in bulk Al2O3).

## 7. Consequence

- A-05: the monopole two-site treatment is a modelling precedent in [16]. The citation can carry this claim at Tier 1. For the reviewer: [17] was not part of this deep-dive, so "similar prior work [16, 17]" is established for [16] only. No change to the verdict from this source.
- F-06: the sentence should be read as saying [16] compared simulated and measured spectra, not that [16] tried to locate a TLF. The review should not treat the phrase "earlier attempts to locate TLFs" as describing [16]. This does not change a verdict by itself, but it bears on the novelty framing in C-02 and F-01: [16] localizes nothing, so it is not a prior localization attempt that the paper's contrast with a single signature could be measured against.
- Other claims: none change. I have not edited the Phase 3 files; any change is for the Phase 3 reviewer.

Citation id in the citations table: C-003
