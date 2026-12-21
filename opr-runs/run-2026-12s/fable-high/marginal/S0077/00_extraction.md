# Phase 0: Extraction

Review mode: standard. The intake question was not asked because the run is automated (see `prompt.md`).

The paper was read in full from the PDF (11 pages) and its text extraction; every page was also rendered and viewed, and the panels behind headline quantities were cropped at 300 to 800 dpi to read values.

## 1. Bibliographic header

- **Title:** Canonical spin glass behavior and memory effects in van der Waals magnet (Fe0.55Ni0.45)3GaTe2
- **Authors as printed:** P. Biswal, Kakan Deb, Nitesh Kumar, D. Samal, Prabhat Mandal
- **Venue:** arXiv preprint, cond-mat.mtrl-sci. No journal reference on the listing.
- **Identifier:** arXiv:2611.22781; version v1, submitted 17 Nov 2026 (the PDF is dated November 18, 2026).
- **Publicly available:** yes (https://arxiv.org/abs/2611.22781v1).
- **Notices:** the arXiv listing (opened 2026-12-21) shows a single version, no withdrawal, no comment field, no journal reference and no correction or retraction notice.

## 2. Abstract (verbatim, from the PDF)

"We demonstrate the canonical spin-glass behavior and non-equilibrium dynamics in a single-crystalline Ni-doped van der Waals magnet (Fe0.55Ni0.45)3GaTe2 with a freezing temperature Tf ≃45.5 K from detailed ac susceptibility and dc magnetization measurements. The temperature-dependent dc magnetization exhibits strong magnetic irreversibility and the ac susceptibility shows that the peak at Tf shifts towards higher temperatures with increase in ac frequency, indicating the presence of a spin-glass state. The relative shift of the freezing temperature δTf per decade of frequency in ac susceptibility is estimated to be 0.0072. Dynamic scaling analysis of the frequency-dependent freezing temperature using the power law reveals the single spin flip relaxation time τ0 =2×10−13 s and critical exponent zν=8.1, while the Vogel-Fulcher law yields Vogel-Fulcher temperature T0 =43 K and activation energy Ea /kB =81 K with Ea /kB T0 =1.88. The obtained values of these characteristic parameters lie well within the range associated with a canonical spin glass. The detailed non-equilibrium dynamics study, involving the magnetic relaxation and memory effect, further confirms the glassy behavior. The memory effect in zero-field-cooled magnetization establishes that the glassy state arises from the cooperative spin-spin interaction and not from superparamagnetism. The asymmetric response of magnetic relaxation with respect to negative and positive temperature cycle favors the hierarchical model of memory effects over the droplet model."

The abstract on the arXiv listing has the same sentences; it differs only in typography ("spin glass state" for "spin-glass state", "≈" for "≃").

## 3. Figures, tables and equations

Readings from plots carry the uncertainty stated with each. All crops were made from the PDF at 300 to 800 dpi.

- **Fig. 1 (p. 2).** (a) EDXS spectrum with a table: Fe 26.0, Ni 23.2, Ga 16.7, Te 34.1 at.%; label "x = 0.45 ± 0.02". (b) Elemental maps for Fe K, Ni K, Ga K, Te L, scale bars 10 μm. (c) Out-of-plane XRD, peaks indexed (002) to (0014); inset photograph of a crystal with a 1 mm scale. (d) Structure schematic with sites Fe1/Ni1, Fe2/Ni2, Ni3.
  - Text, p. 3: "an average ratio of Fe:Ni:Ga:Te = 26:23.2:16.7:34.1"; starting molar ratio "Fe:Ni:Ga:Te = 0.67:0.33:1:2".
- **Fig. 2 (p. 3).** M(T) at 50 Oe, ZFC and FC; marker "Tf ≃ 45.5 K". Upper inset M(H) at 5 K to ±5 T; lower inset 1/χ(T) at 1 T (FC) with a modified Curie-Weiss fit.
  - Read from the 400 dpi crop (±0.01 emu/g, ±0.5 K): peak M ≈ 0.555 emu/g at ≈ 45.5 K; FC ≈ 0.38 at 3 to 10 K, ≈ 0.395 at 20 K, ≈ 0.47 at 30 K; ZFC ≈ 0.075 at 3 to 5 K, ≈ 0.12 at 10 K, ≈ 0.22 at 20 K, ≈ 0.45 at 30 K; ≈ 0.015 at 100 K.
  - Upper inset: M(5 T) ≈ 13.5 ± 0.5 emu/g, loop open near H = 0.
  - Lower inset: 1/χ ≈ 80 mol Oe/emu at ≈ 350 K; data run to ≈ 350 K.
  - Text, p. 4: "χ0=-4.068×10−4 emu mol−1Oe−1, C=3.402(3) emu mol−1Oe−1 K and θCW=78.60(8) K". The fit range is not stated.
- **Fig. 3 (p. 4).** (a) χ′(T) for 1, 3, 10, 30, 100, 300, 999 Hz, in 10⁻⁶ emu/Oe (not normalised to mass); peak ≈ 9.2 to 9.5 × 10⁻⁶ emu/Oe near 46 to 48 K; data points about 0.5 K apart near the maximum and about 1 K apart elsewhere (the embedded image is a raster of about 210 ppi, so single points cannot be read more finely). χ″ is not shown. (b) log τ against log t with a line; labels "Zν=8.1", "τ0=2x10⁻¹³ s". (c) Tf against 1/(log(f0/f)) with a line; labels "EA/kB=81 K", "T0=43 K".
  - Fig. 3(c), marker centres from the 800 dpi crop (±0.02 K): Tf = 46.42, 46.60, 46.65, 46.70, 46.80, 47.00, 47.40 K at abscissae 0.0786, 0.0818, 0.0855, 0.0891, 0.0934, 0.0978, 0.1032. These abscissae equal 1/log10(f0/f) for f = 1 … 999 Hz with f0 = 5 × 10¹² Hz, that is 1/τ0 for τ0 = 2 × 10⁻¹³ s.
  - Fig. 3(b), marker centres (±0.003 in log t): log t = −1.685, −1.588, −1.550, −1.492, −1.461, −1.409, −1.334 at log τ = 0, −0.48, −1, −1.48, −2, −2.48, −3. The drawn line runs from (−1.69, +0.11) to (−1.32, −3.06): slope −8.6, intercept −14.4.
  - Text, p. 4: "δTf is found to be 0.0072"; "τ0 and zν are obtained to be 2×10−13 s and 8.1"; "Ea/kB = 81 K and T0 = 43 K"; "α is obtained to be 0.055"; "Ea/kBT0 is estimated to be 1.88". The value of TSG used in Eq. 2 is not given anywhere.
- **Eq. 1 (p. 4).** Mydosh parameter δTf = ΔTf/(Tf Δ(log10 f)). **Eq. 2.** τ = τ0 ((Tf − TSG)/TSG)^(−zν). **Eq. 3, 4.** Vogel-Fulcher law and its linearised form.
- **Fig. 4 (p. 5).** ZFC M(T) at 50 Oe with 1 h halts at 10, 15, 20, 25 K, with the reference ZFC and FC curves. Steps are visible at each halt.
- **Fig. 5 (p. 5).** (a) ZFC relaxation M(t) at 5 K, 50 Oe, for tw = 100 s and 5000 s, with fits of Eq. 5. Read (±0.0001 emu/g): tw = 100 s curve from ≈ 0.0434 to ≈ 0.0451 at 15 000 s; tw = 5000 s curve from ≈ 0.0451 to ≈ 0.0467. Scatter of the raw points ≈ ±1 × 10⁻⁴ emu/g. (b) S(t) for tw = 3000 s against t (×10⁵ s, log axis), "a.u.", with a dashed line labelled "3000 sec"; inset M(t)/M(t=0) for tw = 3000 s.
  - Fig. 5(b), read from the 400 dpi crop: maximum S ≈ 0.01062 at t ≈ 3100 to 3200 s; first point S ≈ 0.00674 at t ≈ 19 s; last point S ≈ 0.0088 at t ≈ 3.6 × 10⁴ s. The S(t) points show no visible scatter. Inset: M(t)/M(t=0) rises from 1.0 to ≈ 1.33 at 3.5 × 10⁴ s (≈ 1.28 at 1.5 × 10⁴ s).
  - Text, p. 5: "M0=0.045 and 0.047 emu/g, Mg=0.002 and 0.002 emu/g, τ=2797 and 3411 s, β=0.35 and 0.354 for tW=100 and 5000 s".
- **Eq. 5 (p. 5).** M(t) = M0 − Mg exp[−(t/τ)^β]. **Eq. 6 (p. 6).** W(t) = A t^(−n), t ≥ t0.
- **Fig. 6 (p. 6).** (a) log W against log t at 10 and 15 K (50 Oe cooling field) with linear fits; inset TRM decay M(t)/M(0) at 5, 10, 15 K with fits, labels n = 0.86, 0.865, 0.853. (b) Same at 10 K for 25 Oe, n = 0.869; inset compares 25 and 50 Oe. W(t) is noisy beyond log t ≈ 3.5.
- **Fig. 7 (p. 7).** FC memory: reference FC warming curve, cooling curve with zero-field halts of 1.5 h at 10, 18, 28 K, and the subsequent warming curve, which shows steps at the three temperatures.
- **Fig. 8 (p. 7).** ZFC memory: reference and memory ZFC curves, and ΔM. Read (±0.0005 emu/g): dips ΔM ≈ −0.0022 at 10 K and ≈ −0.015 at 25 K (M ≈ 0.31 emu/g at 25 K, so ≈ 5 %); ΔM ≈ +0.0015 between 30 and 42 K, where the plotted ΔM ends.
- **Fig. 9 (p. 8).** Relaxation at 20 K with a 10 K interval, field unchanged. (a) ZFC, 50 Oe: 0.278 → 0.340 emu/g in t1; ≈ 0.333 at 10 K; 0.340 → 0.348 in t3. (b) FC then field off: 0.262 → 0.202; ≈ 0.189 at 10 K; 0.201 → 0.194. Insets: t1 and t3 joined, with a fit of Eq. 5. (Readings ±0.002.)
- **Fig. 10 (p. 8).** As Fig. 9 with the field switched during the 10 K interval. (a) FC: 0.26 → 0.19; 0.415 at 10 K in 50 Oe; 0.192 → 0.180. (b) ZFC: 0.28 → 0.35; 0.125 at 10 K in 0 Oe; 0.343 → 0.357.
- **Fig. 11 (p. 9).** Relaxation at 20 K with a 30 K interval, 50 Oe. ZFC: 0.29 → 0.345; 0.55 → 0.57 at 30 K; ≈ 0.535, flat, back at 20 K. FC then field off: 0.27 → 0.225; 0.03 → 0.01 at 30 K; ≈ 0.04, flat, back at 20 K. (Readings ±0.005.)
- There are no tables other than the EDXS inset of Fig. 1(a).

## 4. Methods (as stated)

- **Growth (p. 3):** self-flux; Fe powder (99.9%), Ni powder (99.99%), Ga lumps (99.9%), Te lumps (99.999%), molar ratio Fe:Ni:Ga:Te = 0.67:0.33:1:2; alumina crucible in evacuated quartz; 1000 °C for 24 h, to 800 °C at 100 °C/h, to 720 °C at 5 °C/h, 50 h hold, to 350 °C at 5 °C/h. Crystals "≈ 4 × 3 × 0.1 mm3".
- **Composition (p. 3):** EDXS (Quanta 250 FEG) "on a few randomly selected crystals".
- **XRD (p. 3):** Rigaku SmartLab, 9 kW, Cu Kα; out-of-plane scan only.
- **Magnetometry (p. 3):** "Magnetic measurements were carried out on single crystals of Ni0.45FGT using a superconducting quantum interference device based magnetometer (Quantum Design SQUID-VSM)."
- **dc (p. 3-4):** M(T) ZFC and FC at 50 Oe; M(H) at 5 K to 5 T; 1/χ at 1 T, FC.
- **ac (p. 4):** 1 to 999 Hz, seven frequencies, Hac = 2 Oe.
- **Relaxation and memory (p. 5-9):** cooling from 100 K at 1 K/min; ZFC relaxation at 5 K, 50 Oe, tw = 100, 5000, 3000 s; TRM at 5, 10, 15 K after 3 h in 50 Oe, and at 10 K in 25 Oe; FC memory with 1.5 h zero-field halts at 10, 18, 28 K; ZFC memory with 2.5 h halts at 10 and 25 K; temperature cycles 20 → 10 → 20 K and 20 → 30 → 20 K.
- **Analysis:** modified Curie-Weiss fit; Mydosh parameter; power-law and Vogel-Fulcher fits of Tf(f); stretched-exponential fits (Eq. 5); S(t) = dM/d(ln t); power-law fits of W(t) (Eq. 6).

**Samples named.** Abstract: "a single-crystalline Ni-doped van der Waals magnet (Fe0.55 Ni0.45 )3 GaTe2". Methods: "Single crystals of (Fe0.55 Ni0.45 )3 GaTe2 were grown"; EDXS "on a few randomly selected crystals"; magnetic measurements "on single crystals of Ni0.45 FGT". Conclusion: "(Fe0.55 Ni0.45 )3 GaTe2". One composition throughout; every figure is labelled or described as Ni0.45FGT. The paper does not say how many crystals were measured, or whether all magnetic figures come from the same crystal.

**Left unstated, which a reader would need:**

- the direction of the applied dc and ac fields relative to the c axis, for a plate-like crystal of a family with strong perpendicular anisotropy;
- the mass of the measured crystal(s), and whether one crystal or several were used across Figs. 2 to 11;
- how Tf was located on each χ′(T) curve (data spacing ≈ 0.5 K near the maximum, total shift ≈ 1 K), and its uncertainty;
- the value of TSG in the power-law fit, whether f0 was fixed in the Vogel-Fulcher fit, and the uncertainty of every fitted dynamic parameter;
- the temperature range of the Curie-Weiss fit;
- how S(t) was obtained from M(t) (numerical derivative, smoothing, or derivative of a fitted curve);
- the warming rate and temperature step of the M(T) and χ′(T) scans;
- how the remanent field of the superconducting magnet was handled before the 50 Oe and zero-field steps;
- the time origin and first-point delay of the relaxation curves.

## 5. Supplementary material

None is referred to in the text, and the arXiv listing has no ancillary files. Nothing is missing. (`run.json` records `supplementary_provided: true` in the sense that no supplementary item is outstanding.)

## 6. Data and code availability

The paper makes no statement about data or code availability.

## 7. Headline claims

The title and abstract depend on these. The numerical values quoted in the abstract (δTf, τ0, zν, T0, Ea) are registered in Phase 2 as supporting quantities of headline claim 5.

1. The compound is established as a canonical spin glass with Tf ≃ 45.5 K (title; abstract sentence 1; p. 2; conclusion). Tier 2.
2. The dc magnetization shows strong irreversibility below a maximum at about 45.5 K (abstract 2; p. 3, Fig. 2). Tier 1.
3. The χ′ peak shifts to higher temperature with frequency (abstract 2; p. 4, Fig. 3a). Tier 1.
4. That shift indicates a spin-glass state (abstract 2; p. 4). Tier 2.
5. The characteristic parameters from the frequency shift lie well within the range of a canonical spin glass (abstract 5; p. 4). Tier 2.
6. Relaxation and memory measurements further confirm the glassy behaviour (abstract 6; p. 5-9). Tier 2.
7. The ZFC memory effect establishes cooperative spin-spin interaction and excludes superparamagnetism (abstract 7; p. 7; conclusion). Tier 2.
8. The asymmetric response to negative and positive temperature cycles favours the hierarchical model over the droplet model (abstract 8; p. 9; conclusion). Tier 2.

## 8. Open questions

- Q-1 (p. 4, Fig. 3b): do the stated τ0 = 2 × 10⁻¹³ s and zν = 8.1 reproduce the line and points plotted in Fig. 3(b)?
- Q-2 (p. 4): what TSG was used in Eq. 2, and how far do τ0 and zν move when it changes by the uncertainty of Tf?
- Q-3 (p. 4, Fig. 3a): how was Tf read to 0.05 K from χ′(T) data spaced ≈ 0.5 K, and what is its uncertainty?
- Q-4 (p. 4, Fig. 3c): was f0 fixed at 1/τ0 in the Vogel-Fulcher fit, and is T0 = 43 K the fitted intercept?
- Q-5 (p. 4): is Ea/kBT0 = 1.88 inside the range "2-3" that the paper gives for canonical spin glasses?
- Q-6 (p. 5, Fig. 5b): how was S(t) computed, given that it shows no scatter while M(t) in Fig. 5(a) does?
- Q-7 (p. 5-6, Fig. 5): does the S(t) maximum follow tw, given that the fitted τ is 2797 s for tw = 100 s and 3411 s for tw = 5000 s?
- Q-8 (p. 5, Fig. 5): why does M(t)/M(0) rise by ≈ 30 % for tw = 3000 s (inset of Fig. 5b) but by ≈ 4 % for tw = 100 and 5000 s (Fig. 5a) under the same stated conditions?
- Q-9 (p. 3, 5; Figs. 2 and 5a): why is the ZFC magnetization at 5 K and 50 Oe ≈ 0.075 emu/g in Fig. 2 but 0.043 to 0.047 emu/g in Fig. 5(a)?
- Q-10 (p. 8-9; Figs. 2, 9, 11): why does M at 30 K in 50 Oe reach 0.55 to 0.57 emu/g in Fig. 11 when the FC value at 30 K in Fig. 2 is ≈ 0.47 emu/g, and why is M_ZFC + M_TRM at 20 K (≈ 0.54) above the FC value in Fig. 2 (≈ 0.40)?
- Q-11 (p. 3): in which direction was the field applied, and is the peak susceptibility affected by demagnetization?
- Q-12 (p. 6): were the TRM exponents n measured over a wide enough range of temperature (5 to 15 K, Tf ≃ 45.5 K) and field (25, 50 Oe) to call n independent of both, and does Ref. [56] give this as a criterion for a canonical spin glass?
- Q-13 (p. 7-9): does the temperature-cycling asymmetry discriminate between the hierarchical and droplet pictures, or would any thermally activated system with a spread of barriers show it?
- Q-14 (p. 3): do the quoted EDXS percentages give x = 0.45, and in what sense is that "nominal" when the feed ratio was Fe:Ni = 0.67:0.33?
- Q-15 (p. 3-4): the susceptibility at Tf is far above C/Tf and θCW exceeds Tf; is freezing of individual atomic spins compatible with that, or are ferromagnetically correlated regions the freezing units?
- Q-16 (p. 4): why is χ″(T) not shown, and no dc-field dependence of the χ′ peak?
- Q-17 (p. 2): the text names "Parkin et al." [32], "Kurebayashi et al." [28], "Zhang et al." [29] and "Chen et al." [35] for works whose reference-list first authors are B. Pal, S. Khan, X. Wang and K. Zhu; is each citation attached to the intended work?
- Q-18 (whole paper): no uncertainty is given for δTf, τ0, zν, T0, Ea, β, τ or n.

No text addressed to a reviewer or to an AI system was found in the paper or on its listing page.
