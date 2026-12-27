# Group C: Ba3HoRu2O9, longitudinal-field µSR and Redfield analysis

Quantities used throughout this group (calculation): γµ = 2π × 13.554 kHz/G = 0.0852 µs⁻¹ G⁻¹. From Eq. (4), λ(0) = 2γµ²Hloc²τc and the field of half suppression is H½ = 1/(γµτc). The fitted-curve plateaus in Fig. 7 were read from a 300 dpi crop: 0.61, 0.835, 0.39, 0.313, 0.275 µs⁻¹ (± 0.01) at 5, 10, 30, 50, 60 K. The highest LF used is 3000 G (Figs. 5–7).

### C-01: Field dependence at 5 K

**Claim (verbatim).** "the amplitude of the fast-relaxing component A1 increases gradually with LF, while the slow component A2 decreases correspondingly. At the same time, the slow relaxation rate λ2 is strongly suppressed with increasing field (shown in Fig. 6a), especially above about 1000 G." (p. 5)

**Internal evidence.** Fig. 6a (5 K): A1 rises from ≈ 2.5 % to ≈ 6.8 % at 3000 G. A2 does not decrease: it stays at ≈ 2 % up to 500 G, dips to ≈ 1.5 % at 1000 G and rises to ≈ 3 % at 3000 G. λ2 falls from ≈ 0.6 µs⁻¹ to ≈ 0.24 at 1000 G and ≈ 0.05 at 3000 G, as stated; it is shown in Fig. 7a, not Fig. 6a (the caption of Fig. 6 is amplitudes).

**Literature.** Not applicable.

**Alternatives.** Not applicable to the observation.

**Standard practice.** P-18 (figure references match the figures).

**Strongest reading.** At 5 K, A1 rises and λ2 is suppressed above ≈ 1000 G; A2 is roughly constant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a; Fig. 7a
- **Would settle it:** correct the description of A2 and the figure reference.
- **Summary:** A1 rise and λ2 suppression are shown, but A2 does not decrease at 5 K (Fig. 6a), and λ2 is in Fig. 7a, not 6a.

### C-02: LF decoupling shows quasi-static fields at 5 K

**Check.** Total amplitude at 5 K rises from ≈ 4.5 % (25 G) to ≈ 10 % (3000 G) (Fig. 6a), and the 3000 G spectrum lies well above the 25 G one (Fig. 5a). Partial restoration of the polarization by a longitudinal field of kG size is the standard signature of quasi-static fields of comparable size (C-001). Together with the ZF loss of asymmetry (B-04) this supports quasi-static order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5a, 6a; C-001
- **Summary:** Partial recovery of asymmetry in kG fields at 5 K is the standard sign of quasi-static internal fields.

### C-03: Decoupling incomplete at the highest field

**Check.** Fig. 5a: at 5 K and 3000 G the spectrum starts near 9 % against ≈ 22 % full asymmetry; λ1 and λ2 remain finite at 3000 G at every temperature (Fig. 7). The observation holds. "Several kG" means 3 kG, the highest field used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7
- **Summary:** Spectra at 3000 G remain far from full asymmetry and both rates stay finite.

### C-04: Residual relaxation shows dynamics deep inside the ordered phase

**Claim (verbatim).** "In a fully homogeneous static magnetic state, nearly complete decoupling would normally be expected at sufficiently high field. The remaining relaxation, therefore, shows that dynamic magnetic fluctuations survive deep inside the ordered phase." (p. 5)

**Internal evidence.** "Sufficiently high" is not reached. The highest field, 3000 G, is about 2 times the Hloc the paper quotes (1488 G) and 1.8–3.9 times the static dipolar fields it calculates for the Ho sites (776.8–1678.3 G, p. 9). Even at 3000 G more than half of the full asymmetry is still missing at 5 K (Fig. 5a), which shows that static fields comparable to or larger than the applied field remain. Restoring the polarization of a static distribution requires a field large compared with its width (C-001); a static, homogeneous magnet with kG fields would also show incomplete decoupling at 3 kG. Some finite longitudinal relaxation (1/T1) is present in any ordered magnet through spin-wave fluctuations. So "dynamics survive" is true in that generic sense but does not mark anything unusual.

Phase 7 (defence pass): the claim's conclusion is only that dynamics survive. Both rates stay finite at 3000 G (λ1 ≈ 2 µs⁻¹, λ2 ≈ 0.05 µs⁻¹ at 5 K, Fig. 7a; p. 5), and relaxation of the polarization along an applied field needs fluctuating fields, so that conclusion stands. What fails is the premise that 3 kG is "sufficiently high". Verdict changed from Unsupported (Major) to Partially Supported (Minor); the step to inhomogeneity is judged in C-05.

**Literature.** C-001 (LF decoupling and the 1/3 tail).

**Alternatives.** (1) A static distribution wider than 3 kG, not fully decoupled; (2) ordinary spin-wave T1 relaxation of the tail. Nothing in the paper separates these from anomalous dynamics.

**Standard practice.** Fit the LF series with a model that contains both a static width and a fluctuation rate (dynamic Kubo-Toyabe or Lorentzian-Kubo-Toyabe), or extend the field well above the static width (P-24, P-25).

**Strongest reading.** At 5 K the field distribution is largely quasi-static with widths of order kG or more, and some longitudinal relaxation, hence some spin dynamics, remains at 3 kG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** C-03
- **Basis:** paper: Fig. 5a; Figs. 6a, 7a; p. 9; C-001
- **Would settle it:** LF measurements to ≥ 1–2 T (e.g. on HIFI) at 2–5 K, analysed with a static-plus-dynamic model.
- **Summary:** Finite LF relaxation does show that spin dynamics persist at 5 K, but 3 kG is comparable to the static field scale, so no anomalous dynamics are shown.

### C-05: Static and fluctuating regions coexist at low temperature

**Claim (verbatim).** "This means that the low-temperature state of Ba3HoRu2O9 is not uniformly static. Instead, static and fluctuating magnetic regions coexist, giving rise to an inhomogeneous magnetic ground state." (p. 5)

**Internal evidence.** Volume fractions (calculation). If a fraction f of the volume has quasi-static fields and the rest fluctuates fast enough to relax slowly, the ZF asymmetry left after the static part dephases is ≈ (1 − f) + f/3 of the full value. Fig. 3a gives A1 + A2 ≈ 4.4–5.3 % of ≈ 20–21 % at 2–8 K, a remaining fraction of ≈ 0.21–0.26. That requires f ≈ 1, and the remaining value is even below the 1/3 tail. There is no room for a slowly relaxing, dynamic volume fraction. Any "fluctuating regions" would themselves have to depolarize the muons quickly, which makes them quasi-static on the µSR time scale. The LF data (C-04) do not separate regions from a single state with T1 relaxation.

**Literature.** [18] (C-002) reports coexistence of two ordered phases (K1, K2) below TN2, both static; it does not report fluctuating regions.

**Alternatives.** A homogeneous (or two-phase, both static) ordered state with ordinary spin dynamics.

**Standard practice.** Spatial coexistence is shown with volume fractions (weak TF, or the ZF fraction lost) (P-8, P-13).

**Strongest reading.** Below 10 K essentially the whole volume is quasi-static on the µSR time scale, with finite longitudinal relaxation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-04
- **Basis:** paper: Fig. 3a; Figs. 5–7; C-002
- **Would settle it:** a weak-TF (≈ 20–50 G) temperature scan to measure the non-static volume fraction below 10 K.
- **Summary:** The ZF asymmetry loss implies quasi-static fields in essentially the whole volume, leaving no measurable fraction of fluctuating regions.

### C-06: Correlated fluctuations and clusters above 46 K

**Claim (verbatim).** "Both relaxation components remain finite at high fields, showing that correlated spin fluctuations survive well above the long-range ordering temperature near 46 K. This suggests the presence of fluctuating magnetic clusters or short-range correlated regions extending to high temperatures." (p. 7)

**Internal evidence.** At 50 and 60 K, λ2 ≈ 0.3 µs⁻¹ falls to ≈ 0.1 µs⁻¹ at 3000 G, and λ1 is scattered at 0.5–1.7 µs⁻¹ (Fig. 7d,e). Finite relaxation in a paramagnet of large-moment ions (Ho3+, free-ion gJ = 10 µB, calculation) is expected without any correlation. Nothing in the data distinguishes correlated from single-ion fluctuations: no comparison with a non-magnetic Ln analogue, no temperature scaling of τc, no shape change.

**Literature.** None cited for "correlated" or "clusters".

**Alternatives.** Single-ion Ho3+ (crystal-field) fluctuations. Nothing excludes them.

**Standard practice.** Correlated fluctuations above TN are usually shown by a rate rising on approach to TN, compared with a high-T single-ion baseline, or by neutron diffuse scattering (P-8).

**Strongest reading.** Fluctuating local fields persist at 50–60 K and are partly suppressed by 3 kG.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5d,e, 6d,e, 7d,e
- **Would settle it:** the same ZF/LF measurements on a non-magnetic-Ln analogue (e.g. Ba3YRu2O9 or Ba3LuRu2O9) or a temperature dependence of τc compared with a single-ion model.
- **Summary:** Finite LF relaxation at 50–60 K is expected from paramagnetic Ho3+ moments; nothing shows correlations or clusters.

### C-07: Redfield fit only to λ2

**Check.** Fig. 7 shows λ1 scattered without a systematic trend (e.g. 2–6.5 µs⁻¹ at 5 K), so not fitting it is reasonable. "Systematic LF decoupling across the entire field range" overstates what Fig. 7 shows: λ2 is flat to ≈ 500 G and falls only at 1000 and 3000 G. The selection rule is stated and visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** λ1 is visibly irregular in Fig. 7, so fitting only λ2 is a stated and reasonable choice.

### C-08: Hloc ≈ 1488, 1412 and 1102 G

**Claim (verbatim).** "the local field Hloc remains quite large at low temperatures, with values of about 1488 G at 5 K, 1412 G at 10 K, and 1102 G at 30 K." (p. 7)

**Internal evidence.** Recomputed from Eq. (4) with the Table I values (calculation):

| T (K) | λ(0) from Table I (µs⁻¹) | Fig. 7 plateau (µs⁻¹) | Hloc giving the plateau (G) |
|---|---|---|---|
| 5 | 691 | 0.61 | 44 |
| 10 | 362 | 0.835 | 68 |
| 30 | 108 | 0.39 | 66 |
| 50 | 57 | 0.313 | 63 |
| 60 | 47 | 0.275 | 60 |

The τc values match the knee of each curve (H½ = 546–2216 G), so they appear to be the fitted values; the Hloc values are off by a factor of 13–34 in field (33.6, 20.8, 16.6, 13.4, 13.1 at 5–60 K), so no single unit factor reconciles them. γµ without 2π gives ≈ 280–430 G, still not 1100–1500 G. With the tabulated values γµHlocτc = 2.7 (5 K) and 1.5 (10 K), outside the fast-fluctuation regime Eq. (4) assumes. No uncertainties are given (P-3).

**Literature.** [36] (Slichter, not opened) is the source of Eq. (4); the check uses the paper's own equation.

**Alternatives.** A unit or prefactor error in Table I; the curves would then imply Hloc ≈ 40–70 G.

**Standard practice.** Fitted parameters with uncertainties that reproduce the plotted fit (P-15, P-17, P-27).

**Strongest reading.** The fitted curves imply fluctuating-field amplitudes of ≈ 40–70 G; the stated kG values are inconsistent with the paper's own figure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Eq. (4); Fig. 7
- **Would settle it:** the fitted parameters with uncertainties, the value and units of γµ used, and Eq. (4) plotted with the tabulated values.
- **Summary:** Eq. (4) with the Table I values gives λ(0) of 47–691 µs⁻¹ against plotted plateaus of 0.28–0.84 µs⁻¹; the curves imply Hloc ≈ 40–70 G.

### C-09: τc decreases from 0.0215 µs to 0.0053 µs

**Claim (verbatim).** "the correlation time τc decreases steadily with increasing temperature, decreasing from about 0.0215 µs at 5 K to about 0.0053 µs at 60 K." (p. 7)

**Internal evidence.** The τc values match the knee positions of the fitted curves (H½ = 1/(γµτc) = 546–2216 G, calculation) and ν = 1/τc reproduces the ν column of Table I exactly. At 30–60 K, H½ (1925–2216 G) lies between the last two field points (1000 and 3000 G), so τc there is fixed mainly by the single 3000 G point. At 3000 G the fitted amplitudes swap at 30–60 K (A1 ≈ 14–17 %, A2 ≈ 6–7.5 %, Fig. 6c–e). The change from 0.0061 to 0.0053 µs between 30 and 60 K is given without uncertainty, and the points are too few to resolve it. If Hloc is wrong (C-08) the fit may not be the one described.

**Literature.** Not applicable.

**Alternatives.** A fit driven by one high-field point at which the components are reassigned.

**Standard practice.** Uncertainties on τc and more fields above 1 kG (P-3, P-27).

**Strongest reading.** τc is of order 5–20 ns and shorter at higher temperature; the decrease from 5 K to 10–30 K is resolved, and the change above 30 K is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 7; Fig. 6c–e
- **Would settle it:** τc with uncertainties from fits that include fields between 1 and 10 kG.
- **Summary:** τc matches the curve knees and falls from 5 to 30 K, but above 30 K it rests on one 3 kG point and has no uncertainty.

### C-10: Redfield analysis confirms magnetic inhomogeneity

**Claim (verbatim).** "Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity." (Abstract)

**Internal evidence.** (1) "Strong local magnetic fields": the Hloc values of Table I are inconsistent with the fitted curves of Fig. 7 under Eq. (4) (C-08); the curves imply ≈ 40–70 G. (2) "Distributed spin fluctuation timescales": each temperature is fitted with one τc (Table I), and one Lorentzian spectral density describes λ2(H) at each temperature (Fig. 7). A τc that changes with temperature is not a distribution of timescales at a given temperature. λ1 could not be fitted (C-07), so the paper presents no second timescale from the Redfield analysis. (3) "Confirming inhomogeneity": fluctuating local fields with a finite correlation time are found in any paramagnet or ordered magnet with dynamics; the paper's sentence "This behavior is inconsistent with a homogeneous magnetic state" (p. 7) does not follow from the two fitted parameters. (4) At 5 and 10 K, γµHlocτc with the tabulated values (2.7, 1.5) lies outside the validity of the Redfield form (C-001 on the motional-narrowing regime).

**Literature.** C-001.

**Alternatives.** A homogeneous state with a single, temperature-dependent fluctuation rate gives the same Fig. 7.

**Standard practice.** A distribution of timescales is shown by a stretched-exponential exponent below 1 or by failure of a single-τ Redfield fit (P-27).

**Strongest reading.** At each temperature, λ2(H) is consistent with a single fluctuating field with τc ≈ 5–20 ns, shorter at higher temperature. This is narrower than the claim, and it contains neither strong fields nor inhomogeneity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Depends on:** C-08, C-09
- **Basis:** paper: Table I; Eq. (4); Fig. 7; p. 7; C-001
- **Would settle it:** a corrected Redfield fit with uncertainties and a demonstration that a single-τ model fails (or a stretched-exponential exponent below 1) at fixed temperature.
- **Summary:** The tabulated strong fields contradict the plotted fits, one τc per temperature describes the data, and inhomogeneity does not follow; no part of the headline survives.

### C-11: Hloc at 50–60 K shows short-range correlations

**Claim (verbatim).** "Even at 50 and 60 K, the extracted values remain sizeable, around 842 G and 781 G, respectively. This clearly demonstrates that short-range magnetic correlations survive far above the long-range ordering temperature." (p. 7)

**Internal evidence.** The values themselves are inconsistent with Fig. 7 (C-08). Taken at face value, a fluctuating field of several hundred G at a muon a few Å from paramagnetic Ho3+ moments (gJ = 10 µB) is expected from single-ion fluctuations alone. A sizeable Hloc measures the size of the fluctuating field, not its spatial correlation.

**Literature.** None cited.

**Alternatives.** Uncorrelated paramagnetic Ho3+ moments. Nothing excludes them.

**Standard practice.** As for C-06 (P-8, P-27).

**Strongest reading.** Fluctuating local fields are present at 50–60 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Depends on:** C-08
- **Basis:** paper: Table I; Fig. 7
- **Would settle it:** comparison with a non-magnetic-Ln analogue, or neutron diffuse scattering above TN1.
- **Summary:** The Hloc values are inconsistent with the fits, and a sizeable fluctuating field in a Ho3+ paramagnet does not by itself imply correlations.

### C-12: Incomplete recovery at 2 K in 2000 G

**Check.** Fig. 8a: the 2 K spectrum at 2000 G starts at ≈ 7 % against ≈ 22 % at 60 K. The observation holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Summary:** At 2 K and 2000 G the initial asymmetry is about a third of its high-temperature value.

### C-13: Incomplete decoupling at 2000 G shows persistent dynamic regions

**Claim (verbatim).** "This incomplete decoupling again demonstrates that the low-temperature magnetic state is neither fully homogeneous nor purely static, but rather contains persistent dynamic magnetic regions." (p. 7)

**Internal evidence.** The paper chose 2000 G because "this field is comparable to the characteristic internal field obtained from the Redfield analysis" (p. 7). A field comparable to the internal field cannot decouple a static distribution (C-001). Incomplete decoupling at 2000 G is therefore expected for a purely static state, and the large missing asymmetry at 2 K (C-12) instead shows static fields of 2 kG or more. The argument about regions is the same as for C-05.

**Literature.** C-001.

**Alternatives.** A static field distribution wider than 2 kG.

**Standard practice.** P-25.

**Strongest reading.** At 2 K, quasi-static fields of at least the order of 2 kG are present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-12
- **Basis:** paper: p. 7; Fig. 8a; C-001
- **Would settle it:** an LF scan to well above the static width at 2 K.
- **Summary:** The paper itself says 2000 G is comparable to the internal field, so incomplete decoupling is expected for a static state.

### C-14: Amplitude trading is redistribution of muon fractions

**Claim (verbatim).** "these amplitude changes are more naturally interpreted as a redistribution of the relative fractions of muons sensing different local magnetic environments, consistent with the evolution of magnetic correlations and the proposed spin-reorientation process, rather than as a loss of muon polarization." (p. 8)

**Internal evidence.** "Rather than a loss of polarization" holds: A1 + A2 stays at ≈ 19–21 % from 12 to 100 K (Fig. 3a). The rest is untested. Between 18 and 46 K the rates differ by a factor of about 3 (λ1 ≈ 1.0, λ2 ≈ 0.3 µs⁻¹, Fig. 3b), where two-exponential fits trade amplitude at little cost in χ². A1 and A2 swing by ≈ 4.5 % in opposite directions between 43 and 46 K and back by 50 K. At 50 K, ZF gives A1 ≈ A2 ≈ 10.5 % (Fig. 3a), but 25 G LF gives A1 ≈ 2.5 %, A2 ≈ 18 % (Fig. 6d); a 25 G field cannot change what muons sense in a 50 K paramagnet. This points to non-unique fits. No covariance, constrained or global fit is shown.

**Literature.** [37] (C-007) shows amplitude redistribution across a transition, between components of distinct shape (oscillating vs paramagnetic). That is a different situation from two exponentials of similar rate.

**Alternatives.** Fit covariance between A1/A2 and λ1/λ2; nothing excludes it, and the 25 G comparison favours it.

**Standard practice.** Global fits with shared parameters, or the correlation coefficients, before reading amplitudes physically (P-11, P-28).

**Strongest reading.** The total asymmetry is conserved above 12 K; how it divides between the two components is not determined uniquely by the fits shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; Fig. 6d; C-007
- **Would settle it:** a global fit across temperatures (or fields) with λ1/λ2 or A1/A2 constrained, with parameter correlation coefficients reported.
- **Summary:** Total asymmetry is conserved, but the A1/A2 split behaves like fit covariance (e.g. ZF vs 25 G at 50 K) and is not tested.

### C-15: Conclusions rest on rates, so covariance does not matter

**Claim (verbatim).** "Importantly, our conclusions are based on the temperature dependence of the relaxation rates and local field distributions, which show clear anomalies at the magnetic transitions and remain robust within fitting uncertainties. Thus, the partial covariance between A1 and A2 does not affect the interpretation of the magnetic behavior discussed in this work." (p. 8)

**Internal evidence.** The paper's interpretation does use the amplitudes. On p. 5 it concludes from the A1/A2 ratio that "This strong temperature dependence confirms that the signals in the Ho compound are driven by genuine magnetic phase coexistence" (E-01), and for Gd that the ratio "confirms" a homogeneous state (E-02). The LF interpretation also uses amplitude redistribution (C-01, Fig. 6 caption: "The redistribution of spectral weight with field reflects mixed static and dynamic magnetic regions"). In a two-exponential fit the rates are correlated with the amplitudes too, and no robustness test is shown.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** P-11, P-28.

**Strongest reading.** The rate anomaly at 10 K does not depend on the amplitude split.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; p. 8; Fig. 4; Fig. 6 caption
- **Would settle it:** remove the amplitude-based arguments, or show that they survive constrained fits.
- **Summary:** The paper's own A1/A2 arguments (p. 5) and the Fig. 6 caption rest on the amplitudes, contrary to the statement that covariance does not affect the interpretation.

### C-16: Amplitude redistribution is common in multi-component µSR

**Check.** [37] (C-007, full text) shows amplitudes trading between a magnetic and a paramagnetic component across a transition in YbRu2Ge2; [38] was not opened. As a general statement about µSR analyses the sentence is supported; whether it applies here is C-14.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** The cited YbRu2Ge2 study shows amplitude redistribution between components, as stated in general terms.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate (C-04 changed in Phase 7)
- Claims that other groups depend on: C-05 (F-02, F-10), C-08 (E-08), C-10 (F-02)
- Registry changes made in this phase: none
