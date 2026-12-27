# Group E: synthesis, mechanism and significance

### E-01: multiscale framework

**Claim (verbatim).** "Here, we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx /Cu/SiOx -based systems." (Abstract; IV)

**Internal evidence.** An empirical map from process to class yields exists (Figs. 5, 9), and forward simulations exist for one plasma condition (Figs. 7, 8). No forward result enters the device model or predicts a yield; Section II C offers only range overlap.

**Literature.** The paper cites prior plasma-to-feature multiscale work.

**Alternatives.** Two parallel studies of the same process.

**Standard practice.** End-to-end prediction (P-19).

**Strongest reading.** A statistical process-to-class map plus illustrative forward simulations of one growth condition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 6b, 7, 8
- **Would settle it:** Run plasma and MD at the powers and O2 fractions of Fig. 5, pass MD outputs into the CIC model and predict yields.
- **Summary:** Both chains are built, but no output of one feeds or predicts the other.

### E-02: wafer position and its mechanism

**Claim (verbatim).** "wafer position emerges as the dominant source of systematic variability through plasma-induced gradients in SiOx stoichiometry and the ion-to-depositedparticle ratio" (IV, p. 18)

**Internal evidence.** Fig. 9 supports position as the largest recorded factor. The ion-to-deposited-particle ratio profile is never shown (no Si flux profile). Simulations cover 5 % O2 only, while data span 5-25 % and show essentially no O2 effect (Fig. 9), although a gradient set by oxygen arrival would be expected to respond to O2 supply.

The authors reply that 5-25 % O2 is a poisoned-mode window with weak O2 sensitivity and that 0-1.25 % tunes stoichiometry (V B, p. 25); this is cited, not simulated or measured here.

**Literature.** Radial non-uniformity in reactive sputtering is established.

**Alternatives.** Film thickness gradient (not considered), Cu dose gradient, lithography or contact variation with radius; the re-centering that minimizes azimuthal variance also favors radial structure (SI S1.2).

**Standard practice.** A radial composition or thickness measurement (P-5).

**Strongest reading.** Radius is the strongest recorded predictor of class frequencies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7, 9; SI S1.2; Sec. V B
- **Would settle it:** Measure x and thickness against radius, and test the predicted O2-fraction dependence.
- **Summary:** Position dominates the yields; attribution to the two plasma gradients is not shown.

### E-03: physical origin of the landscape

**Claim (verbatim).** "Atomistic simulations reveal a stoichiometry-dependent transition between distinct material-response regimes, providing a physical origin for the reconstructed defect-state landscape." (IV, p. 18-19; II C end)

**Internal evidence.** Fig. 7 gives x=1.7 (center) and 1.25 (edge) with Ar+ flux falling about fifteenfold. Fig. 8a at flux ratio 1: V_O about 0.67 nm^-3 at x=1.7 and 0.82 at x=1.25. A lower edge ratio lowers the edge value (0.36 at 0.01). So MD gives a flat or falling radial profile. Fig. 6b at 50 s rises from about 0.13 to 1.0 (125 W) and 0.11 to 0.55 (200 W). This holds for any Si-flux profile that does not raise the edge ratio above 1. DB and NBO densities also change by less than a factor of two to three. Using the arithmetic mean instead (C-06), Fig. 6 would still rise 2-3 times.

**Authors' best reply.** The coordinate is an effective descriptor of disorder and topology, not an isolated vacancy density (III, p. 17; V B, p. 25-26), and the Si-Si/Si-O ratio does rise about fivefold from x=1.7 to 1.25 (Fig. 8b). So MD does not contradict a qualitative origin. No relation between Si-Si content and the descriptor is given, and power and time are not simulated.

**Literature.** Not needed.

**Alternatives.** The reconstructed rise may come from effects outside the MD (thickness, Cu, or the class-assigned values).

**Standard practice.** Forward and inverse compared on the same coordinates (P-19).

**Strongest reading.** MD shows more oxygen deficiency, more Si-Si bonding and slightly more vacancies at lower x, in the direction of the reconstructed rise; it is not shown to account for it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 6b, 7a, 7b, 8a
- **Would settle it:** Show MD V_O along the radial path reproducing the rise of Fig. 6b, with the Si flux profile.
- **Summary:** MD vacancy density changes at most about 1.25 times center to edge, against a fivefold to eightfold rise in Fig. 6b at 50 s; no other MD quantity is linked to the reconstructed coordinate.

### E-04: power shifts defect transition

**Claim (verbatim).** "Within this framework, power regulates where and how strongly the defect-state transition develops, with lower power enabling earlier and more pronounced radial defect amplification, whereas higher power shifts its onset outward and suppresses its severity." (III, p. 16; IV)

**Internal evidence.** Fig. 6b shows a power difference in the constructed map. The plasma simulation is at one voltage and no transition is simulated against power.

**Literature.** None.

**Alternatives.** Thickness (rate times time) differs with power.

**Standard practice.** Vary the variable being explained (P-18).

**Strongest reading.** The reconstructed radial rise is earlier and larger at 125 W than at 200 W (C-07; II B, p. 11; Fig. 6b). That part stands; the tie to a simulated defect-state transition does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Sec. V C
- **Would settle it:** Plasma and MD runs at 125 and 200 W.
- **Summary:** The reconstructed map differs with power as stated, but no simulation varies power, so no link to a defect-state transition is shown.

### E-05: ensemble integration explains variability

**Claim (verbatim).** "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices." (Abstract; III; IV)

**Internal evidence.** The text states that lateral sizes exceed defect-correlation lengths "by several orders of magnitude". No simulation of an ensemble is run; Fig. 9 shows under 1 point yield sensitivity to area.

**Literature.** [C-007] describes parallel recruitment of Cu-particle paths and area scaling, which concerns analog tunability.

**Alternatives.** Averaging N independent domains narrows device-to-device spread roughly as 1/sqrt(N). Large spread then points to wafer-scale or run-scale parameters, or to a few dominant paths (extreme-value statistics, usually area-dependent). The paper mentions dominant conductive paths (III, p. 17-18) but tests neither mechanism.

**Standard practice.** A scaling test.

**Strongest reading.** A large device samples many local environments; that this causes the variability is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Fig. 9
- **Would settle it:** Measure the spread of device properties against area over several decades and compare with a model of independent subdomains.
- **Summary:** No model or test; averaging over very many subdomains would reduce variability, not produce it.

### E-06: smaller devices more deterministic

**Claim (verbatim).** "scaling toward smaller active volumes is expected to reduce ensemble averaging and promote more deterministic functional specialization." (III, p. 18)

**Internal evidence.** No data below 100 um^2.

**Literature.** Not checked.

**Alternatives.** Less averaging ordinarily raises device-to-device variation.

**Standard practice.** Data or model.

**Strongest reading.** A hypothesis for future work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Sec. III
- **Would settle it:** Variability statistics on sub-um devices.
- **Summary:** Stated as an expectation; smaller volumes usually increase sample-to-sample spread.

### E-07: weak area dependence

**Claim (verbatim).** "The weak dependence on device area within the investigated 100–2500 µm2 range suggests that even the smallest studied geometries remain above characteristic defect-correlation scales [31]." (III, p. 18)

**Internal evidence.** Fig. 9 shows about 0.8 points; area bandwidth 0.26.

**Literature.** [C-007] abstract mentions area scaling.

**Alternatives.** Heavy KDE smoothing or a wafer-scale parameter dominating would also flatten area dependence.

**Standard practice.** Direct yields per area.

**Strongest reading.** Class frequencies depend little on area in this range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; C-007
- **Would settle it:** Report yields against area with counts.
- **Summary:** The weak dependence is shown; it does not identify the correlation scale.

### E-08: framework for control

**Claim (verbatim).** "These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability" (Abstract; IV)

**Internal evidence.** No setting is predicted and then tested.

**Literature.** Not needed.

**Alternatives.** Empirical process maps already guide optimization.

**Standard practice.** Out-of-sample test.

**Strongest reading.** The yield maps are a useful empirical guide to which settings favor which classes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; Sec. IV
- **Would settle it:** Use the framework to predict yields for a new setting and verify them on fresh wafers.
- **Summary:** Class frequencies can be organized by process settings; no control or prediction is demonstrated.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
