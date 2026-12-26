# Phase 3: Group A

### A-01: Fabrication-free sensing scheme

**Claim (verbatim).** "We present a flip-chip-based sensing scheme to measure effective microwave losses associated with target materials for quantum technologies, without requiring any device fabrication on the material under test." (Abstract, sentence 1; Sec. II)

**Internal evidence.** The target chip is only diced, placed on SU-8 pillars and pressed (Fig. 1). The scheme responds to targets as expected: vacuum median 1.5e-6, Nb on Si 1.5e-6, Ge 6.7e-6, PtSiGe 158e-6 (Figs. 2a, 4a; recomputed from the public CSV tables [C-008]).

**Literature.** Contactless, lithography-free loss measurement is established for bulk dielectrics in a 3D cavity [C-004]; extending it to chip targets on an on-chip resonator is consistent with that.

**Alternatives.** A change of spacing or package when a target is mounted could change the loss. The vacuum and Nb-on-Si references agreeing to 0.01e-6 argues against a large effect.

**Standard practice.** Reference target and vacuum control are present (P-3, P-4). Effective losses include target bulk, surfaces and any conductance; the paper says so for dielectrics.

**Strongest reading.** The sensor detects additional effective loss from an unpatterned chip above a floor of roughly 0.5e-6 in sensor loss.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2(a), 4(a), 9; C-008
- **Summary:** Reference and target data show the sensor responds to unpatterned chips without processing them.

### A-02: Prior fabrication-free work

**Check.** The cited work [26] is a lithography-free dipper for bulk substrates [C-004]. Two web searches in this run found no earlier flip-chip loss measurement of thin films; absence cannot be proved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No earlier thin-film demonstration was found.

### A-03: Pillar stability

**Check.** A measured number is reported without data, method or number of pillars. It is a routine check and nothing in the paper conflicts with it; its effect on frequency-derived quantities is taken up under E-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine reported stability check.

### A-04: Detectable loss-tangent range

**Claim (verbatim).** "we obtain prmaterial = 2.62%, which corresponds to a detectable loss tangent range of 20 × 10−6 to 1000 × 10−6" (Sec. II)

**Internal evidence.** 2.62 % participation at 4 um. The vacuum resonators have standard deviation 0.44e-6 (recomputed [C-008]), which is 17e-6 in loss tangent; the quoted floor 20e-6 is therefore about one standard deviation of a single resonator, and the Nb-on-Si uncertainty (±1.0e-6, Fig. 9) corresponds to 38e-6. The upper end 1000e-6 (26e-6 in sensor loss) differs from App. F 1 a, which quotes 100e-6 of additional sensor loss, or about 3800e-6 at 2.62 %.

**Literature.** No external source needed.

**Alternatives.** The floor depends on the number of resonators averaged, which the statement does not give.

**Standard practice.** A detection limit is normally stated with its criterion (P-2).

**Strongest reading.** Loss tangents of a few times 1e-5 and above are detectable with several resonators.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, App. F 1 a, Fig. 9; C-008
- **Would settle it:** State the detection criterion and reconcile the upper limit.
- **Summary:** Floor is about one baseline standard deviation and the upper limit disagrees with App. F.

### A-05: Depth weighting

**Check.** Fig. 8 reads about 0.68 % of 2.57 % at 2 um, which is 26 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with the plotted depth profile.

### A-06: Vacuum baseline

**Check.** The seven vacuum resonators give a median of 1.499e-6 [C-008], as quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the data.

### A-07: Effective loss as an upper bound

**Claim (verbatim).** "this metric may serve as an upper bound on the loss tangent of the top few microns of the sample." (Sec. III A)

**Internal evidence.** The metric is excess sensor loss divided by the participation of the whole target. It is a field-energy-weighted average over depth (Fig. 8) of bulk and surface loss.

**Literature.** No external source needed.

**Alternatives.** A lossy surface raises the average above the bulk value; a thin lossy layer of small weight can have a loss tangent far above the average. The heterostructure holds 18 % of the energy (App. F 1 b), so its loss tangent could be up to about 5.6 times the average if the rest were lossless.

**Standard practice.** A bound on a particular region needs its own participation (P-2).

**Strongest reading.** It bounds the participation-weighted average, and hence the bulk value of a uniform substrate, not every layer in the top few microns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (F2), Fig. 8, App. F 1 b
- **Would settle it:** Quote the bound as one on the weighted average, or give per-layer participations.
- **Summary:** A weighted average does not bound the loss tangent of a low-participation layer.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05, A-06
- Registry changes made in this phase: splits or merges, or none: none
