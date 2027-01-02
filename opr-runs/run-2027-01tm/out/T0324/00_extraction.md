# Phase 0: Extraction

## 1. Bibliographic header
- Title: Emergent electric field induced by dissipative sliding dynamics of domain walls in a Weyl magnet
- Authors (as printed): Rinsuke Yamada, Daichi Kurebayashi, Yukako Fujishiro, Shun Okumura, Daisuke Nakamura, Fehmi S. Yasin, Taro Nakajima, Tomoyuki Yokouchi, Akiko Kikkawa, Yasujiro Taguchi, Yoshinori Tokura, Oleg A. Tretiakov, Max Hirschberger
- Server: arXiv:2601.10638v1 [cond-mat.mes-hall], 15 Jan 2026. Publicly available. No ancillary files.
- Landing page: no correction or retraction notice seen. It links the published version, Nature Physics 22, 239-244 (2026), doi:10.1038/s41567-025-03124-z; Crossref shows no update or correction. This review is of v1.

## 2. Abstract (verbatim)
"The dynamic motion of topological defects in magnets induces an emergent electric field, as exemplified by the continuous flow of skyrmion vortices. However, the electrodynamics underlying this emergent field remains poorly understood. In this context, magnetic domain walls —one-dimensional topological defects with two collective modes, sliding and spin-tilt—offer a promising platform for exploration. Here, we demonstrate that the dissipative motion of domain walls under oscillatory current excitation generates an emergent electric field. We image domain patterns and quantify domain wall length under applied magnetic fields in mesoscopic devices based on the magnetic Weyl semimetal NdAlSi. These devices exhibit exceptionally strong domain wall scattering and a pronounced emergent electric field, observed in the imaginary component of the complex impedance. Spin dynamics simulations reveal that domain wall sliding dominates over spin tilting, where the phase delay of the domain wall motion with respect to the driving force impacts the emergent electric field. Our findings establish domain-wall dynamics as a platform for studying emergent electromagnetic fields and motivate further investigations on the coupled motion of magnetic solitons and conduction electrons."

The arXiv listing's abstract has the same content.

## 3. Figures, tables, equations
- Fig. 1 (p. 12): schematics of sliding X and tilt phi.
- Fig. 2 (p. 13): a MFM schematic; b MFM image 2 K, 0 T, field cooled, several stripe walls; c device; d M(B) at 3 K and 8 K; e Re rho_xx(B) at 3.7 K and 8 K, B^2 fit; f -Im rho_xx(B), j = 1.1e8 A/m^2, peak at B = 0, zero at 8 K; g,h schematic. Authors' data (Zenodo): at B = 0, Re = 31.45 uOhm cm, Im = -0.168 uOhm cm; at 8 K Im averages -0.001 and at 0.25-1 T (3.7 K) +0.005 uOhm cm, each with s.d. 0.003.
- Fig. 3 (p. 14): a model Im rho/f over (f/Omega_ext, Omega_int/Omega_ext, j/j_th = 0.008, 0.08, 0.8); b,c MFM at +0.02 and +0.06 T; d DW length vs B (total max about 43 um in 5x5 um^2, 2 K); e DW resistivity vs B/Bd at three tilts (max 1.63-1.69 uOhm cm); f -Im vs B/Bd.
- Fig. 4 (p. 15): -Im vs Re DW resistivity, six tilts; inset: fit of Eq. (22).
- Eqs. (2)-(22) (pp. 5, 20-23): equations of motion, emf (9), analytic Im rho (10), linearised (11,12), field-dependent (13-19), fit (20-22): k = -0.092, l = C3 = 89 T^-2, alpha = 1e-3 to 1e-4.

## 4. Methods
- Samples: self-flux NdAlSi; FIB devices. Transport device thickness about 0.8 um; MFM device 6 um (bulk 60-300 um also imaged); ED Fig. 4 uses "Device C"; ED Fig. 3 devices A and B.
- Transport: lock-in, four probe, f0 about 17 Hz; out-of-phase extrinsic rotation subtracted by setting Im V = 0 in the field-aligned state, "below 0.1 degrees". Temperature under current "estimated" from the critical field.
- MFM: attocube AFM/MFM; demagnetisation correction (flat ellipsoid).
- Left unstated: number of devices behind each figure; excitation frequency of Figs. 2f, 3f, 4 (only "at and around 17 Hz"); field-sweep symmetrisation; uncertainties; Omega_ext, j_th, P, lambda used for the alpha estimate; fit range.

## 5. Supplementary material
None supplied with v1. The text cites Supplementary Notes 1-11, Figs. 1-4, Tables 1-3 and Extended Data Figs. 1-8; none are in the preprint. Looked for on the published version's page (doi above): the Extended Data captions were read there; the Supplementary Information and the Extended Data images are on hosts this session's network refused, so they were not obtained. The authors' source data for main figures (doi:10.5281/zenodo.17188494) was downloaded and read [C-012]. It holds no Extended Data or supplementary items. Headline claims that depend on unseen items are judged Cannot Evaluate for that part. The run is automated, so nobody could be asked for them.

## 6. Data and code availability
None stated in v1. The published page states data on Zenodo and code on request [C-011].

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Imaging and quantification of DW length in the devices | Abstract | 1 |
| 2 | Exceptionally strong DW scattering | Abstract | 2 |
| 3 | Pronounced out-of-phase signal tied to DWs | Abstract; Fig. 2f | 2 |
| 4 | Dissipative DW motion generates an emergent electric field | Abstract | 2 |
| 5 | Negative Im heralds an important role of friction | p. 6-7; title | 2 |
| 6 | Sliding dominates over tilting (simulations) | Abstract | 2 |
| 7 | Phase delay of wall motion impacts the EEF | Abstract | 1 |
| 8 | Platform for studying emergent fields | Abstract | 1 |

## 8. Open questions
- Q-1: Is the 3.7 K state the commensurate ferrimagnet imaged at 2 K? (p. 4, 21)
- Q-2: Does Eq. (10) agree with Eqs. (11,12) and (18)? (p. 21-22)
- Q-3: Do the paper's own simulations give negative Im at f much smaller than Omega_ext? (Fig. 3a)
- Q-4: Is the measured |Im|/Re compatible with alpha and Omega_ext inferred from C3? (p. 23)
- Q-5: Does the B^2 expansion hold up to Bd? (p. 22)
- Q-6: Does the tilt or the slide dominate the emf in Eq. (9)? (p. 21)
- Q-7: Do refs. [38,39] concern semimetals? (p. 8)
- Q-8: Does the Fig. 3 caption's "negative" domain match panels b,c? (p. 14)
- Q-9: Q_DW = 0.15/1.0 although the DW resistivity at zero field is 1.6? (p. 6)
- Q-10: Are the field sweeps symmetrised? (Figs. 2e,f, 3e,f)

No text addressed to a reviewer or AI system was found.
