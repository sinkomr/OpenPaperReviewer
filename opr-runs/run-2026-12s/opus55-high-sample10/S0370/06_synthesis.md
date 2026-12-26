# Review of "Disorder-driven competing magnetic interactions and glassy magnetic behavior in quaternary Heusler alloy FeRuMnGe"

| | |
|---|---|
| Paper | arXiv:2609.02506v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that arc-melted FeRuMnGe has B2-type Fe–Ru/Mn–Ge antisite disorder. It orders ferromagnetically near 161 K, and below ≈ 72 K it enters a cluster-glass state that coexists with long-range order. DFT on 16-atom supercells is used to argue that disorder creates the competing exchange behind this. A comparison with FeRuMnSi and FeRuMnGa is used to argue that disorder drives the series from antiferro- to ferromagnetism. Several parts hold: single-phase Y-type structure, Fe–Ru mixing, a ferromagnetic transition near 161 K, glass-like non-Arrhenius slow dynamics near 73 K, and the half-metal-to-metal change in the calculations. The interpretive headline claims do not hold as written. The quantitative ac-dynamics parameters that carry the cluster-glass and "strong interaction" claims are mis-derived. The Vogel–Fulcher numbers are the slope and intercept of a fit on the wrong abscissa, with T0 above every Tf. The power-law τ0 corresponds to a Tg other than the one stated. The series-wide claim that disorder drives AFM to FM rests on no measured disorder for any compound and no calculation for the Si or Ga compounds, and, under the paper's own B2 model, the cited neutron study of FeRuMnGa is at odds with the stated disorder ranking. The single most important reason is that disorder is never quantified or varied, so its causal role is asserted rather than shown.

**In plain language.** The authors made a magnetic alloy whose atoms are partly mixed up on the crystal lattice. They report that it becomes a magnet at about −112 °C and that some of its magnetic moments freeze into a disordered "glass" at lower temperatures. The measurements do show a magnetic transition and slow magnetic dynamics. But the numbers used to classify the glass come from a fitting error. The claim that atomic mixing is what makes this alloy differ from its sister compounds is not tested, because the amount of mixing was never measured.

## 2. What the paper establishes

- **Structure.** The PXRD pattern is single-phase Y-type (F-43m) with a = 5.898(5) Å, and the lattice parameter recomputes from the (220) position (A-01, A-02). (111) is absent while (200) is present (A-03), which, by the paper's structure-factor expressions, shows Fe–Ru mixing. The composition is near-stoichiometric within large EDX errors (A-06).
- **Ordered-state calculations.** Y-I is the lowest-energy ordered variant, and its relaxed lattice parameter agrees with experiment within 0.3% (A-07). The ordered compound is nearly half-metallic with 2.96 µB/f.u., in line with the Slater–Pauling value of 3 µB for 27 valence electrons (B-01, F-02). In each disordered supercell computed, the spin-down gap fills, so the calculated half-metal-to-metal change with disorder is shown (B-02, B-03). The calculated Jij oscillate in sign and decay with distance, as expected for conduction-electron-mediated exchange (B-07).
- **dc magnetism.** χ(T) shows a ferromagnetic-like transition with dM/dT minima at 160–165 K (C-05), Curie–Weiss parameters µeff ≈ 5.45 µB/f.u. and θP ≈ 203 K that recompute from the plot (C-06), a ZFC–FC split below ≈ 72 K that is suppressed at 1 T (C-01, C-02), non-linear virgin isotherms above TC and positive Arrott slopes (C-10). The magnetization exceeds that of the Ga and Si compounds (F-04), and the coercivity is ≈ 400–500 Oe (F-05).
- **ac dynamics.** The χ″ peak shifts up and weakens with frequency (D-01). The Mydosh parameter recomputes to 0.0065 (D-03), and the Arrhenius law fails with unphysical parameters, as stated (D-07). Taken together, these show cooperative, glass-like slow dynamics near 73–74 K within the ferromagnetic state.
- **Heat capacity.** No anomaly is visible at Tf (C-09), and the Debye description is reasonable (Cp(300 K) ≈ 104 J mol⁻¹ K⁻¹ against 3nR ≈ 100).
- **Series context.** The FeRuMnGa values in Table I agree with ref. [12], whose glassy, disordered ground state the paper reports correctly (G-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Disorder is not shown to drive the change from FeRuMnSi to FeRuMnGe (G-09, G-02, G-05)

The abstract states that "disorder drives the system from an AFM-dominated state in FeRuMnSi to an FM-dominated state in FeRuMnGe" (G-09). The paper gives no measure of disorder for any of the three compounds. For FeRuMnGe it says itself that "the exact disorder fraction cannot be determined solely from conventional XRD" (p. 4). The ranking Si < Ga < Ge in disorder (p. 11, G-02) is asserted. The cited neutron study of FeRuMnGa [C-001] found mixing on all four sites, with Mn on three, and rejected the B2 model that the same XRD signature had suggested. Its occupancies give a mean site entropy of ≈ 0.84 kB, above the ln 2 ≈ 0.69 kB of complete B2 mixing (calculation). So FeRuMnGa is more disordered than FeRuMnGe could be under the paper's own B2 model. That conflicts with the ranking only if FeRuMnGe's disorder is pure B2, which its XRD cannot show (I-8), so the ranking is unsupported rather than contradicted. No calculations are reported for FeRuMnSi or FeRuMnGa, and no experiment resolves Fe–Fe exchange. Ref. [12] attributes the Ga glass to frustrated Mn–Mn RKKY exchange, not to Fe–Fe (G-05) [C-001]. Within FeRuMnGe, the ordered cell is already FM-dominated and the disordered cell is not shown to be more ferromagnetic overall (B-04, B-06). The compounds also differ in other ways. Si and Ge are isoelectronic, but their lattice parameters (5.76 and 5.89 Å, Table I) differ by 2%, and the calculated exchange changes sign with distance (B-07). Preparation also differs, as the paper notes (p. 11).
*What would resolve it:* site occupancies for each compound by one element-sensitive technique (neutron or anomalous XRD), a disorder series of one composition (different anneals or quench rates), and Jij for the Si and Ga compounds computed by the same method.

### 3.2 Major

#### I-2: The Vogel–Fulcher parameters, and everything derived from them, come from a fit on the wrong abscissa (D-08, D-09, D-10)

Fig. 5(d) is labelled 1/log(ν0/ν), but its abscissa values (3.93–5.77) equal log10(ν0/ν) with ν0 ≈ 5.8 × 10⁷ Hz: adding log10 ν to each gives 7.76–7.77 for all six points (calculation). A straight line of Tf against these values has slope −0.491 ± 0.048 K and intercept 75.30 K, which are the reported Ea/kB = 0.49 K and T0 = 75 K. T0 = 75 K is above every Tf (72.55–73.42 K), which makes Tf − T0 negative in Eq. (10) (D-08). Fitting Eq. (11) as written gives T0 ≈ 70.0–70.6 K and Ea/kB ≈ 26–41 K for ν0 = 5.8 × 10⁷–10⁹ Hz. The ratio T0 ≈ 150 Ea/kB, the basis of "strong inter-cluster interactions", then becomes ≈ 1.7–2.7 (D-09). The Tholence value ≃ 0.002 cannot be obtained from the paper's own T0 and Tf, which give −0.033. A corrected fit gives ≈ 0.03–0.04, and the cluster glasses in the cited ref. [34] have ≈ 0.06–0.08 (D-10) [C-005]. Topping & Blundell give the VF form with T0 an interaction temperature [C-003]. The Table I comparison of Ea and T0 across the series inherits the error (G-07, G-08, Minor), and the tabulated FeRuMnSi values also have T0 > Tf.
*What would resolve it:* refitting Tf against 1/ln(ν0/ν) and reporting Ea/kB and T0 with uncertainties.

#### I-3: The power-law τ0 and zν′ correspond to a different Tg, and τ0 is not determined by the data (D-05, D-06)

With the stated Tg = 71.7 K, the Fig. 5(d) Tf values give zν′ ≈ 5.7 ± 0.3 and τ0 ≈ 10⁻¹⁴ s (calculation). The reported zν′ = 2.17 and τ0 ≈ 10⁻⁹ s, and the plotted abscissa of Fig. 5(c), are reproduced only with Tg ≈ 72.4 K, 0.15 K below the lowest Tf. Over Tg = 71.7–72.45 K, τ0 spans 10⁻¹⁴ to 10⁻⁸ s (D-05). Ref. [52] fixes Tg independently for exactly this reason: few points and a small Tf shift [C-004]. Since τ0 values typical of single spins (10⁻¹²–10⁻¹⁴ s [C-004]) fit as well as 10⁻⁹ s, τ0 cannot identify interacting clusters (D-06). The paper also writes τ = 2π/ν, while the plot uses τ = 1/(2πν).
*What would resolve it:* a power-law fit with Tg free, reporting the joint uncertainties of Tg, zν′ and τ0, and Tf(ν) over a wider frequency range.

#### I-4: The cluster glass, and its coexistence with long-range order, are inferred without glass-specific tests or an order-sensitive probe (D-11, D-12, E-03, G-10, G-11, C-08)

Setting aside the mis-derived numbers (I-2, I-3), what remains is a weakly frequency-dependent χ″ peak with S ≈ 0.006, near canonical values (D-04). χ′ shows a step rather than a cusp, and a ≈ 72 K feature persists at 1 T (C-03). No memory, rejuvenation, aging or Tf(Hdc) test is reported, unlike the cited cluster-glass work [C-005]. Re-entrant glass states below a ferromagnetic transition have been suggested not to be true spin glasses [C-003]. Domain-wall pinning or a spin reorientation in the FM state is not excluded (D-11). The relaxation was measured only at 10 and 40 K, below Tf in the FM state, with no control above Tf. It is consistent with ordinary magnetic viscosity (E-03). Long-range order is inferred from dc data alone. The SI says the absence of a λ feature means the transition "is not associated with long-range magnetic ordering", contradicting the main text (C-08). The absence of a Cp anomaly at Tf therefore does not discriminate, because none is seen at TC either (G-11). The headline statements (D-12, G-10, G-11) survive only as "glass-like slow dynamics below ≈ 73 K within a ferromagnetically ordered state".
*What would resolve it:* memory and aging protocols and Tf(H) below 72 K; relaxation between Tf and TC; neutron diffraction through 161 K and 72 K; magnetic Cp after a lattice subtraction.

#### I-6: The magnetization scale differs by more than an order of magnitude between figures (F-03)

Fig. 7(b) shows M(5 T, 2 K) ≈ 0.61 emu/g, which is 0.031 µB/f.u. (1 µB/f.u. = 19.63 emu/g; calculation). The text and abstract give 1.64 µB/f.u. (≈ 32 emu/g). Fig. 4 (emu mol⁻¹ Oe⁻¹) gives 1.61 µB/f.u. at 0.1 T and 1.79 µB/f.u. at 1 T, both at 2 K. That is more at 1 T than the value stated at 5 T, although M is said not to saturate. Fig. 6 gives 0.5–0.63 µB/f.u. in 10 Oe. On the Fig. 4 data, the 2 K magnetization is ≈ 1.6–1.8 µB/f.u., which supports the comparison with the Ga and Si compounds (F-04). The Fig. 7 scale, the Arrott plot and the 5 T value are not supported as given.
*What would resolve it:* sample masses and normalization for each figure; M(H) in µB/f.u. consistent with Fig. 4.

#### I-7: Experiment does not show the disorder-induced increase in moment that the calculations predict (F-06, F-08, F-09)

The calculations give 2.96 µB/f.u. ordered and 5.77 µB/f.u. for 50% disorder. The measurement (≈ 1.6–1.8 µB/f.u.) is below both, and closest to the ordered value. The paper still calls it "consistent with experimental observations" (F-06) and "close agreement" (F-08). Ferromagnetic character does not single out the 50% configuration, since the ordered cell is FM too. No total energy of any disordered cell is reported to support "the theoretically stabilized 50% disordered state" (F-09). The attribution of the deficit to glassiness is untested (F-07, Minor).
*What would resolve it:* measured saturation moments for samples of known, different disorder; energies and moments for several disordered configurations, including antiparallel or excess-Mn ones.

#### I-8: X-ray diffraction alone does not establish B2 disorder with Mn–Ge mixing (A-04)

The absent (111) reflection shows Fe–Ru mixing. With Cu-Kα, the Mn–Ge contrast is weak: in my estimate, Mn–Ge mixing alone lowers I111/I200 only from ≈ 4.0 to ≈ 3.5, while Fe–Ru mixing alone lowers it to ≈ 0.5 (calculation, f ≈ Z). No occupancies or agreement factors are given. The paper itself says the disorder fraction cannot be fixed from XRD (A-05, Minor). Ref. [5] notes that same-period constituents make XRD structure determination ambiguous [C-006]. In FeRuMnGa, the same XRD signature turned out to be non-B2 disorder by neutron diffraction [C-001].
*What would resolve it:* Rietveld refinement with occupancies, plus neutron diffraction or anomalous XRD.

#### I-9: The calculations do not show that disorder creates the competing exchange, and the disordered cell is not well defined (B-09, B-10, G-12, G-13)

By the paper's own account, the ordered cell already has competing FM and AFM couplings, with Jij from ≈ −41 to +54 meV at the nearest distance (B-04). So disorder modifies the competition but is not shown to create it (B-09, G-13). The disordered couplings are mostly smaller than the ordered ones; only one Fe–Fe pair grows (B-05, Minor). The disordered configuration is described three ways: "50% Fe–Ru and Mn–Ge" in the main text, Fe–Ru and Fe–Mn swaps in the SI. An Fe–Fe pair at ≈ 2.45 Å, shorter than the 4a–4b separation of a/2 ≈ 2.95 Å, implies Fe on a 4c/4d site (B-10). One 16-atom cell per disorder level is a specific ordered arrangement rather than random disorder, and the usual remedy (SQS or configurational averaging [C-008]) is not used. The calculated Jij are never used to predict a measured quantity such as TC or θP. On this basis, "a direct correlation between antisite disorder, competing exchange interactions, and glassy magnetism in quaternary Heusler alloys" (G-12) amounts to a co-occurrence in one sample of unquantified disorder.
*What would resolve it:* several configurations or SQS per disorder level with their energies; a clear statement of the configuration behind Figs. 2, 3 and 7(a); TC from the Jij for the ordered and disordered cells; measurements on samples of different disorder.

## 4. Minor and cosmetic points

- A-05: the two simulated disorder levels bound the Fe–Ru mixing from below only; the "50%" match is not a determination.
- B-04, B-05, B-06, B-08: FM dominance, "enhanced" exchange, net positive exchange and frustration are read from scatter plots without a net measure (such as J0 = Σ Jij) or a frustration calculation. The Heisenberg convention is not stated (TB2J uses unit-normalized spins [C-007]).
- C-03, C-04, C-07: irreversibility, convex FC curvature and the Curie–Weiss deviation below 225 K are shown, but each is generic to ferromagnets and is attributed to freezing or competing exchange without a test.
- D-02: the χ″ peaks of Fig. 5(b) lie at ≈ 73.4–74.2 K, about 0.9 K above the 72.5 K quoted. How Tf was extracted is not stated.
- D-04: S = 0.006 matches canonical CuMn (0.005) [C-005] as closely as any boundary value.
- E-01 (listed as Major issue I-5 before verification; lowered to Minor in Phase 7): the stated protocol (zero-field cooling, tw = 10⁶ s, then 10 Oe applied) does not match Fig. 6, where M falls, by 11% at 10 K and 74% at 40 K, over 1.45 × 10⁴ s. As a magnetization in 10 Oe, 10–12 emu/g would be ≈ 40 times the demagnetization limit (0.26 emu/g for a sphere at 9.21 g/cm³; calculation). The paper's own description of the measurement as an "isothermal remanent magnetization (IRM) decay" (p. 9) and its decaying Eq. (12) fit a remanence decay, for which these values are plausible, so the protocol sentence needs correcting but no conclusion changes. Ref. [34] uses the ZFC protocol with a growing M(t) [C-005].
- E-02: τr = 1.36 s at 40 K is below the time resolution, and no uncertainties are given for τr, M0 or Mr.
- F-01: SI Table S2 gives the ordered Fe moment as +0.149 µB, parallel to Mn, while Fig. 7(a) and Fig. S4 show it slightly negative. The Fig. 7(a) site moments do not sum to the printed total.
- F-07: the moment deficit is attributed to glassiness without considering unsaturated, canted or ferrimagnetic (excess-Mn) configurations.
- G-03: the radii attributed to ref. [5] are not in its text [C-006].
- G-04: ref. [20] concerns Co2MnGe and was reached as its abstract only, which does not address ordering changes [C-011].
- G-06: f = θP/TC contains TC and so cannot explain its reduction; coercivity is not a frustration measure. Fig. 8(d–f) are schematics captioned as data.
- G-07, G-08: the series comparison of T0 and Ea inherits I-2. A corrected Ea/kB for FeRuMnGe (≈ 26–41 K) is comparable to FeRuMnGa's 40.2 K.
- Presentation: the Fig. 4 caption describes panels (d)–(f) that are absent; Fig. 4(c) is labelled χ rather than χ⁻¹, and its 1 T curve appears offset by ≈ +5; the ac range is 50–85 K in the methods and 60–80 K in the caption; the SI cites "Fig. S1" for a heat-capacity figure that is not present; which of the 3-day and 5-day anneals was measured is not stated.

## 6. References

Six references were read in full text (arXiv versions); two were reached as abstracts and three as records only. Details are in `04_references/` and Appendix B.
- **Ref. [12], FeRuMnGa** [C-001]: supports the Table I values and the glassy description of FeRuMnGa. It does not support the disorder ranking, and its neutron data show that the XRD signature used here did not identify B2 disorder there. Supports in part.
- **Ref. [34], Bag et al.** [C-005]: its cluster-glass Tholence values (≈ 0.06–0.076) do not support "≃ 0.002 is consistent with those reported for cluster-glass systems". It uses the ZFC relaxation protocol with a growing magnetization. Does not support the use made of it.
- **Ref. [45], Topping & Blundell** [C-003]: cited in general terms, correctly; supplies the VF form used to test D-08. Supports.
- **Ref. [52], Malinowski et al.** [C-004]: gives canonical τ0 as 10⁻¹²–10⁻¹⁴ s, not the 10⁻¹⁰–10⁻¹³ s quoted, and fixes Tg independently. Supports in part.
- **Ref. [5], Bainsla & Suresh** [C-006]: the Mn and Ge radii attributed to it were not found. It does support the difficulty of XRD for same-period Heuslers. Does not support the specific use.
- **Ref. [25], TB2J** [C-007]: confirms the method and its spin-normalization convention, which the paper does not state.
- **Read as abstracts only:** ref. [20] [C-011], whose abstract reports an L21 Co2MnGe0.75Ga0.25 alloy but no change in ordering; and the review's own SQS reference [C-008], which supports its use as the standard model of random disorder.
- **Not read beyond the record:** ref. [9] (FeRuMnSi) [C-002], ref. [55] [C-009] and ref. [56] [C-010]. Statements about FeRuMnSi rest on the paper's Table I.

## 7. Methods

Details are in `05_methods.md`.
- **Structure** (Topic 1): phase and lattice parameter sound; disorder type and fraction unquantified, with no element-sensitive probe.
- **DFT disorder** (Topic 2): ordered-state calculations sound and internally consistent with Slater–Pauling. Disorder is modelled by single 16-atom cells, described inconsistently, without energies.
- **Exchange** (Topic 3): established method with physically reasonable Jij. The convention is unstated and no TC is derived.
- **dc magnetometry** (Topic 4): curve shapes are clear, but the magnitudes in Figs. 4, 6 and 7 are mutually inconsistent, and the stated relaxation field history does not match the data (a remanence decay, by the paper's own description).
- **ac analysis** (Topic 5): the Mydosh parameter and Arrhenius rejection are correct. The power-law and VF analyses are not (I-2, I-3).
- **Glass controls** (Topic 6): none of memory, aging, Tf(H), or a null above Tf.
- **Heat capacity** (Topic 7): the figure is missing from the SI, and the main text and SI interpret it oppositely.
- **Series** (Topic 8): no common disorder metric and no Si or Ga calculations.
- **Availability** (Topic 9): no data statement; few uncertainties; sample identity unclear.

## 8. What would settle the open questions

Most decisive first. Items marked ★ are the smallest set that would resolve the Critical finding (I-1).

1. ★ Element-sensitive site-occupancy refinement (neutron powder diffraction, or anomalous XRD at the Mn/Fe/Ge edges) of FeRuMnGe, with the same metric applied to FeRuMnSi and FeRuMnGa. (I-1, I-8)
2. ★ A disorder series of FeRuMnGe (several anneal temperatures or quench rates) with measured occupancies, TC, Tf and moment, so that disorder is varied while composition and lattice are fixed. (I-1, I-7, I-9)
3. ★ Jij for FeRuMnSi and FeRuMnGa, ordered and disordered, by the same method; TC from the Jij for each. (I-1, I-9)
4. Refit of Tf(ν): power law with Tg free and joint uncertainties; VF in the form of Eq. (11) with T0 < Tf; Tf values with uncertainties; a wider frequency range. (I-2, I-3)
5. Memory and rejuvenation, aging with tw, and Tf(Hdc) below 72 K; relaxation between Tf and TC as a null. (I-4)
6. Neutron diffraction through 161 K and 72 K for long-range order and possible spin reorientation; magnetic Cp after a lattice subtraction. (I-4)
7. Sample masses and normalization for Figs. 4, 6 and 7, and the actual field history of Fig. 6. (I-6; E-01)
8. Several disordered configurations or SQS with total energies, and a clear statement of the configuration behind Figs. 2, 3 and 7(a). (I-7, I-9)

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: XRD reveals B2 disorder with Fe–Ru and Mn–Ge intermixing | established in part |
| B-02: disorder destroys half-metallicity | established |
| B-09: disorder modifies exchange, leading to competing FM and AFM couplings | established in part |
| C-05: enhanced magnetic response below ≈ 161 K | established |
| D-12: power law and VF confirm cluster glass with strong inter-cluster interactions | established in part |
| F-03: maximum magnetization ≈ 1.64 µB/f.u. at 5 T | established in part |
| G-09: disorder drives AFM (Si) to FM (Ge) | not established |
| G-10: cluster-glass state coexisting with long-range order | established in part |
| G-11: absent Cp anomaly at Tf, with ac and relaxation, supports a glassy state | established in part |
| G-12: direct correlation between antisite disorder, competing exchange and glassy magnetism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single phase from Rietveld fit | 1 | Supported | — | Medium |
| A-02 | structure type and lattice parameter | 1 | Supported | — | High |
| A-03 | (111) absent, (200) present | 1 | Supported | — | High |
| A-04 | XRD reveals B2 disorder with Fe–Ru and Mn–Ge intermixing | 2 | Partially Supported | Major | Medium |
| A-05 | 50% B2 simulation matches; substantial disorder | 2 | Partially Supported | Minor | Medium |
| A-06 | near-stoichiometric composition | 1 | Supported | — | Medium |
| A-07 | Y-I ground state and lattice parameter | 1 | Supported | — | High |
| B-01 | ordered phase nearly half-metallic | 1 | Supported | — | High |
| B-02 | disorder destroys half-metallicity | 2 | Supported | — | Medium |
| B-03 | gradual half-metal-to-metal transition with disorder | 2 | Supported | — | Medium |
| B-04 | ordered phase has competing couplings, FM dominates | 1 | Partially Supported | Minor | Medium |
| B-05 | exchange magnitude enhanced by disorder | 2 | Partially Supported | Minor | Medium |
| B-06 | total exchange predominantly positive, stronger FM ordering | 2 | Unsupported | Minor | Medium |
| B-07 | oscillatory Jij consistent with RKKY | 1 | Supported | — | Medium |
| B-08 | stronger Mn–Mn competition and frustration in the disordered cell | 2 | Partially Supported | Minor | Medium |
| B-09 | disorder modifies exchange, leading to competing FM and AFM couplings | 2 | Partially Supported | Major | High |
| B-10 | 50% configuration consistent with experiment | 2 | Partially Supported | Major | Medium |
| C-01 | ZFC–FC separation below ≈ 75 K | 1 | Supported | — | High |
| C-02 | bifurcation suppressed at 1 T | 1 | Supported | — | High |
| C-03 | irreversibility indicates the onset of spin freezing | 2 | Partially Supported | Minor | Medium |
| C-04 | convex FC curvature as sign of competing AFM/FM exchange | 2 | Unsupported | Minor | Medium |
| C-05 | enhanced magnetic response below ≈ 161 K | 1 | Supported | — | High |
| C-06 | µeff ≈ 5.45 µB/f.u., θP ≈ 203 K | 1 | Supported | — | Medium |
| C-07 | CW deviation below 225 K shows short-range correlations of competing interactions | 1 | Partially Supported | Minor | Medium |
| C-08 | long-range order evident from dc data at 161 K; no λ anomaly | 2 | Partially Supported | Major | Medium |
| C-09 | no Cp anomaly at Tf, consistent with short-range glassy correlations | 2 | Supported | — | Medium |
| C-10 | correlations above TC; second-order transition by Arrott slope | 1 | Supported | — | Medium |
| D-01 | χ″ peak shifts up with frequency, amplitude falls | 1 | Supported | — | Medium |
| D-02 | peak at ≈ 72.5 K | 1 | Partially Supported | Minor | Medium |
| D-03 | Mydosh S = 0.006 | 1 | Supported | — | High |
| D-04 | S places it at the canonical/cluster boundary | 2 | Partially Supported | Minor | Medium |
| D-05 | zν′ = 2.17 ± 0.84, τ0 ≈ 10⁻⁹ s | 2 | Contradicted | Major | High |
| D-06 | τ0 ≈ 10⁻⁹ s signifies interacting clusters | 2 | Unsupported | Major | High |
| D-07 | Arrhenius fit unphysical | 1 | Supported | — | High |
| D-08 | Vogel–Fulcher Ea/kB = 0.49 K, T0 = 75 K | 2 | Contradicted | Major | High |
| D-09 | T0 ≈ 150 Ea/kB, strong interaction regime | 2 | Unsupported | Major | High |
| D-10 | Tholence value ≈ 0.002, consistent with cluster glasses | 2 | Contradicted | Major | High |
| D-11 | classified as a cluster glass | 2 | Unsupported | Major | Medium |
| D-12 | power law and VF confirm cluster glass with strong inter-cluster interactions | 2 | Partially Supported | Major | High |
| E-01 | protocol of the relaxation measurement | 1 | Contradicted | Minor | High |
| E-02 | β = 0.20 and 0.12, τr = 153 s and 1.36 s | 1 | Partially Supported | Minor | Medium |
| E-03 | non-exponential relaxation supports frustration and glassy behaviour | 2 | Partially Supported | Major | Medium |
| F-01 | Mn robust; Fe from weak antiparallel to strong FM at 50% disorder | 1 | Partially Supported | Minor | High |
| F-02 | calculated moments 2.96 and 5.77 µB/f.u. | 1 | Supported | — | Medium |
| F-03 | maximum magnetization ≈ 1.64 µB/f.u. at 5 T | 1 | Partially Supported | Major | Medium |
| F-04 | higher than the Ga and Si compounds | 1 | Supported | — | Medium |
| F-05 | coercivity ≈ 400 Oe, smaller than Si and Ga | 1 | Supported | — | Medium |
| F-06 | increase driven by Fe magnetism, consistent with experiment | 2 | Contradicted | Major | High |
| F-07 | reduced experimental moment attributed to spin-glass nature | 2 | Unsupported | Minor | Medium |
| F-08 | close agreement between experiment and theory | 2 | Contradicted | Major | High |
| F-09 | FM character indicates the theoretically stabilized 50% disordered state | 2 | Unsupported | Major | High |
| G-01 | Z substitution in FeRuMnZ changes ordering and ground state | 1 | Supported | — | Medium |
| G-02 | ordering ranking Si > Ga > Ge | 2 | Unsupported | Major | High |
| G-03 | Mn (127 pm) and Ge (122 pm) radii explain intermixing | 1 | Unsupported | Minor | Medium |
| G-04 | Ga for Ge increases ordering [20] | 1 | Cannot Evaluate | Minor | Low |
| G-05 | Fe–Fe AFM in Si, glass in Ga, FM in Ge, consistent with theory | 2 | Unsupported | Major | Medium |
| G-06 | Ga most frustrated (f), reduced TC, coercivity trend | 2 | Unsupported | Minor | Medium |
| G-07 | enhanced T0 in Ge means stronger intercluster interactions | 2 | Unsupported | Minor | High |
| G-08 | small activation energies in Si and Ge mean small clusters | 2 | Contradicted | Minor | High |
| G-09 | disorder drives AFM (Si) to FM (Ge) | 2 | Unsupported | Critical | Medium |
| G-10 | cluster-glass state coexisting with long-range order | 2 | Partially Supported | Major | Medium |
| G-11 | absent Cp anomaly at Tf, with ac and relaxation, supports a glassy state | 2 | Partially Supported | Major | Medium |
| G-12 | direct correlation between antisite disorder, competing exchange and glassy magnetism in QHAs | 2 | Partially Supported | Major | Medium |
| G-13 | antisite disorder modifies exchange, giving rise to competing behaviour | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gupta et al., PRB 107, 184408 (2023) [ref. 12] | full text (arXiv v1) | confirmed |
| C-002 | Panda et al., J. Alloys Compd. 1061, 187369 (2026) [ref. 9] | metadata | unverified |
| C-003 | Topping & Blundell, J. Phys.: Condens. Matter 31, 013001 [ref. 45] | full text (arXiv) | confirmed |
| C-004 | Malinowski et al., PRB 84, 024409 (2011) [ref. 52] | full text (arXiv) | confirmed |
| C-005 | Bag, Baral & Nath, PRB 98, 144436 (2018) [ref. 34] | full text (arXiv) | confirmed |
| C-006 | Bainsla & Suresh, Appl. Phys. Rev. 3, 031101 (2016) [ref. 5] | full text (arXiv) | confirmed |
| C-007 | He et al., Comput. Phys. Commun. 264, 107938 (2021) [ref. 25] | full text (arXiv) | confirmed |
| C-008 | Zunger et al., PRL 65, 353 (1990) | abstract | confirmed |
| C-009 | Shtrikman & Wohlfarth, Phys. Lett. A 85, 467 (1981) [ref. 55] | metadata | unverified |
| C-010 | Tholence, Physica B+C 126, 157 (1984) [ref. 56] | metadata | unverified |
| C-011 | Varaprasad et al., Appl. Phys. Express 3, 023002 (2010) [ref. 20] | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. [9] (FeRuMnSi) could not be read beyond its record (publisher host unreachable, no preprint found). Every statement about FeRuMnSi rests on the paper's Table I. Refs. [55] and [56] were reached as records only; ref. [20] and the review's SQS reference were reached as abstracts only.
- The full texts read were arXiv versions; the published versions of refs. [5], [12], [25], [34], [45] and [52] were not compared.
- No raw data are available. Every recomputation uses values read from figures cropped at 300 dpi, with the reading uncertainties stated in the blocks. The Tf values in particular (±0.02 K reading, but a 1 K data step) limit the precision of the refits in I-2 and I-3. The conclusions there (a wrong abscissa, T0 above Tf, and τ0 depending on Tg) do not depend on that precision.
- Structure-factor and site-entropy estimates use f ≈ Z and ignore anomalous dispersion and Debye–Waller factors. They are order-of-magnitude checks, not refinements.
- The heat-capacity figure the SI refers to is not in the PDF, nor are the Arrhenius plot and the low-temperature Cp fit.
- Nobody checked this review by hand.
