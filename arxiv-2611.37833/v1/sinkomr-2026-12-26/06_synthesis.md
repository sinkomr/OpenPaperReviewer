# Review of "Observing Bosonic Enhancement and Suppression of Forward Light-Atom Scattering"

| | |
|---|---|
| Paper | arXiv:2611.37833, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports forward light scattering from a ¹⁷⁴Yb Bose gas, detected by interfering the scattered light with an annular probe in the Fourier plane, and reads the growth of the signal on cooling as bosonic stimulation, levelled off by repulsive interactions. The measurement of a signal that grows on condensing and then levels off stands. The interpretation does not. A homodyne signal averaged over shots measures the mean scattered field, which is set by the density profile of the cloud (ordinary dispersive imaging). Light scattered because of density fluctuations, where Bose stimulation and interaction-induced correlations appear, has no fixed phase and drops out of that term. The paper's own simulation shows the density profile supplying most of the rise, and fits the rest. A second observable, an effective optical depth, could in principle carry stimulated scattering (light lost from the beam), but refraction is not excluded as its cause.

**In plain language.** The experiment shines ring-shaped light through a very cold gas and sees the light change more as the gas gets colder. The authors say this shows that identical atoms help each other scatter light. The method used mainly sees how dense and compact the gas cloud is, which also changes as it cools. So the data do not yet show the claimed quantum effect.

## 2. What the paper establishes

- A 174Yb gas is prepared from thermal to mostly condensed (A-01, A-02).
- The annular-probe set-up detects a forward, phase-sensitive signal from the cloud (A-03, A-05), and a monitor-spot correction lowers shot-to-shot intensity noise markedly on atom-free pairs (A-06).
- The per-atom contrast rises by about a factor of 3.4 on cooling and is flat below T/Tc ≈ 0.6 (B-03, C-01, C-02, C-03), and the effective optical depth per atom follows a similar curve (D-01, D-02).
- C² rises roughly linearly with the estimated phase-space density (C-06), and atomic motion during the pulse is small (A-08).
- The simulated contrast depends little on whether the probe is uniform or annular (B-05), and the density-only curve is shown, which is useful for judging its size. Repetitions and error bars are defined.

## 3. Main problems

### 3.1 Critical

#### I-1: The interferometric signal does not measure the fluctuation scattering attributed to it (A-04, B-02, B-04, C-07, E-01, E-02, F-02)

The signal is Idiff = 2 Re(Eref* Esc) + |Esc|². Averaged over 50 shots, the first term contains only the mean field ⟨Esc⟩, set by the mean density (its Fourier transform for a thin, weakly shifting cloud). Eq. 2 replaces that field by √Isc, which includes the random-phase light carrying S(q). Order of magnitude from the paper's numbers: the coherent field is about 2×10⁻² of the probe, while the fluctuation intensity adds about 10⁻⁸. The standard account of dispersive imaging says the same, and calls the Bose-enhanced part much weaker than the diffractive signal [C-001]; a forward dispersive signal in a Fermi gas was unchanged by quantum statistics while transmission changed [C-002]. Correlations reach the mean field only through higher-order terms (a refractive-index correction, and extinction by incoherent scattering) at about the percent level for this detuning, which the paper does not invoke.

The consequences: C ∝ √(1/N + g̃(2)) does not follow; "bosonic stimulation" (E-01) and its "suppression by repulsive atomic interactions" (E-02) are not shown; and no route to correlations or compressibility is demonstrated (C-07, F-02). The narrower statement that stands is that the interference encodes the coherent field (A-04, rated Major).

The ordinary explanation is a cloud that becomes smaller and denser as it condenses and stops shrinking once almost all atoms are in the condensate, its size set by the mean-field repulsion. Fig. S6 shows the density-only term giving roughly 60–75 % of the simulated rise, with the rest fitted. This review has not computed whether the density profile explains all of it: with a phase shift of a few radians that needs a propagation calculation.

The optical depth is the authors' best independent evidence, since stimulated scattering removes light from the beam, as in [14] [C-002]. It does not yet separate that loss from refraction (I-4). Separately, stimulation in an ideal gas also disappears as T → 0 [C-003], so levelling off would not identify interactions even with a suitable detector.

What would resolve it: compute C from the measured density profiles with no S(q) term; and detect the fluctuating light itself (noise of the signal, or intensity outside the coherent diffraction pattern), varying interaction or density.

### 3.2 Major

#### I-2: The fitted simulation does not test the interpretation (C-05)

The density term is scaled to the hottest point and the remainder is then fitted (Supp. III); the second coefficient is not reported. Data at T/Tc = 0.94 lie about 2.7 error bars above the curve (the bars are standard deviations), and the plotted curve matches the uniform-beam rather than the annular-beam calculation. An absolute prediction from measured N, T and trap frequencies would test the model.

#### I-3: The normalized contrast depends on exposure time (A-07)

C is defined relative to the probe intensity, so it should not change with pulse length. Fig. S3 shows C² rising from about 0.8×10⁻¹⁴ to 7.1×10⁻¹⁴ between 4 and 25 µs and offers this as evidence of linear response. That is neither a constant C nor the C² ∝ t² of an un-normalized signal. About 3 photons per atom are scattered in 10 µs (about 2 µK of recoil energy, against a 100 nK sample). Either Fig. S3 uses another normalization, which should be stated, or the signal is not an exposure-independent property of the gas.

#### I-4: Refraction can produce the optical-depth signal (D-03)

The coldest cloud has an estimated dispersive phase shift of about 3 rad, enough to refract light beyond the integration disc. Ref. [14], cited for the definition, models lensing for this reason [C-002] (there the density-shape effect was minor beside the statistical one); the paper does not. Propagation through the density profiles, or a detuning scan, would separate refraction from scattering.

## 4. Minor and cosmetic points

- The Fig. 3 inset is offered as a proportionality to (1 + Dtot/8)/N, but the thermal points lie 30–45 % below the line through the origin, and the abscissa varies mostly through atom number (inferred N falls about 3.4-fold). The text's weaker "linear dependence" on Dtot is consistent with the plotted contrasts (C-06).
- S(0) ≈ 1 + Dtot/8 is a thermal-gas result, used below Tc; "atomic peak density" does not match Dtot = ζ(3)(Tc/T)³; Eq. S3 omits the hard-core factor that Fig. S5 appears to include (B-06).
- The thermal contrast is explained by the density term alone in the paper's own simulation; no "weak enhancement" is visible (C-04).
- As T → 0, S(q → 0) of a condensate vanishes; the non-zero value holds at small finite T (E-03).
- Small-angle light scattering has earlier work, including a 1999 measurement of interaction-suppressed S(q) [C-007] (F-01).
- No data identifier or code; the RMS residual has no units; Eq. 2 drops a factor √N; "quantity" for "quantify" and "conside" for "consider".

![Inset of Fig. 3 showing thermal points below the fit line](figures/fig3_inset.png)

*The points at the left end fall below the line through the origin. From Fig. 3 of Wang et al., arXiv:2611.37833v1; cropped to the inset.*

## 6. References

[18] and [19] support their use. [14] supports the OD definition and also shows why lensing must be handled. [17] supports the effect in large-angle incoherent scattering, not in the present signal. [27] supports Eq. S3 in part: it includes a hard-core factor that Eq. S3 omits. [25] was not opened.

## 7. Methods

The homodyne detection and reference normalization are sound as a dispersive measurement; the monitor-spot correction is demonstrated. Gaps: coherent and incoherent scattering are not separated; the exposure dependence is unexplained; N, trap frequencies and temperatures per point are missing; the simulation has fitted scales; lensing is not modelled; probe heating is not assessed. Error bars and repetitions are defined; data have no identifier.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Forward-model the homodyne signal from measured density profiles (paraxial propagation, no S(q)) and compare with C.
2. Measure the fluctuating (incoherent) light, by noise analysis or off-diffraction detection, while varying density or interaction at fixed T/Tc.
3. Show C against intensity and exposure, and the temperature after the pulse.
4. Publish N, T and trap frequencies per point; fit C² against Dtot and 1/N separately.
5. Model refraction for OD_eff, or scan the detuning.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: scattering precisely encoded in the interference | established in part |
| A-06: adaptive calibration improves sensitivity | established |
| C-02: contrast increases on cooling | established |
| C-05: agreement with simulation | established in part |
| D-01: contrast and OD show similar trends | established |
| E-01: enhancement due to bosonic stimulation | not established |
| E-02: suppression by repulsive interactions | not established |
| F-02: opportunities to probe correlations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample preparation | 1 | Supported | | Medium |
| A-02 | Yb avoids Raman complications | 1 | Supported | | High |
| A-03 | homodyne gain | 1 | Supported | | High |
| A-04 | scattering encoded in interference | 2 | Partially Supported | Major | High |
| A-05 | fringes in difference image | 1 | Supported | | High |
| A-06 | adaptive calibration | 1 | Supported | | Medium |
| A-07 | linear response | 2 | Unsupported | Major | Medium |
| A-08 | atomic motion negligible | 1 | Supported | | Medium |
| B-01 | intensity ∝ S(q) | 1 | Supported | | High |
| B-02 | Esc = √Isc | 2 | Contradicted | Critical | High |
| B-03 | C per atom | 1 | Supported | | Medium |
| B-04 | C ∝ √(1/N + g̃) | 2 | Contradicted | Critical | High |
| B-05 | probe shape matters little | 1 | Supported | | High |
| B-06 | S(0) ≈ 1 + Dtot/8 | 1 | Partially Supported | Minor | High |
| C-01 | fringes from Bessel phase | 1 | Supported | | Medium |
| C-02 | contrast rises on cooling | 1 | Supported | | High |
| C-03 | saturates near 0.6 | 1 | Supported | | High |
| C-04 | thermal contrast small | 2 | Partially Supported | Minor | High |
| C-05 | agrees with simulation | 2 | Partially Supported | Major | High |
| C-06 | C² linear in Dtot | 2 | Partially Supported | Minor | Medium |
| C-07 | C² probes S(q)/N | 2 | Unsupported | Critical | High |
| D-01 | similar trends | 1 | Supported | | High |
| D-02 | thermal OD near zero | 1 | Supported | | Medium |
| D-03 | OD rise from bosonic scattering | 2 | Unsupported | Major | Medium |
| E-01 | bosonic enhancement observed | 2 | Unsupported | Critical | Medium |
| E-02 | suppression by repulsion | 2 | Unsupported | Critical | High |
| E-03 | S(q→0) as T→0 | 1 | Partially Supported | Minor | High |
| F-01 | forward scattering unexplored | 2 | Partially Supported | Minor | Medium |
| F-02 | route to probe correlations | 2 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ketterle, Durfee, Stamper-Kurn (1999), arXiv:cond-mat/9904034 | full_text | confirmed |
| C-002 | Deb and Kjærgaard (2021), read as arXiv:2103.02319v1 | full_text | confirmed |
| C-003 | Lu, Margalit, Ketterle (2023), read as arXiv:2204.06639v1 | full_text | confirmed |
| C-004 | Konstantinou et al. (2026), read as arXiv:2503.24386v2 | full_text | confirmed |
| C-005 | Lu et al. (2026), read as arXiv:2508.10966v1 | full_text | confirmed |
| C-006 | Naraschewski and Glauber (1999), read as arXiv:cond-mat/9806362v1 | full_text | confirmed |
| C-007 | Stamper-Kurn et al. (1999), read as arXiv:cond-mat/9906035v2 | full_text | confirmed |
| C-008 | Li et al. (2025), read as arXiv:2503.24383v2 | full_text | confirmed |

## Appendix C: Limits of this review

- Sources C-002 to C-008 were read as preprints; published versions were not opened.
- Ref. [25] (book) was not opened; nothing rests on it.
- The data platform named by the paper gives no identifier and was not accessed.
- The density-only explanation was not simulated by this review; the argument rests on the structure of the homodyne signal, the paper's Fig. S6 and order-of-magnitude estimates. N per point was inferred from the inset abscissa assuming Dtot = ζ(3)(Tc/T)³. The straight-line check for C-06 uses values read from Fig. 3.
- Plot values were read from 400–900 dpi renderings.
