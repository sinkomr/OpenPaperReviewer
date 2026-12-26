# Phase 0: Extraction

## 1. Bibliographic header

- Title: The nature of the "pseudogap" in the insulating phase of highly disordered superconductors
- Authors as printed: Mark Nikolaevsky, Abhisek Samanta, Nandini Trivedi, Aviad Frydman
- Server: arXiv cond-mat.supr-con; identifier arXiv:2608.12508v1, submitted 12 Aug 2026 (date on the PDF: August 14, 2026). Publicly available.
- Notices: arXiv abstract page (https://arxiv.org/abs/2608.12508v1) read on 2026-12-26: no comment, withdrawal, correction or ancillary files; only v1 in the submission history.

## 2. Abstract (verbatim)

Disordered thin films undergoing a superconductor–insulator transition provide a controlled setting for studying pseudogap physics in the absence of competing electronic orders. Although theory predicts that local Cooper pairing can survive deep into the insulating phase, direct spectroscopic confirmation has remained experimentally inaccessible because tunneling measurements in highly insulating films require ultra-high-resistance junctions and picoampere current sensitivity. Here we combine ultra-high-resistance planar tunneling spectroscopy on amorphous indium oxide films with quantum Monte Carlo simulations of the attractive Hubbard model to probe the single-particle excitation spectrum deep in the insulating regime. We find striking agreement between experiment and theory: the single-particle gap not only survives across the superconductor–insulator transition, but increases substantially with disorder, reaching values more than twice those observed on the superconducting side. With increasing temperature, the gap fills rather than closes, while coherence peaks are suppressed and spectral weight redistributes to energies far exceeding the gap scale. Our results provide direct quantitative experimental confirmation of the theoretically predicted Cooper-pair insulating state with localized Cooper pairs and establish a unified connection between the pseudogap above Tc and the insulating gap as manifestations of pairing without global phase coherence.

The arXiv listing has the same text (with "$T_c$" in TeX).

## 3. Figures, tables, equations

- Fig. 1a, p.2: normalized dI/dV at 2 K, two disorder states of "the same sample". Read at 400 %: red (more disordered) minimum 0.14 +/- 0.02, half-depth at about +/-1.3 +/- 0.1 mV, no coherence peaks; blue minimum 0.24 +/- 0.02, half-depth about +/-0.55 +/- 0.1 mV, peaks near +/-1.2 mV. Inset: blue R(T) stays near 2.7 kOhm and turns down at low T; red rises above 10 kOhm; dashed line 6.45 kOhm.
- Fig. 1b, p.2: fitted Delta0 (meV) vs R at 10 K (kOhm). Ten markers (nine filled, one open), no error bars. Readings (+/-0.1 kOhm, +/-0.03 meV): (1.5, 0.70, open), (2.2, 0.65, circled), (4.0, 1.36), (6.1, 1.51), (6.5, 1.49), (6.7, 1.35), (8.4, 1.75), (8.5, 1.96), (9.6, 2.15, circled), (10.5, 2.08). About seven distinct marker colours.
- Fig. 1c, p.2: calculated N(omega) map, U = 2t, V/t 0 to 5.
- Fig. 1d, p.2: E_gap/t vs V/t for U = 1.5, 2, 3, 4 and rho_s for U = 4. At V = 0 all four gaps are 0.40 +/- 0.02. At V/t = 5: 1.00 (U=1.5), 0.64 (U=2), 0.52 (U=3), 0.69 (U=4). Minima about 0.25 to 0.3 near V = 1. rho_s/t about 1.4 at V = 0, zero at V = 2.
- Eq. 1, p.2: attractive Hubbard Hamiltonian with onsite disorder.
- Fig. 2a, p.3: normalized dI/dV at 1.5, 2.5, 3.5, 4.5, 5, 6 K for one sample (not identified). Zero-bias values about 0.26, 0.51, 0.90, 0.95, 0.98, 0.99 (+/-0.01). At 1.5 K half-depth about +/-0.5 +/- 0.05 mV.
- Fig. 2b, p.3: DQMC N(omega), V/t = 2.5, T/t up to 2.5; U not stated. Low-T maxima near omega/t = -1.0 and +1.15; a dip is still visible on the curve near T/t = 1.9.
- Fig. 2c, p.3: normalized low-energy weight vs T (K) (symbols, several samples) and vs T/t (DQMC line). The two axes correspond as T/t = T(K)/2.5.
- Fig. 3a,b, p.4: DQMC N(omega) at V/t = 0.5 and 6, T/t = 0.1 and 2.5; U not stated. Fig. 3c: omega_max/t from 1.0 (V=0) to 7.9 (V/t=6).
- Fig. 3d, p.4: G(0T)/G(9T) at 1.5 K and 6 K against "Log(omega)", 1e-4 to about 1, no unit. 1.5 K: 0.35 at 1e-4, reaches 1.0 near 4e-4, about 1.01 at 1e-2, about 1.11 at the upper end. 6 K: 1.00 +/- 0.01.
- Fig. 4, p.5: schematic of islands.
- Fig. 5, p.7: raw dI/dV at 0 T and 9 T, 2.5 K, +/-15 mV. Zero bias 0.30e-7 (0 T), 0.55e-7 (9 T); 2.70e-7 vs 2.67e-7 at 15 mV; units of dI/dV not stated. The 9 T curve itself falls by a factor of about 4.8 from 15 mV to 0.
- Fig. 6, p.7: G(0T)/G(H) at V = 0, parallel: 0.60, 0.27, 0.14, 0.11 at 3, 5, 7, 9 T; perpendicular: 0.15, 0.09, 0.09, 0.09. Sample and temperature not stated.
- Fig. 7, p.8: R(T)/R(10 K) for samples 1, 2, 3, 5; annealing stages 3 + 2 + 2 + 2 = 9 curves.
- Fig. 8, p.9: DQMC N(omega), U/t = 4: (a) T/t = 0.1, V/t 0.1 to 6; (b) V/t = 0.5, T/t 0.1 to 0.5.
- Eqs. B1, B2, p.7-8: Green function and analytic-continuation relation.

## 4. Methods as stated

- Samples (pp.2, 7): a-InO evaporated at 2 to 5e-5 mbar O2; InO/AlO/Al planar junctions; junction resistance up to 100 MOhm, required at least 100 times the sample resistance; anneal steps at 80 C.
- Sample counts: p.2 "nine measured films"; Fig. 1b caption "Each sample is shown in a different color"; App. A (p.7) "Four samples were measured"; Fig. 7 shows four samples. Figures with data: 1a (one sample, two states, per caption; "two insulating samples" per text), 1b, 2a (one), 2c (several), 3d (one), 5 (one), 6 (one), 7 (four). The abstract and summary give no count.
- Measurement (p.7): lock-in, 0.1 mV ac, dc -100 to 100 mV, FEMTO DDPCA-300, He4 cryostat, 1.5 to 10 K, up to 9 T; spectra normalized by the 9 T spectrum at the same temperature.
- Gap extraction (pp.2, 7): fit to the Dentelski et al. model [40].
- Simulation (p.7): DQMC, L = 8 to 16, 20 disorder realizations, up to 1e6 steps, maximum-entropy continuation; gap defined as peak-to-peak separation.

Left unstated: film thickness; area and resistance of each junction; Al thickness and its Tc; fit function, fit range, fit parameters, fit quality and uncertainties of Delta0; which sample appears in Figs. 2a, 3d, 5, 6; electron density (filling) in the simulations; U used for Figs. 2b, 3a-c; definition and normalization of rho_s; how t was mapped to kelvin; units on Fig. 3d and Fig. 5 ordinate.

## 5. Supplementary material

The text refers to "Supplementary Material" for sample preparation, the fit model and DQMC details. None is attached and the arXiv record has no ancillary files. Appendices A to C cover part of it; they contain no fit details and refer to refs. [37,38] for preparation. No published version is known to this review.

## 6. Data and code availability

No statement.

## 7. Headline claims

B-04 gap survives across the SIT (tier 1); B-05 gap more than doubles with disorder (tier 3); D-02 gap fills rather than closes (tier 2); E-01 spectral weight moves far above the gap (tier 2); F-01 agreement between experiment and theory (tier 2); F-02 confirmation of the Cooper-pair insulator (tier 3); F-03 unified connection with the pseudogap above Tc (tier 3); B-02 monotonic growth with R (tier 2). Ids are those of the registry.

## 8. Open questions

- Q-1 (pp.2,7): How many films were measured: nine or four?
- Q-2 (p.2): Are the Fig. 1a spectra from one sample or two, and is the blue state insulating?
- Q-3 (p.2): What is the open marker in Fig. 1b?
- Q-4 (p.2): What are the uncertainties and fit parameters of Delta0?
- Q-5 (p.2): Why is the gap at V = 0 the same for U = 1.5t and 4t?
- Q-6 (p.7): Is the gap in Fig. 1d a peak-to-peak separation or a gap edge?
- Q-7 (p.3): Which sample is in Fig. 2a?
- Q-8 (p.3): How was T/t matched to kelvin in Fig. 2c?
- Q-9 (p.4): What are the units of the Fig. 3d abscissa, and how does it fit a +/-100 mV sweep?
- Q-10 (p.7): Does Fig. 6 test thermal filling at zero field?
- Q-11 (p.2): How do these gaps compare with the about 0.7 meV reported earlier in insulating InO [37]?
- No text addressed to a reviewer or AI system was found.
