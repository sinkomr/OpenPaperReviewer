# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675v1 (published as doi:10.1103/lqnh-7d73; the published text was not reviewed) |
| Notices on the paper | none found on the arXiv page or in the Crossref record |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetic, thermal, transport, infrared and DFT results on DyPtSb. The basic experimental picture stands: antiferromagnetic order near 2 K, a resistivity maximum near 37 K, carriers of both signs at low temperature, two- and four-fold angular magnetoresistance, a Drude plasma edge that rises on cooling and no linear-in-frequency conductivity. The abstract's statement that both angular harmonics change sign near 4 T holds for the four-fold one only: the paper's own Fig. S4(c) shows the two-fold one keeping its sign. That is the most important finding; because the four-fold reversal does stand, it is rated Major, and no finding is Critical. The link drawn from transport to a field-driven change of electronic structure is a hypothesis that ordinary magnetic-scattering and orbital effects have not been excluded against, and the multiband fit parameters do not reproduce the measured zero-field resistivity.

**In plain language.** The measurements show a magnetic crystal whose electrical resistance changes with magnetic field and direction in an interesting way. One headline detail about those direction patterns does not match the paper's own graph. The explanation offered, that the field reshapes the material's electron energy levels, may be right but has not been demonstrated.

## 2. What the paper establishes

- Order near 2 K seen in two bulk probes, suppressed by a few tesla (A-02, A-08), and a crystal-field-like specific-heat hump (A-07).
- A resistivity maximum near 37 K (B-01); longitudinal MR positive at 2 K, reaching +27 % at 9 T (B-04); negative MR that fades toward room temperature (B-09).
- A Hall sign change implying carriers of both signs (C-01).
- Clear two- and four-fold angular magnetoresistance (D-01), with the four-fold term keeping its sign at 4 K in the main geometry (D-04).
- A screened plasma frequency rising from 230 to 278 cm^-1 on cooling, a Drude conductivity of the same size and minimum position as transport, and no linear sigma1 (E-01, E-02, E-03), with a hedged argument against a dominant massless-Dirac response (E-06).
- Calculated results as plotted: a 1 % compression opens the gap, GGA gives an inverted zero-gap structure, and band positions depend on magnetization (F-02, F-03, F-04).

Done well: in-situ gold referencing for the reflectivity, stated symmetrization of MR and Hall data, raw angular curves shown beside the fits, and two functionals plus a strain test that expose the sensitivity of the calculated gap.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two-fold term does not change sign (D-02)

Fig. S4(c) plots C2 on the right axis from about -0.085 to -0.144 mOhm cm at all fields from 2 to 9 T. Only C4, on the left axis, crosses zero at 4 T. The raw curves in Fig. S4(a) agree. The abstract and Sec. III C say both change sign; Sec. IV mentions only the four-fold reversal, and that narrower statement stands. The phases of Eq. 2 are also left free and unreported. Resolution: correct the statement to the four-fold term and tabulate amplitudes and phases.

#### I-2: The electronic-structure interpretation is not tested against ordinary alternatives (B-07, F-05, G-01, G-02)

No Fermi-surface quantity is followed in field and no transport is calculated. Orbital magnetoresistance can produce the high-field upturn (with mobilities of 1000-4500 cm2/Vs, mu B is 0.9-4 at 9 T), and anisotropic spin scattering by Dy moments can produce field-dependent AMR. The bands of Fig. 7 are for a fully polarized ferromagnet. Resolution: quantum oscillations or field-dependent spectroscopy, or calculated rho(theta, B) that reproduces C2 and C4.

#### I-3: No single 4 T scale (D-05)

Minima of the MR lie at 2.8 T (LMR, 2 K), 3.4 T (LMR, 2.5 K), 4.3 T (TMR, 2 K) and about 7 T (TMR, 8 K). In the second angular geometry (Fig. S5) the four-fold term reverses between 2 and 3 T at 2 K and between 1 and 3 T at 4 K. MR and AMR are the same resistivity, not independent probes. Resolution: a B-T map of the features for all geometries.

#### I-4: The multiband fits are not a description of the carriers (C-02, C-04)

With the quoted 2 K densities and mobilities, rho(0) = 1/(e sum n mu) = 0.65 mOhm cm, against about 4.5 mOhm cm in Fig. 2a. The same parameters match rho and sigma_xy near 9 T, so they imply about +500 % magnetoresistance where about -4 % is measured. Other carriers could only lower rho(0) further, and the two-band values at 4-50 K also miss it, by about 1.7 to 2.5 times. The sigma_xy axes of Figs. S3(d,e) also do not follow from Fig. 2 (30 K: 2 against about 7 kS/m; 50 K: 450 S/m against about 5 kS/m). The Fermi-surface-reconstruction evidence drawn from the switch to three bands therefore does not hold. The qualitative two-sign conclusion (C-01) and the net density near 10^18 cm^-3 do not depend on the fit. Resolution: joint sigma_xx and sigma_xy fit with uncertainties.

#### I-5: Band gap stated more firmly than the calculations allow (F-01)

MBJGGA gives 27 meV; GGA gives a gapless inverted structure; 1 % strain changes the MBJ gap to 0.25 eV; the lattice parameter used is not reported. The body says the result is functional-dependent; the abstract does not. Resolution: report the lattice parameter against experiment and qualify the abstract.

## 4. Minor and cosmetic points

- Figs. 2(a) and 2(b) disagree on the magnetoresistance away from 2 K and 300 K: at 100 K, +13 % at 8 T against about +1 %; at 50 K, -3 % against -12 %. Identify crystals and runs and overlay the data (B-02).
- Curie-Weiss line in Fig. 1(b) gives 9.7 muB, not 10.41; the Dy3+ free-ion value is 10.65 muB (A-03). Saturation should be compared with 10 muB (A-06).
- Composition lacks uncertainty, Bi limit and lattice parameter (A-01); theta includes crystal-field effects (A-04); the 0.8 T dM/dB maximum is broad (A-05).
- Crossover picture stated without a fit (B-03); "above 4 T" spans 2.8-4.3 T (B-05); TMR and LMR are comparable only to a factor of two (B-06).
- Antilocalization (B-08): 2D formula; the plotted conductivity changes are smaller than Fig. 2c implies; alpha computes to about 3.5 x 10^7 per metre, not 10^6; HoPdBi's large prefactor is a sheet-conductance one and not directly comparable [C-002].
- Fitted densities and mobilities hold only as orders of magnitude (C-03).
- Two harmonics miss structure at 2 K, 9 T (D-03).
- Missing linear sigma1 does not show crossings are absent (E-04). "Slightly larger" than GdPtBi holds for screened plasma frequencies near 300 K; at 10 K the GdPtBi unscreened value is about 300 cm^-1 against 1450 cm^-1 here [C-001] (E-05). The 2.4 eV "gap" lies above the 2.23 eV measurement limit (E-07).
- DOS-optics agreement is too qualitative to test (F-06).
- Cosmetic, outside the claim list: Fig. 3 caption says (001) rotation plane, text says (010); Fig. 4(a) legend lists 200K twice; Fig. 2(b) has one curve more than its legend lists; ref. [32] is Communications Physics, not J. Phys. Commun. [C-004]; ref. [35] keeps a URL placeholder.

## 5. Concerns raised at intake

None: standard review.

## 6. References

GdPtBi comparisons (ref. [46]): linearity and temperature trend supported; the magnitude comparison holds near room temperature but not at low temperature [C-001]. HoPdBi (ref. [6]): supports use of HLN with a large prefactor, though on sheet conductance, so its size is not comparable with the value here [C-002]. Other references were checked for record only, and some not at all (see the triage file).

## 7. Methods

Ordering and optics measurements are adequate for their main results. Gaps: sample identification and Bi content; consistency of rho(T,B) with rho(B,T); sigma_xy-only fitting; unreported AMR phases; no computed observable from DFT; no data-availability statement.

## 8. What would settle the open questions

1. (Resolves I-1.) Table of C2, C4 and phases at each field, and a corrected abstract.
2. Joint tensor fit of sigma_xx and sigma_xy from one crystal.
3. rho(T,B) and rho(B,T) overlaid from one crystal.
4. Quantum oscillations or field-dependent optics; calculated rho(theta) and sigma1(omega).
5. Measured lattice parameter and Bi limit; tabulated chi(T).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Antiferromagnetic order at 2.2 K | established |
| B-01: Semiconductor-like resistivity | established |
| C-01: Multiband transport with electrons and holes | established |
| D-01: Two-fold and four-fold AMR components | established |
| D-02: Both harmonics change sign near 4 T | established in part |
| D-05: Common characteristic field of 4 T | established in part |
| E-02: Drude response consistent with transport | established |
| E-03: No clear linear-in-frequency conductivity | established |
| F-01: Narrow-gap semiconductor from calculation | established in part |
| F-04: Anisotropy and polarization sensitivity of valence bands | established |
| G-01: Field-induced modification of the electronic structure | established in part |
| G-02: Multiband low-carrier antiferromagnet tied to electronic-structure evolution | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition and crystal quality | 1 | Partially Supported | Minor | Medium |
| A-02 | Antiferromagnetic order at 2.2 K | 1 | Supported | none | High |
| A-03 | Effective moment against the free ion | 1 | Contradicted | Minor | High |
| A-04 | Antiferromagnetic exchange | 1 | Partially Supported | Minor | Medium |
| A-05 | Metamagnetic transition at 0.8 T | 2 | Unsupported | Minor | Medium |
| A-06 | Reduced moment at 7 T | 2 | Partially Supported | Minor | Medium |
| A-07 | Schottky anomaly | 1 | Supported | none | Medium |
| A-08 | Field suppression of the AFM state | 1 | Supported | none | Medium |
| B-01 | Semiconductor-like resistivity | 1 | Supported | none | High |
| B-02 | Field effect on rho(T) | 1 | Partially Supported | Minor | Medium |
| B-03 | Activated-to-metallic crossover | 2 | Unsupported | Minor | Medium |
| B-04 | Sign of high-field TMR and LMR at 2 K | 1 | Supported | none | High |
| B-05 | Upturn above 4 T | 1 | Partially Supported | Minor | High |
| B-06 | Chiral anomaly unlikely | 2 | Partially Supported | Minor | Medium |
| B-07 | Upturn implies Fermi-surface change | 2 | Unsupported | Major | Medium |
| B-08 | Weak antilocalization | 2 | Unsupported | Minor | Medium |
| B-09 | High-temperature recovery of orbital MR | 1 | Supported | none | High |
| C-01 | Multiband transport with electrons and holes | 2 | Supported | none | Medium |
| C-02 | Hall-conductivity fit parameters | 2 | Contradicted | Major | High |
| C-03 | Carrier densities and mobilities | 2 | Partially Supported | Minor | Medium |
| C-04 | Hall evidence for Fermi-surface reconstruction | 2 | Unsupported | Major | High |
| D-01 | Two-fold and four-fold AMR components | 1 | Supported | none | High |
| D-02 | Both harmonics change sign near 4 T | 2 | Partially Supported | Major | High |
| D-03 | Two-harmonic fit quality | 1 | Partially Supported | Minor | High |
| D-04 | No four-fold sign change at 4 K | 1 | Supported | none | High |
| D-05 | Common characteristic field of 4 T | 2 | Partially Supported | Major | High |
| E-01 | Screened plasma frequency rises on cooling | 1 | Supported | none | High |
| E-02 | Drude response consistent with transport | 2 | Supported | none | Medium |
| E-03 | No clear linear-in-frequency conductivity | 2 | Supported | none | High |
| E-04 | Absence of triple-point crossings | 2 | Unsupported | Minor | Medium |
| E-05 | Plasma frequencies against GdPtBi | 1 | Partially Supported | Minor | Medium |
| E-06 | No dominant massless-Dirac response | 2 | Supported | none | Medium |
| E-07 | Energy gap of 2.5 eV | 1 | Contradicted | Minor | High |
| F-01 | Narrow-gap semiconductor from calculation | 2 | Partially Supported | Major | Medium |
| F-02 | Compression widens the gap | 1 | Supported | none | Medium |
| F-03 | GGA gives an inverted zero-gap structure | 1 | Supported | none | Medium |
| F-04 | Anisotropy and polarization sensitivity of valence bands | 2 | Supported | none | Medium |
| F-05 | Calculated anisotropy accounts for transport anisotropy | 2 | Unsupported | Major | High |
| F-06 | DOS consistent with optics | 1 | Unsupported | Minor | Medium |
| G-01 | Field-induced modification of the electronic structure | 2 | Partially Supported | Major | Medium |
| G-02 | Multiband low-carrier antiferromagnet tied to electronic-structure evolution | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hutt et al., PRL 121, 176601 | full_text | confirmed |
| C-002 | Pavlosiuk et al., Sci. Rep. 6, 18797 | full_text | confirmed |
| C-003 | Zhang et al., PRB 102, 094424 | full_text | confirmed |
| C-004 | Zhu et al., Commun. Phys. 6, 346 | abstract | confirmed |

## Appendix C: Limits of this review

- The published Phys. Rev. B version was not read; findings apply to arXiv v1.
- Numerical data are not available; values were read from plots, with reading uncertainties of roughly 0.1 mOhm cm, 2 % in MR and 0.2-0.3 T in minimum fields.
- Most references were not opened; several records could not be looked up because of rate limits.
- DFT results were not recomputed.
