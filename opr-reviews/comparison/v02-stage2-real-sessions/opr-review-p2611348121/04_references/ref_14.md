# Reference [14]: Asaad et al., Nature 579, 205 (2020)

**Why it is on the reading list.** Main outside support for claim F-05 (Phase 1 reading list: sole support for the statement about electrostatic triangulation of donors).

## 1. Record

Record check: matches. Title "Coherent electrical control of a single high-spin nucleus in silicon", Nature 579, 205 to 209, published 11 March 2020, doi:10.1038/s41586-020-2057-7 (Crossref record opened in this run); first author and all 15 author surnames agree with the reference text. The arXiv version is arXiv:1906.01086v1 (3 June 2019), and its journal reference field gives the same Nature citation.
Notices on the source: none found. The Crossref record carries no update, correction or retraction field (checked in this run); I did not search for notices elsewhere.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/1906.01086 (PDF https://arxiv.org/pdf/1906.01086, 56 pages: main text, Methods, Extended Data and Supplementary Information, including SI section S7.1.2 "Donor triangulation" and Fig. S13). The publisher page https://www.nature.com/articles/s41586-020-2057-7 was also opened, and its Extended Data Fig. 4 caption matches the arXiv one. All analysis below is from the arXiv text; I did not compare the two versions line by line, so any change made during peer review is unchecked. The downloaded PDF was converted with pdftotext and the page with Fig. S13 was read as an image.

## 3. What the source reports

- System, material or population: one implanted 123Sb donor in an isotopically enriched 28Si MOS nanostructure (8 nm SiO2 gate oxide, Al gates in two layers, a nearby single-electron transistor, SET). The paper's subject is electrical (nuclear electric resonance) control of the donor's nuclear spin. The position of the donor is a modelling input, not the headline result.
- Method: the donor's ionization (charge-transition) lines are seen as shifts of SET Coulomb peaks in gate-voltage maps. Along such a line the electrostatic potential at the donor is constant, so the ratio of the voltage changes on two gates equals the ratio of their capacitive couplings to the donor (SI Eqs. 29 to 31). Four such measured slopes (donor gates DFL, DFR, DBL and DBR, each against the plunger PL) are compared with slopes simulated in COMSOL for each trial position (SI Eqs. 33 and 34), using a least-squares probability density with a slope uncertainty set by a 1 degree angle error. The two-dimensional electron gas is replaced by a 1 nm metallic layer, a choice checked against one Thomas-Fermi calculation in one geometry. The triangulation density is then multiplied by the ion-implantation depth profile (mean 2.5 nm below the interface, standard deviation 2.6 nm) to give the final position probability (SI Eq. 35).
- Conditions or regime: planar gate layout, donor within a few nm of the Si/SiO2 interface, gate-to-donor distance of order tens of nm. The donor is known in advance to lie inside a 90 nm by 90 nm implantation window.
- Main results on position: best estimate (x, z) = (13 nm, 8 nm), depth 5 nm below the interface, with 68 % and 95 % confidence contours plotted (Fig. S13 and Extended Data Fig. 4). The text gives no numerical extent for the contours. Read by eye from Fig. S13, the triangulation alone gives lateral 68 % contours of order 10 nm and a vertical extent of tens of nm, reaching the bottom of the plotted 40 nm range. With the implantation prior the contours shrink to a few nm vertically and roughly ten nm laterally. These sizes are my reading of the plots, not values stated by the authors. The position is then used to predict the quadrupole splitting map and the electric-field response; at the triangulated position the three fitted R14 constants differ by about an order of magnitude (10, 1.7 and 0.7 x 10^12 per m), which the authors call "a remarkable achievement" given there are no free parameters.
- Limitations its authors state: the method has "low resolving power" in the vertical direction because of the planar gate layout, and the depth is constrained only by multiplying in the implantation profile. Further narrowing (for example from donor-SET tunnel coupling) "were not adopted here". I found no independent measurement of the donor position in the paper that would test the triangulated value.

Supporting quotation (within the rubric's limit): "The allows us to triangulate the location of the donor by comparing the experimental ratios of different gate capacitances with electrostatic COMSOL simulations." (SI section S7.1.2; the typo "The allows" is in the source)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Introduction, p. 1: "Related electrostatic triangulation methods have also been used to locate individual donors in silicon [14]." This is the only place [14] is cited. | That an electrostatic-triangulation method has been used to locate individual donors in silicon. | F-05 |

The sentence stands next to the paper's novelty statement (F-01, F-02, F-06). Nothing in the paper relies on [14] for a number or a method detail, so those claims do not depend on it.

## 5. Alignment

- Same system, material or population? Partly. [14] locates an implanted Sb donor (a known dopant, in an MOS device with SiO2 and Al gates). The paper under review locates a charge fluctuator, a defect of unknown location, in a Si/SiGe heterostructure. The paper's sentence says "donors in silicon" and is accurate about that.
- Same regime (temperature, scale, geometry, dose, population)? Similar in kind: nm-scale localization using several gate couplings and a finite-element electrostatic model. The differences are the planar single-layer MOS stack versus a buried quantum well, and a donor limited to the implantation window and depth profile.
- Same quantity? Partly. [14] uses only ratios of gate-to-donor coupling slopes from four gate pairs, found from the donor ionization lines. The paper under review uses absolute detuning lever arms (taken from Ref. [15]) together with the sensing-dot chemical-potential shift, six observables in all, plus a dipole orientation and magnitude. Both are electrostatic inversions of gate lever-arm data.
- Experiment or theory, and does the paper treat it as the right one? Experiment compared with electrostatic simulation. The paper under review calls it a "related" method, which fits.
- Does the source report the opposite, or a null result? No. It does not validate the position independently, and it needed the implantation prior to fix the depth. The sentence in the paper does not say anything about precision, so nothing in it conflicts with those points.

## 6. Citation verdict

Supports

## 7. Consequence

F-05: the cited statement is supported as written; the citation verdict does not change the claim's verdict. For the F-05 reasoning, it should be recorded that [14] uses triangulation to place a single implanted Sb donor as one input to a model of its quadrupole interaction, with lateral resolution of order 10 nm and vertical resolution that depends on a prior, and that the position is not independently validated. This weakens neither F-05 nor any other claim. It means [14] gives no precision benchmark against which to compare the paper under review's localization (D-01, E-02), so any statement that the paper's localization is "comparable" to [14] would be unsupported. No change is needed to the novelty framing (F-01, F-02, F-06): [14] does not locate a defect of unknown position or a charge fluctuator. No Phase 3 file was edited.

Citation id in the citations table: C-004
