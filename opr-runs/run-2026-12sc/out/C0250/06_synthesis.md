# Review of "Unified Transport and Susceptibility Analysis of a Thin BSCCO Film: From Local Pairing to Global Phase Coherence"

| | |
|---|---|
| Paper | arXiv:2609.19303v2 (main text and supplement) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the resistance and two-coil screening of one 30-nm sputtered Bi-2212 film, fits the resistance with a Gaussian spread of local Tc and, separately, with an Ambegaokar-Halperin (AH) form, and fits the screening with a Choy-Stoneham model to which it adds the transport-derived superconducting fraction Cs(T) and a connectivity step J(T). The data hold: a broad resistive transition, and diamagnetic screening that starts near 71 K, well below the resistive midpoint of 84 K. The claimed link between the two does not. With the paper's own parameters, Cs(T) equals 1 to within 2% wherever J(T) is non-negligible, so removing it changes the fitted susceptibility by about 0.005%. AH quantities do not enter the magnetic model. The quoted Arrhenius energy, offered as a check on phase dynamics, is about five times smaller than the slope of the plotted resistance.

**In plain language.** The authors measured how a thin superconducting film loses resistance and starts to push out magnetic fields as it cools. These happen at different temperatures, and the data show that. The paper says one model ties the two measurements together, but the quantity that is supposed to tie them has no effect on the result. One of the supporting numbers also does not match the paper's own graph.

## 2. What the paper establishes

- The film shows a broad resistive transition and a broad screening transition that starts near 71 K (D-01, A-01). The NbTiN reference shows the coils detect a sharp transition (A-02).
- A cumulative Gaussian with Tc0 ≈ 84.4 K and σ ≈ 4.6 K follows R(T) on a linear scale (B-01, B-03, B-05, B-07), and the doping arithmetic built on it is correct under the assumed dome (B-08, B-09, B-10).
- An AH form also follows R(T), including its low-resistance tail; its fit arithmetic is correct (C-01, C-03, C-06).
- The low-temperature susceptibility is well described empirically by a T³ law, and the paper rightly does not read a gap symmetry into it (D-06, D-07).
- The width falls within the range of the tabulated literature values (E-08), and the model is built as described (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The model does not link transport to susceptibility (E-02, E-03)

The paper states that putting the transport-derived fraction into the susceptibility model "quantitatively relates the resistive and magnetic transitions". Cs(T) from Eq. 5 with Tc0 = 84.44 K and σ = 4.62 K is 0.998 at 71 K and 0.979 at 75 K, where J(T) is already only 0.093 and 0.012. Below 71 K, Cs is 1 to better than 0.2%. Evaluating Eqs. 8-10 with and without Cs gives a largest difference of 3×10⁻¹⁰ on a signal of 6.1×10⁻⁶. The fitted curve is J(T), with free midpoint and width, times (1 − T/Tc0), times a free amplitude. From transport only Tc0 enters, through the assumed λ(T). The AH parameters appear nowhere in Eqs. 7-10, and J(T) is not derived from EJ(T). The same is true for the reference films (effect of Cs at most 0.4%).

To resolve it: a model in which transport-derived quantities fix where the screening turns on, tested by fitting both data sets together.

### 3.2 Major

#### I-2: The activation-energy check does not follow from the data (C-04, C-05)

The paper quotes ΔU = 2.71×10⁻²¹ J from 85-86 K and says it agrees with 2EJ. Points digitized from the vector plots of Fig. 5a and 5b give R ≈ 12.0 Ω at 85 K and 13.9 Ω at 86 K, hence ΔU ≈ 1.5×10⁻²⁰ J. The paper's own AH curve gives 1.7×10⁻²⁰ J. A wider fit interval does not rescue it: every window centred on 85.5 K, up to 30 K wide, gives at least 1.4×10⁻²⁰ J, and values near the quoted one occur only at about 89–93 K, where R levels off. Also, for a temperature-dependent barrier the model's Arrhenius slope is 2EJ(0) I1(x)/I0(x), not 2EJ(T). The data and the AH curve agree with each other, as a fit should; that is not an independent check.

To resolve it: show the fitted line and interval, recompute, and drop or replace the comparison.

#### I-3: The superconducting fraction is assumed, not measured (B-04)

Cs = 1 − R/Rn holds only if normal and superconducting regions add in series. The paper's own percolation statement implies that resistance vanishes before every region is superconducting; effective-medium theory for a two-dimensional network with a spread of Tc [C-001] puts that point at a superconducting weight of one half. Under that model R/Rn = 1 − 2Cs above percolation, and the fraction is about half the plotted one.

To resolve it: invert R(T) with a stated network or effective-medium model, or measure the fraction directly.

#### I-4: Fit temperatures are presented as physical regimes and mechanisms (C-02, D-02, E-04, E-05, E-06)

- TcAH = 92 K is a parameter of an assumed single-junction form, with no uncertainty; the fit has a kink there that the data do not (C-02).
- TJ = 65.3 K is the midpoint of a free step. The data fix the screening onset near 71 K; a coherent film whose screening length shrinks on cooling would also give gradual growth below it (D-02). Two-coil work on a film network finds shielding appears with zero resistance [C-002].
- The Gaussian and AH forms each account for the whole resistive width by themselves. No combined fit or discriminating measurement apportions it (E-06).
- So two temperature scales are measured, resistive and screening; four regimes and a local-region route to coherence are an interpretation (E-04, E-05).

To resolve it: calibrated superfluid stiffness, I-V and field dependence, and a local probe.

#### I-5: The reference films do not validate the framework (E-07)

Below the steep part of each transition the model departs from the data: in Fig. S1c it runs off the plot while the NbTiN signal flattens towards −1.6×10⁻⁶; in Fig. S2c it reaches about −1.0×10⁻⁶ at 11 K against −0.75×10⁻⁶ measured. Cs again plays no role. The paper allows that the model captures only the transition region (Sec. IV C), but there the free step J alone produces the curve.

To resolve it: a model that fits the whole measured range and is shown to fail with wrong inputs.

## 4. Minor and cosmetic points

- B-02: ±0.01 K on Tc0 and σ are fit errors only.
- B-06: the dR/dT inset in Fig. 3a falls to about −1 Ω/K at 95 K, where the data give about +0.2 Ω/K.
- D-03: agreement of the derivative peak with TJ is circular.
- D-04, D-05: the cited λ0 sources are on crystals (BSCCO) [C-005, C-006]; with χ in arbitrary units the fit cannot fix x0 or a = 13.5 nm at all (the NbTiN and NbN lengths share this).
- Fit quality: the Gaussian form is 4 to 20 times below the data at 65-70 K (B-01).
- Table I's ΔT column is 2.56σ, not measured widths; the measured width of the present film is about 12.3 K.
- Ref. [9], a calculation on boron-nitrogen clathrates, is cited for the anisotropy of cuprate films [C-007].
- Refs [8] and [18] are one article; supplement refs [1]/[3] and [2]/[4] are duplicates.
- Appendix A points to "Inset of Fig. 6" for the simulated derivative; Fig. 9 is meant.
- No XRD, thickness measurement, drive level, frequency or data statement.

## 6. References

[22] (read as preprint) supports the inhomogeneity picture, and supplies the effective-medium relation the paper does not use. [27] (preprint) supports the NbN description and λ0 ≈ 400 nm for NbN. [23] was read only as an abstract, which confirms a single-junction thermal-fluctuation calculation; the formula itself was not read. [42] was read only as an abstract; it shows the original model already obtains its superconducting fraction from a resistance distribution. [46] and [47] do not support a λ0 for thin disordered BSCCO films; [9] does not support the anisotropy statement. [43] and [53] could not be read.

## 7. Methods

Sound: four-probe transport, a two-coil measurement with a clear linear normal-state background, a reference film, and a stated caution on the T³ law and on the screening length. Gaps: two alternative resistive models with no discrimination; Cs tied to R by assumption; an activation analysis that does not match the data; uncalibrated susceptibility; a sphere shielding factor applied to a thin film; no structural characterization or common thermometry statement.

## 8. What would settle the open questions

1. **(Critical)** Fit transport and susceptibility jointly with connectivity fixed by transport quantities, and show the fit with and without each input.
2. Recompute the Arrhenius energy and show the fitted line.
3. Calibrate the coils; report λ⁻²(T) and M″ on the same thermometer as R(T).
4. Invert R(T) with a network or effective-medium model.
5. Measure I-V curves and field dependence to separate phase slips from a Tc spread.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-02: transport fraction in the model relates the two transitions | contradicted |
| E-03: common framework | not established |
| E-04: four temperature regimes | established in part |
| E-05: progressive route from local regions to coherence | established in part |
| E-06: combined inhomogeneity and phase dynamics | established in part |
| B-04: growth of the superconducting fraction | established in part |
| C-02: 92 K as local-pairing scale | established in part |
| D-02: connectivity develops well below Tc0 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 30-nm BSCCO film | 1 | Supported | none | Medium |
| A-02 | Setup check on NbTiN | 1 | Supported | none | Medium |
| B-01 | Gaussian fit quality | 1 | Supported | none | Medium |
| B-02 | Gaussian parameters | 1 | Partially Supported | Minor | High |
| B-03 | Distribution within the model | 1 | Supported | none | High |
| B-04 | Superconducting fraction from resistance | 2 | Partially Supported | Major | High |
| B-05 | 10-90 width against data | 1 | Supported | none | High |
| B-06 | Shape of dR/dT | 1 | Partially Supported | Minor | High |
| B-07 | Internal consistency | 1 | Supported | none | Medium |
| B-08 | Doping values from the dome | 1 | Supported | none | Medium |
| B-09 | Doping-equivalent width | 1 | Supported | none | High |
| B-10 | Disorder length estimate | 2 | Supported | none | Low |
| C-01 | AH fit | 1 | Supported | none | High |
| C-02 | Meaning of the AH Tc | 2 | Partially Supported | Major | Medium |
| C-03 | Coupling energy values | 1 | Supported | none | High |
| C-04 | Arrhenius energy | 1 | Contradicted | Major | High |
| C-05 | Arrhenius against 2EJ | 2 | Contradicted | Major | High |
| C-06 | Resistance floor | 1 | Supported | none | High |
| D-01 | Broad diamagnetic transition | 1 | Supported | none | High |
| D-02 | Connectivity midpoint | 2 | Partially Supported | Major | Medium |
| D-03 | Derivative peak and TJ | 1 | Unsupported | Minor | High |
| D-04 | Imported λ0 | 1 | Unsupported | Minor | Medium |
| D-05 | Screening length a | 2 | Unsupported | Minor | High |
| D-06 | Empirical T³ form | 1 | Supported | none | High |
| D-07 | Saturation at low T | 1 | Supported | none | High |
| E-01 | Model as built | 1 | Supported | none | High |
| E-02 | Does the transport fraction link the data? | 2 | Contradicted | Critical | High |
| E-03 | Common framework | 2 | Unsupported | Critical | High |
| E-04 | Four temperature regimes | 2 | Partially Supported | Major | Medium |
| E-05 | Progressive route to coherence | 2 | Partially Supported | Major | Medium |
| E-06 | Two mechanisms combined | 2 | Partially Supported | Major | High |
| E-07 | Reference films | 2 | Unsupported | Major | High |
| E-08 | Width against literature | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bucheli et al., New J. Phys. 15, 023014 (2013) | full_text | confirmed |
| C-002 | Kumar et al., Appl. Phys. Lett. 103, 262601 (2013) | full_text | confirmed |
| C-003 | Choy and Stoneham, J. Phys.: Condens. Matter 2, 939 (1990) | abstract | confirmed |
| C-004 | Ambegaokar and Halperin, Phys. Rev. Lett. 22, 1364 (1969) | abstract | confirmed |
| C-005 | Ma et al., Phys. Rev. Lett. 71, 781 (1993) | abstract | confirmed |
| C-006 | Waldmann et al., Phys. Rev. B 53, 11825 (1996) | abstract | confirmed |
| C-007 | Han et al., Phys. Rev. B 111, 094520 (2025) | abstract | confirmed |
| C-008 | Presland et al., Physica C 176, 95 (1991) | metadata | unverified |
| C-009 | Lee et al., Appl. Phys. A 130, 504 (2024) | metadata | unverified |

## Appendix C: Limits of this review

- [43] and [53] were not opened; [42], [23], [46], [47] and [9] only as abstracts; [22] and [27] as preprints.
- Refs [1], [44] (value of δp0), [15]-[19] and [48]-[52] (Table I values) were not checked against their content.
- Raw data were not available. Resistance values are digitized from the vector plot of Fig. 5a, after removing a zero offset of about 0.3 Ω in the first reading; a second calibration against the plotted AH curve reproduces that curve to about 0.02 Ω. Panel (b), read independently, gives an 85-86 K slope within about 10% of panel (a).
- The coil geometry and calibration are not given, so the absolute screening strength could not be estimated from first principles.
