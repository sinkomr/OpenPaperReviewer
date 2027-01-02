# Phase 5: Methods deep-dive

## Topic 1: Gating geometry, field and density

**What the paper does.** One back gate; D/ε0 = ε_r V_bg/2d (p. 25). D and density are coupled, which the paper states; no density is given.

**What standard practice requires.** A comparison with a dual-gated phase diagram needs the density as well as D. Ref. 1 reports the FQAHE at low density with two gates and expects density-dependent screening [C-001].

**Assessment.** Gap. n = 2D/e gives 1.0–1.3e13 cm^-2 at 0.93–1.18 V/nm, against about 1e12 cm^-2 or less in Fig. 1.

**Claims affected.** B-02, B-03, D-02, D-03, E-07, E-09, F-02.

**What would close it.** A second gate or surface doping to vary D at fixed n.

## Topic 2: NanoARPES of the flat bands

**What the paper does.** 95 eV, 78 K, 40 meV resolution, spot below 1 µm; EDC peak positions traced in Fig. 4 (p. 26).

**What standard practice requires.** ARPES sees occupied states only, with the Fermi function and resolution shaping features near E_F [C-004].

**Assessment.** The spatial selection, the in-situ gating and the resolved gap are sound. Gap: no fit model or uncertainty for the traces; FCB variation of 4–9 meV is well inside the resolution; the visible FCB range tracks k_F = sqrt(πn).

**Claims affected.** C-03, D-02, D-03, D-04.

**What would close it.** Peak fits including the Fermi function and resolution, uncertainties, one momentum window for all fields.

## Topic 3: Valence-band shape and intensity

**What the paper does.** Traces an M shape (Fig. 4c–e) and compares with the model (ED Fig. 5c).

**What standard practice requires.** A comparison of magnitudes, with uncertainty on weak features.

**Assessment.** Shoulders are sound. The K-point peak is very weak, and the model depth (about 85–105 meV) is about three times the traced one (about 31 meV).

**Claims affected.** D-01, D-05, E-07.

**What would close it.** A second polarization or photon energy to recover weight at K.

## Topic 4: Model and quantum geometry

**What the paper does.** Ten-band single-valley model with parameters from ref. 24 [C-003], Berry curvature and trace ratio in a 0.1 Å^-1 window (Fig. 5).

**What standard practice requires.** Stated parameters, flatness and curvature-fluctuation measures, and saturation and uniformity treated separately [C-002].

**Assessment.** The Hamiltonian reproduces Fig. 5 in this review's diagonalization, and the idealness value is sound. Gaps: parameters not tabulated; Δ(D) not derived; the stated flatness minimum at 60 meV and the uniformity statement do not match the model's own output; Ω_k on p. 28 lacks a factor 2(v_F/γ1)^2 (dimensionless as written: for |u⟩ holomorphic in z = v_F(k_x − ik_y)/γ1 with norm 1/(1−|z|^2), Ω = 2(v_F/γ1)^2/(1−|z|^2)^2 in magnitude). The idealness is written |Ω|/Tr g in the main text and Ω/Tr g in the Methods.

**Claims affected.** E-02, E-03, E-05, E-06, E-08.

**What would close it.** Curves of width, curvature spread and idealness against Δ; a parameter table.

Recalculation of width (peak to peak of the FCB for |k| < 0.05 Å^-1, γ2 = 0) and mean idealness:

| Δ (meV) | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|---|---|---|---|---|---|---|---|---|---|
| FCB width (meV) | 122 | 102 | 84 | 66 | 49 | 32 | 16 | 5 | 15 | 30 |
| FCB idealness | 0 | 0.84 | 0.94 | 0.96 | 0.97 | 0.97 | 0.97 | 0.97 | 0.96 | 0.95 |
| FVB width along k_x (meV, γ2 = −10) | 22 | 31 | 42 | 54 | 66 | 80 | 94 | 108 | 121 | 135 |

Definition used, so the numbers can be repeated: Eq. 1 with a0 = 2.46 Å, γ = (2.96, 0.40, γ2, 0.11, 0.14) eV for (γ0, γ1, γ2, γ3, γ4), V_ISP = −0.049 eV, f(k) as on p. 27, γ2 in the (A, l)–(B, l+2) element; bands 6 (FCB) and 5 (FVB) of 10; g and Ω from the sum over the other nine bands; idealness weighted by area. γ2 is not determined by ref. 24, so 0 and ±10 meV were tried.

## Topic 5: Samples, replication and consistency between sections

**What the paper does.** Two devices; S1 for Figs. 2, 3, S2 for Fig. 4 (p. 25–26); four spots on S2 (ED Fig. 2).

**What standard practice requires.** Devices named with the data they carry.

**Assessment.** Largely sound: two devices agree and spot homogeneity is shown. Minor slips: ED Fig. 6 (a calculation) is listed as S2 data and ED Fig. 7 is omitted; the main text gives only S1's thickness beside S2's maximum field; p. 14 calls γ0 the out-of-plane and t0 the in-plane hopping, while p. 27 and ref. 24 use γ0 in-plane and γ1 out-of-plane; the ED Fig. 5 title lacks "and"; the ED Fig. 8 energy axis is labelled E−E_CNP while similar model panels say E−E_F.

**Claims affected.** B-01, B-05.

**What would close it.** Correct the lists and symbols.

## Topic 6: Availability

**What the paper does.** Data on request; no code statement; γ values by reference.

**What standard practice requires.** Deposited spectra and a parameter table.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit the gate series and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and extraction method | departs | Topic 2; C-02 |
| P-3 | Field and density calibration | departs | Topic 1; E-07 |
| P-4 | Field separated from doping | departs | Topic 1; D-02 |
| P-5 | Alternatives tested | departs | C-05; F-01 |
| P-6 | Processing described | not enough detail to tell | Topic 2 |
| P-7 | Conclusions matched to results | departs | F-02; F-03 |
| P-8 | Numbers recompute | departs | B-04; E-05 |
| P-9 | Figures match text, panels distinct | departs | E-02; E-05 (no repeated panels noticed) |
| P-10 | Devices and spots | complies | Topic 5 |
| P-11 | Occupied-state and Fermi-cutoff limits | departs | D-02 |
| P-12 | Shape change against resolution | departs | D-02 |
| P-13 | Weight separated from occupation | departs | C-03 |
| P-14 | Model magnitudes and mapping | departs | D-05; E-07 |
| P-15 | Trace condition and uniformity separate | departs | E-02; E-03 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed several (see 07_verification.md).
