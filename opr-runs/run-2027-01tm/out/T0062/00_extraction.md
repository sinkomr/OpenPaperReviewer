# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Intrinsic anomalous Hall response in the bilayer kagome ferromagnet Co3Sn
- **Authors as printed:** Yuqi Qin, Soumya Sankar, Xingkai Cheng, Yifan Jiang, Shiming Lei, Junwei Liu, Berthold Jäck
- **Server:** arXiv (cond-mat.mtrl-sci; cond-mat.mes-hall)
- **Identifier:** arXiv:2608.27025, version v1 (27 Aug 2026), 7 pages. Publicly available.
- **Notices:** none on the abstract page (https://arxiv.org/abs/2608.27025v1), opened in this run: no withdrawal, comment or journal reference; no ancillary files listed.

## 2. Abstract (verbatim, p. 1)

"Transition-metal kagome magnets provide a rich platform for investigating the interplay between layer stacking, magnetic order, and band topology. Here, we report the molecular beam epitaxy and experimental investigation of high-quality thin films of the kagome metal Co3Sn, which has not been synthesized in bulk form yet. Structural and chemical analyses confirm a hexagonal lattice structure (P63/mmc) composed of direct A-B stacked Co3Sn kagome bilayers. Magnetometry reveals robust easy-plane ferromagnetism with a Curie temperature exceeding 300 K. Magneto-transport measurements demonstrate metallic behavior (carrier density n ≈ 5.01 × 10^22 cm−3) alongside a temperature-independent anomalous Hall conductivity of σAHE ≈ 90 Ω−1·cm−1, extending from 2 K up to room temperature. Results from first-principles density functional theory calculations attribute this anomalous Hall response to intrinsic Berry curvature hotspots near the Fermi level in the spin-split band structure. Our results establish Co3Sn as a room-temperature kagome ferromagnet and highlight the impact of the layer stacking sequence on the material properties of kagome metals from the CoSn-family."

The listing abstract is the same apart from "CoSn family" for "CoSn-family".

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** schematic structures of Co3Sn, Co3Sn2S2, CoSn; (c) toy-brick sketch. No data.
- **Fig. 2 (p. 3):** (a) RHEED, two azimuths, streaks. (b) θ-2θ, 36–45°, log scale: substrate peak (labelled in caption Al2O3(0006), 41.7°), film peak at 42.6 ± 0.05° labelled Co3Sn(0002), broad hump about 37–42° not labelled. Film-peak FWHM about 0.4 ± 0.1° (read from the enlarged panel). Inset rocking curve, FWHM "0.007°", reflection not labelled. (c) φ-scans of "Co3Sn(11-23)", Pt(002), Al2O3(20-21): six peaks each, 60° apart. (d) Co 2p, two asymmetric peaks; no separate satellite peaks visible. (e) Sn 3d. (f) M/Ms at 300 K, IP and OOP, ±2 kOe. IP remanence about 0.45, coercivity about 0.2 kOe. OOP M/Ms about 0.7 at 1 kOe and 0.92 at 2 kOe, still rising. No absolute M.
- **Fig. 3 (p. 4):** (a) circular Hall bar, M drawn along x. (b) ρxx(T): 151.4 ± 0.2 µΩ cm at 300 K, 142.4 ± 0.2 µΩ cm at 2 K (read). (c) ρxy(B) at several φE, ±2.5 T: B-independent offsets from about −2.8 to +2.7 µΩ cm; offsets persist unchanged above saturation. (d) ρSTR(φE): period π, amplitude about 3 µΩ cm. (e) ρAHE(B), 2–300 K: saturation near |B| = 0.4 T; ρAHE about 0.3, 0.6 of saturation at B = 0.1, 0.2 T (±0.1, read); inset 1.981 (top, blue) to 1.940 µΩ cm (bottom, grey) (±0.003).
- **Unnumbered equations (p. 4):** symmetric and antisymmetric parts of ρxy; ρxy_AS = R0 B + ρAHE fitted for B > 1 T.
- **Fig. 4 (p. 5):** (a) DFT bands with SOC, spin along z. (b) Ωz(k), kz = 0, hotspots at six points roughly halfway to the zone corners. (c) −σAHE vs σxx for magnets; Co3Sn point at σxx ≈ 5–6 × 10^3, −σAHE ≈ 110 Ω−1 cm−1 (read, factor about 1.2); regions labelled "Bad Metal / Side Jump", "Berry Curvature / Intrinsic", "High Conductivity / Skew Scattering", with the lower boundary near 4 × 10^3. (d) ρAHE(T), 2–300 K, about 1.98 to 1.95 µΩ cm.
- **Values in text (pp. 4–5):** ρxx(300 K) ≈ "150 µΩ"; RRR = 1.08; ρAHE ≈ 2 µΩ cm; σAHE ≈ ρxy/ρxx^2 ≈ 90 Ω−1 cm−1; n = 5.01 × 10^22 cm−3 (p-type, room temperature); σxx ≈ 6700 Ω−1 cm−1; σAHE(calc) = 108 Ω−1 cm−1.

## 4. Methods

- **Samples:** "Epitaxial thin films of Co3Sn" on Al2O3(0001) with a 5 nm Pt(111) layer; film about 50 nm (pp. 1–2). Results mention one Hall-bar device and "another device" (supplement). The paper does not say whether XRD, XPS, SQUID and transport used the same film.
- **Growth (p. 2):** base pressure < 5 × 10^-10 Torr; substrate 200–220 °C; Co (99.99%), Sn (99.999%) Knudsen cells; fluxes calibrated by beam flux monitor; about 1.6 Å/min; "a Co:Sn flux ratio of 1:1.3".
- **Structure/chemistry:** XRD Cu Kα, 10–100° (only 36–45° shown); XPS Al Kα, referenced to C 1s.
- **Magnetometry/transport (p. 2):** MPMS3, 2–400 K, to 7 T (only 300 K, ±2 kOe shown); PPMS, 19.375 Hz, 700 µA, lock-in; Ar+ milled circular Hall bar.
- **DFT (p. 2):** VASP, PAW, 600 eV, PBE, 7×7×9 k mesh; Wannier90 (Co d, Sn p); AHC on 201×201×151 mesh.
- **Left unstated:** composition of the film by any quantitative method; thickness used to convert resistances; whether the 50 nm includes Pt; treatment of current through the Pt layer; number of films and devices; uncertainties on every quantity; magnetization direction, lattice constants, moments and U used in DFT; XPS surface preparation; substrate signal subtraction in SQUID; which reflection was rocked.

## 5. Supplementary material

Not supplied and not on arXiv (no ancillary files; no published version found). Referred to: large-range XRD (p. 3), Hall-coefficient analysis (p. 4), second-device data (p. 4), reference [30].

## 6. Data and code availability

"Replication data for this manuscript are available via Zenodo https://zenodo.org/records/XXXXX." (p. 5; placeholder). No code statement.

## 7. Headline claims

1. Films of Co3Sn were grown by MBE; first realization (abstract, p. 1, conclusion). Tier 3.
2. Structure is hexagonal P63/mmc with direct A-B stacked kagome bilayers (abstract, p. 2). Tier 2.
3. Easy-plane ferromagnetism (abstract, p. 3). Tier 2.
4. Curie temperature above 300 K (abstract). Tier 2.
5. Temperature-independent σAHE ≈ 90 Ω−1 cm−1, 2–300 K (abstract, p. 4). Tier 2.
6. AHE arises from intrinsic Berry curvature hotspots (abstract, pp. 4–5). Tier 2.
7. Layer stacking sets the properties, contrasted with Co3Sn2S2 (abstract, p. 5). Tier 2.

## 8. Open questions

- Q-1 (p. 2): How does a Co:Sn flux ratio of 1:1.3 give a 3:1 film at 200–220 °C?
- Q-2 (p. 3): How is a D019 Co3Sn(0002) peak at 42.6° distinguished from CoSn, and is there a (0001) reflection near 20.8°?
- Q-3 (p. 3): Which reflection is the "(001)" rocking curve, which is extinct in P63/mmc?
- Q-4 (p. 3): Does a 2θχ of 61.2° correspond to Co3Sn(11-23)?
- Q-5 (pp. 2, 4): How much current flows through the 5 nm Pt layer?
- Q-6 (p. 4): Can a field-independent ρSTR be magnetic AMR when M is saturated out of plane?
- Q-7 (p. 3): RRR 1.08 against 151.4/142.4 from Fig. 3(b)?
- Q-8 (pp. 3–4): Does ρAHE(B) track the out-of-plane M(H)?
- Q-9 (p. 3): Where are the "shake-up satellites typical of metallic Co"?
- Q-10 (p. 5): Is σxx = 6700 in the intrinsic regime of the cited classification?
- Q-11 (p. 5): Data link placeholder.
- Q-12 (p. 4): Units "µΩ" for ρxx; "Fig. 3(d)" cited for ρAHE(T).
