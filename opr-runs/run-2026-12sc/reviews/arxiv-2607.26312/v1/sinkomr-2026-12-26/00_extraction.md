# Phase 0: extraction

## 1. Bibliographic header

- Title: Superconducting Nanowire Based Surface Acoustic Wave Transduction
- Authors: Jack Guida, Kartikey Agarwal, Marco Colangelo, Siddhartha Ghosh
- Server: arXiv, physics.app-ph; arXiv:2607.26312v1 (28 July 2026; dated July 30, 2026 in the PDF); 10 pages
- Publicly available: yes. Listing https://arxiv.org/abs/2607.26312v1
- Notices: none found on the listing (no withdrawal, no comment beyond "10 pages, 7 figures"). No ancillary files.

## 2. Abstract (verbatim)

This work presents the demonstration of a superconducting niobium nitride (NbN) nanowire surface acoustic wave transducer, enabling a cryogenic acoustic delay line in scandium aluminum nitride (ScAlN) on silicon carbide (SiC). The superconducting nanowire slows the effective electromagnetic phase velocity along the acoustic wave propagation axis to match that of the surface acoustic wave, such that the co-propagating electrical signal continuously and coherently drives the acoustic wave along the length of the wire. The operating principle is validated through coupled full-wave electromagnetic and piezoelectric finite element method simulations and then experimentally confirmed through demonstration of a 500 µm delay line exhibiting a 125 ns time delay, with broadband transduction characterized across 0.5-20 GHz at 0.9 K, establishing superconducting nanowires as an emerging class of acoustic transducers with direct implications for cryogenic signal processing and integration with superconducting quantum circuits.

The listing abstract matches the PDF.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): schematic of meander modes (aperture λEM/2, λEM/4, λEM), standard and split-finger IDT, delay line.
- Eq. 1 (p. 4): I = ∬ jω D·n dA.
- Fig. 2 (p. 4): (a,b) simulated Dz for IDT and meander; (c) normalized simulated Y11, 3.88-3.98 GHz. Meander feature at ≈3.911-3.912 GHz, IDT at ≈3.940-3.944 GHz (±0.001, read from the plot).
- Fig. 3 (p. 5): simulated out-of-plane displacement at fEM,o and 2fEM,o, both at the same acoustic frequency fA,o.
- Fig. 4 (p. 5): (a) SEM, 1 mm bar; four tapers and two small rectangles (≈0.31 mm × 0.07 mm each, ±15 %, read from the embedded 1280×895 image), centres ≈0.57 mm apart; (b) SEM of meander, 2 µm bar; leg pitch ≈0.52 µm (spatial Fourier transform of the embedded image; ±30 % allowing for tilt); (c) I-V: switching ≈18 µA, retrapping ≈11 µA, 20 V compliance.
- Fig. 5 (p. 6): (a) setup schematic; (b) S11 and (c) S21, 1.0-13.5 GHz, curves extracted from the vector drawing: S11 from -23.2 to +1.4 dB; S21 from -46.9 to +0.1 dB (at 11.99 GHz).
- Fig. 6 (p. 6): time-domain S21, 70-150 ns, a.u.; packets peaking at ≈86.6 ns ("Sezawa", window 70-108 ns) and ≈126.0 ns ("Fundamental Rayleigh", 108-145 ns); pulses every ≈2.26 ns. Extracted from the vector drawing (sample step 0.0807 ns).
- Eqs. A1-A3 (p. 7): one-port three-term correction.
- Fig. 7 (p. 8): pseudo-S21 scores; peaks ≈3.2, 5.6, 8.0, 12.0-12.5, 15, 18 GHz (±0.2).

## 4. Methods

- Stack: 500 nm 30 % ScAlN (RF sputtered) on SiC; 15 nm NbN (DC sputtered); e-beam lithography (ma-N 2400), SF6 ICP etch (p. 5).
- NbN: d = 15 nm, Rs = 407 Ω/sq, Tc ≈ 10 K, calculated Lk ≈ 63 pH/sq (p. 3).
- Device: "two nanowire transducers" in a delay line, centre-to-centre 500 µm; aperture 640 µm; εeff ≈ 550 (Sonnet); Klopfenstein tapers to 50 Ω (p. 5).
- Simulation: COMSOL, λA = 1.4 µm, fEM,o = 120 GHz, unit cell with Floquet boundaries, identity mapping of the EM solution into piezoelectric physics; IDT comparison with 30 nm Al (pp. 3-4).
- Measurement: 1 K stage, 0.9 K; S11/S21 with one end of each transducer on the VNA and the other in 50 Ω; one-port SOL correction applied afterwards; time gate, Kaiser window, inverse Fourier transform (pp. 5-6, A).
- Pseudo-S21: VNA as CW source, 1-20 GHz in 0.2 GHz steps, 14 dBm "applied to the launching transducer", spectrum analyser 0.5-20 GHz, harmonics 1-5, Gaussian votes σ = 0.4 GHz (p. 8).
- Samples: one delay-line device (two transducers, "Nanowire 1" and "Nanowire 2"); the I-V panel shows both; Figs. 5-7 show the one delay line. The abstract and conclusion name no other sample.
- Not stated: nanowire width, meander pitch and number of legs, acoustic wavelength of the fabricated device; VNA power and frequency step; gate limits and Kaiser parameter; temperature and reference plane at which the SOL standards were measured; cable loss or attenuation; how S21 was corrected; number of devices measured.

## 5. Supplementary material

None supplied and none referred to. Appendices A and B are in the PDF.

## 6. Data and code availability

"The data that supports the findings of this work are not publicly available. The data is available from the authors upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Demonstration of an NbN nanowire SAW transducer and delay line | Abstract; Sec. V | 2 |
| 2 | The nanowire slows the EM phase velocity to match the SAW | Abstract | 2 |
| 3 | Principle validated by coupled FEM | Abstract; Sec. VI | 2 |
| 4 | 500 µm delay line with 125 ns delay | Abstract | 2 |
| 5 | Broadband transduction characterized over 0.5-20 GHz at 0.9 K | Abstract | 2 |
| 6 | New class of transducer with implications for cryogenic and quantum uses | Abstract; Sec. VI | 2 |
| 7 | Decoupling removes the lithographic upper frequency limit | Sec. VI | 3 |
| 8 | Rayleigh and Sezawa modes unambiguously identified | Sec. VI | 2 |

## 8. Open questions

- Q-1 (p. 6): |S21| reaches 0 dB at 12 GHz and |S11|²+|S21|² exceeds 1; is the data calibrated?
- Q-2 (p. 6): Do S11 dips coincide with S21 maxima, as stated?
- Q-3 (p. 6): Are the resonances spaced by about 3 GHz?
- Q-4 (p. 6): Do the two time-domain packets occupy different frequencies, as two modes of one periodic transducer must?
- Q-5 (p. 8): Is the nanowire superconducting with 14 dBm applied, given a switching current near 18 µA?
- Q-6 (p. 7): Is Eq. A2 consistent with Eq. A1? How is S21 corrected by a one-port model?
- Q-7 (p. 4): How does a field computed at 120 GHz excite a mechanical response at 3.9 GHz?
- Q-8 (p. 3, 5): What are the pitch and acoustic wavelength, and does the meander's axial velocity match the SAW velocity?
- Q-9 (p. 5): Does the SEM agree with a 640 µm aperture?
- Q-10: Where is a control (no piezoelectric, a second delay length, or one transducer only)?
