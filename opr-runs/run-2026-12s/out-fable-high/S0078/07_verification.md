# Verification log

Done in a fresh context: yes
Web access: yes (api.crossref.org and arxiv.org only; publisher sites and PubMed Central were not reachable)

The verifier had the phase files, the paper and the work folder, and not the reasoning that produced the review. Scope, as the phase file sets it: the synthesis, the citations table, the registry entries and scrutiny blocks of the 14 Critical or Major claims and the 2 Contradicted claims were read in full; everything else was reached by search.

## 1. Sources

No source has the result "error". The sources below could not be opened beyond their records.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Gul and Efeoglu, Ceram. Int. 43, 10770 (2017) | metadata | could not open | none | stays unverified; the review attaches no statement to it beyond its title |
| C-008 | van Hattum et al., Thin Solid Films 494, 13 (2006) | metadata | could not open | none | stays unverified; B-08 stays Cannot Evaluate |
| C-009 | Simurka et al., Chem. Pap. 72, 2143 (2018) | metadata | could not open | none | stays unverified; the experimental ranges in E-05 are marked as not checked |
| C-010 | Bhatt and Chandra, J. Micromech. Microeng. 17, 1066 (2007) | metadata | could not open | none | stays unverified; as C-009 |
| C-011 | Bell and Ley, Phys. Rev. B 37, 8383 (1988) | metadata | could not open | none | stays unverified; the transition near x ≈ 1.5 in E-04 is marked as not checked |
| C-015 | Tomozeiu et al., J. Optoelectron. Adv. Mater. 4, 513 (2002) | none | could not open | none | stays unverified; no identifier found; B-08 stays Cannot Evaluate |
| C-016 | Berg and Nyberg, Thin Solid Films 476, 215 (2005) | metadata | could not open | none | stays unverified; checklist item P-28 stays unverified judgement |
| C-017 | Kohonen, Neural Networks 37, 52 (2013) | metadata | could not open | none | stays unverified; checklist item P-25 stays unverified judgement |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-012, C-013, C-014, C-018 (10 sources).

How each was checked:

- **Records.** The record-lookup script was run on `citations.json`: 17 records match (first author, year and, where the reference gives one, title), and C-015 has no identifier. The Crossref records were fetched again in this phase; volume, pages or article number and authors agree with the references as written. None carries an update notice.
- **C-001** (the paper's Ref. [32]; a Critical finding and seven Major findings rest on it). arXiv:2609.10799v2 was downloaded again and converted to text. Every passage the review quotes was found: "one representative simulation obtained using a physically plausible parameter set" (Sec. 8); "is then kept constant" and "the assumption that the Cu-PC-related defect landscape is effectively established from the onset of memristive-type switching" (Sec. 8); "the values used for the device simulations were chosen to represent capacitive-type devices in the 10^25 m^-3 range" (Sec. 8, directly after the sentence that cites the paper under review, its Ref. [34], for the radial vacancy trend). Table 2 has nine columns, all of which differ between the seven sets. Abrupt switching is 9 × 10^26 m^-3 in Table 2 and 8 × 10^26 m^-3 in Table S3. The simulated oxide thickness is 9.2 nm for all sets; the parametric study varies it from 12.2 to 6.2 nm. The Cu-particle areal density is "approximately 0.30 µm−2". A search of the text found no fitting objective, no parameter uncertainty and no simulation in which the vacancy density alone is varied; individual parameters are described as "calibrated" or "adjusted to reproduce" the curves.
- **Abstract-level sources.** For C-002, C-003, C-004, C-006, C-007, C-012, C-013, C-014 and C-018 the quotation recorded in `citations.json`, and every other phrase the review quotes from these abstracts, was found in the abstract of the Crossref record. C-002's abstract says the layers were made by "an off‐center thermal evaporation method", as section 3 of the synthesis notes.
- **Collection.** A search of all phase files for citation ids, DOIs and URLs found 18 sources, each with an entry. The `used_for` list of every entry equals the set of claim blocks and files in which the id appears.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-07, C-05: map value, 125 W and 50 s, read from Fig. 6b | 0.11-0.14, 0.17-0.21, 0.40-0.48, 0.91-1.11 nm^-3 at r = 0, 20, 30, 50 mm | the same four bins | Fig. 6b on the 300-dpi page render, pixel colour matched to the colour bar (ticks at 10^1, 10^0, 10^-1 are 282.5 px apart) | yes |
| I-1, C-07: the map is the yield-weighted mean of log n_VO | reproduces the map within one bin | 0.11 and 0.56 nm^-3 at r = 0 and 50 mm for 200 W and 50 s, against map bins 0.09-0.11 and 0.49-0.59 | independent reading of Fig. 5 (200 W, 50 s): yields 0.50, 0.15, 0.075, 0.025, 0.08, 0.07, 0.10 at r = 0 and 0.07, 0.12, 0.08, 0.17, 0.23, 0.14, 0.19 at r = 50 mm; exp(Σ Y ln n) with n = 0.03, 0.05, 0.079, 0.3, 0.79, 3, 6 gives exp(-2.185) = 0.112 and exp(-0.573) = 0.564 | yes |
| C-05, C-06: arithmetic mean instead | 1.8 nm^-3 at the 200 W, 50 s edge; 0.7-0.9 at the centre | 1.81 and 0.91 | Σ Y n with the same readings | yes (the centre value is at the top of the stated range) |
| C-06: edge ratio 125 W to 200 W | 1.7-1.9 | 1.95, 1.89, 1.68 | 1.09/0.56, 0.89/0.47, 0.62/0.37 | yes, within the reading uncertainty |
| C-05, I-2: rise of the map from centre to edge | 3- to 9-fold | 3.5 and 8 | 200 W, 100 s: 0.35/0.10; 125 W, 50 s: 1.0/0.125 (bin centres read in this phase) | yes |
| C-03: Eq. (1) with the printed coefficients | 0.139, 0.313, 0.430 nm^-3; mean error 12 % | 0.1395, 0.3125, 0.4297; 12.3 % | 0.5(1 − exp(−32.7(n − 0.02))) at n = 0.03, 0.05, 0.08; errors 74.4 %, 4.2 %, 7.4 % and about 0 for four points, divided by 7 | yes |
| C-03: with n_VO^min = 0.025 | mean error 2.4 % | 2.4 % | values 0.0754, 0.2792, 0.4172; errors 5.7 %, 6.9 %, 4.3 %; sum 16.9 % over 7 | yes |
| E-03, F-04, I-2: MD vacancy count along the simulated radial path | 0.61-0.73 nm^-3 at the centre; 0.49-0.90 at the edge | 0.61-0.73 at x = 1.71, flux ratio 0.5-1; at x = 1.26: 0.75-0.90 (ratio 1 and 0.2), 0.61-0.73 (0.1), 0.49-0.59 (0.07) | Fig. 8a vacancy panel on the 300-dpi render, pixel colour matched to the colour bar (177.5 px per decade) | yes |
| E-03: ion flux at the edge | 7 % of the central value | about 0.08e18 against 1.2e18 m^-2 s^-1 = 7 % | Fig. 7b looked at again | yes |
| E-08: 35 eV against the simulated energies | 25 % above the centre maximum, a factor of two at the edge | 1.25 and 2.06 | 35/28 and 35/17; text p. 12 gives 25-27 eV and up to 17 eV; SI p. 4 gives a peak plasma potential of about 30 V | yes |
| E-06: simulated density against x | rises from 2.20-2.25 to 2.35-2.45 g cm^-3 as x falls from 2.0 to 1.0 | the same direction in every row of the panel | Fig. 8c looked at again; SI p. 5: "the increasing mass density" | yes |
| F-05: rare-region scaling | 88 % at 25 times the area | 87.6 % | pA = −ln(1 − 0.08) = 0.0834; 1 − exp(−25 × 0.0834) = 1 − exp(−2.085) | yes |
| F-05: Cu-particle spacing | 1.8 µm; factor 5-27 | 1.83 µm; 5.5 and 27.4 | 1/sqrt(0.30 µm^-2); 10/1.83 and 50/1.83 | yes |
| F-05: area sensitivity in Fig. 9 | about 0.8 points | about 0.8 | Fig. 9 looked at again (marker for A_device) | yes |
| D-04: growth rate from the ion flux | 0.055 nm/s; 2.7-5.5 nm in 50-100 s | 0.0545 nm/s; 2.7 and 5.5 nm | Si density 2.2e6 g m^-3 / 60.08 g mol^-1 × 6.022e23 = 2.2e28 m^-3; 1.2e18 / 2.2e28 | yes |
| E-04: bond counting | ratio 0.1 at x = 1.67 | 1.667 | (2 − x)/(2x) = 0.1 gives x = 2/1.2 | yes |
| C-01: spread of the co-varied inputs | conductivity over three decades, Poole-Frenkel prefactor over four | factors 1.4e3 and 3.5e4 | 4.13e-3/3e-6 and 8.4e-2/2.4e-6, Table 2 of C-001 | yes |

No number failed to reproduce.

## 3. Quotations

- **Claim texts.** All 48 were matched against the paper's text by the claim-check script: 47 exactly, and E-05 as words only. E-05 was checked by hand: the paper breaks the line after the dash in "1.91–2.38", and the numbers agree.
- **Other quotations.** Every passage in double quotation marks in the six scrutiny files, the synthesis, the methods file, the checklist and the reference files was matched mechanically against the text of the paper and of C-001. Those not matched were checked by hand:
  - found in the paper, split by a line-break hyphen: "manifold-like organization around a finite set of emergent regimes" (p. 8), "correlate with an increased occurrence of capacitive-like and leakage-like functionalities" (p. 11), "a physical origin for the reconstructed defect-state landscape" (p. 18), "plasma-induced gradients in SiOx stoichiometry and the ion-to-deposited-particle ratio" (p. 18), "defect-state representation" (p. 9);
  - found in C-001, split in the same way: "reveals a nonlinear increase in oxygen-vacancy density from the wafer center toward the edge";
  - quotations from abstracts and titles of other sources: checked against the Crossref records (section 1).
- None was found to be inexact or mislocated.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks by the script, before and after the corrections; it reported no problem. The Appendix A table of the synthesis was compared with the blocks for the 16 claims in scope and agreed, apart from the row for C-07, which was changed together with its block (section 6). The counts in section 9 of the synthesis were updated. Each of the 14 Critical or Major claims appears in exactly one issue heading of section 3 (I-1: five; I-2: six; I-3: two; I-4: one).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | The parameter sets are "physically plausible" (p. 25) and motivated by microscopy [31]; the variables are declared "effective latent descriptors" (p. 26); the model reproduces the curves (Fig. 4c) | yes, in the block: motivation does not make an assumption a finding. Checked again in C-001: no fit, no run varying vacancy density alone, the Cu plateau called an "assumption" | none. Re-rated: a headline claim for which neither coupling was measured or inferred, so no narrower form of a coupling stands; Critical by the rubric's rule | — |
| C-01 (Major) | "Inverse modelling" is meant loosely, as reproducing curves by simulation; p. 26 states the caveat | yes: the narrower statement (an ordinal label within the model) is given | none. Re-rated: headline, narrower form stands; Major | — |
| C-02 (Major) | Fig. 6a caption: the densities are those "required by CIC device-level simulations" | yes: C-001 calls the plateau an assumption and offers one representative set per class | none | — |
| C-07 (Major) | The paper states that the map is obtained by weighting the class values with the observed yields, so the sentence is true as written | no: the block presented the construction as the reviewer's discovery and did not mention the paper's statement | verdict lowered from Unsupported to Partially Supported; confidence High to Medium, since the literature half rests on one abstract and one record. Severity re-rated and kept at Major: the abstract (C-04) and Sec. IV p. 18 (F-04) go on to treat the map as a separate result, so the stated construction is ignored by the conclusions | Sec. II B p. 9-10: "By weighting the regime-specific defect states (densities) with the experimentally observed cluster yield distributions, an ensemble averaged defect state expectation value is obtained for each process condition." The narrower statement that survives: the map agrees with the yields by construction |
| C-08 (Major) | The descriptor is effective (p. 26), so film thickness may be folded into it; the sentence describes Fig. 6b | yes: the block notes that the parameter sets were made for one thickness. Confirmed in C-001: thickness is a separate input, 9.2 nm for all seven sets | none. Re-rated: Sec. IV p. 18 says deposition time modulates "the resulting defect-state distributions", a conclusion that must be narrowed; Major | — |
| C-09 (Major) | The paper writes "suggests" and says the transport mechanisms "remain to be resolved" (p. 17) | yes: the hedge concerns the mechanism; the "observed" coupling it interprets is an input assumption | none | — |
| D-01 (Major) | The sentence reports simulation output accurately, and the rate mismatch is disclosed (p. 13) | yes: the block grants the description and judges the use of the values as film composition in Sec. III p. 16 and Sec. IV p. 18 | none. The disclosed limitation is ignored by the conclusions, so it is not capped at Minor | — |
| D-03 (Major) | The statement is an expectation, and stoichiometry is a ratio | yes: the paper attributes the mismatch "primarily" to the sputtering yield, that is to the Si flux, which enters the O-to-Si arrival balance (p. 12-13) | none | — |
| E-03 (Major) | The claim is only of "qualitative" consistency between ranges, "despite the fundamentally different physical descriptions" | yes: the ranges do overlap, hence Partially Supported; the profile comparison was repeated in this phase (section 2) | none. Re-rated: it is the paper's only forward-reverse comparison and the link in F-01 depends on it; Major | — |
| F-04 (Major) | The origin is meant qualitatively: the composition gradient crosses the transition near x ≈ 1.7 | yes: the simulated centre, 1.71, sits at the crossover, and the defect counts are flat along the path | none | — |
| F-01 (Major) | A framework is a way of working; Fig. 3 shows the connections | yes: each link is examined; the statistical part is credited | none. Headline, narrower form stands; Major | — |
| F-02 (Major) | Class probabilities are shown, which is what "probabilistic" means | yes: that half is credited (B-06); the cascade through defect formation is not shown at any level | none | — |
| F-03 (Major) | Radial position is shown to dominate (Fig. 9), and reactive sputtering generally gives such gradients | yes: dominance is credited (B-01); the mechanism rests on the unvalidated simulation, with thickness and Cu-dose gradients not excluded | none | — |
| F-05 (Major) | The abstract says "is argued"; "several orders of magnitude" refers to atomic-scale correlation lengths, not to Cu-particle spacing | in part: the hedge is noted, but the review set the Cu-particle spacing against a statement about defect-correlation lengths, which the paper does not equate | answered with evidence, and the wording corrected (section 6, no. 3): for nanometre-scale correlations the paper's statement holds, and averaging over that many subdomains then removes device-to-device spread, which strengthens form (a) of the test. Verdict and severity unchanged | — |
| E-06 (Contradicted, Minor) | The sentence may mean only that density depends on composition | yes, in the block; Fig. 8c and SI p. 5 show the opposite sign to the "reductions in density" named | none | — |
| E-08 (Contradicted, Minor) | "Based on" need not mean "equal to"; an allowance may be included | yes, in the block: the substrate is grounded and the peak plasma potential is about 30 V; the caption calls 35 eV the mean energy | none | — |

No severity was changed. One verdict was changed (C-07).

A note on wording, not a correction: the review calls the parameter sets "hand-chosen". C-001's words are "chosen to represent", "calibrated" and "adjusted to reproduce"; it describes no fitting procedure. The review's word is an inference from that absence and was left as it is.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The C-07 block and item 2 of I-1 presented the dependence of Fig. 6b on the Fig. 5 yields as found by the reviewer, without saying that the paper states this construction itself (p. 9-10). With that statement the first half of the claim is true as written, by construction | The paper's sentence is quoted at the head of group C, in the C-07 block and in I-1; the reviewer's check is described as confirming the construction and identifying the kind of mean. C-07 re-judged: Partially Supported, Major, Medium; basis extended by "Sec. II B p. 9-10"; summary line rewritten | `03_scrutiny/group_C.md`, `06_synthesis.md` (summary, I-1, section 9 counts, Appendix A), `claims.json` (rebuilt) | C-07 | yes: Unsupported to Partially Supported |
| 2 | Verdict counts no longer matched after no. 1 | 23 Partially Supported and 8 Unsupported in section 9 of the synthesis; group C summary updated | `06_synthesis.md`, `03_scrutiny/group_C.md` | none | no |
| 3 | F-05 and I-4 set the Cu-particle spacing (1.8 µm, a factor of 5-27 below the device side) against the paper's statement about "defect-correlation lengths" and concluded "not several orders of magnitude". The paper names no length, and for atomic-scale correlations its statement would hold | Both passages now say that the Cu-particle spacing is the one heterogeneity scale that could be found, that the paper's statement would hold for nanometre-scale correlations, and that averaging would then leave almost no spread between devices | `03_scrutiny/group_F.md`, `06_synthesis.md` (I-4) | F-05 | no |
| 4 | `citations.json` did not record the Phase 7 check | A sentence added to the note of each confirmed and each record-only entry; statuses, access levels, quotations and `used_for` lists unchanged | `citations.json` | none | no |
| 5 | `run.json` to be completed | `review.finished` set from the system clock (`date -u +%F`: 2026-12-20); `citation_verification` partial and `verification_context` separate confirmed | `run.json` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.

Final counts: 14 Supported, 23 Partially Supported, 8 Unsupported, 2 Contradicted, 1 Cannot Evaluate; 1 Critical, 13 Major, 20 Minor.

Sources still unverified and the statements that rest on them:

- C-005 (Ref. [34]) and, at abstract level only, C-004 (Ref. [33]): whether earlier studies show vacancy density controlling the transition between regimes, the second half of C-07. The verdict on C-07 does not rest on them.
- C-008 and C-015 (Refs. [58], [59]): B-08, which is Cannot Evaluate for that reason.
- C-009 and C-010 (Refs. [38], [39]): the experimental density and stress ranges quoted in E-05.
- C-011 (Ref. [43]): the transition near x ≈ 1.5 mentioned in E-04.
- C-016 (Ref. [14]) and C-017: the checklist benchmarks for reactive sputtering (P-28) and for cluster validation (P-25), which are unverified judgement.

No Critical severity and no Contradicted verdict rests on an unverified source: C-04 rests on the paper and on C-001 (full text); E-06 and E-08 rest on the paper's own figures and text.

Not checked in this phase: the 32 Minor or Supported claims beyond the searches above; the figure readings behind Minor findings (Fig. 4, Fig. S2, the stress panel of Fig. S7); 28 of the 32 points of the Fig. 6b reproduction (four were re-read from the map, and two were recomputed from an independent reading of Fig. 5); the dangling-bond and non-bridging-oxygen values in E-03; and the record checks of the references that are not in the citations table.
