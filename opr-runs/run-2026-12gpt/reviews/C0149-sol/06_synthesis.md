# Review of "Nodeless d-wave pairing in monolayer FeSe revealed by intra-unit-cell Josephson interferometry"

| | |
|---|---|
| Paper | [arXiv:2610.34382v1](https://arxiv.org/abs/2610.34382v1) |
| Notices on the paper | none found on the version listing |
| Review | standard, 2026-12-29 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model, phases 0–6 | gpt-6.2-sol (gpt-6.2-sol), effort: medium |
| Model, phase 7 | gpt-6.2-sol, effort: medium |
| Tool | Codex CLI 0.180.0 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The Nb-tip images resolve deep Fe–Se minima and Fe–Fe bond maxima in a credible local Josephson signal. The strongest theoretical result is a selection rule. An ideal mirror-symmetric junction over a d state with opposite bond signs must cancel its first Josephson harmonic along precisely those directions. The measurement records zero-bias conductance, which loses the sign and also falls when the junction transmits less of the relevant electronic states. The latter explanation matters because the finite-bias peaks fade on the same rows. **The v1 data support nodeless d pairing as a candidate. They do not uniquely establish the phase reversal or a full excitation gap on this film.** Supplementary spectra, repetitions and alternative-state calculations were unavailable.

**In plain language.** The microscope sees bright spots between iron atoms separated by very dark lines. Two currents with opposite signs can cancel there. A probe that couples poorly at those positions can also see very little current. Checking whether the current reverses direction across a line would distinguish those explanations.

## 2. What the paper establishes

**A credible pair signal.** The Nb probe resolves the surface lattice, and spectra at a fixed location acquire a central peak with negative flanks as the junction opens. Both the central and finite-bias peaks track the square of the setpoint conductance. The bias dependence gives more information than that common power alone. Together the spectra and the spatial contrast support atomic-resolution pair tunnelling (A-06, A-07, B-01, B-04 to B-08).

![Resistance series with negative flanks and two quadratic trends](figures/spectra.png)

*The peak and two dips grow together. The two series on the right have different slopes. From Fig. 1c,d of Li et al., arXiv:2610.34382v1, p.11. Cropped at 300 dpi for commentary. The listing specifies the arXiv nonexclusive distribution licence.*

**A spatial pattern with a reference.** Registered maps and six site spectra show strong central features near bond centres and weak ones over the assigned Fe and Se sites. The peak and dip maps reverse contrast, and the selected Fe–Se path stays close to zero. Both NbSe2 cuts stay finite. This makes a compulsory imaging artefact less likely (C-02, C-03, C-05, C-07 to C-10).

**A coherent explanation of the geometry.** In the unfolded model, the two small pockets avoid the zeros of cos kx − cos ky. This harmonic gives opposite signs on orthogonal Fe bonds. Reflection exchanges these signs and leaves an ideal local s probe invariant along the Fe–Se lines. The projected first harmonic then vanishes even though the pockets are gapped. The continuum projection keeps cross-site phase information. The displayed NbSe2 reference calculation has weak finite modulation (A-05, D-01 to D-03, D-05, D-08 to D-10, D-12).

## 3. Main problems

### 3.1 Critical

None. The mirror argument and the experimental contrast retain a narrower interpretation.

### 3.2 Major

#### I-1: Low conductance can have several causes (C-12, E-01, E-02, E-04)

The interference argument on pp.6–7 requires two finite channels at the dark positions. Fig.4 imposes this geometry. In the limit on p.16 the measured signal is proportional to the squared magnitude of their sum. For weights a and b and relative phase φ this gives a² + b² + 2ab cos φ. At known equal weights the experiment would have strong phase discrimination. The two weights at the minimum are unknown.

![Simultaneous height, central, dip and finite-bias maps with point spectra and cuts](figures/contrast.png)

*Compare b and d, then the central and side features in e. From Fig. 2a–f of Li et al., arXiv:2610.34382v1, p.12. Cropped at 300 dpi for commentary. Panels g–i omitted.*

Fig.2d,e and p.4 show that the finite-bias response also weakens along the lines. Both channels vary approximately quadratically with conductance at one point. In a simple common-transmission test, reducing the peak from 70 to 5 nS would take a 130 nS side peak to about 9 nS. This estimate combines the line cut and point spectra as an illustration. Within Fig.2e alone, the largest bond peak is about 60 nS. Even a 5 nS residual would predict only 11 nS at finite bias under that scaling. Two weak-centre spectra retain about 35–40 nS. Those positions challenge a common scale factor and motivate a joint fit of both channels. The side peak can itself carry pairing information. Dividing the two images without a spectral model could remove part of the effect (Methods Topic 4).

The fixed setpoint constrains current over a broad energy range. The probe height and orbital mix can still vary. The NbSe2 comparison changes the surface and the bias window. A transmission filter specific to FeSe survives that control. A signed first-harmonic measurement across a mirror would test whether the dark region separates currents of opposite sign. A same-film transmission series could independently test the filter.

#### I-2: A deep trough needs a measured floor and replication (C-06)

The contrast in Fig.2f is large. Minima within a few nS of zero alternate with crests of roughly 35 and 70 nS. Under the stated square law a 5 nS residual versus 70 nS would still permit about 27% of the maximum current amplitude. This illustrates the sensitivity required and supplies no statistical upper bound. Fig.2b extends to −2.2 nS on the colour bar. The electronic floor, offsets, modulation amplitude and repeat scatter matter near zero. p.4 acknowledges varying maxima and refers to Supplementary Fig.4 for stable line positions. The main field by itself establishes the repeated troughs within that image. Show independent tips and films with uncertainty on the trough floor, position and angle (Methods Topics 2 and 5).

#### I-3: The spatial current-to-conductance conversion needs calibration (D-04)

![Experimental conductance, gap cartoon, normalized current and theoretical cut](figures/comparison.png)

*The left image in a is in nS. Panel c and the vertical axis in d give the magnitude of normalized current. From Fig. 3a–d of Li et al., arXiv:2610.34382v1, p.13. Cropped at 300 dpi for commentary. The reference panels are omitted.*

Page 6 specifies bond maxima and Fe–Se suppression as the principal features. Figs.2f and 3a,c,d agree on both, and squaring preserves that agreement (D-06). But Fig.1d tests scaling with approach at a point and p.16 gives g0 ∝ |IJ|². Fig.3d displays |IJ|. At constant prefactor and zero background, half amplitude gives one quarter of peak conductance. A linear amplitude crossing then produces a quadratic conductance minimum. In addition, Fig.2f has alternating unequal crests where Fig.3d repeats equal crests. A square preserves positions of ideal zeros and cannot create unequal crests from equal ones. Page 4 acknowledges the intensity variation. This comparison tests whether one can infer the current profile from a scan. Figure 3 leaves the widths and relative conductance heights untested. Predict g0 at the feedback height with the measured background, broadening and phase dynamics, then compare registered widths, residuals and bond ratios (Methods Topics 3 and 7).

#### I-4: The full-gap premise and competing states require separate evidence (A-09, D-13, E-03)

Fig.2e covers only ±2 mV with a superconducting tip. That tip can obscure low-energy spectral weight. The supplied version places the same-film normal-tip spectrum in Supplementary Fig.1. Full gaps in related films support plausibility [C-027, C-030]. The distinction matters because an excitation node, a zero of the gap function away from the Fermi surface and a zero of a projected junction amplitude are three different things.

A trivial s representation lacks the enforced mirror sign reversal. Symmetry still allows small even matrix elements. For example, the signed amplitude u=cos(2πx)−cos(2πy) in Fe units and an even nonnegative amplitude u²/2 share bond maxima and diagonal zeros in magnitude. They differ in the transverse power of the conductance (Methods Topic 6). This is an identifiability check. Whether an actual s state gives a comparably deep minimum in this junction remains a microscopic question. The FeSe alternatives are assigned to missing Supplementary Fig.5. Fig.3e changes material. Show the sample gap bound and compare FeSe states with the same independently constrained tunnelling weights. Include folding and spin–orbit mixing when going beyond the one-Fe illustration [C-040].

#### I-5: Transfer to other pairing classes requires a junction model (E-05)

The closing paragraph includes candidate p-wave and twist-engineered systems. In the spin-independent limit of p.16 a singlet tip contracted with a pure triplet gives a trace proportional to the trace of the Pauli matrices, hence zero everywhere. A spin-active interface could change that result. Specify the allowed coupling, its angular response and a discriminating test before extending the inference.

## 4. Minor and cosmetic points

- Restrict the statement about phase blindness to gap magnitude alone. Scattering experiments can constrain sign through coherence factors (A-03).
- Supply the two characteristic film energies with uncertainty, the tip-gap subtraction and the corresponding current curves. Clarify whether 0.4 meV is the fixed imaging bias or a fitted minimum across the resistance series. The deepest visible high-conductance dip is closer to 0.3 ±0.05 mV (A-08, A-10, B-02, B-03).
- The quoted 2.67 µS follows from the setpoint. Show its relation to low-energy transmission. Give residual bounds where p.4 describes zero minima and limit the artefact exclusion to the shared part of the control (C-01, C-04, C-11).
- Supply the NbSe2 fit targets and uncertainties. Off the mirror, a finite coupling is allowed. Its necessity requires further constraints (D-07, D-11).

## 6. References

Thirteen source comparisons appear in [the reference files](04_references/). The scope of the claim attached to each citation matters.

- [C-013](04_references/ref_13.md) supplies the phase-fluctuation line shape. [C-043](04_references/ref_43.md) derives the fluctuating response in a specified circuit. [C-044](04_references/ref_44.md) supplies transmission powers in a specified contact limit. These support consistency in part and leave the local environment and unequal-gap spectrum to be fitted.
- [C-019](04_references/ref_19.md) supports atomic Josephson contrast. [C-021](04_references/ref_21.md) supports transparency-dependent frustrated coupling on crystal FeSe. [C-015](04_references/ref_15.md) supports the continuum method and explicitly shows a signed spatial projection in a different material.
- [C-027](04_references/ref_27.md) supports a full gap but favours plain s on impurity and quasiparticle interference grounds. [C-030](04_references/ref_30.md) supports nodeless anisotropy and questions a single harmonic. [C-040](04_references/ref_40.md) gives conditions for gapped d pairing. [C-050](04_references/ref_50.md) gives multiband context. The latter two partially support the simplified model's motivation.
- [C-051](04_references/ref_51.md), [C-052](04_references/ref_52.md) and [C-053](04_references/ref_53.md) support the reference band construction and data sources. The fit in this manuscript still requires its own parameters.

The reference analysis also distinguishes gap alternatives on other materials. Some of the evidence in [C-037, C-038, C-039] depends on a different crystal structure. Two cited classifications [C-047, C-049] leave the actual junction weights unspecified (D-01, D-12, D-13).

## 7. Methods

The growth protocol, superconducting conditioning, resistance sweep, simultaneous lattice reference and second material all contribute specific checks. The current and conductance scales are plausible. The most consequential missing calibration is the local channel transmission after constant-current stabilization. Environmental broadening and image alignment both affect estimates near zero. Unknown tip and film counts preclude a between-junction estimate. The modelling equations identify the symmetry limit clearly. Their numerical implementation and the settings needed to compare competing orders require the absent inputs (Topics 1–8).

## 8. What would settle the open questions

1. Test for an actual reversal of the first harmonic between adjacent bond families with a phase reference. Measure the residual at the intervening line and bound any second harmonic.
2. Obtain a normal-tip gap bound on the same film. Repeat the maps across independent tips and films, varying height and setpoint. Compare the central and finite features against a normal reference recorded at matched heights.
3. Use the same calibrated transfer model for all FeSe candidates. Predict the squared, broadened observable at withheld locations and compare transverse shape, bond asymmetry and the depth of both line families. Report the signed intermediate result.
4. Release Supplementary Figs.1–5, S1–S4, Tables 1–2, raw spectral grids, calibration records and numerical inputs. This would allow immediate assessment of the gap, repeatability and model comparisons.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
|B-08 Atomic-scale pair transport|established|
|C-02 Fe–Fe bond maxima in the field shown|established|
|C-06 Robust nodal lines along Fe–Se|established in part|
|D-06 Reproducing bond maxima and mirror minima|established|
|E-01 Cancellation between opposite signs|established in part|
|A-09 Fully gapped spectrum on this sample|not established in the accessible material (Cannot Evaluate)|
|E-03 Identification of nodeless d pairing|established in part|
|E-04 Local phase-sensitive probe|established in part|

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
|A-01|Phase in Josephson transport|1|Supported|none|High|
|A-02|Conventional geometry|1|Supported|none|Medium|
|A-03|Gap probes|1|Partially Supported|Minor|High|
|A-04|Atomic precedent|1|Supported|none|Medium|
|A-05|Pocket premise|2|Supported|none|Medium|
|A-06|Film preparation|1|Supported|none|High|
|A-07|Surface reference|1|Supported|none|Medium|
|A-08|Two film scales|2|Cannot Evaluate|Minor|Low|
|A-09|Spectral gap|2|Cannot Evaluate|Major|Medium|
|A-10|Tip energy|1|Partially Supported|Minor|Medium|
|B-01|Dip pair|1|Supported|none|High|
|B-02|Dip position|2|Partially Supported|Minor|Medium|
|B-03|Integrated current|2|Cannot Evaluate|Minor|Low|
|B-04|Finite-bias scale|1|Supported|none|Medium|
|B-05|Quadratic trends|2|Supported|none|High|
|B-06|Phase diffusion consistency|2|Supported|none|Medium|
|B-07|Andreev compatibility|2|Supported|none|Medium|
|B-08|Pair tunnelling with atomic resolution|2|Supported|none|Medium|
|C-01|Setpoint proxy|1|Partially Supported|Minor|High|
|C-02|Bond locations|2|Supported|none|Medium|
|C-03|Point spectra|1|Supported|none|High|
|C-04|Literal zeros|2|Partially Supported|Minor|High|
|C-05|Low line|2|Supported|none|High|
|C-06|Robust lines|2|Partially Supported|Major|High|
|C-07|Unequal lobes|2|Supported|none|Medium|
|C-08|Dip inversion|1|Supported|none|High|
|C-09|Finite-bias texture|1|Supported|none|High|
|C-10|Finite reference|1|Supported|none|High|
|C-11|Reach of control|2|Partially Supported|Minor|High|
|C-12|Intrinsic assignment|2|Partially Supported|Major|High|
|D-01|Pocket avoidance|2|Supported|none|High|
|D-02|Band convention|1|Supported|none|High|
|D-03|Continuum projection|2|Supported|none|High|
|D-04|Spatial conversion|2|Partially Supported|Major|Medium|
|D-05|Ideal dark line|2|Supported|none|High|
|D-06|Map agreement|2|Supported|none|High|
|D-07|NbSe2 fit|2|Cannot Evaluate|Minor|Low|
|D-08|Finite reference simulation|2|Supported|none|High|
|D-09|Bond transform|1|Supported|none|High|
|D-10|Mirror selection rule|2|Supported|none|High|
|D-11|Off-axis necessity|2|Partially Supported|Minor|High|
|D-12|Trivial representations|2|Supported|none|High|
|D-13|Alternative maps|2|Cannot Evaluate|Major|Low|
|E-01|Interference as cause|3|Partially Supported|Major|High|
|E-02|Excluding a matrix minimum|2|Unsupported|Major|High|
|E-03|State identification|3|Partially Supported|Major|High|
|E-04|Local phase inference|3|Partially Supported|Major|High|
|E-05|Extensions|3|Unsupported|Major|High|

## Appendix B: Sources

C-nnn follows the printed bibliography. The audit reached full text for 16 works and abstracts or summaries for 37. Each status applies to the specific passage used. The [source ledger](01_checklist_and_references.md#source-ledger) gives locators and supporting passages. The [verification log](07_verification.md) records the independent check.

| Citation id | Source | Access | Status |
|---|---|---|---|
|C-001|[Josephson, B. D. Possible new effects in superconductive tunnelling. Phys. Lett. 1, 251–253 (1962).](https://physics.umd.edu/courses/Phys798C/AnlageSpring22/Josephson-1962-Possible%20New%20Effects.pdf)|full_text|confirmed|
|C-002|[Wollman, D. A., Van Harlingen, D. J., Lee, W. C., Ginsberg, D. M. & Leggett, A. J. Experimental determination of the superconducting pairing state in YBCO from the phase coherence of YBCO-Pb dc SQUIDs. Phys. Rev. Lett. 71, 2134–2137 (1993).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevLett.71.2134)|abstract|confirmed|
|C-003|[Tsuei, C. C. et al. Pairing symmetry and flux quantization in a tricrystal superconducting ring of YBa2Cu3O7-δ. Phys. Rev. Lett. 73, 593-596 (1994).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevLett.73.593)|abstract|confirmed|
|C-004|[Van Harlingen, D. J. Phase-sensitive tests of the symmetry of the pairing state in the high-temperature superconductors—Evidence for dx2−y2 symmetry. Rev. Mod. Phys. 67, 515-535 (1995).](https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.67.515)|abstract|confirmed|
|C-005|[Tsuei, C. C. & Kirtley, J. R. Pairing symmetry in cuprate superconductors. Rev. Mod. Phys. 72, 969–1016 (2000).](https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.72.969)|abstract|confirmed|
|C-006|[Tsuei, C. C. & Kirtley, J. R. Phase-sensitive evidence for d-wave pairing symmetry in electron-doped Cuprate superconductors. Phys. Rev. Lett. 85, 182– 185 (2000).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevLett.85.182)|abstract|confirmed|
|C-007|[Volovik, G. E. & Gor’kov, L. P. Superconducting classes in heavy-fermion systems. Sov. Phys. JETP 61, 843–854 (1985).](https://www.jetp.ras.ru/cgi-bin/dn/e_061_04_0843.pdf)|full_text|confirmed|
|C-008|[Sigrist, M. & Ueda, K. Phenomenological theory of unconventional superconductivity. Rev. Mod. Phys. 63, 239-311 (1991).](https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.63.239)|abstract|confirmed|
|C-009|[Damascelli, A., Hussain, Z. & Shen, Z.-X. Angle-resolved photoemission studies of the cuprate superconductors. Rev. Mod. Phys. 75, 473-541 (2003).](https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.75.473)|abstract|confirmed|
|C-010|[Fischer, Ø., Kugler, M., Maggio-Aprile, I., Berthod, C. & Renner, C. Scanning tunneling spectroscopy of high-temperature superconductors. Rev. Mod. Phys. 79, 353-419 (2007).](https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.79.353)|abstract|confirmed|
|C-011|[Pan, S. H., Hudson, E. W. & Davis, J. C. Vacuum tunneling of superconducting quasiparticles from atomically sharp scanning tunneling microscope tips. Appl. Phys. Lett. 73, 2992-2994 (1998).](https://api.openalex.org/works/https://doi.org/10.1063/1.122654)|abstract|confirmed|
|C-012|[Šmakov, J., Martin, I. & Balatsky, A. V. Josephson scanning tunneling microscopy. Phys. Rev. B 64, 212506 (2001).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.64.212506)|abstract|confirmed|
|C-013|[Naaman, O., Teizer, W. & Dynes, R. C. Fluctuation dominated Josephson tunneling with a scanning tunneling microscope. Phys. Rev. Lett. 87, 097004 (2001).](https://arxiv.org/abs/cond-mat/0103229v1)|full_text|confirmed|
|C-014|[Graham, M. & Morr, D. K. Imaging the spatial form of a superconducting order parameter via Josephson scanning tunneling spectroscopy. Phys. Rev. B 96, 184501 (2017).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.96.184501)|abstract|confirmed|
|C-015|[Choubey, P. & Hirschfeld, P. J. Theory of Josephson scanning microscopy with s-wave tip on unconventional superconducting surface: Application to Bi2Sr2CaCu2O8+δ. Phys. Rev. B 110, 184519 (2024).](https://arxiv.org/abs/2406.09878v1)|full_text|confirmed|
|C-016|[Hamidian, M. H. et al. Detection of a Cooper-pair density wave in Bi2Sr2CaCu2O8+x. Nature 532, 343-347 (2016).](https://www.nature.com/articles/nature17411)|abstract|confirmed|
|C-017|[Liu, X., Chong, Y. X., Sharma, R. & Davis, J. C. S. Discovery of a Cooper-pair density wave state in a transition-metal dichalcogenide. Science 372, 1447–1452 (2021).](https://api.openalex.org/works/https://doi.org/10.1126/science.abd4607)|abstract|confirmed|
|C-018|[Kimura, H., Barber, R. P., Jr., Ono, S., Ando, Y. & Dynes, R. C. Scanning Josephson tunneling microscopy of single-crystal Bi2Sr2CaCu2O8+δ with a conventional superconducting tip. Phys. Rev. Lett. 101, 037002 (2008).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevLett.101.037002)|abstract|confirmed|
|C-019|[Randeria, M. T., Feldman, B. E., Drozdov, I. K. & Yazdani, A. Scanning Josephson spectroscopy on the atomic scale. Phys. Rev. B 93, 161115(R) (2016).](https://arxiv.org/abs/1603.04370v1)|full_text|confirmed|
|C-020|[Cho, D., Bastiaans, K. M., Chatzopoulos, D., Gu, G. D. & Allan, M. P. A strongly inhomogeneous superfluid in an iron-based superconductor. Nature 571, 541-545 (2019).](https://www.nature.com/articles/s41586-019-1408-8)|abstract|confirmed|
|C-021|[Sharma, N., Toole, M., McKenzie, J., Ran, S. & Liu, X. Atomic-scale frustrated Josephson coupling and multicondensate visualization in FeSe. Nat. Mater. 24, 1709-1715 (2025).](https://www.nature.com/articles/s41563-025-02290-y.pdf)|full_text|confirmed|
|C-022|[Wang, Q.-Y. et al. Interface-induced high-temperature superconductivity in single unit-cell FeSe films on SrTiO3. Chin. Phys. Lett. 29, 037402 (2012).](https://api.openalex.org/works/https://doi.org/10.1088/0256-307X/29/3/037402)|abstract|confirmed|
|C-023|[Liu, D. et al. Electronic origin of high-temperature superconductivity in singlelayer FeSe superconductor. Nat. Commun. 3, 931 (2012).](https://www.nature.com/articles/ncomms1946)|abstract|confirmed|
|C-024|[He, S. et al. Phase diagram and electronic indication of high-temperature superconductivity at 65 K in single-layer FeSe films. Nat. Mater. 12, 605-610 (2013).](https://www.nature.com/articles/nmat3648)|abstract|confirmed|
|C-025|[Tan, S. et al. Interface-induced superconductivity and strain-dependent spin density waves in FeSe/SrTiO3 thin films. Nat. Mater. 12, 634-640 (2013).](https://www.nature.com/articles/nmat3654)|abstract|confirmed|
|C-026|[Lee, J. J. et al. Interfacial mode coupling as the origin of the enhancement of Tc in FeSe films on SrTiO3. Nature 515, 245-248 (2014).](https://www.nature.com/articles/nature13894)|abstract|confirmed|
|C-027|[Fan, Q. et al. Plain s-wave superconductivity in single-layer FeSe on SrTiO3 probed by scanning tunnelling microscopy. Nat. Phys. 11, 946-952 (2015).](https://www.nature.com/articles/nphys3450.pdf)|full_text|confirmed|
|C-028|[Lu, X. F. et al. Coexistence of superconductivity and antiferromagnetism in (Li0.8Fe0.2)OHFeSe. Nat. Mater. 14, 325-329 (2015).](https://www.nature.com/articles/nmat4155)|abstract|confirmed|
|C-029|[Shiogai, J., Ito, Y., Mitsuhashi, T., Nojima, T. & Tsukazaki, A. Electric-fieldinduced superconductivity in electrochemically etched ultrathin FeSe films on SrTiO3 and MgO. Nat. Phys. 12, 42-46 (2015).](https://www.nature.com/articles/nphys3530)|abstract|confirmed|
|C-030|[Zhang, Y. et al. Superconducting gap anisotropy in monolayer FeSe thin film. Phys. Rev. Lett. 117, 117001 (2016).](https://arxiv.org/abs/1512.06322v1)|full_text|confirmed|
|C-031|[Du, Z. et al. Sign reversal of the order parameter in (Li1−xFex)OHFe1−yZnySe. Nat. Phys. 14, 134-139 (2018).](https://www.nature.com/articles/nphys4299)|abstract|corrected|
|C-032|[Huang, D. & Hoffman, J. E. Monolayer FeSe on SrTiO3. Annu. Rev. Condens. Matter Phys. 8, 311-336 (2017).](https://api.openalex.org/works/https://doi.org/10.1146/annurev-conmatphys-031016-025242)|abstract|confirmed|
|C-033|[Hirschfeld, P. J., Korshunov, M. M. & Mazin, I. I. Gap symmetry and structure of Fe-based superconductors. Rep. Prog. Phys. 74, 124508 (2011).](https://api.openalex.org/works/https://doi.org/10.1088/0034-4885/74/12/124508)|abstract|confirmed|
|C-034|[Chubukov, A. Pairing Mechanism in Fe-Based Superconductors. Annu. Rev. Condens. Matter Phys. 3, 57-92 (2012).](https://api.openalex.org/works/https://doi.org/10.1146/annurev-conmatphys-020911-125055)|abstract|confirmed|
|C-035|[Si, Q., Yu, R. & Abrahams, E. High-temperature superconductivity in iron pnictides and chalcogenides. Nat. Rev. Mater. 1, 16017 (2016).](https://arxiv.org/abs/1604.03566)|abstract|confirmed|
|C-036|[Fernandes, R. M. et al. Iron pnictides and chalcogenides: a new paradigm for superconductivity. Nature 601, 35-44 (2022).](https://www.nature.com/articles/s41586-021-04073-2)|abstract|confirmed|
|C-037|[Mazin, I. I. Symmetry analysis of possible superconducting states in KxFeySe2 superconductors. Phys. Rev. B 84, 024529 (2011).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.84.024529)|abstract|confirmed|
|C-038|[Maier, T. A., Graser, S., Hirschfeld, P. J. & Scalapino, D. J. d-wave pairing from spin fluctuations in the KxFe2−ySe2 superconductors. Phys. Rev. B 83, 100515(R) (2011).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.83.100515)|abstract|confirmed|
|C-039|[Wang, F. et al. The electron pairing of KxFe2−ySe2. Europhys. Lett. 93, 57003 (2011).](https://api.openalex.org/works/https://doi.org/10.1209/0295-5075/93/57003)|abstract|confirmed|
|C-040|[Agterberg, D. F., Shishidou, T., O’Halloran, J., Brydon, P. M. R. & Weinert, M. Resilient nodeless d-wave superconductivity in monolayer FeSe. Phys. Rev. Lett. 119, 267001 (2017).](https://arxiv.org/abs/1706.01978v3)|full_text|confirmed|
|C-041|[Ding, C. et al. Parity breaking and sublattice dichotomy in monolayer FeSe superconductor. Phys. Rev. Lett. 136, 066502 (2026).](https://api.openalex.org/works/https://doi.org/10.1103/f3w1-rn6p)|abstract|confirmed|
|C-042|[Ternes, M. et al. Subgap structure in asymmetric superconducting tunnel junctions. Phys. Rev. B 74, 132501 (2006).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.74.132501)|abstract|confirmed|
|C-043|[Ivanchenko, Yu. M. & Zil’berman, L. A. The Josephson effect in small tunnel contacts. Sov. Phys. JETP 28, 1272–1276 (1969).](https://jetp.ras.ru/cgi-bin/dn/e_028_06_1272.pdf)|full_text|corrected|
|C-044|[Cuevas, J. C., Martín-Rodero, A. & Levy Yeyati, A. Hamiltonian approach to the transport properties of superconducting quantum point contacts. Phys. Rev. B 54, 7366-7379 (1996).](https://arxiv.org/abs/cond-mat/9605023v1)|full_text|confirmed|
|C-045|[Huang, D. et al. Dumbbell defects in FeSe films: a scanning tunneling microscopy and first-principles investigation. Nano Lett. 16, 4224-4229 (2016).](https://api.openalex.org/works/https://doi.org/10.1021/acs.nanolett.6b01163)|abstract|confirmed|
|C-046|[Fang, C., Wu, Y.-L., Thomale, R., Bernevig, B. A. & Hu, J. Robustness of swave pairing in electron-overdoped A1−yFe2−xSe2(A=K,Cs). Phys. Rev. X 1, 011009 (2011).](https://journals.aps.org/prx/pdf/10.1103/PhysRevX.1.011009)|full_text|confirmed|
|C-047|[Saito, T., Onari, S. & Kontani, H. Emergence of fully gapped s++-wave and nodal d-wave states mediated by orbital and spin fluctuations in a ten-orbital model of KFe2Se2. Phys. Rev. B 83, 140512(R) (2011).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.83.140512)|abstract|confirmed|
|C-048|[Yu, R., Goswami, P., Si, Q., Nikolic, P. & Zhu, J.-X. Superconductivity at the border of electron localization and itinerancy. Nat. Commun. 4, 2783 (2013).](https://www.nature.com/articles/ncomms3783)|abstract|confirmed|
|C-049|[Chen, X., Maiti, S., Linscheid, A. & Hirschfeld, P. J. Electron pairing in the presence of incipient bands in iron-based superconductors. Phys. Rev. B 92, 224514 (2015).](https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.92.224514)|abstract|confirmed|
|C-050|[Mei, J., Qin, S. & Hu, J. Interband-pairing–boosted supercurrent diode effect in multiband superconductors. arXiv, 2510.15788 (2025).](https://arxiv.org/abs/2510.15788v1)|full_text|confirmed|
|C-051|[Habara, R. & Wakabayashi, K. Nonlinear optical Hall effect of few-layered NbSe2. Phys. Rev. Res. 4, 013219 (2022).](https://journals.aps.org/prresearch/pdf/10.1103/PhysRevResearch.4.013219)|full_text|confirmed|
|C-052|[Kundu, A. K. et al. Charge density waves and the effects of uniaxial strain on the electronic structure of 2H-NbSe2. Commun. Mater. 5, 208 (2024).](https://www.nature.com/articles/s43246-024-00661-7.pdf)|full_text|confirmed|
|C-053|[Soumyanarayanan, A. et al. Quantum phase transition from triangular to stripe charge order in NbSe2. Proc. Natl Acad. Sci. USA 110, 1623-1627 (2013).](https://arxiv.org/abs/1212.4087v1)|full_text|confirmed|

## Appendix C: Limits of this review

The supplied v1 PDF and text were available throughout. I inspected all four figures and read plot values from 300 dpi crops. Reading uncertainties describe graphical resolution. The arXiv listing had no journal DOI or ancillary download and the source endpoint returned the same PDF. Supplementary Figs.1–5, Sections S1–S4 and Tables 1–2 were unavailable. Data on request, processing files and model code could not be checked. A-08, A-09, B-03, D-07 and D-13 remain unevaluable on the supplied evidence.

Phase 7 recovered C-001 and both English JETP articles (C-007 and C-043). The preprint abstract of C-035 provides general background. The scaling test uses C-013 Eq.2 and C-043 Eq.9. For C-013, C-015, C-019, C-030, C-040 and C-044, the publisher PDF was inaccessible. C-053 also failed through PNAS and the attempted PMC route. The open-copy index returned matching deposits. I read cond-mat/0103229v1, 2406.09878v1, 1603.04370v1, 1512.06322v1, 1706.01978v3, cond-mat/9605023v1 and 1212.4087v1 respectively. C-050 was read in its cited preprint version. C-017 was checked through a publisher summary indexed by OpenAlex. Abstract checks establish only the specific context recorded for each work. The [reference ledger](01_checklist_and_references.md) records these distinctions.

Phases 0–6 ran in one context. Phase 7 ran independently in a fresh context. A qualified human check remains pending.
