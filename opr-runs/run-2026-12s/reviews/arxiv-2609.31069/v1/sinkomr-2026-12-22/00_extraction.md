# Extraction

## 1. Bibliographic header

- Title: Plasmonic Modes in hybrid Josephson Junction Arrays
- Authors (as printed): Alex Kirchner, Simon Feyrer, Vjeko Dimić, Johanna Berger, D. Curcio, G. Biasiol, Michael Prager, Matthias Kronseder, Dominique Bougeard, Nicola Paradiso, Christoph Strunk, Leandro Tosi
- Server: arXiv:2609.31069v1 [cond-mat.mes-hall], 25 Sep 2026 (title page dated September 28, 2026). Public. 12 pages.
- Landing page https://arxiv.org/abs/2609.31069v1: only v1 listed; no withdrawal, correction or retraction notice seen; no ancillary files seen.

## 2. Abstract (verbatim)

"We present microwave characterization measurements of Josephson junction arrays (JJAs) based on epitaxial Al-InAs quantum well heterostructure. The Josephson inductance of the constituent planar junctions can be derived by probing the low-energy plasmon modes of these devices. Applying an out-of-plane magnetic field gives rise to a Fraunhofer-like diffraction pattern, from which the current-phase relation and the effective transparency can be extracted. JJAs can be used to achieve high inductances, suitable for the implementation of quantum circuits. They also provide an excellent test-bed for studying the microscopic excitations of hybrid superconductor-semiconductor devices associated with the presence of Andreev states. Here, we demonstrate their tunability over a broad range of out-of-plane magnetic fields."

The listing abstract is the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): a schematic and heterostructure (10 nm Al / 10 nm InGaAs / 7 nm InAs / 9 nm InGaAs / 50 nm InAlAs); b SEM; c circuit; d dispersion at C0/CJ = 2/3; e layout.
- Fig. 2a (p. 3): device A at B = 0, resonances near 2.368 and 11.17 GHz (read ±0.005 GHz).
- Fig. 2b: device A, 0-8 mT. Zero-field frequency about 2.78 ± 0.03 GHz. Lobe apexes (field mT / frequency GHz, read ±0.03 / ±0.03): 1.25/1.62, 2.13/1.34, 2.98/1.15, 3.8/1.00, 4.57/1.00, 5.33/0.85, 6.14/0.82, 6.9/0.76, 7.72/0.72.
- Fig. 2c: device B (1000 and 200 junctions on one line); 1000j modes m = 0-5 at about 0.35, 1.2, 2.2, 3.3, 4.35, 5.4 GHz; 200j m = 0, 1 at about 1.1, 6.2 GHz; guides to the eye on the left half.
- Fig. 3a-c (p. 4): theory, Ic, LJ and "inverse squared" (axis 1/√LJ) for τ → 0, 0.4, 0.8, 0.99.
- Fig. 3d: device A normalised frequency with fit, τ ≈ 0.9385, LJ ≈ 180 pH; fit nodes at 0.765, 1.53 mT.
- Fig. 3e: extracted CPR (crosses) and fit; peak about 3.0 µA (data), 2.9 µA (fit), near 2.2 rad.
- Fig. 3f: device B with sinc overlay, "τ → 0", LJ ≈ 1.5 nH; nodes 1.0, 2.0 mT; second-lobe apex of data about 0.48 ± 0.02.
- Fig. 3g: "Expected sinusoidal CPR for device B", peak 0.05 (own ticks, no axis label; µA inferred from panel e).
- Fig. B.1, B.2 (pp. 6-7): interference schematics. Fig. C.1 (p. 7): central lobe of device A with extracted frequencies, 2.37 GHz at zero field, to 0.75 mT.
- Fig. C.2 (p. 8): two cooldowns of device A, zero field about 2.37 (cooldown 1) and 2.86 GHz (cooldown 2), τ ≈ 0.94 and 0.896.
- Eqs.: (1) ω0 = 1/(N√(LJ C0)); (2) LJ⁻¹; (3) interference integral; (4) sinusoidal; (5) Beenakker-Furusaki; (6) central lobe; A1-A2, B1-B11, C1.

## 4. Methods

- Samples: Sec. II: "We present results of two devices: A and B, fabricated from similar heterostructures." Device A: 300 islands, 282 working junctions (footnote [95]). Device B: two arrays, 1000 and 200 junctions (Fig. 2c). a = 1 µm, w = 3.1 µm, gap ≈ 100 nm, ground distance ≈ 2 µm, AlOx dielectric. Device B's Al grown without active substrate cooling ([98]). Abstract and conclusion give no sample list.
- Measurement: dilution refrigerator, T ≈ 20-100 mK; VNA S21; background from a higher-T and higher-field reference (A); two-power difference (B); warming above Tc before each field value.
- Analysis: resonance fit of [94]; C0 by conformal mapping [79]; two-parameter coupling model (App. A); two-parameter fit (τ, B0) of central lobe; offset field ±15 µT.
- Not stated: C0, CC, CJ, ω0, B0; fit uncertainties; Q values; powers; magnet calibration; which cooldown Figs. 2b and 3d show; kinetic and geometric inductance values.

## 5. Supplementary material

None separate; Appendices A-C are in the PDF. Ref. [102] is in preparation and not available.

## 6. Data and code availability

No statement.

## 7. Headline claims

LJ from plasmon modes (abstract; tier 1); CPR and τ extraction (abstract, tier 2); high inductance for circuits (abstract, tier 1); field tunability (abstract, tier 2); non-sinusoidal CPR of device A (conclusion, tier 2); τ ≈ 0.93 (Sec. V and conclusion, tier 2); JJA spectroscopy as a characterisation tool (conclusion, tier 2).

## 8. Open questions

- Q-1: Why does Fig. 2b start near 2.8 GHz and Fig. 2a at 2.37 GHz at zero field? (pp. 3, 8)
- Q-2: Why do the fitted periods (0.77, 1.0 mT) differ from Φ0/(a w) = 0.67 mT and from each other? (pp. 4, 6)
- Q-3: Does Fig. 3g's amplitude agree with LJ = 1.5 nH? (p. 4)
- Q-4: What supports a narrow transparency distribution? (p. 5)
- Q-5: How does N ≈ 123 change with cooldown and the 20% on LJ? (p. 5)
- Q-6: Where are the quality factors behind the vortex and loss statements? (pp. 2, 5)
- Q-7: Are CJ and "real part" in App. A meant to be C0 and imaginary part? (p. 6)
- Q-8: Where is the gate-tunability shown? (p. 5)
- Q-9: Is Ref. [102] needed for any claim? (p. 6)
