# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Observation of the In-plane Anomalous Nernst Effect
- **Authors (as printed):** Jiachen Zhang, Kunjie Dai, Jinhui Shen, Jiahao Han, Yang Gao, Qian Niu, Zhiyong Qiu, Lingfei Wang, Dazhi Hou
- **Affiliations (as printed):** International Center for Quantum Design of Functional Materials and Hefei National Research Center for Physical Sciences at the Microscale, USTC; Department of Physics, USTC; Anhui Luxet Infrared Technology Co. Ltd; Center for Science and Innovation in Spintronics, Tohoku University; CAS Key Laboratory of Strongly-Coupled Quantum Matter Physics, USTC; Dalian University of Technology (two laboratories).
- **Venue:** arXiv preprint, cond-mat.mtrl-sci. The arXiv comment line reads "submitted to Physical Review Letters on 30Apr2026, in press".
- **Identifier:** arXiv:2612.07828
- **Version reviewed:** v2 (7 Dec 2026). v1 was posted 4 Dec 2026.
- **Public:** yes.
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2612.07828v2), opened in this run, shows no withdrawal, correction or other notice. No ancillary files are listed.

## 2. Abstract (verbatim)

"The anomalous Nernst effect (ANE) has long required three mutually orthogonal directions for the heat flow, the magnetization, and the induced electric field, a constraint that limits the architecture of transverse thermoelectric devices. We show that this constraint is lifted when the heat-charge conversion plane breaks the symmetries that constrain the relevant off-diagonal elements of the ANE tensor to zero. Guided by this symmetry analysis, we observe the in-plane ANE in two contrasting platforms whose conversion planes satisfy the required symmetry breaking. Because these conditions are set by sample geometry, our results establish the in-plane ANE as a broadly accessible transport phenomenon that opens a qualitatively new configuration for transverse thermoelectric devices."

## 3. Structure

| Part | Location | Content |
|---|---|---|
| Introduction | p. 1-2 | ANE orthogonality constraint, IPAHE analogy, ANE vector S_i = Q_ij mu0 M_j, two symmetry conditions |
| LCMO experiment | p. 2-3, Figs. 2-3 | Setup, H-odd S_xy loop, parasitic channels, linearity in grad T, angular and temperature dependence |
| Co experiment | p. 3, Fig. 4 | Two hcp Co crystals, S1 (0001) null, S2 (62 deg tilted) IPANE and IPONE |
| Conclusion and outlook | p. 3-5 | Generality, magnitude caveats, toroidal (antisymmetric) and octupolar channels |
| Note added | p. 5 | Yoneda et al. report of IPANE in (111) SrRuO3 |
| References | p. 5-7 | 49 references |
| End Matter | p. 8 | Proofs of the symmetry conditions (Eqs. 1-8) |
| Supplemental Material | p. 9-13 | I film growth and XRD (Fig. S1); II IPANE vs PNE and extraction (Fig. S2, Eqs. S1-S4); III LCMO parasitic checks (Fig. S3); IV Co tilt and flip controls (Fig. S4, Eq. S5); V Co magnitude estimate (Eq. S6); VI Co angular and temperature dependence (Figs. S5, S6); references S1-S5 |

## 4. Figures, tables and equations

- **Fig. 1a,b:** schematics, isotropic vs anisotropic Q. Illustration for the symmetry argument.
- **Fig. 2a:** LCMO setup (heater, sink, two thermocouples, V_y, V_x leads, field angle theta from x).
- **Fig. 2b:** S_xy(H) for H along y at ~95 K (red) with SQUID M-H (gray). Main LCMO evidence; S_IPANE = 4.5 nV/K taken from it.
- **Fig. 2c:** E_y vs grad T_x at ~150 K (linear, up to ~100 nV/mm at ~15 K/mm) and heater power P vs grad T_x. Linearity claim.
- **Fig. 2d:** S_IPANE vs field angle theta at ~150 K, points every 30 deg, sinusoidal fit, amplitude ~7 nV/K. 360 deg periodicity claim; vanishing for M along x.
- **Fig. 3a,b:** S_xy and M loops from ~90-95 K to ~240 K. Fig. 3c: coercive fields from both, ~70-230 K. Fig. 3d: S_IPANE(T) and M(T), ~75-240 K, S_IPANE peaks ~6.3 nV/K near 160 K.
- **Fig. 4a-c:** Co S1, (0001) conversion plane; XRD single (0002) peak; S_xy(H) for H along z, x, y at ~300 K. Null for in-plane fields.
- **Fig. 4d-f:** Co S2, conversion plane tilted ~62 deg from (0001), y along [-2110]; XRD of (01-12) plane; S_xy(H) for H along z, x (x10), y. IPANE and IPONE for H along x; null for H along y.
- **Fig. S1:** omega-2theta XRD of the LCMO trilayer, (110)O and (220)O with fringes.
- **Fig. S2:** angular dependence of V_y at 2000 Oe, ~150 K, first and second harmonic decomposition.
- **Fig. S3:** geometries of two parasitic channels; out-of-plane M-H loops 80-240 K; S_xx(H) 92-223 K.
- **Fig. S4:** Co S2 at 300 K: field-odd V_y for tilts of -2, 0, +2 deg with intercepts +0.099, +0.091, +0.068 microvolt; S_xy^odd before and after flipping the crystal.
- **Fig. S5:** Co S2 angular dependence of S_IPANE and IPONE slope at 300 K.
- **Fig. S6:** Co S2 S_xy(H) at 70-336 K and S_IPANE(T): sign change near 250 K, minimum ~-0.045 microvolt/K near 110 K.
- **Eqs. (1)-(8), End Matter:** S_z = mu0 q^T M_par; Q' = O Q O^T; m_z, C_nz, in-plane C3, C4, -4 and C2 cases.
- **Eqs. (S1)-(S4):** PNE (second harmonic, M-even) vs IPANE (first harmonic, M-odd); remanence difference and high-field intercept extraction.
- **Eq. (S5):** crystal flip transformation; **Eq. (S6):** Q_zx = (Q[110] - Q[001]) sin theta cos theta, estimate 0.050 microvolt/K.

## 5. Methods summary

- **LCMO samples:** CaRuO3/La2/3Ca1/3MnO3/CaRuO3 trilayers on NdGaO3(110)O by PLD (KrF, 1.8 J/cm2, 700 C; PO2 7.5 Pa for CRO, 30 Pa for LCMO; RHEED monitoring; 15 min in-situ anneal; cooled in 2000 Pa O2). Substrates annealed 1000 C for 4 h. x = [001], y = [1-10]. **Unstated:** layer thicknesses, sample lateral dimensions, number of samples grown and measured, whether M and S_xy were measured on the same piece, how many cooldowns.
- **LCMO structure:** one wide-range omega-2theta scan. No RSM, rocking curve, or thickness determination shown.
- **Thermoelectric set-up:** sample end on a copper sink on a PPMS puck; chip-resistor heater at the other end, constant current; sample and heater suspended; two T-type thermocouples on the surface for Delta T_x and mean T; two gold wires with silver paste for V_y. S_xy = -V_y / Delta T_x. **Unstated:** thermocouple separation and voltage-contact separation (and hence the geometric factor between V_y/Delta T_x and E_y/grad T_x), voltmeter, averaging, Delta T values used for loops, thermocouple calibration in field, sweep rates.
- **Magnetometry:** SQUID M-H loops (in-plane, and out-of-plane along the hard axis). Instrument settings and background subtraction unstated.
- **LCMO processing:** S_IPANE as half the difference of S_xy between the two remanent states; angular data (Fig. S2) fitted with first and second harmonics after removing an offset V0; for angles off the easy axis, a high-field intercept procedure "also applies". The field used for Fig. 2d is not stated.
- **Co samples:** two bulk hcp Co single crystals, S1 with (0001) conversion plane, S2 with conversion plane ~62 deg from (0001). Orientation by XRD (0002) and (01-12) peaks. **Unstated:** source, purity, dimensions, orientation accuracy, twinning or fcc content, thermocouple and contact geometry.
- **Co processing:** S_xy^odd(H) = [S_xy(H) - S_xy(-H)]/2; linear fit of the branches above 3 T; zero-field intercept gives S_IPANE, slope gives IPONE. Controls: +/-2 deg tilt about y and a 180 deg flip about x, both at 300 K.
- **Statistics:** error bars appear in Figs. 2b-d, 3, S5c, S6b without a stated origin; quoted values (4.5 nV/K, ~6 nV/K, 0.017 microvolt/K) carry no uncertainty. One LCMO film and one crystal per Co orientation appear to be reported.

## 6. Supplementary material

The Supplemental Material (Secs. I-VI, Figs. S1-S6) is included in the PDF (p. 9-13). All supplementary items referred to in the main text (Secs. I, II, V; Figs. S3, S5(c), S6(b)) are present. Nothing referred to is missing. The arXiv page lists no ancillary files.

## 7. Data and code availability

No data or code availability statement appears in the paper.

## 8. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | The orthogonality constraint is lifted when the conversion plane breaks the symmetries that force the relevant off-diagonal Q elements to zero | Abstract; p. 2; End Matter | 2 |
| H2 | Dipolar IPANE requires only (i) no m_z, C2z, C3z and (ii) no in-plane C3, C4, -4 axis | p. 2; End Matter | 2 |
| H3 | In-plane ANE observed in two contrasting platforms | Abstract; p. 2-3 | 2 |
| H4 | LCMO signal arises from in-plane M, not from an out-of-plane M tilt or heat leakage | p. 2-3; SM III | 2 |
| H5 | IPANE present in hcp Co S2 (H along x), with magnitude 0.017 microvolt/K (the second platform of H3; registered as a non-headline component, D-05) | p. 3; Fig. 4f; SM IV-VI | 2 |
| H6 | 360 deg angular dependence confirms a dipolar origin (supporting evidence for H3; registered as B-08, D-14) | Fig. 2d; Fig. S5c | 2 |
| H7 | Because the conditions are set by sample geometry, IPANE is a broadly accessible transport phenomenon | Abstract; p. 2; p. 3 | 2 |
| H8 | It opens a qualitatively new configuration for transverse thermoelectric devices | Abstract; p. 3 | 2 |
| H9 | An in-plane ANE with all three vectors in one plane had not been observed (registered as E-04, non-headline) | p. 1 | 2 |

## 9. Open questions

- Q-1. What are the sample dimensions and the thermocouple and voltage-contact positions, and is S_xy = -V_y/Delta T_x converted with the geometric factor to E_y/grad T_x?
- Q-2. What are the layer thicknesses of the CRO/LCMO/CRO trilayer, and how much of the thermovoltage is carried by the CRO layers?
- Q-3. Was the M-H loop in Fig. 2b and Fig. 3b measured on the same piece of film as the thermoelectric data?
- Q-4. What uncertainty attaches to 4.5 nV/K, ~6 nV/K and 0.017 microvolt/K, and where do the plotted error bars come from?
- Q-5. Does the out-of-plane M-H loop (Fig. S3c), taken with H along z, test whether the remanent state reached by an in-plane field is canted out of the plane?
- Q-6. What is the conventional (out-of-plane) ANE of the LCMO trilayer, which sets how large an out-of-plane canting would need to be to mimic 4.5-6 nV/K?
- Q-7. In Co S2, the c axis lies 28 deg from x in the xz plane. How far does magnetocrystalline anisotropy tilt M out of the plane at 3-9 T, and what conventional ANE does that tilt produce?
- Q-8. In bulk Co S2, does anisotropic thermal conduction with a tilted c axis produce an intrinsic grad T_z when grad T_x is applied, and does the flip control (Fig. S4b) distinguish that from IPANE?
- Q-9. What field was used for Fig. 2d, and how is S_IPANE(theta) extracted at angles away from the easy axis?
- Q-10. Fig. 3d shows S_IPANE down to ~75 K, but Fig. 3a shows loops only from ~95 K. Where are the lower-temperature loops?
- Q-11. Fig. 3c shows H_c from S_xy systematically above H_c from M at most temperatures. Is this a field-calibration or sample difference?
- Q-12. How accurate is the 62 deg orientation of S2, and was the in-plane azimuth (y along [-2110]) confirmed?
- Q-13. What is the detection limit for an H-odd signal in S1 for in-plane fields?
- Q-14. The text says the conditions are set "rather than by the intrinsic point group of the lattice" (p. 2) but later that they "depend jointly on the crystal point group and the orientation" (p. 3). Which is intended?
- Q-15. The introduction states an all-in-plane ANE "has not been observed", while the Note added reports Yoneda et al. Is the novelty statement still accurate for v2?
- Q-16. Refs. [35] and [36] lack years; [18]-[20], [24], [33], [34], [41], [42], [44] lack page or article numbers.
- No text addressed to a reviewer or to an AI system was found.

## 10. Summary

The paper argues that the anomalous Nernst effect need not have heat flow, magnetization and voltage mutually perpendicular. Writing the ANE as S_i = Q_ij mu0 M_j with an anisotropic tensor Q, it shows by symmetry that an in-plane magnetization can produce an in-plane transverse voltage when the measurement plane lacks a mirror m_z, a twofold or threefold normal axis, and any in-plane threefold, fourfold or -4 axis. It then reports such a signal in two systems: an epitaxial CaRuO3/LCMO/CaRuO3 film on NdGaO3(110), about 5-6 nV/K, following the in-plane magnetization loop and its angular dependence; and a bulk cobalt crystal cut 62 deg from the basal plane, about 0.017 microvolt/K, absent in a basal-plane crystal. Control measurements are offered against field misalignment and out-of-plane heat flow. The authors conclude the effect is broadly accessible and opens new device geometries.
