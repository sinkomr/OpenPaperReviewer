# Phase 3: Group D

### D-01: High loss of PtSiGe

**Claim (verbatim).** "finding high microwave losses that limit the suitability of the films studied here as the sole superconductor for high-quality resonator applications." (Abstract; Sec. III C)

**Internal evidence.** Six resonators span 34 to 488e-6, median 158 [C-008], against 1.5 (Nb/Si) and 6.1 (Nb/Ge). Even the lowest is over five times the Nb-on-Ge value; the BOE-treated chip (65e-6) is also far above. High-power values are similar.

**Literature.** No external source needed.

**Alternatives.** Spacing or package faults would not reproduce across two chips and the control films. Aging of the oxide is possible, but every film state measured is lossy.

**Standard practice.** Reference film and several resonators (P-4, P-11).

**Strongest reading.** The studied PtSiGe films are much lossier than Nb, by one to two orders of magnitude in sensor loss. The abstract restricts the statement to the films studied.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); C-008
- **Summary:** Every PtSiGe resonator is far above the Nb references.

### D-02: Nb on Ge loss

**Check.** Five resonators, median 6.14e-6, standard deviation 0.55 [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the data.

### D-03: Origin of Nb-on-Ge excess

**Claim (verbatim).** "The higher loss observed for Nb on Ge suggests increased surface oxide and/or conductor loss, likely arising from differences in the metal–substrate interface or the growth conditions" (Sec. III C)

**Internal evidence.** The sentence attributes excess to the metal-substrate interface. Later the same section says that interface 'is not probed by the flip-chip method because the electric fields are screened'.

**Literature.** No external source needed.

**Alternatives.** Nb surface oxide or conductor loss from growth on Ge, which the paper also mentions; field leakage at film edges or through pinholes.

**Standard practice.** Consistency of the loss model (P-10).

**Strongest reading.** Nb on Ge is lossier than Nb on Si; the buried interface cannot be the direct dielectric cause under the paper's own screening argument.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III C
- **Would settle it:** Compare oxide and film resistivity of the two Nb films.
- **Summary:** Invokes an interface the paper says the method cannot probe.

### D-04: Aging of bare PtSiGe

**Claim (verbatim).** "For the as-grown PtSiGe film, we measure δLP = (158 ± 141) × 10−6 , which increases to (736 ± 112) × 10−6 after two months of ambient exposure." (Sec. III C)

**Internal evidence.** The aged value is one resonator (7.49 GHz). Its two points with n<10 are 847 and 625e-6; 736 is their mean and ±112 half their difference [C-008]. At higher power it reads about 520 to 585e-6. The as-grown set spans 34 to 488e-6, so the aged value is 1.5 times the largest as-grown resonator. The median as-grown 158±141 is compared with this single resonator without saying so.

**Literature.** A single-resonator loss can be uncertain by up to an order of magnitude [C-007].

**Alternatives.** Resonator-to-resonator or chip-to-chip variation, mounting difference; the high-power rise of about fourfold over the as-grown median favours a real change.

**Standard practice.** Several resonators, same chip before and after (P-11, P-13).

**Strongest reading.** One resonator after two months shows higher loss than any as-grown resonator; the size of the aging effect is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); C-008; C-007
- **Would settle it:** Remeasure the same chip with several resonators visible, or report matched-resonator ratios.
- **Summary:** The aged value is one resonator; ±112 is not a sample uncertainty.

### D-05: Oxide etch lowers PtSiGe loss

**Claim (verbatim).** "Following BOE treatment, we measure a lower loss of δLP = (65.3 ± 9.7) × 10−6 ." (Sec. III C)

**Internal evidence.** BOE chip: 56, 73, 79, 58e-6 (four resonators). As-grown chip: 197, 168, 488, 148, 34, 124 [C-008]. The medians differ by 2.4 times, but the sets overlap; an exact two-sided Mann-Whitney test gives p = 0.11 (U = 4, n = 4 and 6).

**Literature.** No external source needed.

**Alternatives.** Chip-to-chip variation (different dies).

**Standard practice.** Matched chips and enough resonators (P-5, P-11).

**Strongest reading.** Lower median after BOE, suggestive and not resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-008
- **Would settle it:** Same chip before and after BOE, or several chips each.
- **Summary:** Distributions overlap; one chip each.

### D-06: Nb coating lowers loss

**Claim (verbatim).** "By coating Pt with Nb prior to the reaction, we observe a substantial reduction in microwave loss" (Abstract; Fig. 4(a))

**Internal evidence.** Nb-PtSiGe: seven resonators, 10.5 to 17.0e-6, median 13.2, against 34 to 488 for PtSiGe [C-008]: no overlap, median ratio 12.

**Literature.** No external source needed.

**Alternatives.** The reduction is expected from the Nb screening the fields; aging state does not explain it.

**Standard practice.** Replicated across resonators.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); C-008
- **Summary:** Non-overlapping distributions with a twelvefold median ratio.

### D-07: Reduced sensitivity to aging

**Claim (verbatim).** "This reduced sensitivity to aging is consistent with the relatively slow growth of the native surface oxide of Nb [45]." (Sec. III C)

**Internal evidence.** Nb-PtSiGe goes from 13.2 (seven resonators, chip as-grown) to 18.1 (three). Matched by nearest frequency the ratios are 1.1, 1.7 and 1.35 [C-008]. The PtSiGe side of the comparison is one resonator (D-04). App. G 2 itself says a Nb overlayer 'does not afford the same aging resistance as Nb grown directly on Si'.

**Literature.** [45] reports slow logarithmic regrowth of Nb2O5 on etched Nb [C-009], which supports the background statement.

**Alternatives.** Selection of resonators: the README drops three further aged scans (6.44, 7.22, 7.63 GHz) as duplicates of included resonances. Their frequencies differ from the three kept, and their 15 mK loss in the temperature table is lower (about 3 to 7e-6); this review could not reconcile that [C-008].

**Standard practice.** Matched-resonator comparison for both films (P-11, P-13).

**Strongest reading.** The coated film's absolute rise (about 5e-6) is far below the bare film's apparent rise, but the latter rests on one resonator, which at high power reads only about 10 % above the lossiest as-grown one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4(a), App. G 2; C-008; C-009
- **Would settle it:** As for D-04.
- **Summary:** The comparison film has one aged resonator.

### D-08: Loss as conductor plus surface oxide

**Check.** App. G 2 concludes that metal-air dielectric loss cannot account for the loss and that the dominant channel is not dielectric. 'A combined effect' with surface oxide loss is looser than, and partly at odds with, that analysis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III C, App. G 2
- **Would settle it:** Align Sec. III C with App. G 2.
- **Summary:** App. G 2 rules out oxide dielectric loss as a main part.

### D-09: Oxide dielectric loss insufficient

**Check.** Recomputed: (13.2-1.5)/5.4e-6 = 2.18 and (736-1.5)/17.2e-6 = 42.7; a dielectric loss tangent far above 1 in a nm oxide is not credible, even with a factor of several uncertainty in permittivity or thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Required loss tangents exceed unity.

### D-10: Power-independent, non-dielectric channel

**Claim (verbatim).** "indicate that the microwave loss of these films is dominated by a power-independent channel that is not dielectric in origin. The most likely candidate is residual conduction associated with quasiparticles in low-gap or incompletely proximitized regions" (App. G 2)

**Internal evidence.** Low- and high-power medians are close for PtSiGe (158, 157), BOE (65.3, 62.6) and coated film (13.2, 11.0) [C-008].

**Literature.** No external source needed.

**Alternatives.** Non-superconducting Pt-rich silicide or germanide regions, or other normal-metal inclusions, give power-independent conductor loss without a low-gap quasiparticle picture. The STEM data show phase segregation but do not identify phases.

**Standard practice.** Phase identification or local gap measurement (P-5).

**Strongest reading.** A power-independent loss not explained by oxide dielectric; quasiparticles in low-gap regions are one candidate, which the paper words as 'most likely'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. G 2; C-008
- **Would settle it:** Tunnelling or STM gap maps, or phase-resolved diffraction.
- **Summary:** Low-gap quasiparticles are not separated from normal-metal inclusions.

### D-11: Sheet-resistance estimate announced

**Claim (verbatim).** "An estimation of bounds on the RF sheet resistance, calculated using measured microwave loss, can be found in App. G 2." (Sec. III C)

**Internal evidence.** App. G has two subsections, baseline performance (G 1) and surface-oxide loss (G 2). Neither gives an RF sheet resistance or bounds on it; searching the text for 'sheet' finds only the announcement.

**Literature.** No external source needed.

**Alternatives.** The estimate may have been dropped between versions.

**Standard practice.** Cross-references lead to the stated content (P-10).

**Strongest reading.** No such estimate is in the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III C, App. G 2
- **Would settle it:** Add the estimate or remove the sentence.
- **Summary:** The announced estimate is absent from App. G 2.

### D-12: Missing resonance of on-chip coated film

**Check.** No transmission data, number of devices or yield check are given. With Qc 3000, Qi of 300 would still give a dip of about 1 dB, so 'more than 10x lower' depends on the noise floor; fabrication faults or a shifted frequency are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** Show the transmission trace and a control device from the same run.
- **Summary:** A single unreported non-detection bounds Qi only loosely.

### D-13: Generalization to reaction-based superconductors

**Check.** One recipe (60 nm Pt, 400 C, 9 min) of one material was measured. The data limit these PtSiGe films; 'such as PtSiGe' extends to a class not sampled. The abstract's wording ('the films studied here') is the supported one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract, Sec. IV
- **Would settle it:** Measure other recipes and silicides.
- **Summary:** One recipe of one material does not limit the class.

## Group D summary

- Verdicts: 4 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: splits or merges, or none: none
