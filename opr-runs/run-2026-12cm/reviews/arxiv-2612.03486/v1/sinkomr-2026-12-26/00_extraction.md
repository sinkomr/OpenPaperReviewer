# Phase 0: Extraction

## Bibliographic header

- Title: Pure-Shear Elastomeric Fracture Testing Simplified: Do We Really Need a Pristine Sample?
- Authors: Mohammad Shojaeifard, Mattia Bacca
- Venue: arXiv preprint. Identifier: arXiv:2612.03486, version v1 (listing date 2026/12/02). Public: yes.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.03486v1), fetched in this run, showed no withdrawal or correction notice. No ancillary files.

## Abstract (verbatim from the PDF; the listing differs only in writing "percent" for "%")

Conventional pure-shear testing of elastomers requires two specimens: a notched one to identify the critical stretch λc at crack propagation and a pristine one to characterize the elastic response. But is the pristine specimen truly necessary, or can toughness be accurately determined using only a notched specimen? Here, we propose four alternatives: (1) integration of the notched nominal stress–displacement response; (2) reconstruction of the pristine response through model fitting (using incompressible Ogden) over the first 50% of critical extension; and (3–4) two analytical estimates based on the critical nominal stress measured in the notched specimen. We test these methods on Ecoflex 00-30, Mold Star 16, and PDMS 15:1 against the conventional two-specimen reference method (0). Using pulling force normalized by the undeformed cross-sectional area of the remaining ligament, the notched and pristine stress responses closely overlap over most of the critical extension but depart near fracture. Method (2) addresses this discrepancy by extrapolating the undamaged elastic response. Methods (1) and (2) estimate toughness within 11% and 9% of the reference, respectively, while method (3) remains within 20%. Method (4), a large-stretch analytical approximation, estimates toughness within 20% of the reference for highly extensible elastomers but is not applicable to materials exhibiting relatively small critical stretches, such as PDMS. This study provides a framework for the simplified estimation of elastomeric toughness with reduced material consumption.

## Figures, tables, equations

- Fig. 1 (p. 5): Ecoflex 30 nominal stress vs displacement (left) and vs stretch, log-log (center), pristine and a = 10, 12.5, 15 mm. Read at 197 ppi (embedded image): δc ≈ 10.67 ± 0.1 mm, λc ≈ 3.67 ± 0.04, S'c ≈ 101 ± 2 kPa, Sc ≈ 121 ± 2 kPa.
- Fig. 2 (p. 6): schematic; H plus 25 mm gripped at each end.
- Fig. 3 (p. 8): relative deviation of methods (0)-(4) from the material mean reference. Γref = 0.68, 3.275, 0.265 kJ/m2; SD = 5.95, 1.90, 1.61 %. Readings ±0.3 %: method (1) from -1.2 to -10.5 %; (2) +4.9 to -8.7 % (Ecoflex), -1.2 to -5.2 % (Mold Star), +1.3 to -4.7 % (PDMS); (3) down to -19.3 % (Ecoflex a = 15) and -14.8 % (PDMS a = 10); (4) -10.7 to +3.8 %. Circles carry error bars (PDMS about ±7.5 %) that are not defined.
- Fig. S1 (p. 12): Mold Star 16: δc ≈ 8.8 mm, λc ≈ 3.2. PDMS 15:1: δc ≈ 1.40 ± 0.03 mm, λc ≈ 1.35 ± 0.01, S'c ≈ 224 ± 3 kPa, Sc ≈ 250 ± 3 kPa; pristine curve ends at δ ≈ 2.0 mm and λ ≈ 1.50; notched curves end at δ ≈ 4.2 mm and λ ≈ 2.05.
- Table S1 (p. 11): μ (kPa), α, toughness error: Ecoflex pure shear 25.9±0.9, 2.33±0.05; uniaxial 27.0, 2.40, 6.3 %; indentation 26.7, 2.64, 20.9 %. Mold Star 133.9±2.4, 2.71±0.02; 140.0, 3.10, 25.8 %; 143.3, 3.19, 35.8 %. PDMS 284.5±4.8; uniaxial 326.7, 11.9 %.
- Eqs. (1)-(5) (pp. 2-3): definitions, G = Hψ. Eq. (6): method (1). Eqs. (7)-(11): one-term Ogden, method (2). Eqs. (12)-(13): method (3). Eq. (14): large-stretch asymptote. Eq. (15): method (4). Eqs. (16)-(19) (pp. 5-6): small-stretch expansion.

## Methods

- Materials (p. 6): Ecoflex 00-30 (1:1, cured RT 24 h), Mold Star 16 Fast (1:1, RT 24 h), Sylgard 184 PDMS 15:1 (60 °C, 8 h, then at least 12 h at RT).
- Specimens (p. 7): width 45 mm, thickness 1.4 mm; H = 4 mm (Ecoflex, Mold Star), 5 mm (PDMS); 25 mm gripped regions bonded to rigid plates; razor notches 10, 12.5, 15 mm and pristine. Instron, 0.05 mm/s.
- Analysis: λc at the peak of notched nominal stress (p. 3). Method (2): least squares on Eq. (10), 1 ≤ λ ≤ 1 + 0.5(λc - 1) (p. 3). PDMS uses Eqs. (18)-(19) (p. 8).
- Sample lists: abstract, methods, results, conclusion name the same three materials; figures show all three.
- Not stated: number of specimens per material and notch length; meaning of the error bars in Fig. 3; load-cell capacity and calibration; how H and thickness were measured; which α is used in methods (3) and (4); how δ = 0 (slack, toe) was set; fitting weights and initial values; data or code location.

## Supplementary material

Table S1 and Fig. S1 are included in the PDF (pp. 11-12). Nothing referenced is missing.

## Data and code availability

No statement.

## Headline claims

1. Notched and pristine stress responses overlap over most of the critical extension and depart near fracture (abstract). Tier 2.
2. Methods (1) and (2) estimate toughness within 11 % and 9 % of the reference (abstract). Tier 2.
3. Method (3) remains within 20 % (abstract). Tier 2.
4. Method (4) is within 20 % for highly extensible elastomers (abstract). Tier 2.
5. Method (4) is not applicable to PDMS (abstract). Tier 1.
6. The study provides a framework for simplified toughness estimation with less material (abstract). Tier 2.

## Open questions

- Q-1: Do the PDMS plots (δ and λ axes) agree with the stated H = 5 mm? (pp. 7, 12)
- Q-2: How many specimens were tested, and what are the Fig. 3 error bars? (p. 8)
- Q-3: Which α enters methods (3) and (4), and does obtaining it need the fit of method (2)? (pp. 4, 8)
- Q-4: Is the better agreement of method (4) over method (3) more than cancellation of two errors? (p. 7)
- Q-5: Was crack onset checked against the force peak? (p. 3)
- Q-6: How sensitive is method (2) to the 50 % fitting limit? (p. 3)
- Q-7: Are literature parameters from comparably prepared material? (p. 8)
- Q-8: Does the α-independent truncation at λc = 1.35 carry a stated size of error? (p. 5)

No text addressed to a reviewer or an AI system was found. The paper declares use of ChatGPT for manuscript editing and analysis scripts (p. 9).
