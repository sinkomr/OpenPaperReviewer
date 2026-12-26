# Review of "Easy-plane anisotropy of magnetic fluctuations in UTe2"

| | |
|---|---|
| Paper | arXiv:2609.26869, version v1 (22 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page and HTML version checked 2026-12-18; no ancillary files, no published version) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material the paper refers to was not supplied and is not on the preprint server. Statements that rest on it are marked Cannot Evaluate or carry a stated limit (Appendix C).

## 1. Summary

The paper reports a polarised inelastic-neutron study (ThALES, 70 mK, 1.0–2.8 meV) of the antiferromagnetic spin fluctuations at the Y point of UTe2, with unpolarised maps and a triple-axis l-scan as support, and builds a dual itinerant/localised RKKY–RPA model of them and a nearest-neighbour pairing analysis on top. The neutron result holds: the in-plane components are equal within about 20 % (M_c/M_a = 1.0 ± 0.2, my combination of values read off Fig. 3g–i), the b component is consistent with zero, and the a-axis Ising picture that earlier unpolarised analyses assumed is excluded for these conditions (B-02, B-03, C-06). What does not stand as written is that the model "captures" the INS data (D-04: the dispersion and intensity curves are fits made independently at each wave vector, the anisotropy is an input, and the calculated exchange maximum is at k ≈ 0.48 against the measured 0.577) and that the d vector along b is "strongly favoured" for UTe2 (F-02: it follows in the nearest-neighbour model for the low-field state, but by the paper's own estimate in its Methods a d ∥ b state is Pauli-limited near 14.6 T for H ∥ b, the abstract and conclusion do not carry this, and the continuation above that field is conjectural). The quantum-critical origin of the O(2) symmetry is a suggestion whose criterion is not evaluated (E-01). The single most important reason for caution is that several steps of the polarised analysis (the background construction, NSF data, per-channel flipping ratios and the below-and-above-Tc comparison) are in a supplement that was not available.

**In plain language.** The authors measured the direction in which the magnetic fluctuations of UTe2 wiggle and found that they wiggle in one plane (the a–c plane) with no clear motion along b. This contradicts the earlier assumption that they wiggle along a single axis, and the measurement looks sound within its stated errors. The paper then builds a theory to explain the data and to say what kind of superconductivity results; here the claims are stronger than the evidence, because the theory is partly fitted to the data it is said to explain, and its preferred superconducting state is, by the paper's own estimate, limited to fields below about 15 T along b (a limit stated only in its Methods), with what happens above that left as a conjecture.

## 2. What the paper establishes

- **Direction of the fluctuations at Y (B-02, B-03, B-07, C-06).** From the spin-flip cross sections at l = 0 and l = 3 and the dimer form factor, M_c/M_a = 1.00 ± 0.20 and M_b/M_c = −0.19 ± 0.12 (both my calculations from values read off Fig. 3, Poisson errors); a-axis Ising fluctuations (M_c = 0) are excluded at about 5σ. The raw differences σx − σy at l = 3 give the same result without the background line (A-03, B-01). The result holds at 1.0, 1.6 and 2.8 meV (B-04) and does not depend on the model.
- **Supporting neutron observations (C-01 to C-03, C-05, D-03).** The dispersion along b is steep, the c-axis scattering is broad, the l-dependence has the zero near l ≈ 1.9 expected for in-phase moments on the dimer (checked against the geometry of the source [C-001]), and the calculated weak inter-plane coupling agrees with the broad c-axis scattering.
- **Model results that stand as calculations (D-03, D-05, F-01, F-03).** An overdamped response of a gapped dimer model with Landau damping can describe the Y-point energy cut (D-05); for easy-plane antiferromagnetic exchange the triplet pairing energy vanishes (I checked the spin algebra, F-01, and it is stable against a small b weight); in the model the B1u state is preferred over the intra-dimer B3u state, with a singlet not excluded (F-03).
- **Cited and routine statements (A-01, A-02, A-04, C-03).** The sample mounting and the motivation statements are routine and agree with the sources opened.
- **Method done well.** The scattering geometry is the standard one; the l-dependence method is the one of the cited reference [C-004]; the raw cross sections are shown in the main text next to the derived quantities (Fig. 3d–i); the error bars are stated to be counting statistics; the experiment covers three energies; the unpolarised l-scan is an independent line of evidence.

## 3. Main problems

### 3.1 Critical

No Critical finding. No headline claim was found not to stand in any form.

### 3.2 Major

#### I-1: The model "captures" the INS data only by per-wave-vector fitting, with the anisotropy imposed (D-04)

The abstract and conclusion say the microscopic framework captures the observations. What is compared with data: (i) the calculated exchange maxima near Y and T, but the calculated peak and nesting vector are at k = 0.48, not 0.577, and the T maximum needs a different coupling (J1dρ = 1) than the Y maximum (J1dρ = 2) (D-02, Fig. 4 caption; the p. 8 text gives J1dρ = 1 for both Figs. 4a and 4b); (ii) the dispersion, intensity and line shape of Fig. 2b, e, f, which are Eq. 8 with free damping and curvature, "performed independently for each wave vector" (caption); the curve is about 40–45 % below the data at h ≥ 0.25 (D-06); (iii) the ac-plane isotropy, which is imposed (D_a = D_c "motivated by the INS results") although the source of the anisotropy parameters gives D_a/D_c = 11.6 [C-003] (E-01); (iv) the tight-binding hoppings are taken from Ref. 41 [C-006], which the paper describes as a model with "fully itinerant f -electrons" (p. 15; the text of [C-006] opened here describes a two-sheet Fermi-surface model fitted to quantum-oscillation data and does not itself say this), and the Fermi surface of the present model is not compared with the quantum-oscillation data (D-07). A model-free reading of the same line shape (interband response of a hybridised Kondo lattice [C-007]) is not discussed. What stands: a mean-field RKKY calculation puts the largest exchange near the zone edge with weak inter-plane coupling, and Eq. 8 describes the Y-point line shape. To settle it: recompute the Fig. 2b, e, f curves with Γ(Q), ω_c(Q) and λ(Q) taken from the calculation and a single overall scale, and tabulate the real-space couplings J(r).

#### I-2: "The d vector along b is strongly favoured" omits the Pauli limit the paper itself estimates (F-02)

In the nearest-neighbour model every triplet that survives easy-plane exchange has d ∥ b (F-01 is supported). For UTe2, though, Sec. 6.5.2 (Methods, p. 19) estimates that for H ∥ b a d ∥ b state, taken as the zero-field state, loses all its condensation energy at h*_b ≈ 14.6 T and states that "the only way for superconductivity to survive above h*_b is to transition to another state". The introduction (p. 2) and p. 12 take the Pauli-exceeding Hc2, "in particular along the b-axis", as the observation any pairing state must meet, and Butch et al. [C-007] report a transition limiting superconductivity at 35 T and a re-entrant phase above 40 T (the sentence does not name the field direction; the paper itself places the metamagnetic transition at a field "applied along b", p. 12). The paper's answer is Sec. 6.5.3: a b-axis easy-axis state, Au + iB2u, above h*_b, offered as "tempting to extrapolate" with no calculation. The "protection" argument on p. 12 ("neglecting the direct Zeeman energy") is made there for a singlet state, not for d ∥ b. The abstract and the Conclusion (p. 13) state d ∥ b, as "strongly favoured" and "dominant", without this limit, and the inputs H_c and Δχ of Eqs. 36–38 are not stated. What stands: in this model the triplet states compatible with easy-plane fluctuations have d ∥ b, as the low-field state, with the singlet not excluded. To settle it: a calculation of the critical field of the d ∥ b state for H ∥ b including the coupling to the dimer fluctuations, against the observed Hc2(b).

## 4. Minor and cosmetic points

- The polarisation correction relies on raw spin-flip differences that are independent of the background only if the three SF channels have equal backgrounds; the y and z flipping ratios and the NSF data are not shown (A-03, B-01).
- No upper limit on M_b/M_a is stated; per energy the 2σ limit is about 0.6 (1.0 meV), 0.12 (1.6 meV) and 0.21 (2.8 meV) of M_c, and the best-fit values are negative (B-03). "Conclusively established" (Conclusion) is stronger than the data.
- The below-and-above-Tc statement rests on supplementary data not supplied (B-05, Cannot Evaluate).
- The text says M_z goes to zero and M_y follows the form factor; the figure shows the reverse (B-06, Cosmetic). The energy of the middle scan is 1.8 meV in the text and 1.6 meV in the caption and panel (e) (B-04).
- The Fig. 2g comparison between a-only and a+c has no fit statistic and neither curve matches the data at l ≳ 2.5; the other fits are in the supplement (C-04).
- Eq. 13 uses d_dimer without defining it (C-05); "static magnetism" for the earlier a-axis analysis is the paper's wording, not that of the source (C-03).
- "More than an order of magnitude" for the intra-dimer exchange holds "for some parameters"; the real-space couplings are not tabulated (D-01).
- The conversion of the susceptibility constants to meV assumes a spin-1/2 moment of 2 μB; for 1 μB the energies are 4 times smaller (1.4 and 0.04 meV), the ratio 34 is unchanged (E-02, E-03).
- Eq. 9 is the field theory of the ordered phase, applied to a system assumed still gapped; the criterion is not evaluated (E-01).
- The text writes the gap-closing condition as max J̃ = Δ1² where Eq. 7 gives Δ1/2; Eq. 22 writes f†_{2,1↓}f†_{2,2↓} in |0⟩ where ↑↓ seems meant; the explanation after Eq. 38 says "c direction" where b is meant; "UT2" occurs on p. 2. The author-contribution initials (C.D., A.P., K.K.F., T.M.W.) do not match the printed author list, and the "Additional information" section is unfilled template text with no data availability or competing-interests statement.
- Two abstracts (PDF and arXiv listing) differ in a few words; no claim differs.

## 5. Concerns raised at intake

Standard review; the intake question was not asked because the run was automated. No concerns were given.

## 6. References

Opened in this run (full text of the relevant passages): Knafo et al. [23] (C-001; supports the a-axis best fit, with "static" being the paper's wording), Duan et al. [25] (C-002; the source of Fig. 2b–f data and of an earlier a-axis conclusion from unpolarised intensities), Scott et al. [42] (C-003; its anisotropy parameters give D_a/D_c = 11.6), Liu et al. [13] (C-004; per-channel backgrounds and SF+NSF combination), Tei et al. [52] (C-005; Ising-based pairing model), Eaton et al. [41] (C-006, corrected in Phase 7: the source gives the quasi-2D Fermi-surface model fitted to quantum-oscillation data; "itinerant f electrons" is the paper's description of Ref. 41, not the source's), Butch et al. [24] (C-007; its 35 T sentence was re-opened in Phase 7 and is verbatim, but does not name the field direction), Raymond et al. [26] (C-008) and Halloran et al. [27] (C-009, abstract only). The record lookup of 56 references with identifiers found that all matched; ref. 55 carries an erratum (J. Phys. Soc. Jpn. 95, 018001) whose content was not opened and which is cited only as background. Not read: refs. 19–21, 48–50 (inputs to Eqs. 36–38 and the susceptibility values), 46–47 (basis of Eq. 9), 40, 54, 57. Statements resting on them are marked unverified in Appendix C.

## 7. Methods

The polarised measurement and the l-dependence analysis are standard and mostly sound; gaps are the per-channel polarisation correction, the missing NSF data and BG construction, the undefined d_dimer and the missing sample characterisation (Tc, mass of the polarised assembly, mosaic) (Topics 1–3). The unpolarised comparison has no fit statistic (Topic 4). The model comparison of Fig. 2 consists of per-Q fits (Topic 5). Uncertainties are counting statistics; no limit on M_b is stated (Topic 6). The theory has several inputs in tension with each other (Topic 7). No data or code availability statement exists and the supplement is missing (Topic 9).

## 8. What would settle the open questions

Smallest set for the main open points, most decisive first:

1. The NSF raw data and the per-channel flipping ratios, with the SF+NSF-corrected M_y, M_z and a stated upper limit on M_b/M_a, and the polarised data above Tc (B-03, B-05, A-03).
2. The Fig. 2b, e, f curves recomputed with the damping, curvature and gap taken from the calculation and one overall scale (D-04, D-06).
3. A calculation of the critical field of the d ∥ b state for H ∥ b, or a Knight-shift measurement along b in the superconducting state, against the prediction (F-02).
4. The numerical evaluation of the O(2) criterion with the model's own J_yy and δ_c, with D_a ≠ D_c as in the source (E-01).
5. The real-space exchange table, the fit statistics of the Fig. 2g comparison and the sample Tc and mass (D-01, C-04, Topic 2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Y-point fluctuations highly isotropic in the ac-plane | established (M_c/M_a = 1.0 ± 0.2) |
| B-03: no observable magnitude along b | established (consistent with zero; no limit stated) |
| C-06: results rule out the assumed Ising anisotropy | established (for Y point, 1–2.8 meV, 70 mK) |
| D-04: model captures the experimental observations | established in part |
| D-05: gapped excitations plus Landau damping can give the overdamped response | established (existence statement) |
| F-01: AFM exchange no longer pair forming in the triplet channel | established (within the pairing model) |
| F-02: d vector along b strongly favoured | established in part |
| F-03: gap equation favours B1u; singlet not excluded | established (within the model) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 27 co-aligned pieces, 0.9 g (CNCS) | 1 | Supported | none | High |
| A-02 | ≈111 co-aligned pieces (polarised) | 1 | Supported | none | High |
| A-03 | M solved without separate background measurement | 2 | Partially Supported | Minor | Medium |
| A-04 | χ, Hc2, Knight-shift anisotropy suggests triplet pairing | 1 | Supported | none | Medium |
| B-01 | σy ≈ σz at Y gives in-plane isotropy without correction | 2 | Partially Supported | Minor | Medium |
| B-02 | Y-point fluctuations highly isotropic in the ac-plane | 2 | Supported | none | Medium |
| B-03 | no observable magnitude along b | 2 | Supported | none | Medium |
| B-04 | robust for all measured energies | 1 | Supported | none | Medium |
| B-05 | true below and above Tc | 2 | Cannot Evaluate | Minor | Low |
| B-06 | text: M_y follows F², M_z → 0 | 1 | Contradicted | Cosmetic | High |
| B-07 | b is a hard axis for fluctuations | 2 | Supported | none | Medium |
| C-01 | near-vertical dispersion along b | 1 | Supported | none | Medium |
| C-02 | broad, diffusive along c | 1 | Supported | none | Medium |
| C-03 | a-axis static magnetism fits best (Ref. 23) | 1 | Supported | none | High |
| C-04 | ac-plane fluctuation fits Fig. 2g best | 2 | Partially Supported | Minor | Medium |
| C-05 | dimer form factor confirms in-unison response | 2 | Partially Supported | Minor | Medium |
| C-06 | results rule out the assumed Ising anisotropy | 2 | Supported | none | Medium |
| D-01 | FM intra-dimer exchange by far the strongest | 2 | Partially Supported | Minor | Medium |
| D-02 | exchange maxima near Y and T (5p_y, 6d) | 2 | Partially Supported | Minor | Medium |
| D-03 | magnetically decoupled ab-planes | 2 | Supported | none | Medium |
| D-04 | model captures the experimental observations | 2 | Partially Supported | Major | Medium |
| D-05 | gapped excitations + Landau damping give overdamped response | 2 | Supported | none | Medium |
| D-06 | theory dispersion/intensity in excellent agreement | 2 | Partially Supported | Minor | Medium |
| D-07 | only two tunable parameters; hoppings from QO fits | 2 | Partially Supported | Minor | Medium |
| E-01 | QCP proximity could drive response and O(2) symmetry | 3 | Unsupported | Minor | Medium |
| E-02 | a–c anisotropy > 30 times smaller than out-of-plane | 2 | Partially Supported | Minor | Medium |
| E-03 | Δ1 ≈ 5.5 meV, t ≈ 0.16 meV (2 μB assumed) | 2 | Partially Supported | Minor | Medium |
| F-01 | AFM exchange no longer pair forming in the triplet channel | 3 | Supported | none | Medium |
| F-02 | d vector along b strongly favoured | 3 | Partially Supported | Major | Medium |
| F-03 | gap equation favours B1u; singlet not excluded | 2 | Supported | none | Medium |
| F-04 | results revise the microscopic picture | 2 | Partially Supported | Minor | Medium |

Counts: 15 Supported, 13 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Knafo, Knebel, Steffens, Kaneko, Rosuel, Brison, Flouquet, Aoki, Lapertot, Raymond, Low-dimensional antiferromagnetic fluctuations in the heavy-fermio… | full_text | confirmed |
| C-002 | Duan, Sheng, Podlesnyak, Dai et al., Resonance from antiferromagnetic spin fluctuations for superconductivity in UTe2, Nature 600, 636 (2021) | full_text | confirmed |
| C-003 | Scott, Wu, Weinberger, Eaton, Kwasigroch, Coherence-driven origin of metamagnetism in anisotropic heavy-fermion systems, arXiv:2607.20261 (2026) | full_text | confirmed |
| C-004 | Liu, Lester, Kulda, Lu, Luo, Wang, Hayden, Dai, Polarized neutron scattering studies of magnetic excitations in electron-overdoped superconducting BaF… | full_text | confirmed |
| C-005 | Tei, Mizushima, Fujimoto, Pairing symmetries of multiple superconducting phases in UTe2: Competition between ferromagnetic and antiferromagnetic fluct… | full_text | confirmed |
| C-006 | Eaton, Weinberger, Popiel, Wu, Hickey, Cabala, Pospisil, Prokleska, Haidamak, Bastien, Opletal, Sakai, Haga, Nowell, Benjamin, Sechovsky, Lonzarich, G… | full_text | corrected |
| C-007 | Butch, Ran, Saha, Neves, Zic, Paglione, Gladchenko, Ye, Rodriguez, Symmetry of magnetic correlations in spin-triplet superconductor UTe2, npj Quantum … | full_text | confirmed |
| C-008 | Raymond, Knafo, Knebel, Kaneko, Brison, Flouquet, Aoki, Lapertot, Feedback of superconductivity on the magnetic excitation spectrum of UTe2, J. Phys. … | full_text | confirmed |
| C-009 | Halloran, Duan, Stephens, Podlesnyak, Dai, Butch et al., Connection between f-electron correlations and magnetic excitations in UTe2, npj Quantum Mate… | abstract | confirmed |
| C-010 | Scalapino, A common thread: The pairing interaction for unconventional superconductors, Rev. Mod. Phys. 84, 1383 (2012) | metadata | unverified |
| C-011 | Ran et al., Nearly ferromagnetic spin-triplet superconductivity, Science 365, 684 (2019) | metadata | unverified |
| C-012 | Aoki et al., Unconventional superconductivity in UTe2, J. Phys.: Condens. Matter 34, 243002 (2022) | metadata | unverified |
| C-013 | Matsumura et al., Intimate relationship between spin configuration in the triplet pair and superconductivity in UTe2, Phys. Rev. B 113, 094506 (2026) | metadata | unverified |
| C-014 | Duan et al., Incommensurate spin fluctuations in the spin-triplet superconductor candidate UTe2, Phys. Rev. Lett. 125, 237003 (2020) | metadata | unverified |
| C-015 | Moon, Riste, Koehler, Polarization analysis of thermal-neutron scattering, Phys. Rev. 181, 920 (1969) | metadata | unverified |
| C-016 | Christovam et al., Stabilization of U 5f2 configuration in UTe2 through U 6d dimers in the presence of Te2 chains, Phys. Rev. Res. 6, 033299 (2024) | metadata | unverified |
| C-017 | Lazarides, Tieleman, Morais Smith, Pokrovsky-Talapov model at finite temperature: A renormalization-group analysis, Phys. Rev. B 80, 245418 (2009) | metadata | unverified |
| C-018 | Pokrovsky, Talapov, Ground state, spectrum, and phase diagram of two-dimensional incommensurate crystals, Phys. Rev. Lett. 42, 65 (1979) | metadata | unverified |
| C-019 | Li et al., Magnetic properties under pressure in novel spin-triplet superconductor UTe2, J. Phys. Soc. Jpn. 90, 073703 (2021) | metadata | unverified |
| C-020 | Matsumura et al., Large reduction in the a-axis Knight shift on UTe2 with Tc = 2.1 K, J. Phys. Soc. Jpn. 92, 063701 (2023) | metadata | unverified |
| C-021 | Kitagawa et al., Clear reduction in spin susceptibility and superconducting spin rotation for H || a in the early-stage sample of spin-triplet supe… | metadata | unverified |
| C-022 | Knafo et al., Incommensurate antiferromagnetism in UTe2 under pressure, Phys. Rev. X 15, 021075 (2025) | metadata | unverified |
| C-023 | Hakuno, Nogaki, Yanase, Magnetism and superconductivity in mixed-dimensional periodic Anderson model for UTe2, Phys. Rev. B 109, 104509 (2024) | metadata | unverified |
| C-024 | Haruna, Nomura, Kaneyasu, Possible unconventional s-wave pairing with point-node-like gap structure in UTe2, J. Phys. Soc. Jpn. 93, 063701 (2024) | metadata | unverified |
| C-025 | Tokunaga et al., Longitudinal spin fluctuations driving field-reinforced superconductivity in UTe2, Phys. Rev. Lett. 131, 226503 (2023) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material the text refers to was not supplied and does not exist on the preprint server: the NSF data, the background estimate, the decomposition, the below-and-above-Tc data, the fits of other models in Fig. 2g, the form-factor terms J2, J4, the alignment photograph and the "full k dependence" of the pairing states. Claim B-05 is Cannot Evaluate for this reason and A-03, B-01 to B-03 and C-04 carry limits.
- Values read off plots (Figs. 2 and 3) carry a reading uncertainty of about ±0.03–0.05 (Fig. 3) and ±0.5 (Fig. 2g, e) in the plotted units; the derived ratios M_c/M_a and M_b/M_c are my calculations from those readings with the plotted Poisson errors.
- References 19–21, 40, 46–50, 54, 57 were not opened (records only); ref. 55's erratum was not opened; Halloran et al. [27] was read at abstract level.
- The Phase 4 sources include a preprint by overlapping authors of the paper (Ref. 42), read only for the parameter values it states.
- Lattice parameters (a = 4.16, b = 6.12, c = 13.95 Å) were taken from a source opened here [C-002]; the paper does not state them.
- The review is of v1 as posted on 22 Sep 2026; no published version exists.
- This is an AI-assisted draft for a qualified person to check.
