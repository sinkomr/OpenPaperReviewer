# Phase 0: Extraction

## 1. Bibliographic header

- Title: Reducing TLS Losses in Superconducting Circuits Using Solid Neon
- Authors (as printed): A. Palmer, K. Matkovic, P. Russell, E. Helgemo, L. Delventhal, Y. Ashlea Alava, K. Zuo, S.N. Coppersmith, M.C. Cassidy
- Server: arXiv, quant-ph; arXiv:2611.15021v1, submitted 11 Nov 2026 (PDF dated November 13, 2026). Publicly available.
- Landing page https://arxiv.org/abs/2611.15021v1 opened 2026-12-26: no correction, withdrawal or retraction notice; no ancillary files.

## 2. Abstract (verbatim, from the arXiv listing; same wording as the PDF)

Two level systems (TLSs) are a major source of loss in superconducting devices, limiting the performance of qubits, detectors, and resonators. These defects arise from a range of sources, including surface oxides, crystal defects, as well as fabrication residues which are often difficult to remove. Using NbTiN coplanar waveguide resonators, we show that depositing and subsequently removing a solid neon film can significantly improve device performance. Analysis of the temperature and power dependence indicates that this enhancement arises from reduced TLS dissipation, which we attribute to the redistribution and removal of surface contaminants during neon deposition and evaporation. Atomic force microscopy images of contaminated hexagonal boron nitride flakes before and after neon exposure show that neon treatment can redistribute and remove surface residues. These results demonstrate a simple, non-destructive approach for mitigating TLS losses in superconducting devices and other sensitive materials that cannot withstand aggressive cleaning processes.

## 3. Figures, tables, equations

- Fig. 1 (p.2): (a) sketch of TLS sources; (b) 8 resonators: 1-4 w=6 um gap 5 um (red), 5-8 w=10 um gap 8 um (green); (c) example S21 fit, resonator 6.
- Eq. 1 (p.3): S21 notch model. Eq. 2: 1/Qi = 1/QTLS + 1/QQP + 1/Qother. Eq. 3: QTLS = QTLS0 sqrt(1+n/nc)/tanh(hbar w/2kT). Eq. 4: QQP. Eq. 5 (p.11): QTLS = QTLS0 sqrt(1 + n^b2/(D T^b1) tanh(hbar w/2kT))/tanh(hbar w/2kT).
- Fig. 2a (p.3): measured Qi at n~1e5, 20 mK, device A, at four stages. Read from 300 dpi crop (+-0.15e6): res 4 final ~9.1e6, res 1 final ~7.1e6, res 6 ~2.2e6, res 2 ~1.9e6; initial values all 0.25-0.75e6.
- Fig. 2b (p.3): dQi/Qi box plot. Device A dots (+-0.2): ~13.5, 9.2, 2.5, 1.6, 0.05, 0.0, -0.2, -0.35; mean diamond ~3.3; median ~0.85. Device B: max ~4.8, mean ~1.4.
- Fig. 3 (p.4): Qi vs n, resonators 1 (a) and 5 (b). Res 1 at n~1 (+-0.1e6): Cd1 ~0.63e6 (curve), Cd2 neon ~0.47e6, Cd3 no neon ~1.15e6, Cd3 neon ~1.3e6.
- Fig. 4 (p.5): Qi vs T, resonator 6: Cd2 neon (data to ~1 K only), Cd3 no neon, Cd3 neon. In (c) data at 4 K ~3.5e3, fitted curve ~3e4.
- Fig. 5 (p.6): Qi(t)/Qi(0) and QTLS(t)/QTLS(0), at n=1 (a,c) and 1e5 (b,d), for Cd1, Cd2 neon, Cd3 no neon, Cd3 neon.
- Fig. 6 (p.6): (a) cartoon; (b,d) AFM of hBN before/after neon, 5x5 um, 0-50 nm; (c,e) line cuts, 0-10 nm.
- Fig. S1-S3 (p.10-11): resonator layout, RF chain, wide sweep. Fig. S4 (p.13): 20 mK power sweeps and fits, all resonators. Fig. S5 (p.14): temperature fits for res 1, 2, 3, 5, 6. Fig. S6 (p.18): Qi at 4 K, res 1 and 6: bare ~1.2e4, neon ~4.5-5e3 (means).
- Table I (p.11): Cd1 15-16 Sep; Cd2 7-12 Feb; Cd2 neon 13 Feb-15 Apr; Cd3 30 Apr-20 May; Cd3 neon 21 May-2 Jun.
- Tables II-IV (p.15-17): fit parameters, 32 resonator-state fits. Table V (p.18): QTLS initial and final at n=1e5. Table VI (p.19): device B initial and final Qi at n~1e5 (units '000); 6 of 8 improved; state of "final" (neon or not) not stated.

## 4. Methods

- Device A: 40 nm NbTiN on 525 um high-resistivity Si, HF dip, e-beam lithography, SF6 RIE, NMP strip, O2 ash (p.10). Device B: 12 nm NbTiN on sapphire, same design (p.19).
- Sample lists: Sec. II (p.2): "We observed similar behaviour across two resonator samples measured in different setups." Intro (p.2): "replicated on an identical chip in a different dilution refrigerator setup". Appendix H (p.19): "A separate device was prepared using the same design, with 12 nm thick NbTiN film on a sapphire substrate." Appendix I: hBN flake on a separate FET-patterned NbTiN chip (one flake). Figures show device A except Fig. 2b (both) and Table VI (B).
- Measurement (p.10-11): dilution refrigerator ~20 mK, 60 dB input attenuation, HEMT ~37 dB, VNA, 20 mK to 4 K. Sample removed from fridge and cell between cooldowns (p.11).
- Neon (p.11): 5N gas in 2.1 bar volume doses through 0.18 mm capillary into cell at ~26 K; presence confirmed by frequency shift.
- Fits (p.11-12): 1934 sweeps, 1572 kept (exclusions: Qi uncertainty >20%, missing temperature, unstable temperature). lmfit weighted least squares; Qother often fixed; Tc bounded 10-17 K; model selected by R2. QTLS uncertainty from covariance (p.18).
- AFM (p.19): ScanAsyst-air tip; flake placed with polycarbonate tape and cleaned in chloroform.
- Left unstated: neon film thickness/dose per deposition; how photon number is calibrated; resonance frequencies and their shifts per state; Qc; which lab/setup measured device B and in what neon state; AFM image registration and handling between images; times under air between cooldowns.

## 5. Supplementary material

Appendices A-I are part of the PDF. Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Depositing and subsequently removing solid neon significantly improves performance (abstract; tier 2).
2. Device A improved on average to 4.3x initial Qi, device B to 2.4x (p.4; tier 2).
3. Almost a factor 2 at single photon and over an order of magnitude at high power (p.5; tier 2).
4. The enhancement arises from reduced TLS dissipation (abstract; tier 2).
5. It is due to redistribution/removal of surface contaminants (abstract, conclusion; tier 3).
6. Not from participation ratio or radiation-induced quasiparticles (p.5, p.7; tier 2).
7. AFM shows neon treatment redistributes and removes residues (abstract; tier 2).
8. A simple, non-destructive approach applicable to sensitive materials (abstract; tier 2).

## 8. Open questions

- Q-1: Are the 4.3x and order-of-magnitude figures taken with neon on the chip, and what remains after removal? (p.3-7)
- Q-2: Is the initial Qi=4.7e5 for resonator 1 (p.4) the cooldown 1 value? Fig. 5a and Fig. 3a suggest not.
- Q-3: Is QTLS comparable between fits with Qother fixed at 3e7 and fits with Qother 2.4e5-1e6? (p.15-17)
- Q-4: Which resonators are "wide gap"? Text (p.5) and Fig. 1 disagree.
- Q-5: Is device B "identical" (p.2) given it differs in film thickness and substrate (p.19)?
- Q-6: Does a 4 K comparison test radiation-induced quasiparticles? (p.4, p.18)
- Q-7: Do Fig. 6b and 6d show the same area? (p.6)
- Q-8: Is "cooling of the TLS bath" (p.2) tested anywhere?
- Q-9: Why do fitted curves miss the data above 1.5 K, e.g. Fig. 4c at 4 K? (p.5)
- Q-10: Is there a thermal cycle without neon as control for the third cooldown? (p.11)
- Q-11: Do unsaturated TLS losses lose their temperature dependence when lifetimes are short, as stated on p.5?
- Q-12: Is ref. [23], on hydrogen, correctly cited for noble gases? (p.1)
- No text addressed to a reviewer or AI system was found.
