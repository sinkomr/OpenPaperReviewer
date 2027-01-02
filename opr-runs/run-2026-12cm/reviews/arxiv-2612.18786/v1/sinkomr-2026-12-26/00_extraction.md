# Phase 0: Extraction

## 1. Bibliographic header

- Title: Unveiling the ultrafast multicomponent decay dynamics of Frenkel excitons at an organic semiconductor/metal interface
- Authors as printed: Wibke Bronsch, Kristof Zielke, Malte Wansleben, Sebastian Baum, Ebrahim Ghanbari, Thorsten Wagner, Cornelius Gahl, Martin Weinelt
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2612.18786v1, submitted 11 Dec 2026. Publicly available. 25 PDF pages: main text and Supporting Information (SI).
- Notices: none shown on https://arxiv.org/abs/2612.18786v1 (opened 2026-12-26). No ancillary files listed. No published version known from that page.

## 2. Abstract (verbatim)

"Understanding how excitons relax at organic–metal interfaces is key to designing efficient hybrid semiconductor devices. Here we combine differential reflectance and time-resolved two-photon photoemission of α-sexithiophene films on Au(111) and model the exciton dynamics within a rate-equation framework that includes interfacial charge and energy transfer, long-range Förster migration, and exciton–exciton annihilation. By fitting interface- and bulk-related processes, we disentangle the competing decay channels and pinpoint the time windows where each process dominates. An important ingredient for transport and efficient exciton-exciton annihilation is delocalization, with a Förster radius spanning several molecules. Mapping exciton lifetimes as a function of distance from the electrode reveals how proximity to the metal converts long-lived excitations into rapidly quenched states. This yields a distance-resolved picture of exciton relaxation that can guide the engineering of hybrid interfaces for optoelectronic applications."

The arXiv listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 3): molecule, growth cartoon, p-polarized -ΔR/R0 during growth (1 to 10 ML). Peaks near 2.3 and 2.5 eV; sign change near 3.0 eV.
- Fig. 2 (p. 4): (a) 10 ML 2PPE map, hν1 = 2.32 eV, hν2 = 4.19 eV; long-lived state at E_fin - E_F = 5.3 ± 0.1 eV, E - E_F = 1.1 ± 0.1 eV. (b) t = 0 spectra at 2.10, 2.32, 2.47 eV; peak at 1.1 eV for 2.32 and 2.47 eV, none for 2.10 eV. The text mentions a "gray shaded energy region" in (b); the figure has two dotted lines at 0.8 and 1.4 eV.
- Eq. 1, 2 (p. 6): layer rate equations. k_i = Γ/((i-0.5)d)^3; k_S = 1/τ_rad; k_D = D_eff/d^2; k_Q(t) = 4π·1.411 (k_S D_eff^3 R_ee^6)^(1/4) + 2π (π k_S R_ee^6)^(1/2)/(3 √t). N1 = N2 = 0; layer 3 has an extra k_CT.
- Model inputs (pp. 6-7): d ≈ 3 Å; Γ = 4 Å^3/ps; τ_rad = 700 ps; τ_h = 1 ps, "D = τ_h^-1·d^2 = 6·10^-4 cm^2/s"; 12·10^-4 cm^2/s for curves without EEA; R_ee ≈ 15 nm; n_e = 5·10^18 cm^-3; detection weight "exp(−0.1/(n − i))"; 80 fs cross-correlation; Poisson heights centred on 12 (6 ML) and 15 (10 ML) layers. k_CT: no value given.
- Fig. 3 (p. 5): (a) exciton traces for 3, 6, 10 ML, 2.47 eV pump, with model curves; label ρ_ex = 5·10^18 cm^-3. Read from the 300 dpi crop (reading uncertainty about ±15 % on the log axis): 10 ML data ≈ 0.23 at 5 ps, 0.10 at 20 ps, 0.055 at 45 ps; 6 ML ≈ 0.055 at 20 ps, 0.02 at 45 ps; 3 ML at 0.5 ps ≈ 0.011 (data) against ≈ 0.03 (model). The dotted (no-EEA) curves start near 0.14 (10 ML) at t ≈ 0, not at 1. (b) process cartoon.
- Fig. S1 (SI p. 2): raw data, about 20 % intensity loss over about 10^3 s, exponential correction, background subtraction.
- Figs. S2, S3 (SI p. 3): linear background under the exciton peak, 6 ML.
- Fig. S4 (SI p. 4): maps for 1, 3, 6, 10 ML.
- Fig. S5, S6 (SI p. 5): t = 0 spectra; 1 ML decay τ = 60 ± 5 fs.
- Fig. S7, Table 1 (SI p. 6): DRS fit with 6 Lorentzians, about 4 % absorption at 10 ML.
- Eq. S3 (SI p. 7): n_ph = 4.7·10^13 cm^-2; 2D density 1.9·10^11 cm^-2 = 0.0019 nm^-2 per layer; molecular density 0.56 nm^-2; "≈0.6 %"; n_e ≈ 6·10^18 cm^-3.
- Fig. S8 (SI p. 8): 10 ML, D = 6·10^-4 cm^2/s, n_e = 5·10^18 cm^-3. Read from the plot (±10 %): complete model ≈ 0.23 at 5 ps and 0.058 at 50 ps; without direct EEA ≈ 0.85 and 0.27; without any EEA ≈ 0.92 and 0.55. Text: A ≈ 8·10^-3 nm^3/fs, B ≈ 5 nm^3/√fs, equality at 390 ps.
- Eqs. S4-S46 (SI pp. 8-14): derivation. Fig. S9 (SI p. 14): insensitivity to EEA layer weights.

## 4. Methods

Samples: "a nominal coverage of 10 ML" (DRS, Fig. 2); "3, 6, and 10 ML coverage" (dynamics, Fig. 3); "1, 3, 6 and 10 ML" (SI, Fig. S4); "up to 10 monolayer thick films" (introduction); "up to 10 ML" (conclusion). Data are shown for 1, 3, 6, 10 ML (2PPE) and growth up to 10 ML (DRS).

- Deposition from a Knudsen cell at 533 K onto room-temperature Au(111); PEEM monitoring; coverage calibrated by thermal desorption (p. 4).
- DRS: Xe lamp, 65° incidence (p. 2).
- tr-2PPE: 300 kHz Ti:sapphire with two OPAs; pump 2.10, 2.32, 2.47 eV; probe 4.19 eV; hemispherical analyzer, 25 eV pass energy; sample at 120 K (p. 4). 45° incidence, pump power 2.7 ± 0.2 mW, spot A = (4.85 ± 0.33)·10^4 µm^2 (SI p. 7).
- Processing: exponential intensity-loss correction; subtraction of negative-delay background; linear background under the exciton peak up to 1 ps with rescaling at 0.8-1.0 ps (SI pp. 1-3).

Not stated: number of samples or films per coverage; repetitions of the coverage series; probe fluence; any pump-fluence series; k_CT; how R_ee was fitted and its uncertainty; boundary condition at the vacuum surface; how model curves were normalised (in particular the dotted curves of Fig. 3a); spot-size definition (radius, FWHM).

## 5. Supplementary material

The SI is in the same PDF. No item referred to in the main text is missing. The main text's SI cross-references "Figs. S2 and S3" (for the wetting layer) and "Fig. S4" (for the 60 fs decay) do not point to the matching figures (S4/S5 and S6 do).

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. The long-lived state is the directly excited Frenkel exciton (p. 4; tier 1).
2. Resonant excitation at the band edge populates it; the transport gap need not be overcome (Conclusions; tier 2).
3. EEA accounts for the rapid sub-ps decay (Conclusions; tier 2).
4. The decay at tens of ps is set by diffusion to the interface sink (p. 7; Conclusions; tier 2).
5. Fitting disentangles the channels and their time windows (abstract; tier 2).
6. Data are described with R_ee ≈ 15 nm (p. 7; tier 3, well above usual Förster radii).
7. Delocalization is an important ingredient (abstract; Conclusions; tier 3).
8. Lifetimes mapped against distance from the metal (abstract; tier 2).

## 8. Open questions

- Q-1: Does τ_h = 1 ps with d = 3 Å give 6·10^-4 cm^2/s (p. 6)?
- Q-2: Is 0.0019/0.56 equal to 0.6 % (SI p. 7)?
- Q-3: Which exciton density applies, 5 or 6·10^18 cm^-3 (p. 7; SI p. 7)?
- Q-4: Does 15 nm correspond to five or six molecules (p. 7; Conclusions)?
- Q-5: Does exp(−0.1/(n − i)) decrease with distance from the vacuum surface (p. 6)?
- Q-6: Why do the dotted curves of Fig. 3a differ from the no-EEA curve of Fig. S8?
- Q-7: Is a three-dimensional annihilation rate applicable to a film thinner than R_ee?
- Q-8: Is there a pump-fluence series to identify annihilation?
- Q-9: Where is the lifetime-versus-distance map the abstract mentions?
- Q-10: What is k_CT, and can a 50 fs decay be separated from an 80 fs cross-correlation and a 60 fs substrate background (p. 7)?
- Q-11: Is the interlayer distance source (ref. 34) a study on Au(111)?
- Q-12: Do the SI values of A and B agree with R_ee = 15 nm (SI p. 8)?

No text addressed to a reviewer or an AI system was found.
