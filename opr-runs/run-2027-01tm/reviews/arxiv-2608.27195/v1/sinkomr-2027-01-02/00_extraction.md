# Phase 0: Extraction

## 1. Bibliographic header

- Title: Terahertz anomalous Hall effect in magnetic Weyl semimetal Co3Sn2S2
- Authors (as printed): Ashutosh Singh, Hongjing Xu, Xielin Wang, Kohei Fujiwara, Atsushi Tsukazaki, Shengxi Huang, Andrey Baydin, Junichiro Kono, Alexey Belyanin
- Server: arXiv, cond-mat.mes-hall. Identifier: arXiv:2608.27195v1, submitted 27 Aug 2026. Publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2608.27195v1), fetched in this run. No ancillary files, no journal reference or DOI listed. Comments: "8 pages, 7 figures".
- No text addressed to a reviewer or an AI system was found.

## 2. Abstract (verbatim from the listing; same wording as the PDF)

Time-reversal-symmetry-broken Weyl semimetals are known to have at least two nodes in their electronic band structure, separated in momentum space and acting as sources and sinks of Berry curvature. This gives rise to a transverse Hall conductivity, known as the anomalous Hall effect (AHE), which, in the simplest two-node picture, is proportional to the momentum-space separation between the nodes in the zero frequency limit. In the recently discovered Weyl semimetal Co3Sn2S2, a giant AHE has been observed. However, experimental investigations in the low-energy regime, which directly probe quasiparticle excitations near the Weyl nodes, remain limited. Here, we present a systematic study of the intrinsic low-energy gyrotropic optical response of Co3Sn2S2 using terahertz spectroscopy combined with semianalytical calculations based on a physically intuitive effective model. Our results provide a robust and transparent explanation of the observed magnetooptical phenomena in terms of intrinsic gyrotropy arising from momentum-space separation of the Weyl nodes. Furthermore, quantitative comparison between experiment and theory places stringent constraints on the material parameters.

## 3. Figures, tables, equations

- Fig. 1, p. 2: crystal structure, reproduced from Ref. 23.
- Fig. 2, p. 2: model bands; b = 0.12 eV, t1 = 0.25 eV, t2 = 3 eV, a = 1 Å; node separation 0.4 Å−1.
- Eqs. 1–6, pp. 2–3: two-band Hamiltonian, Kubo formula with unspecified "spin degeneracy factor g", current operator.
- Fig. 3, p. 3: Re σxx, 0.25–2.5 THz, T = 5, 10, 20, 50, 100 K. (a) measured; (b) model (µ = 43 meV, γ0 = 7 meV, γ = 0.034 meV/K). Read from crops at 400 dpi (±200 Ω−1cm−1): measured at 2.4 THz about 200 (10 K) and about 2000 (5 K); model at 0.25 THz about 6050 (5 K) and 4600 (100 K).
- Fig. 4, p. 4: model Re and Im σxy, 0–70 THz, 5 and 50 K, Γinter = 10 meV. Re σxy(0) ≈ 1000 Ω−1cm−1; Re peak ≈ 1900 near 20.5 THz; Im peak ≈ 2150 near 24 THz; Re changes sign near 27.5 THz (±1).
- Eq. 7, p. 4: thin-film Faraday angle. Eq. 8: its real part.
- Fig. 5, p. 4: Re θF, 0.25–2.0 THz. (a) measured: about 145–190 mrad at low frequency rising to 225–250 mrad at 2 THz (±5 mrad); (b) model: 5–50 K about 133–163 mrad, 100 K about 172–193 mrad. d = 50 nm, ns = 1.6.
- Fig. 6, p. 5: model ratio Re σxy/Re σxx against µ and b at T ≈ 12 K; frequency not stated.
- Fig. 7, p. 7: µ(T) for a linear node, µ0 = 10, 30, 50 meV.
- Eqs. A1–A19, pp. 5–6: eigenstates, matrix elements, conductivity integrals, µ(T). Eqs. A20–A21, p. 7.

## 4. Methods

- Sample: not described. Film thickness d = 50 nm appears only in the Fig. 5 caption; a sapphire substrate is mentioned only as the reference (p. 7). One sample is implied; the list of samples is never given (abstract, methods, results and conclusion say only "Co3Sn2S2").
- Instrument: TOPTICA TeraFlash Pro THz-TDS, Lake Shore DryMag cryostat (p. 7). Setup details deferred to Ref. 32.
- Magnetization: 2 T applied at 250 K, removed at 50 K; measurements at zero field (p. 7).
- Polarimetry: one THz polarizer at ±45°; Ex, Ey from sum and difference; θF = arctan(Ey/Ex) (p. 7).
- σxx: Tinkham equation with bare sapphire as reference (p. 7).
- Processing: step-function cut of the time trace to remove the back-reflection (p. 3).
- Model: single node pair multiplied by 3; σxx uses intraband only (p. 3); parameters chosen by hand ("best fit", p. 4), no fit procedure.

Unstated: film growth and characterization; substrate thickness and orientation; magnetization state and Curie temperature of the film; number of samples and repeats; time window and cut position; uncertainties; whether field reversal was used; ns used in the Tinkham analysis; value of g; direction of the field relative to the light.

## 5. Supplementary material

None supplied; none referred to. Ancillary files: none.

## 6. Data and code availability

No statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Measured σxx spectra (C-01) | Fig. 3a | 2 |
| Measured Faraday rotation spectra (E-01) | Fig. 5a | 2 |
| Systematic study by THz spectroscopy and model (F-01) | abstract | 2 |
| Node separation explains the magneto-optics (F-02) | abstract | 2 |
| Model reproduces measured σxx and θF (F-03) | introduction, conclusions | 2 |
| Comparison places stringent constraints (F-04) | abstract, conclusions | 2 |

## 8. Open questions

- Q-1: What value of g is used in Eq. 5, and do the plotted values follow from it? (p. 3)
- Q-2: Does e²|Q|/(πh) agree with Ref. 3 for node separation Q? (p. 1)
- Q-3: Is ns = 1.6 right for sapphire at THz frequencies, and does it enter Fig. 3a? (pp. 4, 7)
- Q-4: Was a ±magnetization antisymmetrization or an above-Tc null measured? (p. 7)
- Q-5: Is µ held at 43 meV or temperature dependent in Figs. 3b and 5b? (pp. 3, 5)
- Q-6: How was the "best fit" made and how unique is it? (p. 4)
- Q-7: Do the Fig. 4 features agree with Ref. 22? (p. 4)
- Q-8: How do the measured θF values compare with Ref. 22 on films of the same compound? (p. 4)
- Q-9: At what frequency is Fig. 6 computed? (p. 5)
- Q-10: Why does the measured 10 K σxx fall far below the 5 K and 20 K curves at high frequency? (p. 3)
