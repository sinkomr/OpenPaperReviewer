# Source brought in by the review: A. Bachleitner-Hofmann, B. Bergmair, T. Schrefl, A. Satz, D. Suess, "Grain structure dependence of coercivity in thin films", arXiv:1610.03630v3

**Why it is on the reading list.** A Major finding rests on it: C-02 and F-03 (the paper dismisses a grain-size origin of the coercivity pattern because "D changes by only about 30%" while HC varies "almost fivefold"). The paper cites Herzer, IEEE Trans. Magn. 26, 1397 (1990) [45] for the random-anisotropy model; the full text of [45] was not reachable, so this open full-text source, which reviews and applies Herzer's model, was read instead.

## 1. Record

Record check: matches as an arXiv e-print (arXiv:1610.03630v3, physics.comp-ph, 15 Dec 2016; authors and title as above, from the arXiv listing and the PDF).
Notices on the source: none seen on the arXiv abstract page.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/1610.03630v3 (downloaded and read in this run).

## 3. What the source reports

- System, material or population: finite-element micromagnetic simulation of 200 nm × 1200 nm × 5 nm nanocrystalline thin-film elements, grain sizes 5–60 nm, with an extended random-anisotropy model for interpretation.
- Method: granular finite-element models with lognormal grain distributions; hysteresis calculations along easy and hard axes; analytical random-anisotropy model, bulk (3D) and film (2D) forms.
- Conditions or regime: the source states that in the random-anisotropy model, when D is below the exchange length the effective anisotropy is strongly reduced and "the coercive field strongly depends on the nanocrystalline grain size D".
- Main results: in the bulk model ⟨K⟩ ∝ D^6, "the well known D^6 law"; for films where thickness is at most the grain size the averaging is 2D and ⟨K⟩ ∝ D² (the source notes an experimental exponent of 1.5 in a cited study); coercivity "should reach a maximum when average grain size and exchange length are equal".
- Limitations its authors state: results for large grains depend on few grains per model; the exchange length in thin films is not well defined; shape anisotropy adds an independent contribution.

Supporting quotation: "which has been extensively studied and experimentally verified by Herzer" (in the passage giving the D^6 law for bulk materials); "coercive fields should reach a maximum when average grain size and exchange length are equal" (section on exchange length in thin films).

## 4. How the paper uses it (the source is not cited by the paper; the comparison is to the paper's argument)

| Passage in the paper (location) | What the paper says | Claim ids |
|---|---|---|
| Sec. 3.2.2, p. 7: "D changes by only about 30% across the series, whereas HC at 175 K varies almost fivefold and non-monotonically. The thickness dependence of the coercivity is therefore more likely to arise from the interfaces." | A 30% change in D cannot account for a fivefold change in HC | C-02, F-03 |

## 5. Alignment

- Same system? No: simulated soft-magnetic CoFe-like films with other parameters; the relevance is the scaling of the model, which the paper itself invokes (it quotes L0 ≈ 6 nm and says D is comparable to L0).
- Same regime? The paper's grains (3–5 nm lateral, 5–6.6 nm apparent crystallite size) are at or below L0 ≈ 6 nm, the regime where the model predicts a steep dependence on D.
- Same quantity? Coercivity versus grain size.
- Experiment or theory? Simulation plus analytical model; a quantitative prediction for this stack would need its own parameters.
- Opposite or null result? Not applicable: the source does not address Co/Ir/Co.

## 6. Citation verdict

Not applicable as a citation by the paper. As a check on the paper's argument: with D^6 scaling (bulk) a 30% change in D gives a factor (6.57/4.98)^6 ≈ 5.3; with D² scaling (2D films) a factor of about 1.7; with the exponent of 1.5 mentioned in the source a factor of about 1.5. The film thickness here (magnetic layers of 2–9 nm against grains of 3–5 nm) sits between the 2D and 3D cases, so the argument "30% cannot give a fivefold change" is decisive only for the 2D exponent and not for the 3D one. The source also gives a maximum of HC at D equal to the exchange length, a non-monotonic dependence of the kind observed.

## 7. Consequence

C-02 Unsupported (Major) and F-03 Partially Supported (Major): the dismissal of a grain-size origin is not shown. Citation id in the citations table: C-003
