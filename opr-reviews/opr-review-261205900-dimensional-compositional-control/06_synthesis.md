# Review of "Dimensional and compositional control of coherent transport in direct-bandgap GeSn"

| | |
|---|---|
| Paper | arXiv:2612.05900, v1 (3 December 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports low-temperature magnetotransport in heavily P-doped GeSn. It claims four things. Thinning the layer to 20–25 nm keeps the Shubnikov–de Haas (SdH) oscillations of minority Γ electrons, and tilted-field data show a 3D origin. The oscillations persist in 200–300 nm nanowires. In high-Sn wires, conductance fluctuations (UCF) are hidden by a conducting p-type buffer. In a lower-Sn (8.5 at.%) layer with less buffer conduction, UCF appear, with phase-coherence lengths of 100–200 nm. What holds: light-mass SdH oscillations survive thinning (B-08). They do not follow the 1/cos θ law of a 2D sheet (C-03). SdH-like oscillations persist in the wires (D-01). Weak localization (WL) is seen everywhere (G-01). The 8.5 at.% devices show aperiodic, temperature-damped fluctuations consistent with UCF (F-05). What does not hold as written is the explanatory part. The stated mechanism, that UCF "scale with the fractional contribution" of the coherent channel, is not what UCF theory gives for an absolute conductance fluctuation (E-04). The comparison changes composition, geometry and transport regime together (G-02). The 100 nm UCF coherence length was extracted without thermal averaging, although the paper's own diffusion constant gives a thermal length shorter than lφ (F-07). The single most important reason is that the buffer-conduction mechanism behind both compositional headlines is argued, not tested.

**In plain language.** The authors measured how electrons move in tiny devices made of a germanium–tin alloy at temperatures near absolute zero. They show that a special group of fast electrons keeps showing its quantum signature when the material is made thinner and narrower. They also see quantum "interference noise" in one alloy but not another, and blame a leaky layer underneath. That explanation is plausible, but the paper does not test it, and one of the two coherence lengths it reports is probably underestimated because of how it was calculated.

## 2. What the paper establishes

- **SdH oscillations of a light minority electron population survive thinning to 20–25 nm** in 12 and 14 at.% layers (B-02, B-07, B-08). The masses are 0.04–0.06 m0 and the quantum mobilities 2400–3500 cm²V⁻¹s⁻¹. Temperature series and raw data are shown, and masses carry uncertainties.
- **The oscillations are not from a single strictly 2D sheet** (C-01, C-03): their extrema stay fixed in 1/B from 0° to 45°, where a 2D sheet would shift them by a factor 0.71. This is a clean test.
- **SdH-like oscillations persist in 200–300 nm nanowires** (D-01, D-06). Their two maxima sit where Landau levels n = 1, 2 of a 16 T orbit fall. They are symmetric in B and reproduced in a second segment of the same wire. The raw resistance shows them before any subtraction. μq is ≈3000 cm²V⁻¹s⁻¹ (D-04, narrower form).
- **Weak localization is present in every device type** (G-01).
- **The p-type buffer conducts, and conducts less at 8.5 at.% Sn** (E-01, F-01). The paper measured this directly on buffer-only Hall bars, the right kind of control to attempt.
- **Aperiodic, temperature-damped magnetoconductance fluctuations recurring at the same fields across temperatures appear in two 8.5 at.% Hall bars**, consistent with UCF (F-05).
- **The apparent nanowire mass is 0.157–0.166 m0** (E-05), as fitted.
- Recomputations agree with the figures for μq in the thinned layer (0.11 ps, 0.061 m0 → 3170 cm²V⁻¹s⁻¹), for the UCF rms length (Eq. 7 → 118 nm) and for the ACF length (Bc ≈ 0.45 T → 96 nm).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**3.2.1 The buffer mechanism for suppressed UCF is argued, not shown, and its stated basis does not follow from UCF theory (E-03, E-04, E-06, G-02, G-05).**
The paper says buffer conduction hides UCF but leaves SdH and WL visible, because UCF "scale with the fractional contribution of the coherent electronic channel to the total conductance" (Sec. 3.4, p. 13). For a conductor in parallel, Gtot = Gn + Gb. An absolute conductance fluctuation δGn appears unchanged in Gtot, just as the WL correction of the same channel does. Only δR/R is diluted. The cited theory gives an absolute amplitude "of order e²/h independent of sample size" [C-006, abstract] and treats independent contributions by adding variances [C-005, full text]. The wires show WL of ≈0.025–0.06 × 2e²/h (Fig. SI-3), so a buffer that leaves WL visible would leave UCF of similar size visible too. The paper gives no expected UCF amplitude and no noise floor, and does not analyse the ≈10 Ω aperiodic structure at |B| < 5 T in Fig. 3b. The supporting heavy apparent mass (E-06) is not corrected with the measured buffer conductance, although the paper has the data to try. The comparison behind "lower Sn enables UCF" (G-02) changes composition, geometry (300-nm wires vs 1-μm Hall bars) and transport regime (Γ-SdH vs L-dominated) at once. *Resolve with:* same-geometry devices on both wafers; an expected-amplitude estimate and noise floor for the wires; a buffer-corrected mass fit.

**3.2.2 The UCF coherence length (~100 nm) is not an independent lφ (F-07, F-08, F-10, G-02, G-03).**
SI Eq. 7 omits thermal averaging. The paper's own D ≈ 13 cm²s⁻¹ (Fig. SI-4d) gives lT = (ħD/kBT)^{1/2} ≈ 79 nm at 1.6 K. That is shorter than the WL lφ (≈230–290 nm) at all temperatures. Beenakker and van Houten [C-005] state that thermal averaging "may be neglected if lφ ≪ lT"; here the opposite holds. An order-of-magnitude 2D estimate with thermal averaging, δG ≈ (e²/h)·lT/√(LW) ≈ 0.088 e²/h, equals the measured 0.08 e²/h. So the "systematically shorter" UCF length and its steeper T^-0.78 law (lT alone gives ≈T^-0.6 with the measured D(T)) are what thermal averaging predicts. The paper instead explains the difference as "expected" from disorder sensitivity (F-08), while its own ref. 42 found WL and UCF "governed by the same dephasing rate" [C-007, abstract]. The conclusion that WL and UCF "yield consistent coherence scales" (G-03) is also stronger than Sec. 3.6, which calls the UCF values "systematically shorter". *Resolve with:* reanalysis using the finite-temperature UCF expressions and the measured D.

**3.2.3 The 8.5 at.% device is not shown to be single-channel (F-02).**
With μ ≈ 30–70 cm²V⁻¹s⁻¹, μB ≤ 0.1, so a linear Hall trace cannot distinguish one channel from several. The paper's own single-channel analysis gives n rising from ≈1.6 to ≈4.1 × 10¹⁹ cm⁻³ and μ falling from ≈68 to ≈28 cm²V⁻¹s⁻¹ between 1.6 and 8 K (Fig. SI-4d). A single degenerate electron gas at this density does not do that, and a p-type parallel channel that grows with T produces exactly this trend. On a sheet basis, the 8.5 at.% buffer at 2 K is about two thirds of the device's sheet conductance, if connected. Fig. SI-2a compares conductivities, not sheet conductances, and understates the buffer by its 5–7× larger thickness (E-02). The mesa etch depth is not stated (A-05). *Resolve with:* temperature-dependent two-channel Hall fits including the measured buffer; the etch depth.

**3.2.4 The dimensionality and Γ attribution are narrower than claimed (C-02, C-04, B-05, D-03).**
The claimed FFT drop from 24.8 to 19.2 T at 45° is contradicted by the extrema in Fig. 2e. A shift of that size would move the 1/B = 0.167 T⁻¹ maximum by ≈0.9 of a period, and the extrema do not move. The window holds about three periods and has ≈4 T resolution. The data exclude a strictly 2D sheet, but in a film 20–25 nm thick, about one Fermi wavelength (λF ≈ 23 nm), with angles only to 45°, quasi-2D multi-subband transport is not excluded. The paper's density formula is itself 2D. In the nanowires, the fitted mass (0.157 m0) is twice the paper's own L-valley reference (0.08 m0, uncited). So by the criterion used for the planar layers the oscillations would not count as Γ electrons, and the attribution rests on frequency alone. Even in the planar layers the mass is only ≈1.9 standard uncertainties below 0.08 m0. *Resolve with:* F(θ) from extrema over 0–90°; a cited L cyclotron mass; a buffer-corrected wire mass.

**3.2.5 WL lengths come from fits near their limit of validity (F-06, D-05, B-10).**
The HLN fits have a fixed unit prefactor, no uncertainties, and a 1.6 K value below the 2 K value. The 8.5 at.% layer has kF·l ≈ 1–2, near the limit where perturbative HLN applies. In the wires the 2D fit returns lφ > W and the 1D fit lφ < W, so neither is self-consistent. SI Eq. 6 is misprinted relative to the cited 1D formula [C-005]: wrong sign, no −½ power. The values of order 100–300 nm are plausible; single numbers are not established.

## 4. Minor and cosmetic points

- τq is "~11 ps" in the text but 1.1 × 10⁻¹³ s in Fig. 2c; only the latter matches μq = 3500 cm²V⁻¹s⁻¹ (B-06). SI Eq. 2 has B in the numerator of the Dingle exponent.
- The Γ density uses n = f e/(h t) with no spin factor and an inconsistent t (20 vs 25 nm). The reported 3.75× density increase after thinning is mostly the halved thickness; the frequency rose by only ≈1.3–1.5× (B-03, B-04). A 3D sphere gives ≈7 × 10¹⁷ cm⁻³.
- "Resistances remain essentially unchanged" after thinning is not shown; only the thinned sample is plotted (B-01). If true, the sheet density was unchanged.
- The L-valley two-channel fit fixes convention-dependent Γ inputs and omits the buffer (B-09).
- n "≈10¹⁹ cm⁻³" in the text vs 2–4 × 10¹⁹ cm⁻³ in Fig. 4b (F-03).
- Boundary scattering cannot reduce mobility when lmfp ≈ 2–3 nm and W = 1 μm (F-04).
- The Larmor radius "~15 nm" does not follow from the SI's stated 1 T and 8 × 10¹⁶ cm⁻³, which give 88 nm. At the fields where the oscillations appear, rL is 8–32 nm, so the conclusion holds (E-07).
- The SI says fluctuations are "difficult to resolve above 6 K", yet the UCF are analysed to 10 K (F-11).
- For device 2, the SI exponents (T^-0.6, T^-0.79) disagree with the figure (T^-0.44, T^-1), and the stated amplitude 0.01 e²/h implies lφ ≈ 15 nm (F-12).
- The 1D lφ values are "90–130 nm" in the main text but 87 and 141 nm in the SI; HLN gives 300 vs 306 nm (D-05).
- The ACF and rms UCF lengths agree only at 1.6–2 K (F-09).
- The cited works do not support the vacancy-acceptor and p-type-buffer statements as far as they could be read. Ref. 6 does not discuss them (full text). The ref. 19 abstract reports no increase of vacancies with Sn (A-02, A-03). Table 1 hole densities are not monotonic in Sn.
- An HR-TEM lattice image a few nm across does not establish layer quality (A-04). SEM shows conformal metal, not contact quality (A-05).
- The 100 nA current across a 500-nm, 3.4 kΩ wire segment gives eV/kB ≈ 4 K, above the 1.6 K bath. No excitation-dependence check is reported.
- No data-availability statement. Reference-list artefacts ("Science (1979)", duplicated volume strings).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- **Ref. 31, Beenakker & van Houten (full text, arXiv):** supports in part. It is the right source for 1D WL, but SI Eq. 6 differs from it and is applied outside its condition lφ ≫ W. Its thermal-averaging condition is the basis of 3.2.2.
- **Ref. 6, Elbaz et al. (full-text preprint):** does not support the p-type-buffer/vacancy statements it is cited for. It concerns tensile-strained 5.4 at.% microdisks.
- **Ref. 29, Lee–Stone–Fukuyama (abstract):** supports in part. It supports the UCF framework, not the "fractional contribution" scaling.
- **Ref. 18 (the authors' earlier paper), ref. 5 (Wirths), ref. 19 (Assali), ref. 42 (Shamim):** could not access beyond abstracts. Ref. 18's numbers, ref. 5's 80–100 meV and ref. 42's lφ values were not checked. Ref. 19's abstract does not report acceptors increasing with Sn. Ref. 42's abstract reports WL and UCF agreeing.
- All 20 references with identifiers that were looked up have matching records; none carries a notice.

## 7. Methods

1. **Quantum-oscillation analysis:** sound in kind (raw data, temperature series, LK and Dingle fits), with gaps in the density convention, FFT resolution and stated fit windows.
2. **Thickness:** inconsistent and not measured on the devices.
3. **Buffer conduction:** measured directly, which is good. It is compared as conductivity rather than sheet conductance, its current path is undetermined, and it is not included in the Hall fits.
4. **WL fits:** shown and regime-checked for the Hall bars. Fixed prefactor, no uncertainties, near the kF·l limit; wire regime unresolved.
5. **UCF:** thermal averaging omitted although lT < lφ; rms range and WL-cusp exclusion not stated.
6. **Measurement conditions:** contacts, excitation dependence and thermometry not reported.
7. **Replication:** second devices exist, all on the same wafers. Composition, geometry and transport regime are confounded in the key comparison.
8. **Consistency:** numerous value mismatches, listed in §4; no data availability statement.

## 8. What would settle the open questions

1. **Same-geometry devices (wires and Hall bars) on the 8.5 and 12 at.% wafers**, with UCF amplitude and noise floor reported. This decides 3.2.1 and the compositional headlines (G-02, G-05).
2. **Reanalysis of δGrms with the finite-temperature UCF expressions and the measured D**, and comparison with WL lφ (3.2.2; F-07, G-03).
3. **Temperature-dependent multi-channel Hall fits including the measured buffer, plus the mesa etch depth** (3.2.3; F-02, E-02).
4. **Landau-index plots of F(θ) over 0–90°**, a 3D density conversion and the thinned-layer thickness (3.2.4; C-02, C-04, B-03).
5. **A buffer-corrected nanowire mass and a cited L-valley cyclotron mass** (D-03, B-05, E-06).
6. **Free-prefactor WL fits with uncertainties, a 2D–1D crossover fit for the wires, and an excitation-dependence check at 1.6 K** (F-06, D-05).
7. **Correction of the listed numerical inconsistencies and a data repository.**

There are no Critical findings; items 1–3 are the smallest set that would resolve the Major findings on the paper's compositional headlines.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-08: vertical scaling preserves Γ-electron Landau quantization | established |
| C-04: angle dependence establishes a 3D Fermi surface | established in part (strictly 2D excluded; quasi-2D not) |
| D-03: Γ-electron SdH persist under lateral confinement | established in part (oscillations persist; Γ attribution rests on frequency only) |
| E-03: buffer conduction, not decoherence, limits UCF in high-Sn wires | established in part (coherence persists; buffer cause not shown) |
| F-05: fluctuations in low-Sn Hall bars are UCF | established |
| G-01: WL persists across all structures | established |
| G-02: reduced buffer conduction enables UCF with lφ 100–200 nm | established in part |
| G-03: WL and UCF give consistent coherence scales | established in part |
| G-05: dimensional scaling and competing channels govern accessibility | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Γ 80–100 meV below L (ref. 5) | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Lower Sn reduces vacancy acceptors (ref. 19) | 2 | Unsupported | Minor | Medium |
| A-03 | Refs. 5, 6 support buffer p-type suppression | 1 | Unsupported | Minor | Medium |
| A-04 | HR-TEM confirms crystalline quality | 1 | Partially Supported | Minor | Medium |
| A-05 | Sidewall metal ensures reliable contact | 1 | Partially Supported | Minor | Medium |
| B-01 | Resistances unchanged after thinning | 1 | Unsupported | Minor | Medium |
| B-02 | SdH persist after thinning | 1 | Supported | none | High |
| B-03 | Γ density 3 × 10¹⁷ vs 8 × 10¹⁶ cm⁻³ | 1 | Partially Supported | Minor | High |
| B-04 | Increase from reduced buffer density | 1 | Unsupported | Minor | Medium |
| B-05 | Mass 0.061 m0 < L mass 0.08 m0 | 2 | Partially Supported | Major | Medium |
| B-06 | τq ≈ 11 ps, μq 3500 | 1 | Contradicted | Cosmetic | High |
| B-07 | Thinned 12 at.% also shows SdH | 1 | Supported | none | Medium |
| B-08 | Vertical scaling preserves Γ Landau quantization | 2 | Supported | none | Medium |
| B-09 | L density 4 × 10¹⁹, μ 248 | 1 | Partially Supported | Minor | Medium |
| B-10 | lφ ≈ 250 nm at 2 K (thinned) | 1 | Partially Supported | Minor | Medium |
| C-01 | Extrema fixed with tilt | 1 | Supported | none | High |
| C-02 | F falls 24.8 → 19.2 T at 45° | 1 | Contradicted | Minor | Medium |
| C-03 | 1/cos θ (2D) excluded | 1 | Supported | none | High |
| C-04 | 3D Fermi surface established | 2 | Partially Supported | Major | Medium |
| D-01 | Wire oscillations are SdH, not UCF | 2 | Partially Supported | Major | Medium |
| D-02 | Wire Γ density 8 × 10¹⁶ cm⁻³ | 1 | Partially Supported | Minor | High |
| D-03 | Γ Landau quantization persists in wires | 2 | Partially Supported | Major | Medium |
| D-04 | Wire τq 0.25–0.28 ps, μq ≈ 3000 | 1 | Partially Supported | Minor | Medium |
| D-05 | Wire lφ ≈ 325 nm, quasi-1D | 1 | Partially Supported | Minor | Medium |
| D-06 | Reproducible across nanostructures | 1 | Partially Supported | Minor | Medium |
| D-07 | Coherent-transport features preserved | 2 | Partially Supported | Major | Medium |
| E-01 | Buffer conduction increases with Sn | 1 | Supported | none | High |
| E-02 | Buffer approaches wire conductance | 2 | Partially Supported | Minor | Medium |
| E-03 | Buffer, not decoherence, limits UCF | 2 | Partially Supported | Major | Medium |
| E-04 | UCF scale with fractional contribution | 2 | Unsupported | Major | Medium |
| E-05 | Apparent wire mass 0.157 m0 | 1 | Supported | none | High |
| E-06 | Heavy mass from buffer damping | 2 | Unsupported | Minor | Medium |
| E-07 | Width ≫ Larmor radius ~15 nm | 1 | Partially Supported | Minor | High |
| F-01 | Reduced buffer p-conductivity at 8.5 at.% | 1 | Supported | none | High |
| F-02 | Linear Hall shows single channel | 2 | Contradicted | Major | Medium |
| F-03 | n ≈ 10¹⁹, μ ≈ 50 | 1 | Contradicted | Minor | High |
| F-04 | Reduced mobility from boundary scattering etc. | 1 | Unsupported | Minor | Medium |
| F-05 | Fluctuations are UCF | 2 | Supported | none | Medium |
| F-06 | WL lφ ≈ 200 nm, T^-0.5, e–e | 2 | Partially Supported | Major | Medium |
| F-07 | UCF lφ ≈ 100 nm | 2 | Unsupported | Major | Medium |
| F-08 | WL–UCF difference expected | 2 | Unsupported | Minor | Medium |
| F-09 | ACF also ≈100 nm | 1 | Partially Supported | Minor | Medium |
| F-10 | T^-0.78 from thermal averaging and e–ph | 2 | Partially Supported | Minor | Medium |
| F-11 | UCF unresolvable above 6 K | 1 | Partially Supported | Minor | Medium |
| F-12 | Reproduced on second device | 1 | Partially Supported | Minor | Medium |
| G-01 | WL persists in all structures | 1 | Supported | none | High |
| G-02 | Low Sn enables UCF, lφ 100–200 nm | 2 | Partially Supported | Major | Medium |
| G-03 | WL and UCF consistent scales | 2 | Partially Supported | Major | Medium |
| G-04 | lφ comparable to other systems | 1 | Cannot Evaluate | Minor | Low |
| G-05 | Scaling and channels govern accessibility | 2 | Partially Supported | Major | Medium |

Counts: 10 Supported, 25 Partially Supported, 9 Unsupported, 4 Contradicted, 2 Cannot Evaluate (50 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kaul et al., Adv. Electron. Mater. 11, 2400565 (ref. 18) | abstract | confirmed |
| C-002 | Wirths et al., Nat. Photonics 9, 88 (2015) (ref. 5) | abstract | confirmed |
| C-003 | Elbaz et al., Nat. Photonics 14, 375 (2020), read as arXiv:2001.04927 (ref. 6) | full_text | confirmed |
| C-004 | Assali et al., APL 114, 251907 (2019) (ref. 19) | abstract | confirmed |
| C-005 | Beenakker & van Houten, Solid State Phys. 44, 1 (1991), arXiv:cond-mat/0412664 (ref. 31) | full_text | confirmed |
| C-006 | Lee, Stone & Fukuyama, PRB 35, 1039 (1987) (ref. 29) | abstract | confirmed |
| C-007 | Shamim et al., Sci. Rep. 7, 46670 (2017) (ref. 42) | abstract | confirmed |
| C-008 | Blömers et al., Nano Lett. 11, 3550 (2011) (ref. 14) | abstract | confirmed |
| C-009 | Lin & Bird, JPCM 14, R501 (2002) (ref. 43) | abstract | confirmed |
| C-010 | Moontragoon et al., Semicond. Sci. Technol. 22, 742 (2007) (ref. 4) | abstract | confirmed |

"Confirmed" means the source, as read, supports the statement this review attaches to it (often a statement about what the source does or does not contain). Every source this review cites was opened and supports the statement attached to it, so citation verification is "all"; but seven of the ten were read only as abstracts, and the specific numbers the paper takes from refs. 18, 5 and 42 remain unchecked (Appendix C).

## Appendix C: Limits of this review

- Full texts of refs. 18, 5, 19, 29, 28 and 42 were not reached (paywall or unreachable repository host); their specific numbers are unverified. In particular, the as-grown values of ref. 18 that Sec. 3.1 compares against are unchecked.
- References 24, 25–27, 30, 32–41 were not opened; the standard results attributed to them (HLN, 1/cos θ, ACF) were judged as standard physics.
- The 2D thermal-averaging estimate in F-07 is an order-of-magnitude argument following C-005, which warns that the energy-interval argument is exact only in 1D; the LSF 2D expressions (ref. 29) were not read in full.
- No raw data were available; values were read from figures at 300 dpi, with reading uncertainty of order 5–10%.
- The review ran in a single agent with no sub-agents (none available), so Phase 7 was not done in a fresh context.
