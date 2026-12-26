# Phase 0: Extraction

## 1. Bibliographic header

- Title: Microwave dielectric properties of LiNbO3 and AlN at millikelvin temperatures and single-photon power
- Authors as printed: Alessandro Reineri, Francesco Crisa, Maithlee Shinde, Daniel Bafia, Akshay Murthy, Changqing Wang, Tanay Roy, Alexander Romanenko, John Zasadzinski, Anna Grassellino, Silvia Zorzetti
- Server: arXiv:2609.22002v2 [quant-ph], 10 Oct 2026 (v1 18 Sep 2026). Publicly available. Main text pp. 1-18, supplement pp. 19-32 in the same PDF.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2609.22002v2, checked 2026-12-26). No ancillary files listed. No journal reference listed.

## 2. Abstract (verbatim)

"Efficient bidirectional microwave-optical photon conversion is a key capability for scaling superconducting quantum processors into distributed networks. However, achieving the necessary conversion efficiency requires filling a critical knowledge gap in understanding the loss mechanisms of electro-optic materials. Here, we characterize the microwave properties of single-crystal bulk LiNbO3 and AlN over a broad range of powers, down to single-photon levels, and spanning from millikelvin temperatures to above 1 K. We demonstrate that both materials exhibit two-level systems (TLS) behavior, while piezoelectric-related losses are excluded. We show that TLS-induced dissipation is predominantly localized on the surface rather than being an intrinsic bulk property, a result further corroborated by room-temperature 3D XPS and time-of-flight SIMS analyses. These findings provide useful insights to engineer hybrid architectures that integrate bulk electro-optic crystals within superconducting cavities, proving that microwave quality factors compatible with high-efficiency microwave–optical transduction are within reach."

The arXiv listing abstract is the same apart from typography.

## 3. Figures, tables, equations

- Fig. 1 (p. 4): cavity CAD, wiring, TM010 and TE011 field maps. Attenuators 20 + 6 + 0 + 20 dB; DC-11 GHz filter removed for AlN TE011.
- Fig. 2 (p. 6): base-temperature Q0 vs input power, four panels, read at 220 dpi. AlN TM010: plateau 0.83e5, 1.094e5 (±0.002e5) at -40 dBm, Qother line 1.082e5. LiNbO3 TM010: 1.10e5 to 1.293e5 at -40 dBm, Qother 1.267e5. AlN TE011: 7.03e4 plateau, 7.60e4 at -60 dBm, still rising, Qother 7.79e4; top axis puts n = 1 at -160 dBm. LiNbO3 TE011: 4.69e4 to 5.37e4; outlier 5.26e4 at -40 dBm.
- Table 1 (p. 6): TM010 fits. AlN: QTLS0 3.59(4)e5, Qother 1.08(4)e5, Q0(n→0) 0.829(2)e5, Pc -70.3(1) dBm, Qlog 2.39(7)e3, Pc,log -50(1) dBm; 9.566 GHz. LiNbO3: 8.52(9)e5, 1.27(1)e5, 1.11(1)e5, -93.9(3) dBm, 1.01(1)e3, -60(1) dBm; 7.675 GHz.
- Table 2 (p. 7): TE011 fits. AlN: QTLS0 7.2(6)e5, Qother 7.8(3)e4, Q0 7.0(4)e4, Pc -75(1) dBm; 15.508 GHz. LiNbO3: 3.64(3)e5, 5.38(4)e4, 4.68(4)e4, -84.9(2) dBm; 7.021 GHz.
- Eqs. (3a,b), (4) (p. 5): piecewise model. (3b) reads 1/Q0 = 1/[Qlog log(P/Pc,log)].
- Eqs. (5)-(7) (p. 8): temperature model, six fit parameters.
- Fig. 3 (p. 10): Q0 vs T. Data begin near 40 mK. AlN TM010 curves go up to about -50 dBm, peak near 400 mK. LiNbO3 panels to 1.5 K; the -40 dBm TM curve stays near 1.29e5.
- Fig. 4 (p. 11): XPS Al 2p (Al-Al component near 71.2 eV), N 1s, Nb 3d (Nb5+, Nb4+), Li 1s (peak at the noise level).
- Eq. (8), (9) (pp. 11-12): 1/Q0 = sum p_m tan δ_m.
- Table 3 (p. 12): Q0, p, tan δ. AlN TM010 8.29(2)e4, 48.9(1) %, 2.47(4)e-5; AlN TE011 7.0(4)e4, 93.3(1) %, 1.5(6)e-5; LiNbO3 TM010 11.1(1)e4, 44.9(1) %, 2.01(1)e-5; LiNbO3 TE011 4.68(4)e4, 94.1(1) %, 2.27(9)e-5.
- Eq. (10) (p. 12): n = 4 Ql^2 Pin / (h ν0^2 Qext).
- Suppl. Figs. 1-3 (pp. 20-21): cavities, field maps, participation bars (sapphire up to about 0.18 in AlN TM010).
- Suppl. Fig. 4, Suppl. Table 1 (p. 22): Qext vs spacer (AlN measured and simulated differ by about 10x); line attenuation -60, -90, -60, -60 dB (printed as Pl in dBm).
- Suppl. Fig. 5 (p. 23): compression correction examples; it fails for a 7.018 GHz trace (LiNbO3 TE011).
- Suppl. Figs. 6-8 (pp. 25-26): XPS survey, SIMS depth profiles (sputter time), mass spectra.
- Suppl. Tables 2-3 (p. 28): fits with β (0.77, 0.60, 1.4, 1.05).
- Suppl. Fig. 9 (p. 29): temperature-fit parameters vs power.
- Suppl. Figs. 10-11 (pp. 30-31): frequency shift vs T.

## 4. Methods

- Samples: two 6 mm cubes, z-cut: one AlN (diamond-cut, unpolished), one LiNbO3 (z faces chemically polished). Abstract: "single-crystal bulk LiNbO3 and AlN". Results: "a single-crystal, z-cut AlN specimen in the form of a cube with a side length of 6 mm, as well as a single-crystal, z-cut LiNbO3 specimen". Discussion: "two widely used electro-optic materials, AlN and LiNbO3". XPS/SIMS: SIMS on "separate AlN and LiNbO3 samples taken from the same lot".
- Cavities: AlN in an aluminium 6061 cavity (Transene etch), LiNbO3 in a niobium cavity (high-temperature anneal); bare Q0 > 1e8 stated (p. 20). Sample on the cavity floor, held by a spring-loaded sapphire rod (tan δ 1e-7).
- Measurement: one-port S11 in a dilution refrigerator; circle fit [33] with an added ellipse "decompression" for HEMT compression; input power from a round-trip line calibration.
- Power sweeps at about 10 mK; temperature sweeps 10-700 mK (AlN), 10 mK-1.5 K (LiNbO3); ruthenium-oxide thermometer on the cavity.
- Each mode measured in two cool-downs (p. 5).
- Participation ratios from FEM with room-temperature permittivity (Suppl. Fig. 3).
- XPS: SPECS, 2 mm spot, Shirley background, C 1s at 285 eV. ToF-SIMS: Bi+ primary, 500 eV Cs sputter.
- Left unstated: photon-number uncertainty; Ql and Qext per mode; which traces were corrected for compression; empty-cavity Q; uncertainty of p and of permittivity; second cool-down data; FEM split of p between E components; XPS peak-fit constraints and sensitivity factors; SIMS crater depth.

## 5. Supplementary material

Supplied in the same PDF: Notes 1-4, Figs. 1-11, Tables 1-3. No referenced item is missing.

## 6. Data and code availability

"available from the authors upon reasonable request" for both.

## 7. Headline claims

1. Both materials show TLS behaviour (abstract). Tier 2.
2. Piezoelectric-related losses are excluded (abstract, Discussion). Tier 3.
3. TLS dissipation is predominantly on the surface, not bulk (abstract). Tier 3.
4. Room-temperature surface analyses corroborate this (abstract, Discussion). Tier 2.
5. Quality factors compatible with high-efficiency transduction are within reach (abstract, Discussion). Tier 2.
6. Single-photon loss tangents of both crystals in two field directions (Table 3, Discussion). Tier 2.
7. Low-power loss is well described by a standard TLS model (Discussion). Tier 2.
8. A logarithmic power dependence appears only in TM modes (Discussion). Tier 2.
9. The results clarify which dissipation channels limit macroscopic electro-optic crystals (Discussion). Tier 2.

## 8. Open questions

- Q-1: How large is the saturable TLS part compared with Qother in each mode? (pp. 6-7)
- Q-2: What test separates piezoelectric loss from the power-independent channel? (pp. 7, 13)
- Q-3: Is the measured saturation photon number "low", and compared with what? (p. 7)
- Q-4: Do any measurements vary surface participation or surface treatment? (all)
- Q-5: Is Eq. (3b) as printed consistent with Fig. 2 and Table 1? (p. 5)
- Q-6: Does Eq. (10) carry the right factor of 2π, and can AlN TE011 hold one photon at -160 dBm? (p. 6, p. 12)
- Q-7: Why do the Table 3 uncertainties not follow from the Q0 and p uncertainties? (p. 12)
- Q-8: How do the LiNbO3 values compare with reference [29]'s? (p. 12)
- Q-9: Is Q⊥ for AlN saturated at the highest power reached? (p. 6)
- Q-10: Do the frequency-shift data agree with the loss-derived TLS strength? (pp. 27-31)
- Q-11: Where are the "3D" XPS data? (abstract)
- Q-12: Can a Li/Nb ratio be obtained from the Li 1s spectrum shown? (p. 11)
- Q-13: Do the fitted parameters in Suppl. Fig. 9 match the statements about them in the text? (pp. 8-9, 29)
