# Phase 0: Extraction

## 1. Bibliographic header

- Title: Photon Momentum Enabled Symmetry Breaking and Nonlinear Photocurrents in the Centrosymmetric Dirac Semimetal PdTe
- Authors as printed: Sambhu G Nath, Subhadip Manna, R K Gopal, Chiranjib Mitra
- Venue: arXiv preprint, cond-mat.mes-hall. Identifier arXiv:2605.11113, version v1 (submitted 11 May 2026; paper dated 13 May 2026), 10 pages. Publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2605.11113v1), read 2027-01-02. No ancillary files and no journal reference listed.
- Type: experimental (new photocurrent measurements on thin films). In scope.

## 2. Abstract (verbatim)

"In centrosymmetric Dirac semimetals, second order nonlinear photocurrents are forbidden by the coexistence of time-reversal and inversion symmetries. Here, we demonstrate that finite photon momentum transfer acts as a dynamic symmetry breaking mechanism in PdTe, enabling nonlinear optical responses that are nominally forbidden in the centrosymmetric bulk. Through polarization sensitive measurements, we resolve distinct contributions from the circular photogalvanic effect (CPGE), geometric shift currents, and photon drag mediated processes. We show that the helicity dependent current vanishes at normal incidence and reverses sign with the angle of incidence, reflecting the coupling between photons and spin polarized surface states. Crucially, thickness dependent analysis reveals that the helicity dependent photocurrent component C scales with film thickness, establishing a robust bulk contribution enabled by momentum transfer. This confirms that incident photons provide the directional axis required to probe interband quantum geometry, rather than the response originating solely from surface states or strain. Our results demonstrate that optical excitation can dynamically reduce the effective symmetry of the system, enabling access to quantum geometric tensors and establishing PdTe as a promising platform for exploring nonequilibrium dynamics governed by photon momentum in high-symmetry topological materials."

The arXiv listing has the same abstract ("high symmetry" without hyphen).

## 3. Figures, tables, equations

Values marked "read" were read from panels rendered at 300 dpi; "digitized" values are least-squares fits by the reviewer of Jy = D + C sin2a + L1 sin4a + L2 cos4a + E cos2a to the column-wise centres of the coloured markers (uncertainty about +/-0.02 to 0.03 nA cm^2/W). The y-axis ticks of all panels are multiples of 0.143.

- Fig. 1 (p. 2): geometry. Plane of incidence at azimuth phi from x; current Jy measured between two contacts along y; phi = 0 is the x-z plane (Jy transverse), phi = 90 deg the y-z plane (Jy longitudinal). Substrate drawn as "SiO2".
- Fig. 2 (p. 3): QWP scans, phi = 0. (a) theta = -50, -25; (b) theta = +50, +25; (c,d) polar plots. Digitized (C, L1, L2, D; E): theta=-50: +0.56, -0.12, -0.32, 0.65; E=+0.10. theta=-25: +0.33, -0.08, -0.13, 0.76. theta=+25: -0.36, +0.15, +0.11, 0.62. theta=+50: -0.49, +0.32, +0.18, 0.51. Polar panel labelled theta=-50 (c) has lobes where the theta=+50 Cartesian trace has maxima, and (d) the reverse.
- Fig. 3 (p. 4): fitted C, L1, L2, D against theta (21 angles, 5 deg steps). Fit forms: C: J_CPGE sin(theta) + J_shift sin(2 theta); L1: A sin(theta); L2: sin(theta)(A - B cos^2 theta); D: constant, printed "D = 0.407 +/- 0.032 nA cm^2/W". Fitted J_CPGE, J_shift, A, B not printed. Read: C(-50) = -0.49, C(+50) = +0.57; L1(-50) = +0.35, L1(+50) = -0.23; L2(-50) = +0.16, L2(+50) = -0.26; D points 0.3 to 1.25 (mean 0.76), drawn line at about 0.85; D(0) = 1.2 +/- 0.1.
- Eq. (1) (p. 4): Jy = C sin(2a) + L1 sin(4a) + L2 cos(4a) + D.
- Fig. 4 (p. 6): theta = -50, phi = 0 and 90. Read from (c): phi=0: C=0.565, L1=-0.18, L2=-0.28; phi=90: C=0.08, L1=0.06, L2=-0.20. Digitized from (a): phi=0: C=0.55, L1=-0.13, L2=-0.31, D=0.64; phi=90: C=0.07, L1=+0.14, L2=-0.15, D=-0.42.
- Fig. 5 (p. 6): (a) QWP scans at 40, 20, 10 mW, theta=-50, phi=0, y axis "Jy (nA cm^2/W)"; digitized D = 0.65, 0.30, 0.135 and C = 0.55, 0.27, 0.12. (b) "Current / Intensity (nA cm^2/W)" against laser power 5-40 mW; read at 40 mW: C=0.57, D=0.64, L1=-0.23, L2=-0.25; all rise in magnitude linearly with power. (c) C = 0.19, 0.57, 0.90 nA cm^2/W at 15, 30, 45 nm (+/-0.02), no error bars, theta not stated.
- Fig. 6 (p. 7): HWP scans, phi = 0. Period of all traces is 180 deg in the plotted "HWP angle". Arrows above: horizontal at 0, vertical at 90, horizontal at 180. Digitized, fit offset + s sin2a + c cos2a: theta=+50: offset 0.54, s -0.39, c -0.40; +25: 0.90, -0.19, -0.17; -50: 0.20, +0.50, +0.22; -25: 1.05, +0.30, +0.07. sin4a and cos4a amplitudes below 0.02.
- Fit function for HWP (p. 7, not numbered, called Eq. (2) in the Fig. 6 caption): "j(theta) = A sin(2 theta) + B cos(2 theta)".
- Fig. 7 (p. 8): (a) A, B against theta; read A(-50)=0.22, B(-50)=0.53, A(+50)=-0.45, B(+50)=-0.37. (b,c) HWP scans at theta=-50 for phi=90 and 0. Digitized phi=90: offset 0.86, s +0.30, c -0.61.

## 4. Methods

- Samples: "Thin films of the Dirac semimetal PdTe with varying nominal thicknesses" on Al2O3 by PLD (p. 2). Target from Pd and Te. KrF 248 nm, 4 Hz, base pressure 6e-6 mbar, Ar 5e-1 mbar, 260 C, about 1.2 J/cm^2, in-situ anneal 15 min (p. 2).
- Sample list: abstract, conclusion: "PdTe" and film thickness dependence, no list. Data shown: thicknesses 15, 30, 45 nm appear only in Fig. 5c. The thickness of the film in Figs. 2-4, 5a,b, 6, 7 is not stated (C(30 nm) in Fig. 5c equals C at theta=-50 in Figs. 4c and 5b).
- Optics: 691 nm CW, spot about 100 um, chopped at 227 Hz, SR830 lock-in, unbiased, beam at device centre (p. 2). QWP or HWP. theta from -50 to +50 deg, "precision of 0.5 deg". QWP angle zero gives P polarization.
- Unstated: structural, compositional or thickness characterization of the films (no XRD, no orientation); transport data; device geometry, contact material, channel dimensions; laser power used for Figs. 2, 3, 4, 6, 7; how "intensity" and "current density" are computed; how the lock-in signal sign is fixed; number of devices; repeat scans; fit uncertainties other than Fig. 3d and the bars in Fig. 4c; temperature; fitted parameters of Fig. 3a-c.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"The data supporting the findings of this article are not publicly available. The data are available from the authors upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Photon momentum acts as a symmetry-breaking mechanism that enables second-order photocurrents in PdTe | Abstract, Conclusion | 3 |
| H2 | CPGE, shift and photon-drag contributions are resolved | Abstract, Conclusion | 3 |
| H3 | C vanishes at normal incidence and reverses sign with theta | Abstract | 1 |
| H4 | C scales with thickness, establishing a bulk contribution from momentum transfer | Abstract, Conclusion | 3 |
| H5 | The response does not originate solely from surface states or strain | Abstract | 2 |
| H6 | Photocurrent gives access to interband quantum geometry | Abstract, Conclusion | 3 |
| H7 | Linear components come from photon-drag processes | pp. 6-8 | 2 |

## 8. Open questions

- Q-1: Do the signs of C, L1, L2 in Fig. 3 agree with the traces of Fig. 2 and the values of Figs. 4c and 5b at the same theta? (pp. 3-6)
- Q-2: Why does L1 at theta=-50 take different values in Figs. 3b, 4c and 5b and in the traces? (pp. 4, 6)
- Q-3: Why does "current / intensity" rise in proportion to laser power? (p. 6)
- Q-4: Can a second-order response vary with period 180 deg in the half-wave-plate angle? (pp. 7-8)
- Q-5: Are L2 and D allowed in a current transverse to the plane of incidence? (pp. 4, 6)
- Q-6: Where does the cos(2a) modulation visible in the QWP traces come from (J differs between equivalent P settings)? (p. 3)
- Q-7: Does the printed D agree with the plotted D? (p. 4)
- Q-8: Are the HWP coefficients A and B assigned as in the stated fit function? (pp. 7-8)
- Q-9: Is the substrate Al2O3 or SiO2? (p. 2)
- Q-10: Where are the film characterization data? (p. 2)
- Q-11: Is the polarization-independent current at theta=0 thermoelectric? (p. 4)
- Q-12: Does Ref. [32] concern acentrosymmetric materials as the text says? (p. 8)
- Q-13: Are the Fermi arcs of Refs. [23, 24] on the film's surface? (p. 4)
