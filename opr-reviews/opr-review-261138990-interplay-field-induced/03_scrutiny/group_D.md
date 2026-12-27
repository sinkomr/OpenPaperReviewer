# Group D: ac susceptibility and spin dynamics

Figures re-read for this group: Fig. 3, Fig. 4 (rendered at 250–600 dpi), Fig. 2(c), (d), Fig. 5(e), Fig. S3, Fig. S4.

Quantities recomputed here from the paper's own fit (Fig. 4(e): τ0 = 5.41 × 10⁻³ s, zν = 11.57, Tg = 3.2 K, τ = 1/2πf): Tf = Tg[1 + exp((ln τ0 − ln τ)/zν)] gives Tf = 6.18, 6.43, 6.85, 7.19, 7.35 K at 13, 33, 133, 373, 603 Hz, matching the abscissae plotted in Fig. 4(e) (−0.07 to 0.26) and the χ″ peaks in Fig. 4(c) (≈ 6.3 → 7.5 K). From these: Mydosh parameter Ω = ΔTf/[Tf Δlog10 f] = (7.35 − 6.18)/(6.18 × 1.666) ≈ 0.11; a least-squares Arrhenius fit ln τ = ln τ0′ + Ea/kBTf gives Ea/kB ≈ 149 K and τ0′ ≈ 4 × 10⁻¹³ s.

### D-01: χ″ peaks indicate dissipation from domain processes

**Check.** Fig. 3(b), (c) show χ″ peaks at the transitions, which indicate dissipation; the link to domain-wall motion and irreversible processes is a standard reading for first-order transitions in ordered magnets ([39], [40], not opened, unverified). The plotted χ″ goes below zero away from the peaks (Figs. 3(c), 4(a), 4(c)), which points to a phase or background offset that is not discussed (P-45); the peaks themselves are well above it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: No frequency shift at 1.5 T (first MMT)

**Claim (verbatim).** "Notably, all transitions with a superposed dc field of 1.5 T exhibit no frequency-dependent peak shift, as illustrated in Fig. 4 (a)." (Sec. 3.3, p. 6)

**Internal evidence.** Fig. 4(a) (23–273 Hz, 9 Oe): the χ′ step near 10–11 K, the kink near 16 K and the χ″ peaks near 3 K, 10 K and 16 K do not move with frequency at the resolution of the plot (≲ 0.1–0.2 K); only amplitudes change. Fig. S4(a) on a crystal from another batch (13–603 Hz, 5 Oe) shows the same. With the plotted resolution, a shift below ~0.15 K over 1.67 decades at ~10 K corresponds to Ω ≲ 0.01, an order of magnitude below the Ω ≈ 0.11 found at 2.7 T.

**Literature.** For long-range-ordered transitions Ω ≈ 0 is the usual finding [48] (C-005).

**Alternatives.** A shift below the resolution; the noisy 13 Hz χ″ trace in Fig. S4(a) limits the bound there. The two measurements used different drive amplitudes (9 and 5 Oe) and frequency windows; S4 removes this difference.

**Standard practice.** P-7: this is the paper's null comparison, and it is shown. P-15: no numerical bound on the shift is given.

**Strongest reading.** As written, within 13–603 Hz and ~0.1–0.2 K resolution, in two crystals.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), Fig. S4(a)

### D-03: Frequency-dependent peak shift at 2.7 T (second MMT region)

**Claim (verbatim).** "However, the lower temperature peak in the second MMT region demonstrates a clear frequency-dependent peak shift, as shown for an applied dc field of 2.8 T and 2.7 T in Fig. 4 (b) and 4 (c) respectively." (Sec. 3.3, p. 6). Judged here for 2.7 T; the 2.8 T part is D-11.

**Internal evidence.** Fig. 4(c) (13–603 Hz, 5 Oe): the χ″ peak moves monotonically from ≈ 6.3 K to ≈ 7.5 K and the low-T χ′ shoulder moves with it, while the PM→1/3 peak near 10.8 K in the same runs does not move, an internal control against thermometry lag. Fig. S4(b) on a second-batch crystal reproduces the shift (≈ 6.0 → 7.3 K, 13–603 Hz). Ω ≈ 0.11.

**Literature.** Ω ≈ 0.11 lies in the range [48] (C-005) associates with non-interacting superparamagnet-like relaxation (Ω > 0.05), well above cluster glasses (0.01–0.05).

**Alternatives.** Thermal lag between sweeps at different frequencies would shift all peaks alike; the unshifted 10.8 K peak excludes it. Sweep direction and protocol (ZFC or FC; cooling or warming) are not stated (P-39) although the ZFC and FCW curves at 2.7 T differ below ~5 K (Fig. 2(d)); the shift could depend on history, which is not tested.

**Strongest reading.** At 2.7 T, the χ peak at the 1/3→2/3 boundary shifts by ≈ 1.2 K between 13 and 603 Hz, reproducibly in two crystals.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c), Fig. S4(b)

### D-04: τ0 = 5.41(4) × 10⁻³ s from critical slowing down

**Claim (verbatim).** "...the best fit in the ln τ vs ln (Tf/Tg − 1) curve in Fig. 4 (e) obtained by employing the method described in [48] yielded τ0 = 5.41(4) x 10−3 sec." (Sec. 3.3, p. 6)

**Internal evidence.** The values reproduce the plotted points (see recomputation above). But: (i) three parameters (τ0, zν, Tg) are fitted to five points; the quoted uncertainties (±0.04 × 10⁻³ s, ±0.05) are those of a straight-line fit at fixed Tg, and Tg = 3.2 K carries none, so they omit the dominant correlation with Tg (P-17, P-40). (ii) The reduced temperature Tf/Tg − 1 is 0.93–1.30, far outside the critical region where the power law applies (P-28). (iii) The law describes critical slowing down at a continuous spin-glass freezing; here the feature sits at a first-order phase boundary. (iv) No alternative is compared; the Arrhenius description fits the same points with Ea/kB ≈ 149 K and τ0′ ≈ 4 × 10⁻¹³ s (P-43).

**Literature.** [48] (C-005), the method cited, states that "the magnitudes of the evaluated parameters ... depend on the choice of T0 and TSG" and gives typical ranges τ0* ≈ 10⁻¹²–10⁻¹³ s (canonical) and 10⁻⁷–10⁻¹⁰ s (cluster glass), zν ≈ 4–12. τ0 = 5 × 10⁻³ s is four to ten orders above these, and the paper does not address this (P-11, P-42).

**Strongest reading.** The five (f, Tf) points can be described by the power law with these parameters; the parameters are not uniquely determined and the quoted uncertainties are too small.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(e); C-005
- **Would settle it:** a joint fit with Tg free, reporting the covariance, and a comparison with Arrhenius and Vogel–Fulcher forms.

### D-05: Large τ0 indicates slow relaxation

**Claim (verbatim).** "The relatively large value of τ0 indicates slow spin relaxation dynamics across the second metamagnetic transition." (Sec. 3.3, p. 6)

**Internal evidence.** Slow relaxation is shown directly by D-03: a peak that shifts within 13–603 Hz means relaxation times of ~0.3–12 ms at 6–7.5 K. The inference through τ0 does not hold: τ0 in the power law is set by forcing Tg far below Tf, and the Arrhenius description of the same points gives an ordinary attempt time (~10⁻¹³ s) with a barrier of ~150 K, i.e. slow because thermally activated over a large barrier, not because the microscopic time is slow.

**Literature.** C-005 (typical τ0 ranges, parameter non-uniqueness).

**Strongest reading.** The dynamics at the 2.7 T feature are slow (ms at 6–7 K); τ0 = 5 ms is not a microscopic spin-flip time.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c), (e); C-005
- **Would settle it:** relaxation measured over a wider frequency or time window (e.g. dc relaxation after field steps), fitted with an activated law.

### D-06: Origin in domain dynamics or correlated spin textures

**Claim (verbatim).** "Such slow relaxation may originate from domain dynamics or other non-equilibrium magnetic processes associated with slow collective spin dynamics due to the presence of correlated spin textures near this transition [49–52]." (Sec. 3.3, p. 6)

**Internal evidence.** No measurement distinguishes the options. Features consistent with domain or nucleation dynamics at a first-order boundary are in the paper: field and thermal hysteresis (C-03, C-06), ZFC/FCW bifurcation that SM Sec. 3 attributes to phase coexistence, and activated-type parameters (D-05). Nothing points specifically to "correlated spin textures".

**Literature.** [49–52] (not opened, unverified) concern skyrmion or antiskyrmion hosts and EuAuBi.

**Strongest reading.** Thermally activated domain or phase-front dynamics at a first-order boundary is consistent with the data; spin textures are not evidenced.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), (d), Fig. 4(c), SM Sec. 3
- **Would settle it:** magnetic imaging (MFM) across the 2.7 T boundary, or ac-amplitude and dc-relaxation dependence.

### D-07: The two MMTs are "fundamentally distinct"

**Claim (verbatim).** "Here, we show that the two metamagnetic transitions in TbTi3Bi4 are fundamentally distinct, based on the ac susceptibility measurements." (Abstract)

**Internal evidence.** The basis is D-02 against D-03: at a fixed dc field, the temperature-sweep crossing of the AFM→1/3 boundary (1.5 T, ~10 K) shows no peak shift, while the crossing of the 1/3→2/3 boundary (2.7 T, ~6–7.5 K) shifts with Ω ≈ 0.11, in two crystals. This is a real, reproducible difference in low-frequency response. What is compared, however, is one field and one temperature window for each boundary; the field-driven steps at 2 K that the abstract calls the two MMTs were not measured at several frequencies (Fig. 3(c) is at 57 Hz only). Both transitions are first-order and hysteretic and both dissipate (χ″ peaks at each, D-01; the paper itself attributes the first's χ″ to "domain-wall motion, pinning and depinning"). The ac amplitude dependence was not tested (P-44). The 1/3→2/3 boundary at 2.7 T has no resolved Cp anomaly (Fig. 5(e)).

**Literature.** [48] (C-005): Ω ≈ 0 is usual for long-range ordering, and Ω > 0.05 for activated, non-interacting relaxation. [58] (C-004) finds stripe domains at both MMTs in GdTi3Bi4, with a different character at each.

**Alternatives.** A single mechanism (thermally activated motion of phase fronts or domain walls) with a much larger barrier, or a different pinning landscape, at the AFM→1/3 boundary than at the 1/3→2/3 boundary would place the first's relaxation outside the 13–603 Hz window and produce the same contrast. From the Arrhenius relation Ω ≈ ln10·kBT/Ea, Ω ≲ 0.01 at 10 K requires only Ea/kB ≳ 2000 K. Nothing in the paper distinguishes "different kinetics of one kind" from "fundamentally distinct mechanisms".

**Standard practice.** P-7 (control) is met; P-8 (alternatives tested by measurement) and P-9 (independent line of evidence) are not (see E-08).

**Strongest reading.** In temperature sweeps at fixed field, the 1/3→2/3 boundary shows slow (ms) relaxation in the 13–603 Hz window and the AFM→1/3 boundary does not, reproducibly in two crystals; the two transitions differ in their low-frequency dynamics. That they are "fundamentally distinct" in mechanism is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), (c), Fig. S4, Fig. 3(b), Fig. 5(e); C-005
- **Would settle it:** frequency- and amplitude-dependent χ(H) through both MMTs at the same temperatures (2–8 K), with dc relaxation after field steps, to compare barriers or relaxation spectra directly.

### D-08: Only the second MMT is frequency dependent; slow non-equilibrium dynamics absent at the first

**Claim (verbatim).** "...only the second metamagnetic transition exhibits frequency dependence in ac susceptibility, indicating slow non-equilibrium spin dynamics that are absent at the first metamagnetic transition." (Abstract)

**Internal evidence.** "Only the second ... exhibits frequency dependence": the peak position shifts only at 2.7 T (D-02, D-03); the amplitudes do depend on frequency at 1.5 T (Fig. 4(a): the χ″ peak near 3 K drops by ~40% from 23 to 273 Hz; Fig. S4(a)). So the statement holds for peak position, not for frequency dependence in general. "Absent at the first": the paper's own χ″ peak at the AFM→1/3 transition (Fig. 3(b), Fig. 4(a)) is attributed in Sec. 3.2 to irreversible domain processes, i.e. non-equilibrium dissipation is present there too; what is absent is relaxation on the 1.7–12 ms scale probed.

**Literature.** C-005 as in D-07.

**Alternatives.** As in D-07; the absence is bounded by one frequency window and one temperature.

**Strongest reading.** Only the 1/3→2/3 feature shows a frequency-dependent peak position within 13–603 Hz, indicating slow (ms) relaxation there; no relaxation in that window is seen at the AFM→1/3 transition, which is nonetheless dissipative.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), (c), Fig. S4, Fig. 3(b), Sec. 3.2
- **Would settle it:** as for D-07; in particular χ(f) over a wider window (e.g. 0.1 Hz–10 kHz) at the first transition.

### D-09: dM/dT shows the same transitions

**Claim (verbatim).** "The transitions observed in the temperature-dependent ac susceptibility data are also evident in the temperature-dependent dM/dT data derived from ZFC-M(T) data, as shown in Fig. 4 (d)." (Sec. 3.3, p. 6)

**Internal evidence.** At 1.5 T the dM/dT peak near 3.5 K and dip near 10.5 K match the ac features (Fig. 4(a)) and the ZFC M(T) of Fig. 2(d). The 2.7 T and 2.8 T traces in Fig. 4(d) coincide point for point over 2–20 K, including a gap in both near 6.5 K (seen at 600 dpi). The ZFC M(T) curves at these fields in Fig. 2(d) differ (2.7 T: low-T maximum near 4.5 K, cusp near 11 K; 2.8 T: rise below ~3 K, cusp near 9 K), so their derivatives cannot be identical; one trace appears to have been plotted twice (P-6). The common low-T dM/dT peak near 3 K also does not match the 2.7 T ac peak at 6.3–7.5 K.

**Strongest reading.** At 1.5 T, dM/dT shows the transitions seen in ac susceptibility. For 2.7 T and 2.8 T the figure does not show two independent data sets.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d) vs Fig. 2(d) and Fig. 4(c)
- **Would settle it:** the separately derived 2.7 T and 2.8 T dM/dT curves.

### D-10: Replicate on a second-batch crystal

**Check.** Fig. S4 shows, for a crystal from an independent growth, no shift at 1.5 T and a shift of ≈ 1.3 K at 2.7 T over 13–603 Hz. One replicate; it supports D-02 and D-03 (P-47).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-11: Frequency-dependent peak shift at 2.8 T

**Claim (verbatim).** "...the lower temperature peak in the second MMT region demonstrates a clear frequency-dependent peak shift, as shown for an applied dc field of 2.8 T ... in Fig. 4 (b)..." (Sec. 3.3, p. 6)

**Internal evidence.** In Fig. 4(b) (33–373 Hz, 5 Oe) the χ′ peak near 9 K does not move (the arrow marks a falling amplitude), and the χ″ features labelled "2/3 to FP" (~7–8 K) and "PM to 2/3" (~9 K) change in amplitude with frequency; the χ″ trace is broad and noisy (±0.5 × 10⁻³ emu mol⁻¹ Oe⁻¹), and any shift of the lower feature is a few tenths of a kelvin at most, not clearly resolved.

**Strongest reading.** At 2.8 T the ac response is frequency dependent in amplitude; a peak shift is not clearly resolved.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** a wider frequency range at 2.8 T, as at 2.7 T.

## Group D summary

- Verdicts: 4 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-07, D-08 (E-07, E-08, G-03, G-04)
- Registry changes made in this phase: D-03 split: the 2.8 T part becomes D-11. D-04 and D-05 changed from headline to not headline (they support the abstract's "slow ... dynamics" through D-08 but are not themselves in the title, abstract or conclusion).
