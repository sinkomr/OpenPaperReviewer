# Group F: Link to theory, prior experiments and significance

Re-read: pp. 2–3, 9–12; reference files `ref_4.md`, `ref_11.md`, `ref_37.md`, `ref_39.md`, `ref_41.md`, `ref_91.md`.

### F-01: suppression is caused by c-axis compression

**Claim (verbatim).** "Thus, the suppression of the superconducting state that we observe in this stress range is the result of compressive strain on the c-axis." (p. 9)

**Internal evidence.** Follows from two premises: that the reduction is a superconducting suppression caused by stress (B-04, Unsupported) and that the c-axis is initially along the pillar axis (E-04, Unsupported). Neither is shown.

**Alternatives.** As for B-04 and E-04.

**Strongest reading.** Conditional: if both premises held, c-axis compression would be the strain acting in this range.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04, E-04
- **Basis:** paper: p. 9; Fig. 2; pp. 3–4
- **Would settle it:** The pillar orientation and initial domain state, plus load–unload data tying the reduction to stress.

### F-02: models predict c-axis compression suppresses and c-axis tension enhances

**Claim (verbatim).** "these models predict that c-axis compressive strain will stiffen the ferroelectric TO phonon mode, tune the material away from the ferroelectric QCP, and reduce the superconducting coupling constant [4,11]." (p. 9)

**Literature.** [4] [C-001] contains no strain analysis; it tunes by doping and isotope substitution. [11] [C-002] predicts Tc reduction under uniform compression and enhancement under uniform tension, and finds that ferroelectric modes parallel and perpendicular to the c-axis respond oppositely to biaxial strain; but for uniaxial strain it states that "both decreases and increases in Tc under uniaxial compressive strains are possible", depending on unknown couplings. Neither source gives the definite sign for c-axis uniaxial compression that the sentence attributes to them. See `ref_4.md`, `ref_11.md`.

**Strongest reading.** The cited models predict suppression under uniform compression and enhancement under uniform tension, and allow the sign under uniaxial strain to depend on the strain direction relative to the c-axis.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** A calculation, within the cited model, of the sign of ΔTc for uniaxial compression along and perpendicular to the c-axis of a single tetragonal domain.

### F-03: QC models' "strict prediction" for tuning away from the QCP

**Claim (verbatim).** "A major challenge that quantum critical models of superconductivity have faced is matching results from compressive strain experiments to their strict prediction that tuning away from the ferroelectric quantum critical point (QCP) will suppress the superconducting state [4]." (p. 2)

**Literature.** [4] [C-001] attributes the high-doping edge of the dome to "departure from the quantum critical regime", which supports the general principle; it says nothing about compressive strain. [11] [C-002], from the same theoretical framework, explicitly allows Tc to increase under uniaxial compression, so "strict prediction" for compressive-strain experiments overstates what the cited theory says.

**Strongest reading.** QC models predict lower Tc when the system is tuned away from the QCP; which strains do that is model-dependent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Cite a source that derives the sign for uniaxial compression.

### F-04: the behaviour strongly supports QC ferroelectric models (headline)

**Claim (verbatim).** "Overall, the susceptibility behavior strongly supports quantum critical ferroelectric models of superconductivity in SrTiO3 when considering domain mechanics." (p. 9)

**Internal evidence.** The argument is a chain: (1) the signal reduction is a stress-induced superconducting suppression (B-04, Unsupported); (2) the rise is an enhanced superconducting state (B-06, Partially Supported); (3) the c-axis starts along the pillar axis and rotates 90° (E-04 Unsupported, E-05 Partially Supported); (4) the models predict suppression for c-axis compression and enhancement for c-axis tension (F-02, Partially Supported). No measurement in the paper determines the c-axis direction or the strain on it at any stress; the pillar orientation is not stated (pp. 3–4). The c-axis sign assignment in Fig. 4b is chosen so that the data fit the model; it is not an independent test.

**Literature.** The cited strain theory [C-002] allows uniaxial compression to raise or lower Tc depending on couplings, so a non-monotonic response under compression is accommodated by the framework without being predicted by it in a way that would exclude other pairing models. The same authors' earlier bulk experiment on the same composition saw a decrease then a relative increase of Tc and attributed it to a stress-induced polar transition [C-003], a different mechanism within the same framework. The paper does not compare its data with predictions of the non-quantum-critical mechanisms it lists in the introduction (refs. [3,5,6,19,25–27]).

**Alternatives.** Any mechanism in which Tc depends anisotropically on strain would give a sign change if the domain picture held; the data do not discriminate. If the features are contact or coupling effects (B-04, B-06), there is no strain effect to explain.

**Standard practice.** "Strongly supports" for a pairing mechanism would normally need a quantitative comparison (predicted ΔTc per unit strain vs measured) and a discriminating test against alternatives (P-10, P-12).

**Strongest reading.** If the domain interpretation were confirmed, the sign of the effects would be consistent with soft-mode models in which c-axis tension softens the relevant mode; the paper does not show that the data favour these models over others.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp. 3–4 (pillar orientation not stated); p. 9; Fig. 4b (schematic); C-002; C-003
- **Would settle it:** Measured c-axis orientation and strain in the pillar under load, and a quantitative comparison of ΔTc per unit c-axis strain with the soft-mode model's prediction.

### F-05: explains previous contradictory experiments (headline)

**Claim (verbatim).** "and explains previous contradictory experiments in the context of strain-tuning within the quantum critical models of superconductivity." (Abstract)

**Internal evidence.** The explanation (pp. 10–11) is that bulk samples have low domain mobility so reorientation is incomplete, while mesoscopic samples reorient fully. The paper itself states that "The exact dimensions of Pfeiffer’s samples are unknown to us" (p. 11), so the size argument cannot be checked against the prior data. No prior sample's domain state is known. The explanation rests on the domain interpretation of one pillar (E-05).

**Literature.** Herrera & Sochnikov [C-003] observed, in 2 × 0.2 × 10 mm3 bulk crystals of the same composition, a Tc decrease followed by a relative maximum under [001] compression, and interpreted it as a stress-induced polar transition, not incomplete domain reorientation. Chang [C-006] found complete reorientation (only c-perpendicular domains) in a bulk crystal under [001] stress at 2 K, which runs against the premise that bulk samples cannot reorient. Pfeiffer & Schooley [39] could not be opened [C-004]; secondary accounts [C-002, C-003] describe their uniaxial results as varying in sign with carrier concentration, which is the explanation the paper sets aside.

**Alternatives.** Carrier-concentration dependence of the strain couplings (proposed in [C-002] and, by the paper's account, by Pfeiffer); stress-induced polar transitions [C-003]; sample-dependent domain states. None is excluded.

**Standard practice.** Reconciling prior experiments would require knowing their samples' geometry/domain states or testing the size hypothesis directly (pillars of several sizes).

**Strongest reading.** Domain mechanics is a possible factor in the spread of earlier results; the paper offers it as a hypothesis, without data on the earlier samples or a size series.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 11 (dimensions of earlier samples unknown); C-003; C-006
- **Would settle it:** A series of pillars (and bulk bars) of different sizes from the same crystal, measured under the same protocol, showing the predicted size dependence.

### F-06: mesoscopic samples will enhance superconductivity

**Claim (verbatim).** "This manuscript shows that compressed mesoscopic samples, conversely, will ultimately enhance the superconducting state because the increased domain mobility will result in an elongation of the c-axis." (p. 11)

**Internal evidence.** One mesoscopic sample; the causal "because" rests on E-05 and B-06. No size series.

**Strongest reading.** In one micropillar, the diamagnetic signal at high stress exceeded the zero-stress value.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 11; Fig. 2
- **Would settle it:** Several pillars of different sizes.

### F-07: bulk samples indicate low domain mobility

**Claim (verbatim).** "When considering sample size and domain mobility, past experiments on compressed SrTiO3 present a clear picture that bulk samples show a superconducting response indicating low domain mobility." (p. 11)

**Literature.** No cited work measured domain mobility in the superconducting samples. Chang [C-006] shows bulk SrTiO3 at 2 K does reorient fully under [001] stress (abstract); Kityk et al. [C-012] show mobile domain walls in bulk crystals. [C-003] reports a non-monotonic bulk response attributed to a polar transition.

**Strongest reading.** Bulk compression results vary; their relation to domain mobility is a hypothesis.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-006; paper: p. 11
- **Would settle it:** Domain imaging of bulk samples under the stresses used in the earlier Tc experiments.

### F-08: same carrier concentration as [37] and HR33; neither enhanced

**Claim (verbatim).** "Our sample has a carrier concentration of 6.4×1019 cm-3, which is the same as the samples of Herrera et al. [37] and very similar to Pfeiffer’s sample HR33, neither of which exhibited an enhanced superconducting state under uniaxial compression." (p. 11)

**Literature.** [37] [C-003]: same carrier concentration; its Tc decreased and then recovered to a local maximum, with "the enhancement ... relative (not absolute)", i.e. not above the zero-stress Tc. That matches "not enhanced" in the absolute sense, though the paper's p. 2 describes [37] as revealing "both enhancement and suppression". HR33: [39] not opened [C-004].

**Strongest reading.** Supported for [37] (no Tc above its zero-stress value; a relative recovery was seen); HR33 unchecked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-09: challenges carrier-concentration explanation

**Claim (verbatim).** "The results presented in this manuscript challenge the notion that changing the carrier concentration in SrTiO3 can change whether the superconducting state is enhanced or suppressed under compression." (p. 11)

**Internal evidence.** One carrier concentration was measured; no data bear on carrier-concentration dependence. Showing that a sample at one concentration can respond differently from a bulk sample at the same concentration shows that something other than concentration matters; it does not show that concentration does not.

**Strongest reading.** At 6.4×10^19 cm^-3, a micropillar responded differently from bulk samples of the same concentration [C-003].

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** Pillars at several carrier concentrations.

### F-10: prior experiments show enhancement, suppression, or both

**Claim (verbatim).** "some experiments show an enhancement in the critical temperature [39,41], others a suppression [42], while yet other experiments have observed more complicated results that reveal both enhancement and suppression [37,39]." (p. 2)

**Literature.** [37] [C-003]: decrease then relative increase, supports "both". [42] [C-011] (abstract): "an anisotropic uniaxial stress effect" and a large hydrostatic decrease; consistent with suppression. [41] [C-009]: Tc enhancement after *plastic* compressive deformation of several percent with dislocation structures, which is not the elastic c-axis compression the sentence (p. 2, "Experiments with c-axis compression") is about. [39] not opened [C-004].

**Strongest reading.** Elastic uniaxial compression experiments have given both signs and non-monotonic results; [41] is a different (plastic) regime.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-009; C-011
- **Would settle it:** Separate the plastic-deformation result [41] from elastic compression experiments.

### F-11: the technique offers a unique set of advantages (headline)

**Claim (verbatim).** "In addition, our newly developed technique provides a unique set of advantages for future experiments on stress- or strain-tuned quantum materials." (Abstract)

**Internal evidence.** The paper demonstrates something real: a FIB-milled micropillar loaded by a scanning-SQUID chip on a force-sensing cantilever at 13–424 mK, with simultaneous susceptibility and force, and an intact pillar afterwards (A-01, A-02, Fig. 2). That combination is not shown in any cited work. The specific advantages listed later ("huge tunable strains, structural homogeneity, and sample versatility", p. 12) are not demonstrated: the maximum strain is ≲0.1% (A-04), uncalibrated (A-03); the paper's own interpretation is that the pillar's domain structure is inhomogeneous and changes under load (E-05); one material was measured as the sample. The contact-related effects (B-04) and unquantified coupling to the base (A-07) are limitations of the technique as implemented.

**Literature.** Strain tuning of SrTiO3 superconductivity to larger strains is reported in films [87,88] (records checked, not opened); Dunnett et al. note critical strains for ferroelectricity "on the range of 0.3%" [C-002], above what was reached here.

**Strongest reading.** The paper demonstrates a working combination of micropillar compression and scanning-SQUID susceptometry at millikelvin temperatures, with continuous loading to ~0.1 GPa; its advantages over other strain methods are plausible but not yet shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Fig. 2; p. 5; p. 12; C-002
- **Would settle it:** Calibrated stress, demonstrated strains beyond ~0.1%, and reproducible load–unload data on more than one sample.

### F-12: structurally homogeneous samples and huge continuous strains

**Claim (verbatim).** "Structurally homogenous samples and huge, continuous strains are accessible with the technique presented in this manuscript, which integrates microstructure fabrication with scanning probe microscopy." (p. 11)

**Internal evidence.** Strains reached: ≲0.1% by the paper's estimate (A-04), ≈0.04% with E ≈ 270 GPa [C-009]. The paper's own model (Fig. 4b) has the pillar passing through mixed-domain states, i.e. structurally inhomogeneous. Continuous loading is shown, though the stress is step-like at low load (Fig. S1).

**Strongest reading.** Continuous loading to ~0.1 GPa is accessible; "huge" strain and structural homogeneity are not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; Fig. 4b; Fig. S1
- **Would settle it:** Demonstrated strain values with calibration, and structural characterization of the pillar.

### F-13: ~100 MPa reaches the ferroelectric QCP [91]

**Claim (verbatim).** "in our experiment it achieved a maximum of ~100 MPa of stress. This is about the same pressure which is known to reach the ferroelectric quantum critical point and drive strontium titanate into an ordered ferroelectric state [91]." (p. 11–12)

**Literature.** The abstract of [91] [C-008] confirms that uniaxial stress normal to (100) or (110) induces ferroelectricity in SrTiO3 at liquid-helium temperature, but gives no critical stress. The number could not be checked. (For orientation only: [37] [C-003] places its Tc maximum near −0.05% strain, which it associates with the ferroelectric transition; with E ≈ 270 GPa [C-009] that is ≈135 MPa.)

**Strongest reading.** Stress-induced ferroelectricity in SrTiO3 is established; the ~100 MPa value is unchecked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** The critical stress from the full text of [91], for the relevant stress direction.

### F-14: features occur well below the stress for ferroelectricity

**Claim (verbatim).** "the pressures at which the suppression (~0-10 MPa) and sharp enhancement (~10-50 MPa) occur in this experiment are much lower than the 100 MPa necessary to induce ferroelectricity." (p. 12)

**Internal evidence.** By the paper's own stress axis, the features occur at ≲50 MPa, below 100 MPa by a factor of ≥2. But: the stress is uncalibrated in the text (A-03); it is a nominal stress over the full 6 μm cross-section, while contact on a flat Si surface with FIB-terraced or slightly tilted pillar tops can concentrate stress locally (P-45); the critical stress of [91] is for undoped bulk SrTiO3 and was not verified (F-13); and the paper elsewhere gives the suppression range as ~0–5 MPa and the enhancement as ~10–100 MPa (p. 6). A factor of two is not "much lower" given these uncertainties. The bulk experiment [C-003] on the same composition associated its non-monotonic Tc with the ferroelectric transition at strains of a few ×10^-4, comparable to those estimated here.

**Strongest reading.** The nominal stresses at which the features appear are below the cited critical stress by about a factor of two, with uncertainties that make the exclusion of a stress-induced polar transition inconclusive.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6 vs p. 12 stress ranges; p. 5; C-003
- **Would settle it:** Calibrated stress with uncertainty, and a polarization or dielectric probe on a compressed pillar.

## Group F summary

- Verdicts: 1 Supported, 5 Partially Supported, 7 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-02, F-13
- Registry changes made in this phase: none
