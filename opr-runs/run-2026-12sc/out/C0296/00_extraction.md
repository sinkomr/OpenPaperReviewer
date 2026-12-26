# Extraction

## 1. Bibliographic header

- Title: Engineering multi-photon dissipation with a dc-voltage-biased Josephson junction
- Authors: Marco Paradina, Ambroise Peugeot, Roberto Negrin, Oscar Novat, Tristan Villain, Anil Murani, Jean-Loup Ville, Sébastien Jezouin, Raphaël Lescanne, Audrey Bienfait, Benjamin Huard
- Server: arXiv:2608.31154v2 [quant-ph] (v1 31 Aug 2026; v2 25 Sep 2026). Public: yes. 28 pages including supplement.
- Landing page (https://arxiv.org/abs/2608.31154v2): no correction or withdrawal notice. Comment: v2 "provides an independent determination of the single photon loss rate and details about the model used in Fig. 4c". No ancillary files.

## 2. Abstract (verbatim)

"Multi-photon dissipation – a key resource for bosonic qubits – is usually realized by parametrically pumping a Josephson coupler at the cost of spurious nonlinear terms. Here we instead engineer it using a dc-voltage-biased SQUID, such that these parasitic terms average out. We activate the conversion of one, two, or four photons of a high-Q mode into a single photon of a lossy mode. We characterize the two-photon dissipation by Wigner tomography, establishing dc-biased junctions as a resource for reservoir engineering and a viable route to cat-qubit stabilization."

The listing's abstract is the same apart from dash typography.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): level scheme and circuit.
- Eqs. (1)-(3) (p. 2): Hamiltonian, gn = EJ φa^n φb/(2ħ n!), κn = 4gn²/κb.
- Fig. 2 (p. 3): (a) |rb| vs flux, 1-to-1; 2g1/2π ≈ 85 MHz at |cos| = 0.2 (read 85 ± 5 MHz). (b) |rb| at |cos| = 0.024; minimum data about 0.04, curve about 0 (±0.02). (c-e) 1-, 2-, 4-photon lines at EJ/h = 0.2, 0.4, 0.5 GHz, V ≈ 7.3, 1.1, 17.9 µV.
- Fig. 3 (p. 4): pulse sequence; Wigner functions at EJ/h = 2.5 GHz; n̄(τ), control κa = (3.1 ± 0.1 µs)⁻¹, two-photon fit κ2/2π = 0.48 MHz. Late data about 0.1 at 1.6 µs, curve about 0.05.
- Eq. (4) (p. 4): semiclassical n̄(t).
- Fig. 4 (p. 4): (a) n̄(τ) at five EJ; g2max/2π = 18.2 ± 0.5 MHz. (b) κ2 (two amplitudes), 4g2²/κb, κa vs cos². (c) memory spectroscopy vs V at EJ/h = 0.6 GHz; inset κφ.
- Table S1 (p. S2): ωa/2π = 4.0429 GHz, ωb/2π = 7.56 GHz, EJmax/h = 13 ± 2 GHz, ε = 0.016 ± 0.005, φa = 0.18, φb = 0.21, σJ/2π = 1.5 MHz, T1 = 3.1 µs, κb/2π = 85 ± 5 MHz.
- Figs. S3-S7: flux spectroscopy, emission calibration, asymmetry, Re Z, bias-line mode (227 MHz, 14 MHz width).
- Eqs. (S6), (S7), Fig. S8 (p. S9): g1/2π = 3, 6, 10 (±1) MHz at |cos| = 0, 0.058, 0.110.
- Figs. S9-S10: memory reflection (Qbuff = 4×10⁶, Qtot = 8×10⁴), thermal qubit spectrum (600 mK).
- Eqs. (S13)-(S18), Figs. S11-S12: idler loss, filter impedance, Stark shifts.
- Tables S2, S3, Figs. S13-S16: two-mode fit; A = 1.131 ± 0.009; κa, κφ per flux (κa/2π 0.064-0.815 MHz; κφ/2π 8.8×10⁻⁴-12.1 MHz); K/2π ≲ 10 kHz at |cos| = 0.036.

## 4. Methods

- One device: Ta on sapphire, Al junctions, λ/4 buffer and memory joined at a SQUID, transmon with χ/2π = 1.51 MHz; 8 mK.
- dc bias through attenuated coax with 3.4 µF filter; voltage calibrated by Josephson emission.
- Buffer VNA reflectometry; memory Wigner tomography (420 ns sequence); memory spectroscopy by selective π pulse.
- Data: 29 n̄(τ) traces at ten flux points (0.016 ≤ |cos| ≤ 0.439, n̄(0) 0.75-7.52); tomography movies at n̄(0) = 4.1 (20 frames, 51×51); Kerr movie at |cos| = 0.036 (38 frames, n̄(0) up to 9.4).
- Processing: axis rescaling c(Φ) from vacuum (measured three months later) times fitted A; correction for decay during tomography; weighted least squares with dynamiqs; fixed κa from parity fits.
- Not stated: probe powers for Fig. 2, number of averages/shots, fit parameters of Fig. 2b, parity traces, data for the zero-EJ Kerr bound.

## 5. Supplementary material

Included in the same PDF and read. Its reference list is separate. No ancillary files.

## 6. Data and code availability

None stated.

## 7. Headline claims

A-01 (tier 2), B-01 (2), E-01 (3), E-02 (2), E-03 (2), E-04 (3).

## 8. Open questions

- Q-1: Does Eq. (S7) with the quoted g1 and σJ reproduce Fig. 2b? (p. 3)
- Q-2: Do the Fig. S8 swap rates agree with Fig. 2a? (p. S9)
- Q-3: Which model gives κa when two-photon loss is on? (p. S11)
- Q-4: κa/2π = (1.1 µs)⁻¹: is the 2π intended? (p. 4)
- Q-5: Is "state-of-the-art" supported by any comparison? (p. 5)
- Q-6: Table S3 caption says κ values at 0.088 and 0.036 are interpolated; which were, given fitted points with uncertainties there and Fig. S15 showing a fit at 0.088? (p. S17)
- Q-7: Is the bias-line mode 758 or 766 MHz? (p. 4, p. S13)
- Q-8: Is Eq. (S16)'s prefactor consistent with Eq. (S15)? (p. S12)
- Q-9: Does the self-Kerr bound test any EJ dependence? (p. S18)
- Q-10: The paper states that Claude models were used to improve readability and to derive Eq. (S7). No text addressed to a reviewer or AI system was found. Is Eq. (S7) correct? (p. S9)
