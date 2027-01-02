# Phase 0: Extraction

## 1. Bibliographic header
- Title: Coherent canted ferrimagnetism and higher-order anisotropy in the nodal-line magnetic semiconductor Mn3Si2Te6
- Authors as printed: Chang-woo Cho, Beomtak Kang, Ildo Choi, Jitae Gwak, Jisung Lee, Seung-Young Park, Seyoung Kwon, Sungkyun Park, Joonyoung Choi, Younjung Jo, Benjamin A. Piot, Jun Sung Kim
- Server: arXiv:2603.19673v1 (cond-mat.str-el), 20 Mar 2026; 15 pages; publicly available.
- Notices: none found on https://arxiv.org/abs/2603.19673v1 (no withdrawal, no ancillary files).
- Experimental paper (new torque, ESR and susceptibility measurements): in scope for this batch.

## 2. Abstract (verbatim from the PDF; the listing abstract has the same content)
     The interplay between magnetic order and electronic topology in van der Waals materials
enables extreme responses to external stimuli. The nodal-line semiconductor Mn3Si2Te6
exemplifies this, exhibiting colossal angular magnetoresistance (CAMR) where resistivity
changes by orders of magnitude upon rotating the magnetic field. While this phenomenon
implies a profound coupling between spin orientation and charge transport, the microscopic
magnetic potentials driving spin orientations remain elusive. Here, we combine thermodynamic
torque magnetometry and electron spin resonance spectroscopy to reconstruct the magnetic
anisotropy energy that controls magnetization rotation in Mn3Si2Te6. We show that low-
temperature ground state is a coherent canted ferrimagnet stabilized by competing second- (K1)
and fourth-order (K2) magnetic anisotropy. Crucially, torque requires a substantial symmetry-
allowed sixth-order term (K3), which provides near-plane stiffness and sustains canting at high
fields. Using the resulting anisotropy parameters, we compute the non-linear relation between
field angle 𝜃𝐻 and magnetization angle 𝜃𝑀 and reparameterize CAMR in terms of 𝜃𝑀
providing a concrete magnetic basis for how sharp angular transport features can emerge near
the in-plane configuration.

## 3. Figures, tables, equations
- Fig. 1 (p.10), Sample#1: (a) setup; schematic draws the vertical axis as [100] and an in-plane axis as [001]; (b) tau/H vs theta_H, 0.8 T, 2-90 K; (c) polar d(tau/H)/dtheta_H, extrema near 97 and 262 deg (arrows); (d) dchi/dT, Tc = 78 K.
- Fig. 2 (p.11), Sample#2 as labelled: (a) polar derivatives 2-85 K, 0.5-9 T; the 2 K arrow runs from 0.5 T (outer, black) to 9.0 T (inner, red), the caption says "0.5 to 9 T (red to black)"; (b-d) traces at 5, 20, 40 K with two maxima; at 5 K near 70/108 deg at low field and 77/102 deg at 9 T (+/-2 deg); (e) theta_c(T,H) surface.
- Equation (p.4, unnumbered): F = K1 sin^2 theta_M + K2 sin^4 theta_M + K3 sin^6 theta_M - MH cos(theta_H - theta_M), theta measured from c.
- Fig. 3 (p.12): (a-c) ESR maps at 5 K, theta_H = 90, 80, 0 deg with red dashed "fitted" lines; in (a) the line reaches about 35 GHz at 0.2 T, 47 GHz at 0.4 T, 59 GHz at 0.6 T (+/-3 GHz). (d) theta_c from torque: 5 K 16.4 / 14.4 / 12.5 deg at 2 / 5 / 9 T; all values lie in 5-19 deg (+/-0.3). Orange diamonds ("ESR K1-K2 model"): 22.4, 15.5, 4.7 deg at 5, 20, 40 K. Blue "simulation" curves (axis "a.u."): solid (0 T) 23.5 deg falling to 9; dashed (15 T) 17.5 to 20.7 to 1. (e) K/M in T:

| T | K1/M | K2/M | K3/M |
|---|---|---|---|
| 5 K | -2.40 +/- 0.25 | 1.40 +/- 0.15 | 0.92 +/- 0.2 |
| 20 K | -2.24 +/- 0.5 | 1.20 +/- 0.45 | 1.13 +/- 0.12 |
| 40 K | -1.42 +/- 1.15 | 0.72 +/- 0.85 | 1.11 +/- 0.12 |

(values read from the panel, +/-0.03 T; error bars read +/-0.05 T; K1, K2 at 5 K also in text p.5)
- Fig. 4 (p.13): (a) rho_ab(theta_H) at 1-7 T, data of ref. [9]; temperature not stated. (b) computed theta_M(theta_H), 1-9 T: at theta_H = 0 about 82, 69, 54, 36 deg (+/-2) at 1-4 T and 0 at higher fields; all curves cross near (97, 96) and (263, 264) deg; 1 T curve runs 82 to 108 deg over theta_H 0-180. (c) ln(rho/rho0) vs cos theta_M at 1, 2, 3, 5 T (7 T not shown); red lines slope -47.9; 1 T data end at cos = 0.222, 2 T at 0.437, 3 T near 0.59; inset vs cos theta_H.

## 4. Methods
- Samples: "All crystals used in this study (Sample #1 to #4) were selected from the same growth batch" (p.8). Data shown: #1 (Fig. 1b-d), #2 (Fig. 2a; panels b-e not labelled), #3 ESR (Fig. 3), #4 torque "in maintext and Supplementary Information Section 2" (p.8) but no main-text figure is labelled #4. Abstract and conclusion give no sample list.
- Flux growth Mn:Si:Te = 1:2:6 (p.8). Torque: piezoresistive cantilever; vector magnet to 0.8 T (#1); CFMS and 9 T PPMS with rotator (#2, #4); 2-90 K. SQUID MPMS3. ESR: 1-60 GHz, bolometric phase, custom setup [22] (pp.8-9).
- theta_c = half the separation of the two extrema of d(tau/H)/dtheta_H near in-plane (p.4, Fig. 2 caption).
- Fits: ESR global fit at 5 K with Smit-Beljers (pp.4-5); K3/M from least squares on theta_c(H) at 5, 20, 40 K (p.6); details in SI Sections 4-6.
- Unstated: derivative/smoothing procedure; torque background and gravity subtraction; demagnetization; value of M; how K1, K2 at 20 and 40 K were obtained from H//ab points alone; uncertainty method; g for theta_H = 80 deg; the hysteresis correction of Fig. 4c; temperature of the transport data; number of sweeps.

## 5. Supplementary material
None supplied; none in arXiv ancillary files; no published version found. Referred to: Fig. S1 (hysteresis), SI Section 2 (reproducibility), 4 (ESR fit), 5 (K3 fit), 6 (theta_c simulation).

## 6. Data and code availability
No statement.

## 7. Headline claims
1. Low-temperature state is a coherent canted ferrimagnet stabilized by competing K1, K2 (abstract), tier 2.
2. Torque requires a substantial sixth-order term K3 (abstract, conclusion), tier 2.
3. K3 provides near-plane stiffness and sustains canting at high fields (abstract), tier 2.
4. ESR fit gives K1/M, K2/M (p.5, conclusion), tier 2.
5. K1<0, K2>0, K3>0 give a quantitative description (p.6), tier 2.
6. theta_M(theta_H) computed from the extracted parameters (abstract, Fig. 4b), tier 2.
7. This gives a magnetic basis for sharp angular transport features (abstract), tier 2.
8. Results establish a quantitative magnetic basis linking canting, anisotropy and transport (conclusion), tier 2.

## 8. Open questions
- Q-1: Do the quoted K1-K3 reproduce the measured theta_c? (p.6, Fig. 3d,e)
- Q-2: Do the quoted K1, K2 reproduce the red ESR lines? (Fig. 3a-c)
- Q-3: How does a uniaxial F give a finite resonance frequency for H//c below saturation? (p.5)
- Q-4: Does 2|K1|/M = 4.8 T agree with the reported c-axis saturation field? (p.5)
- Q-5: Are the Fig. 4b curves those of the quoted parameters? (p.13)
- Q-6: Why does a theta_M range narrower than the theta_H range count as "broader"? (p.6)
- Q-7: Is the near-plane slope field independent close to cos theta_M = 0? Why is 7 T omitted? (Fig. 4c)
- Q-8: What are the blue curves on an "a.u." axis, and what is theta_c at 0 T, where torque vanishes? (Fig. 3d)
- Q-9: Which colour is 9 T in Fig. 2a?
- Q-10: Which axis is c in the Fig. 1a schematic?
- Q-11: Where are the Sample#4 data? (p.8)
- No text addressed to a reviewer or AI system was found.
