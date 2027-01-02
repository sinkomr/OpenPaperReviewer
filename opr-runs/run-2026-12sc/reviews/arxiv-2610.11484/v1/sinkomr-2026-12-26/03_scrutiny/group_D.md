# Group D scrutiny

### D-01: in-gap scattering is Bogoliubov QPI

**Claim (verbatim).** "distinct new sets of scattering signals (marked by green and cyan circles) within the gap energy. These are identified as BQPI wave vectors." (Sec. 2.3; Fig. 3(d)-(f))

**Internal evidence.** Fig. 3(d)-(f) show intensity inside the gap energies with an edge that follows the gap, and it is replaced by featureless normal-state dispersion at 77 K (Fig. 4(c)). The signals are broad; most of the weight is a saturated blob near q = 0, and "distinct new sets" matching the drawn circles are not evident over the whole range (D-02).

**Literature.** Extraction of superconducting gaps from intraband BQPI follows the approach used on LiFeAs, where the maximum-intensity trajectory was extracted from g(|q|,E) [C-009]. QPI rings on FeSe/STO change near gap energies [C-004].

**Alternatives.** Set-point effects and non-dispersing gap-edge density of states at q ≈ 0 also give in-gap weight that disappears above Tc.

**Standard practice.** Intensity maxima should be shown with line cuts (P-4, P-8).

**Strongest reading.** There is gap-related scattering inside the gap; it is consistent with BQPI.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)-(f); Fig. 4(c); C-009
- **Would settle it:** Energy-resolved q line cuts with peak fits.
- **Summary:** In-gap gap-tied intensity exists, but distinct dispersing sets are weak.

### D-02: q1 and q2 are clearly resolved and disperse as predicted

**Claim (verbatim).** "These characteristic BQPI wave vectors are clearly resolved in (figure 3(d)-(f)). As energy increases from Δmin, q1 progressively decreases and terminates at Δ2, while q2 increases and terminates at Δ1" (Sec. 2.3; Fig. 3(d)-(f))

**Internal evidence.** At positive energy the maps do show a broad ridge on the unmarked side as well: it falls from the centre to a minimum near q ≈ 0.4 Å⁻¹ and rises again, in all three panels. It does not show separate q1 and q2 peaks or where either ends. Pixel analysis of the published panels: (i) in (e) and (f) the lower-branch circles are exact mirror images of the upper ones (midpoint constant to 0.6 px) while the maps are not symmetric in energy (upper-lower correlation 0.64 to 0.78). (ii) On the unmarked side of each map (left-right correlation 0.86 to 0.92) there is intensity within about ±1.3 meV of the upper branch, but for q = 0.3 to 0.52 Å⁻¹ the lower-branch positions in (e) and (f) fall in dark regions, with the nearest stronger intensity at least 6 meV further from EF. (iii) About 30 to 40 points per branch are spaced about 0.012 Å⁻¹ in q, finer than the 2π/30 nm = 0.021 Å⁻¹ FFT bin, while the q1 energy range (6 to 18 meV) holds only about 7 map energies at the 1.5 mV step of the supplementary maps. The points therefore cannot all be independent measurements. (iv) Near q = 0, q1 lies in the saturated central blob.

The likely reply, that intensity at the two energy signs differs in BQPI and one sign is enough, supports the upper-branch envelope but not the circles drawn at negative energy or the claim that both vectors are clearly resolved. The mismatch between points and map energies would not apply if an energy was fitted at each q; the spacing finer than the FFT bin still would.

**Literature.** The cited method extracts maxima from the measured intensity and shows them against data [C-009].

**Alternatives.** The circles could be a smooth curve through a few broad features, or a model curve drawn over the maps; the paper states no extraction procedure. SI Note III takes the normal-state dispersion and anisotropic gap from ARPES to construct the Bogoliubov dispersion, and does not say how the plotted points were obtained from data.

**Standard practice.** Peak extraction with error bars, both energy signs fitted independently, and raw line cuts (P-4, P-7, P-8).

**Strongest reading.** At positive energy, in-gap intensity has a broad dispersing envelope, gone at 77 K (Fig. 4(c)), that is consistent with Bogoliubov QPI with a gap-like dispersion. Separately resolved q1 and q2 peaks, their end points at Δ2 and Δ1, and the lower branch are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)-(f); Fig. 4(c); Sec. 2.3; Supplementary Note III; figs. S5-S7; C-009
- **Would settle it:** Released dI/dV(q,E) data with the peak-finding procedure, showing independent maxima and uncertainties at each measured energy.
- **Summary:** A broad upper-branch envelope is visible; resolved q1 and q2, their end points and the lower branch are not.

### D-03: gap function is reconstructed from the dispersion

**Claim (verbatim).** "a quantitative analysis of the BQPI dispersions allows us to reconstruct the momentum-dependent superconducting gap function Δ(θ)" (Sec. 2.3; Fig. 3(i)-(k))

**Internal evidence.** Note III converts q to angle by θ = arcsin[(q/2)/kF] with a circular Fermi surface. kF from the paper's own fits is 0.228 to 0.232 Å⁻¹, so 2kF ≈ 0.46 Å⁻¹, yet q2 reaches 0.51 Å⁻¹ (q/2kF ≈ 1.11), where the arcsine is undefined. The polar plots place Δ1 at θ = 90°, which implies kF ≈ 0.255 Å⁻¹. The kF used is not stated. The points inherit the problems of D-02.

**Literature.** The method is that of intraband BQPI [C-009]. ARPES finds elliptical electron pockets [C-001], which the circular assumption ignores.

**Alternatives.** A three-parameter form Δ0 + A cos2θ + B cos4θ will fit any smooth set of points constrained at its extremes.

**Standard practice.** Uncertainties on Δ(θ), a stated kF and a test of the circular approximation (P-2, P-4).

**Strongest reading.** A schematic angular gap profile consistent with the STS peak energies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Supplementary Note III; Fig. 2(e); Fig. 3(i)-(k); C-001
- **Would settle it:** The kF and conversion used, with independently extracted q(E) points.
- **Summary:** The q-to-angle conversion is inconsistent with the paper's own kF, and the inputs are not established.

### D-05: profiles agree fully with ARPES

**Claim (verbatim).** "The extracted gap profiles at all three currents are well described by the anisotropic form of Eq. (1) (figure 3(i)-(k)), in full agreement with prior ARPES measurements [21]." (Sec. 2.3; Sec. 4 (matches in amplitude and anisotropy))

**Internal evidence.** The paper's profiles have maxima Δ2 = 17.6 to 21.15 meV and Δ1 = 10.8 to 13.4 meV with Δmin = 6.3 to 6.4 meV (Fig. 3(a)-(c)), so max/min = 2.8 to 3.3.

**Literature.** Ref. [21] fitted Δ(θ) = 9.98 − 1.24 cos2θ + 1.15 cos4θ meV [C-001]. That gives a largest gap of 12.4 meV, a secondary maximum of 9.9 and a minimum of about 8.7 meV, max/min 1.43. Neither amplitude nor anisotropy matches. Even at the lowest current (0.35 nA) Δ2 is 40% above the ARPES maximum and Δmin is 2.3 meV below the ARPES minimum. The functional form is the same, which is the only agreement.

The likely reply, that agreement means the same nodeless anisotropic form and that gap sizes differ between samples, does not fit Sec. 4, which says the gap function matches in amplitude as well as anisotropy.

**Alternatives.** Differences in temperature, sample or pocket assignment could explain differing values; the paper does not argue any of them, it states agreement.

**Standard practice.** A comparison should plot or tabulate both parameter sets (P-6). The paper gives no fit coefficients.

**Strongest reading.** The same harmonic form used by ARPES can describe the STS peak energies.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)-(c), (i)-(k); Sec. 4; C-001
- **Would settle it:** A table of Δ0, A, B for each current beside the ARPES values.
- **Summary:** Amplitude and anisotropy differ greatly from the cited ARPES fit.

### D-06: BQPI gap maxima agree quantitatively with STS

**Claim (verbatim).** "the gap amplitudes Δ1 and Δ2 extracted from this momentum-resolved, collective quasiparticle response agree quantitatively with those measured locally by STS (figure 3(a)-(c))." (Sec. 2.3; Sec. 4)

**Internal evidence.** The values agree to the precision of reading, but the plotted q branches end exactly at the STS peak energies (q1 at Δ2, q2 at Δ1), and Note III builds the construction from the ARPES form. No independent BQPI value with an uncertainty is given.

The upper-branch ridge (D-02) is compatible with the STS energies, but it does not give Δ1 or Δ2: the q1 end at Δ2 lies in the saturated centre and the ridge shows no end at Δ1.

**Literature.** The method precedent takes gap values from intensity-maximum trajectories [C-009]. Agreement would test something if those maxima were found without reference to the STS values (judgement).

**Alternatives.** The agreement can arise from constraining or drawing the trace with the STS energies.

**Standard practice.** Independent extraction and error bars (P-2, P-8).

**Strongest reading.** The STS peak energies are compatible with the in-gap scattering envelope.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3(a)-(f), (i)-(k); Supplementary Note III; C-009
- **Would settle it:** Gap maxima obtained from FFT data alone, with the procedure stated.
- **Summary:** Independence of the two gap determinations is not shown.

### D-07: concordance proves the amplified gap is superconducting

**Claim (verbatim).** "This concordance provides unambiguous proof that the tip-amplified gap is indeed superconducting in nature." (Sec. 2.3; Sec. 4)

**Internal evidence.** The gap vanishing at 77 K (Fig. 4(a)) and particle-hole-symmetric coherence peaks support a superconducting origin. The BQPI concordance adds little (D-06), and 77 K against 0.4 K is a single warm point far above the relevant range.

**Literature.** Superconductivity in monolayer FeSe/STO with a gap of this size is established [C-004, C-001]; that the tip-enhanced part is also superconducting is not tested by those works.

**Alternatives.** A gap of mixed origin (for example density-wave or stripe contributions that grow with strain) would also close on warming and could coexist with the superconducting gap.

**Standard practice.** Temperature dependence of the enhanced gap, impurity-bound-state response or Josephson spectroscopy at high current (P-5, P-9).

**Strongest reading.** The enhanced gap behaves like the low-current superconducting gap as far as tested; superconducting origin is likely, not proven.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 3(a)-(c); Fig. 4(a); C-004; C-001
- **Would settle it:** Δ(T) at high current tracking a closing temperature, or a phase-sensitive or Josephson probe.
- **Summary:** Likely superconducting, but "unambiguous proof" from this concordance is not warranted.

### D-08: Δmin is nearly constant

**Check.** Fig. 3(a)-(c) give 6.32, 6.44 and 6.38 meV and Fig. 5(b) shows a flat series; the low-energy edge of the STS gap supports this independently of BQPI. Its definition and uncertainty are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)-(c); Fig. 5(b)
- **Summary:** STS gap edge is nearly fixed.

### D-09: upturn in slope at I4

**Claim (verbatim).** "with a pronounced upturn in slope occurring at I4 (figure 5(b)), marking a clear transition point." (Sec. 2.5; Fig. 5(b))

**Internal evidence.** Fig. 5(b) has 13 points per series on a log axis, a shaded guide with a bend drawn at I4, and no error bars; above I4 there are about four points. 

**Literature.** No external source.

The authors' strongest support is figs. S3(b), (c): Δ1 and Δ2 from STS at some fifty currents bend upward at 4 nA in both. Fig. S19, at seven currents, also rises faster per decade above 4 nA.

**Alternatives.** A smooth, accelerating dependence on current (or on tip height) gives the same appearance.

**Standard practice.** Fitted slopes with uncertainties (P-2, P-7).

**Strongest reading.** Δ1 and Δ2 rise faster above about 4 nA, as the STS values of figs. S3(b), (c) show; Fig. 5(b) by itself, without error bars and resting on BQPI extraction that is not established, adds little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); figs. S3(b), (c), S19
- **Would settle it:** Model comparison of broken-line and smooth fits to Δ against Δz.
- **Summary:** The upturn near I4 is visible in STS data; Fig. 5(b) alone does not establish it.

### D-10: anisotropy is nearly unchanged

**Claim (verbatim).** "indicating that the gap anisotropy remains nearly unchanged during amplification" (Sec. 2.5; Fig. 5(a))

**Internal evidence.** Using the paper's own numbers, Δ2/Δmin goes from 2.79 at 0.35 nA to 3.32 at 6 nA and Δ2 − Δmin from 11.3 to 14.8 meV, a 31% increase, while Δmin is flat. Δ2/Δ1 alone is steady (1.63 to 1.58). That all sets fit Eq. (1) does not show constant anisotropy.

**Literature.** No external source needed.

**Alternatives.** None; this is arithmetic.

**Standard practice.** Report A/Δ0 and B/Δ0 against current (P-2).

**Strongest reading.** The fourfold-twofold shape is similar and the ratio Δ2/Δ1 is steady; the max-to-min anisotropy grows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)-(c); Fig. 5(a)
- **Would settle it:** Fit coefficients against current.
- **Summary:** Gap max-to-min ratio grows by about 19%.

### D-11: JDOS maxima reproduce the measured dispersion

**Claim (verbatim).** "The resulting intensity maxima reproduce the Bogoliubov dispersion obtained from our BQPI measurements" (Sec. 2.5; Fig. 5(d); Supplementary Note IV)

**Internal evidence.** Fig. 5(d) overlays the circles on the simulation. Note IV says the ε(k) and Δ(k) forms are selected from the experimental results, and the circles end at the same gap values put into the model. The simulation also shows several branches, and agreement is judged by eye; for part of the range the circles lie between broad features.

**Literature.** JDOS of the BdG spectral function is standard [C-009].

**Alternatives.** Agreement is built in when the model takes the extracted Δ(θ) as input.

**Standard practice.** An independent input (ARPES gap and dispersion) would make it a test (P-8).

**Strongest reading.** The extracted profile is roughly self-consistent with a JDOS calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d); Supplementary Note IV
- **Would settle it:** Simulation from independent inputs compared with the raw intensity.
- **Summary:** A consistency check, not an independent confirmation.

### D-12: 13 currents

**Check.** Fig. 5(b) has 13 markers per series, but Fig. 3 and fig. S12 show 11 currents; the other two are not shown anywhere in the main text or supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(b); Fig. 3(d)-(f); fig. S12
- **Would settle it:** The two missing datasets.
- **Summary:** Two of the thirteen datasets are not shown.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-05, D-06, D-09
- Registry changes made in this phase: none
