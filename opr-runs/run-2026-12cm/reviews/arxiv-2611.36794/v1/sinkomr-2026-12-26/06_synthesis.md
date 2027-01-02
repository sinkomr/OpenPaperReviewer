# Review of "Size asymmetry and dynamic cluster persistence in quasi-two-dimensional colloids with competitive interactions"

| | |
|---|---|
| Paper | arXiv:2611.36794, v1 |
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

The paper simulates binary colloid monolayers with short-range attraction and field-tunable dipolar repulsion at seven radius ratios, and adds microscopy and SEM of four experimental mixtures. The geometry behind the 2:1 "magic" ratio is right, and the simulations show a persistence time that varies nonmonotonically with size ratio, longest (or tied) at 0.50, where square S1 motifs appear. The links offered to explain this are weaker than written. The curvature-persistence anticorrelation is a pooled one that does not appear at fixed field strength 1, where composition changes give the opposite sign; the motif correlations pool conditions too. The experiments are single images of unmatched samples, and they show clusters surviving at high field at a ratio other than 2:1. The most important reason is that pooled correlations are read as saying what controls persistence.

**In plain language.** The paper asks which mix of small and large beads keeps its clumps longest when a magnet pushes the beads apart. Computer simulations suggest a 2:1 size ratio is special. The statistical links offered to explain this are weaker than stated, and the laboratory pictures illustrate the idea without proving it.

## 2. What the paper establishes

- The pair potentials give a crossover in which large-small attraction is the deepest at high field (A-01), and a 2:1 radius ratio in this tilted-contact geometry corresponds to the S1 magic ratio (A-02).
- In the simulations, S1 squares appear essentially only at 0.50 (B-03), hexagonal large-particle order with or without small interstitials dominates at high asymmetry (B-04), and small particles segregate as the ratio falls (B-02).
- Persistence varies nonmonotonically with size ratio and is longest, or tied longest, at 0.50 in every composition and field strength shown (D-03). The 0.50 series comes from earlier work.
- Mean curvature drops at 0.50 and small particles are generally more positive than large ones (C-01, C-02).
- At field strength 1, mixtures with mostly large particles have the longest persistence at every ratio and lose it fastest as the field rises (D-04).
- Particle sizes are characterized with histograms (F-01). In-situ imaging over four measured fields plainly shows the large domains of the 0.76 sample breaking up.
- Motif assignment is exclusive by construction (A-05), and the potentials and cutoffs are written out consistently.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The curvature anticorrelation comes from pooling (E-04, E-05)

The abstract's strong anticorrelation is given only as three pooled ρ values (−0.89, −0.78, −0.76) with no scatter plot. At ε̃m = 1 both quantities can be read from Figs. 6, 7 and S14. Over 21 state points this review finds ρ = +0.27 for total curvature, and +0.71 without the 0.50 points. At all seven ratios the mostly-large mixture has both higher curvature and longer persistence than the mostly-small one (at 0.50: 0.30 and about 515, against 0.16 and about 52). The abstract's words "across the simulated dataset" hold as a pooled statement, but curvature is not a general predictor of faster exchange; the pooled value is likely set mainly by ε̃m, which itself correlates at −0.76. Resolution: show τ̃char against curvature coloured by ε̃m, with correlations at fixed ε̃m.

#### I-2: Motif-persistence correlations (E-01)

The correlations for hexagonal large-particle order (0.69) and S1 (0.50) pool over field strength, composition and ratio. At field strength 1 the hexagonal-order value is still about 0.69 across the 21 state points (fractions estimated from Fig. 5), so field strength is not the only cause; within each composition it is negative (about −0.3 to −0.45), and hexagonal order is lowest at 0.50, where persistence is highest. So it does not explain the size-ratio effect. Motifs cover only a few per cent of particles. Resolution: correlations at fixed field and composition, with numbers of points.

#### I-3: The experiments do not establish the size-ratio effect (F-02, F-06, F-07)

The area fraction is said to be fixed near 0.4, but the 0.52 images are far sparser than the others. The large particle evidently differs between samples (2.21 or 1.50 µm, inferred from the ratios), so equal gauss means dipolar energies differing by about 3.2 in the large-large pair. The ranking of resilience rests on one still image per condition, and by eye the 0.31 clusters change less with field than the 0.52 ones. No ferrofluid concentration, waiting time or replicate is given. Resolution: matched loading, cluster-size statistics against field with replicates, and an ε̃m estimate per sample.

#### I-4: "Clusters dissociate except at 2:1" (F-08)

Fig. 10(b) shows many compact clusters at 31 G for ratio 0.31. In the simulations the mostly-large 2:1 mixture is also largely dispersed at ε̃m = 5 (Fig. 4). What stands is narrower: in the simulations, the 2:1 mixtures with equal or mostly small particles keep mixed clusters where other ratios mostly do not.

## 4. Minor and cosmetic points

- The SEM outline sizes do not match the particle list: about 3.0 µm "large" in Fig. 9(c) and about 0.8 µm "small" in 9(a,d), against populations of 0.47-2.21 µm (F-03).
- Fig. 9(b) does not show the T2 arrangement of Fig. S16(c) (F-04).
- About half of the plotted persistence times are a floor value, not a 1/e crossing: many curves in Figs. S9-S14 are below 1/e at the first lag, yet τ̃char = 1 is plotted (43 of 90 points in Fig. 7). The lag axis appears to count saved frames, not τ (saving every 4 τ, p. 8). Mark limits and state the unit (D-01).
- The 0.50 times come from reference 37, read as abstract only; no 0.50 decay curves are shown, and Fig. 7 omits ratio 0.85, which ties with 0.50 at field strength 1 in the mostly-small mixture (D-03).
- The conclusions list T1 among the correlated motifs, while Fig. 8 gives about 0.06 and p. 22 calls it insignificant (E-02).
- ε̃d calibration rests on reference 37, unread (A-03); the 0.50 study is attributed to reference 46 on p. 10 but to 37 elsewhere (A-04).
- Persistence of clusters to higher field "across the size ratios" is visible mainly at 0.50 (B-01).
- H2 exceeds hexagonal order at 0.65 in the equal mixture (B-05); the square-order preference from ψ4 is weak in the mostly-small mixture (B-06).
- No force distribution supports "more evenly distributed force network" (C-03).
- The decrease with field is shown only down to the floor (D-02); the high-field ordering by composition rests on 0.50 alone (D-05).
- One ρ exceeds the stated 0.16 bound and H2 is not mentioned (E-03, cosmetic).
- Smaller clusters at higher field are clear for 0.21, weak for 0.31 (F-05).
- No data or code is provided despite the statement (G-01); ãd is not given; ratio 0.15 appears in Fig. 6 but not in the methods.

## 6. References

Reference 30 (read in full as a preprint) supports the motif catalogue; it concerns hard disks at infinite pressure. Reference 18 (read in full) supports the experimental platform for one particle size. Reference 45 (abstract) supports the platform; it carries a correction notice whose content was not read. References 37, 46 and 20 could be read only as abstracts, which do not settle the statements attached to them.

## 7. Methods

The potentials, geometry and system size are sound, as is the use of a rank correlation for times spanning decades. Gaps: censored persistence times; a mixed provenance for one series; pooled correlations; unstated depletant size and small-particle friction; unmatched and unquantified microscopy; SEM of dried droplets; no data or code.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Plot τ̃char against curvature and against each motif fraction at fixed ε̃m and composition (I-1, I-2).
2. For each experimental ratio: particle pair, measured area fraction, ε̃m estimate, and cluster size against field with replicates (I-3, I-4).
3. Re-save fast state points finely, state the time unit, mark limits.
4. Show the ãS = 0.50 decay curves from the same pipeline, add 0.85 to Fig. 7, and give repeats.
5. Calibrate Fig. 9 and report motif counts from in-fluid images.
6. Deposit inputs, code, derived tables and raw images.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: 2:1 projects to the S1 magic ratio | established |
| D-03: nonmonotonic persistence, slowest at 2:1 | established |
| E-01: persistence correlates with close-packed or enclosing motifs | established in part |
| E-04: persistence anticorrelates with curvature across the dataset | established in part |
| F-07: experiments and BD establish nonmonotonic field effects | established in part |
| F-08: clusters dissociate at high field except at 2:1 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LS deepest well at high field | 1 | Supported | none | High |
| A-02 | 2:1 maps to S1 magic ratio | 1 | Supported | none | High |
| A-03 | ε̃d = 7.5 matched to experiment | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | 0.50 studied in ref. 46 | 1 | Cannot Evaluate | Minor | Low |
| A-05 | unique motif assignment | 1 | Supported | none | Medium |
| B-01 | mixed clusters persist to higher field | 2 | Partially Supported | Minor | Medium |
| B-02 | segregation at small ratio | 1 | Supported | none | Medium |
| B-03 | S1 only near 0.50 | 2 | Supported | none | High |
| B-04 | HexL or T1 at high asymmetry | 1 | Supported | none | High |
| B-05 | HexL or HexS at low asymmetry | 1 | Partially Supported | Minor | High |
| B-06 | strong square order at 0.50 | 2 | Partially Supported | Minor | Medium |
| C-01 | S curvature above L | 2 | Supported | none | High |
| C-02 | curvature drop at 0.50 | 2 | Supported | none | Medium |
| C-03 | more even force network | 2 | Unsupported | Minor | Medium |
| D-01 | τ̃char is the 1/e time | 1 | Contradicted | Minor | High |
| D-02 | τ̃char falls with field | 1 | Partially Supported | Minor | High |
| D-03 | nonmonotonic, slowest at 2:1 | 2 | Supported | none | Medium |
| D-04 | mostly-L longest and most sensitive | 2 | Supported | none | Medium |
| D-05 | mostly-S ordering at low and high field | 2 | Partially Supported | Minor | High |
| E-01 | motifs correlate with persistence | 2 | Partially Supported | Major | Medium |
| E-02 | HexL, S1 and T1 correlate | 2 | Contradicted | Minor | High |
| E-03 | other motifs at most 0.16 | 1 | Partially Supported | Cosmetic | Medium |
| E-04 | anticorrelation with curvature | 2 | Partially Supported | Major | Medium |
| E-05 | higher curvature means faster exchange | 2 | Partially Supported | Major | High |
| F-01 | particle diameters | 1 | Supported | none | Medium |
| F-02 | area fraction fixed at 0.4 | 1 | Contradicted | Major | Medium |
| F-03 | SEM shows simulated motifs | 2 | Partially Supported | Minor | Medium |
| F-04 | Fig. 9(b) is complex T2 | 2 | Unsupported | Minor | Medium |
| F-05 | smaller clusters at high field, 0.21 and 0.31 | 1 | Partially Supported | Minor | Medium |
| F-06 | 0.52 most resilient | 2 | Unsupported | Major | Medium |
| F-07 | experiment and BD establish the effect | 2 | Partially Supported | Major | Medium |
| F-08 | dissociation except at 2:1 | 2 | Partially Supported | Major | High |
| G-01 | data and code in the paper | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Al Harraq et al. 2022 | full_text | confirmed |
| C-002 | Fayen et al. 2020 | full_text | confirmed |
| C-003 | Yeh et al. 2026 | abstract | unverified |
| C-004 | Gauri et al. 2023 | abstract | confirmed |
| C-005 | Yeh et al. 2025 | abstract | unverified |
| C-006 | Likos and Henley 1993 | abstract | unverified |
| C-007 | Hallstrom et al. 2026 (record check only) | metadata | unverified |
| C-008 | Correction to Gauri et al. (record only) | metadata | unverified |

## Appendix C: Limits of this review

- References 37, 46, 45 and 20 were read as abstracts only; the statements on what 37, 46 and 20 show remain unverified. Publisher pages refused automated access and the ChemRxiv and NSF repository hosts were not allowed by the session's network settings.
- The content of the correction to reference 45 was not read.
- Values were read from plots (about ±5 % for times, ±0.005 for curvature, ±5 % for SEM outlines; motif fractions from colour shades are rougher). The correlations recomputed here cover ε̃m = 1 only.
- The area-fraction estimate is a rough threshold on compressed images; the finding rests on the visible contrast between rows.
- Which particle populations form each experimental ratio is inferred from the diameters.
- No simulation was rerun; no data or code was available.
- The ad hoc checklist items other than P-19 rest on unverified judgement.
