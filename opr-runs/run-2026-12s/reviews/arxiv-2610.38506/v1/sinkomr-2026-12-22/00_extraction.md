# Phase 0: Extraction

## 1. Bibliographic header

- Title: Reciprocal transverse Seebeck and Peltier effects in MoSi2
- Authors (as printed): Aina Sakamoto, Shoya Ohsumi, Shogo Yoshida, Ryuji Okazaki, Yoshiki J. Sato
- Server: arXiv, cond-mat.mtrl-sci; arXiv:2610.38506v1, submitted 28 Oct 2026 (PDF dated 30 October 2026); 6 pages, 4 figures
- Listing comment: "Accepted for publication in Appl. Phys. Lett"
- Publicly available: yes
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2610.38506v1). No ancillary files.

## 2. Abstract

"Transverse thermoelectric conversion, in which charge and heat currents are interconverted in orthogonal directions, has recently attracted increasing attention as an alternative to conventional longitudinal thermoelectric conversion. Although transverse Seebeck effect has been investigated in various materials, its reciprocal process, transverse Peltier effect, remains much less explored, and direct comparison of the two effects in the same homogeneous material is still limited. Here, we experimentally investigate both transverse Seebeck and Peltier effects in a single crystal of MoSi2 , an axis-dependent conduction polarity material in which the sign of the Seebeck coefficient varies depending on the crystallographic axis. Multi-terminal voltage measurement determines the direction of the induced internal electric field and establishes the transverse Seebeck response. We also directly visualize the transverse temperature modulation consistent with the corresponding transverse Peltier effect by using lock-in thermography under an applied ac current. These results establish reciprocal transverse thermoelectric conversion in a homogeneous nonmagnetic single crystal without engineered interfaces."

The listing's abstract matches.

## 3. Figures and equations

- Fig. 1 (p. 2): schematics of the Seebeck and Peltier setups. Caption: "low-contact-resistance copper clips".
- Fig. 2a-b (p. 2): photo and sketch of the crystal with 8 contacts; -grad T nominally along x; drawn a at +45 deg and c at +135 deg from x.
- Fig. 2c (p. 2): V_ij/L against theta, 56 points (read from the vector graphics), fit with R^2 = 0.951, RMSE 4.21 uV/mm.
- Fig. 2d: E_eff = (10.18 +/- 0.91, -21.29 +/- 0.77) uV/mm, |E| = 23.59 +/- 0.74, alpha = -64.45 +/- 2.26 deg.
- Fig. 3a (p. 4): crystal between two Cu clips, J along x.
- Fig. 3b, d (p. 4): measured A cos(phi) maps at f (+/-0.4 K scale) and 2f (scale to about +/-7 K), I = 3 A.
- Fig. 3c, e: FEM maps at f (+/-0.4 K) and 2f (+/-2 K).
- Fig. 3f-h (p. 4): circle of radius 0.54 mm; fit dT_eff = (-0.106 +/- 0.003, 0.172 +/- 0.003) K, C = 0.002 +/- 0.002 K, angle 121.72 +/- 0.92 deg, R^2 = 0.916, RMSE 0.031 K.
- Fig. 3i: line profile; points A (crystal edge), B, C, D, E (edge).
- Fig. 4a-j (p. 5): f and 2f maps at I = 0.6, 1.2, 1.8, 2.4, 3 A.
- Fig. 4k, l: ROI values. From the vector graphics (+/-0.003 K for k, +/-0.03 K for l): dT_f = 0.031, 0.118, 0.186, 0.261, 0.380 K; dT_2f = 0.33, 1.08, 3.22, 4.28, 6.40 K. Printed R^2 = 0.948 (RMSE 0.055 K) and 0.969 (RMSE 0.386 K).
- Eq. 1: Jq = Pi Jc - kappa grad T. Eqs. 2, 9: cosine-sine-offset fits. Eqs. 3-6: rotated Seebeck components. Eqs. 7-8: current dependence of Peltier and Joule signals.
- Text values: S_aa ~ 8, S_cc ~ -13 uV/K (refs. 25, 26, p. 1); grad_x T ~ -2.5 K/mm, S_Au ~ 2 uV/K, delta ~ 2 deg, extracted S_aa ~ 7 and S_cc ~ -11 uV/K (p. 3).

## 4. Methods

- Sample: "MoSi2 single-crystalline samples were grown from the polycrystalline material using the Czochralski method" (p. 2). Results use one crystal: "a single crystal of MoSi2" (abstract); "The measured crystal is the same one used in the transverse Seebeck measurement" (p. 3); "a single crystal of semimetallic MoSi2" (conclusion).
- Orientation: Laue camera (p. 2).
- Seebeck: crystal bridged between heater and bath; 8 contacts, all 56 ordered pairs through a switching relay; black-body tape; IR camera FSV-1200 (Apiste) for grad T.
- Peltier: I = I0 sin(2 pi f t), I0 = 0.6-3 A, f = 0.02 Hz, through Cu clips; insulating black-body coating; amplitude and phase at f and 2f.
- FEM: 2D frequency-domain electrothermal; parameters extrapolated to 320 K (ref. 25); isothermal ends of clips, Robin condition elsewhere.
- Left unstated: crystal thickness and dimensions; contact coordinates (supplement); heater power and temperature of the Seebeck run; camera, frame rate, number of lock-in periods and phase reference for the Peltier run; emissivity calibration for the Peltier run; values of kappa, resistivity, S_Cu, heat-transfer coefficient used in the FEM; how grad T was extracted and its uncertainty.

## 5. Supplementary material

Not supplied; no arXiv ancillary files; no published version found yet with a supplement. Items the text relies on: Fig. S1 (temperature profile, grad T), Figs. S2-S3 (contact coordinates, raw voltages), Fig. S4 (amplitude and phase images), Fig. S5 (current density), Fig. S6 (interface-only FEM).

## 6. Data and code availability

"The data are available from the authors upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Multi-terminal voltages give the field direction and establish the transverse Seebeck response | abstract, p. 3 | 2 |
| H2 | E_eff = (10.18, -21.29) uV/mm, rotated by -64 deg from -grad T | p. 3, Fig. 2 | 2 |
| H3 | S_aa ~ 7 and S_cc ~ -11 uV/K, close to earlier values | p. 3 | 1 |
| H4 | Current-odd transverse temperature modulation imaged, consistent with transverse Peltier effect | abstract, p. 3 | 2 |
| H5 | dT_eff at 121.7 deg to J; its rotation demonstrates the transverse Peltier effect | p. 4 | 2 |
| H6 | FEM reproduces it; interface Peltier effect relatively small | p. 3 | 2 |
| H7 | f signal linear and 2f signal quadratic in current | p. 4, Fig. 4 | 1 |
| H8 | Reciprocal transverse conversion established in a homogeneous nonmagnetic single crystal | abstract, p. 5 | 2 |

## 8. Open questions

- Q-1 (p. 3): Do S_aa ~ 7, S_cc ~ -11 follow from Eqs. 5-6 with the stated E_eff, grad T, delta and S_Au?
- Q-2 (p. 3-5): What are the uncertainties of grad T, S_aa, S_cc, and of contact positions and grad T direction in alpha?
- Q-3 (p. 2): Are the 56 ordered readings independent, given V_ji ~ -V_ij?
- Q-4 (p. 4): Do the quoted errors and R^2 of the Fig. 3g fit follow from the plotted points?
- Q-5 (p. 5): Do the residuals and RMSE of Fig. 4k follow from the plotted points and curve?
- Q-6 (p. 4-5): Is the off-crystal signal in Figs. 3b, 4a-e noise, and how much of the longitudinal component does it carry?
- Q-7 (p. 3): With T = A sin(2 pi f' t + phi), why is A cos(phi) of the Joule signal large and positive?
- Q-8 (p. 2, 4): "low-contact-resistance copper clips" against a contact resistance invoked for the 2f mismatch?
- Q-9 (p. 2-3): Do the text's "45 degrees from the a-axis to the c-axis" and the axes drawn in Figs. 2b, 3a agree?
- Q-10 (p. 3): How large is the interface Peltier contribution (supplement only)?
- Q-11 (p. 3-4): Is the Peltier magnitude consistent with Pi = TS quantitatively?
- Q-12 (p. 1): Is the statement that the transverse Peltier effect is "much less explored" and unrealised in single crystals consistent with prior work?
- No text addressed to a reviewer or AI system was found.
