# Phase 5: methods

## Topic 1: irradiation and in-situ current measurement

**What the paper does.** One mounted die with wire-bonded diodes is irradiated in air with 15 MeV/u Au while one diode is held at −100 V; current is logged every 0.1 s before, during and after (pp. 3–4, Fig. 3).

**What standard practice requires.** A way to separate device current from current collected elsewhere in the beam (dummy channel, unbiased diode, beam on with the device disconnected). Unverified judgement.

**Assessment.** The long continuous record with a quiet baseline and two exposures is a real strength. Gap: no control, and the roughly 1 nA plateau exceeds what pairs made by the ions in the diode can give (claim D-02). Air ionization near exposed bond wires is one candidate [C-007].

**Claims affected.** D-02, F-01.

**What would close it.** A bonded dummy pad under the same beam and bias; a bias-polarity or in-vacuum comparison.

## Topic 2: J–V extraction and before/after comparison

**What the paper does.** Forward and reverse J–V before and 24 h after; n, ΦB, Ron,sp extracted (p. 5, Fig. 2).

**What standard practice requires.** Stated extraction window and constants; repeatability from several devices. Ai et al. analysed at least ten electrodes per fluence [C-001].

**Assessment.** Dual sweeps and the same device before and after are sound. Gap: no repeat or control, so the 10% on-resistance change has no error scale; extraction details absent. The leakage rise is large enough not to depend on this.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Before/after data on several irradiated and unirradiated diodes.

## Topic 3: C–V profiling

**What the paper does.** Dual-sweep C–V from about +0.6 to −8 V; apparent N(depth); integrated charge (p. 5, Fig. 2g).

**What standard practice requires.** Doping profile from reverse bias, identical limits before and after, stated frequency and permittivity [C-002].

**Assessment.** The dual sweeps overlap, which is good evidence of repeatability within a session. Gap: the plotted curves give equal 0 to −8 V charge before and after; the quoted pair matches different limits; the lower apparent N is confined to near-zero and forward bias. Frequency and ε_r are not stated. The epilayer is labelled 1×10¹⁶ cm⁻³ in Fig. 1a while C–V gives about 1.2×10¹⁵ cm⁻³; a 7.5 µm depletion width at −100 V (Fig. 2a) corresponds to about 2×10¹⁵ cm⁻³ (W = [2ε(V+V_bi)/qN]^½ with ε_r = 10), matching neither (about 3.3 µm for 10¹⁶, 9.6 µm for 1.2×10¹⁵).

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Tabulated C–V data, integration limits, frequency; profiles to larger reverse bias.

## Topic 4: decay fitting

**What the paper does.** Single exponentials on the early and late parts; then a two-exponential with both times fixed at those values (p. 8, Fig. 4).

**What standard practice requires.** Free fit or a stated window-sensitivity test, goodness of fit, uncertainties, and comparison with a distributed-rate law. Unverified judgement.

**Assessment.** The two-exponential curves do follow both records. Gaps: windows unstated; fixing the times means the double-exponential is not an independent test; a stretched exponential fits decay 1 as well; decay-2 slow time depends on the window (claims E-01, E-02).

**Claims affected.** E-01, E-02, F-01.

**What would close it.** Report windows and free-fit values with covariance; equal windows for both decays.

## Topic 5: leakage-model fitting

**What the paper does.** TAT, PF and VRH curves fitted to the post-irradiation reverse J–V; ranked by R² (p. 5).

**What standard practice requires.** Expressions, parameters with physical values and temperature dependence; Bu et al. used I–V–T [C-009].

**Assessment.** The ranking is reproducible from the figure. Gap: nothing else needed to identify a mechanism is given.

**Claims affected.** B-04, B-05, F-02.

**What would close it.** I–V–T and reported parameters.

## Topic 6: replication, internal consistency and availability

**What the paper does.** One diode; data "available ... upon reasonable request".

**What standard practice requires.** Several devices; data for the headline results deposited.

**Assessment.** Gap: every result is from one diode although the die carries many (Fig. 1). The text calls it "devices" in places. Inconsistencies: LET (A-01), epilayer doping (Topic 3), "Au193" in Fig. 3 (the stable gold isotope is ¹⁹⁷Au), "Beam: Au193" printed over the second beam-off interval, "(a.b. unit)" for seconds in Fig. 4c.

**Claims affected.** B-01, E-02.

**What would close it.** Data from the other bonded diodes; deposited I–t, J–V and C–V files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data in a repository | departs | Topic 6 |
| P-2 | analyses repeatable from text | departs | Topics 2, 4, 5 |
| P-3 | uncertainties on derived values | departs | Topics 2, 4 |
| P-4 | instruments and constants stated | departs | Topics 2, 3 |
| P-5 | control where effect absent | departs | Topic 1; claim D-02 |
| P-6 | alternatives tested by measurement | departs | claims D-02, F-01 |
| P-7 | fits survive window and model | departs | Topic 4 |
| P-8 | evidence matches mechanism claimed | departs | claim F-01 |
| P-9 | more than one kind of measurement | not enough detail to tell | leakage yes (B-03); mechanism no (F-01) |
| P-10 | abstract within body results | departs | claims C-02, E-02 |
| P-11 | same samples everywhere | departs | Topic 6 |
| P-12 | quoted numbers follow from plots | departs | claims A-01, C-01 |
| P-13 | figures and labels match text | departs | Topic 6 |
| P-14 | independent devices per result | departs | Topic 6 |
| P-15 | scatter and calculated curves | complies | claims B-04, D-01 |
| P-16 | C–V from reverse bias, same limits | departs | Topic 3 |
| P-17 | beam current against deposited charge | departs | claim D-02 |
| P-18 | decay times against other laws | departs | Topic 4 |
| P-19 | temperature dependence for mechanism | departs | Topic 5 |
| P-20 | several devices per condition | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
