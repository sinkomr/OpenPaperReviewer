# Reference [41]: Razmadze et al., Phys. Rev. B 107, L081301 (2023)

**Why it is on the reading list.** High priority in Phase 1 | main outside support for claim B-06 (the only comparison for "abrupt 0–π transitions ... discrete magnetic-domain reversals") | the novelty claim F-01 ("we go beyond discrete 0–π switching") rests on it, with [42, 43]

## 1. Record

Record check: matches. Crossref (doi:10.1103/PhysRevB.107.L081301) gives the same ten authors, the same title, Phys. Rev. B 107 (8), article L081301, published 13 February 2023. The arXiv record (arXiv:2204.03202) gives the same title and journal reference.
Notices on the source: none found (the Crossref record carries no update or correction relation).

## 2. Access

Level reached: full text (arXiv:2204.03202v3, 11 March 2023, main text and Supplemental Material appended to the PDF; read with pdftotext). The publisher's version was not opened, so the arXiv v3 text is taken as the same work. Read at: https://arxiv.org/pdf/2204.03202v3 and the abstract record at https://export.arxiv.org/api/query?search_query=ti:%22Supercurrent+reversal+in+ferromagnetic+hybrid%22 .

## 3. What the source reports

- System, material or population: InAs nanowires with epitaxial two-facet EuS and three-facet Al shells. A multi-interferometer device: a ferromagnetic (target) wire A with junctions j1F, j2F and a nonmagnetic reference wire B with junctions j3, j4 (no EuS), joined by ex situ Al contacts; top gates over each junction. Three triple-hybrid junctions from two devices; one representative junction (j2F) in the main text, the other two in the Supplemental Material.
- Method: phase-sensitive. Switching current ISW of the loop formed by the target junction and the reference junction (the other two junctions depleted) is measured against the flux-threading perpendicular field H⊥, at a series of parallel fields H∥ stepped across the window. The sign of the interferometer pattern at H⊥ = 0 (maximum or minimum of ISW) gives a 0 or π relative phase. The zero-flux offset was calibrated with the loop of the two nonmagnetic junctions. So it is a current-phase measurement in an interferometer, not an inference of a sign change from a single switching current. Dilution refrigerator, 20 mK, vector magnet, lock-in differential resistance.
- Conditions or regime: the ferromagnetic junctions are superconducting only in a narrow, sweep-direction-dependent window of H∥ near the coercive field (about 15 to 25 mT in one sweep direction, centred near -21 mT in the other; about 10 mT wide), and are normal outside it. The data are CPRs at selected H∥ values and at selected demagnetising fields, not a dense continuous trace of a phase against H∥. After polarising at 100 mT.
- Main results: within the window the junction shows a π-shifted CPR at the onset (about -16 to -18 mT) and then "switches abruptly" to a state without phase shift (0 phase) around -18 mT (Fig. 3, Fig. S2); qualitatively the same around positive coercive field and for a second junction (j1F, Figs. S6, S7), which shows hints of a second 0–π transition at the end of its window. The π phase did not depend on the junction-gate voltages V2, V3 (Figs. S3–S5). The transition field shifted by a fraction of a millitesla between runs. By demagnetising at H∥D = -23 or -25 mT and returning to zero field, the junction is found in the π or the 0 state at zero applied field (Fig. 5). The transition is attributed to discrete flips of EuS domains that change the average induced magnetisation ⟨M⟩ξ, and a Green-function model of a single spin-split level with exchange field h gives a 0–π transition for h ≲ Δ. The supplement's random-field Ising simulation gives abrupt domain-flip avalanches around the coercive field. The text notes the discrete domain flips "lead to discontinuous jumps". A quantum-dot origin is excluded by the absence of gate dependence. A spin-orbit extension of the model is mentioned only by reference to another paper.
- Limitations its authors state: the magnetic junctions show residual resistance at I = 0, tentatively attributed to phase diffusion in a low-Josephson-energy junction; the transition field varies slightly between runs (stochastic domain switching); the model is "simple" and qualitative; an electrostatic discharge damaged j4 in some runs. In Fig. S6 the authors note that the CPR "displays a small drift with H∥, presumably due to a slight tilt of the chip" and, in addition, a more abrupt shift of about π at the end of the window.

Supporting quotation (within the rubric's limit): "find an abrupt switch between π and 0 phases within the superconducting window. We attribute the 0 – π transition to the discrete flipping of the EuS domains" (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2, results on the axial-field sweep: the phase offset "evolves continuously between opposite saturated values [Fig. 2(c)], in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals [41]" | [41] reported abrupt 0–π transitions, associated with discrete domain reversals | B-06 |
| p. 1, introduction: "magnetic-domain-dependent superconductivity, including 0–π switching [41–43]" | [41] belongs to the work showing magnetic-domain-dependent superconductivity with 0–π switching | F-01 |
| p. 1, introduction: "Here, we go beyond discrete 0–π switching by demonstrating a continuously evolving anomalous Josephson phase"; p. 4 "extending phase control beyond discrete 0–π switching" | the earlier work (with [42, 43]) is limited to discrete 0–π switching, so the present result is a step beyond it | F-01 |

## 5. Alignment

- Same system, material or population? Same material family and the same device concept: InAs nanowire, epitaxial EuS and Al shells, interferometer with a nonmagnetic reference junction in a parallel-field sweep. The paper's target junction is reported (Fig. 1b, c, p. 2, per 00_extraction.md) to superconduct across about ±110 mT with abrupt changes near ±25 mT, so its phase is followed over a much wider H∥ range than the roughly 10 mT window of [41]; the regime differs (see below).
- Same regime (temperature, scale, geometry, dose, population)? Partly. [41]'s ferromagnetic junctions superconduct only near the coercive field (a window of about 10 mT), so the phase there is sampled across a narrow field range and a few demagnetising fields. A phase change that would be smooth over tens of mT cannot be tested in that window. The paper's statement is about the shape of the phase against H∥, and [41] gives no data outside the window to compare with.
- Same quantity? Yes for what the paper takes from it: the relative phase of the target junction measured against a reference junction in an interferometer, with values 0 and π. [41] reports no anomalous phase φ0 different from 0 and π, and no spin-orbit-controlled phase. The paper's own sentence is therefore about the type of phase evolution (abrupt versus continuous), not about a value that [41] measured differently.
- Experiment or theory, and does the paper treat it as the right one? Experiment with a supporting qualitative model. The paper cites it as an experiment, which is how [41] presents itself.
- Does the source report the opposite, or a null result? No. [41] does not report a continuous or gradual evolution of the phase with field. Points a reader might raise: the Fig. S6 drift of the CPR with H∥ attributed to chip tilt (an artefact the authors name, small and not reported as a phase change of the junction), and the "incomplete 0–π transition [27]" it cites from earlier work on metallic multidomain junctions (not its own result). Neither is a continuous phase evolution reported by [41].

Accuracy of the paper's description. "Abrupt 0–π transitions ... associated with discrete magnetic-domain reversals" matches the abstract, Fig. 3 and the model discussion of [41] closely. [41] is phase-sensitive (interferometer, switching-current pattern against flux with a nonmagnetic reference), attributes the 0–π switching to discrete flipping of EuS domains that change the average induced magnetisation and hence the effective exchange splitting of the Andreev states, and does not report a gradual evolution. The word "reversals" in the paper is slightly loose: [41] speaks of domain flips and changes of the averaged magnetisation relative to a critical value, not of reversal of the exchange field direction as such. Not a mismatch that affects the sentence. One narrower point: in [41] the 0 and π states are the two phases seen, so "discrete 0–π switching" is an accurate summary of the data it shows, but the data it shows are CPRs taken at selected fields inside a narrow window, so "abrupt" is established at the field resolution of those scans.

## 6. Citation verdict

Supports.

## 7. Consequence

B-06 and F-01: the description of [41] is accurate, so the comparison in B-06 and the "beyond discrete 0–π switching" framing in F-01 rest on a correct account of [41]. No change of verdict is made on the strength of this reference. Two caveats go in the Phase 3 text for B-06 and F-01: [41]'s junctions are superconducting only in a narrow window near the coercive field, so it cannot be known from [41] whether a continuous evolution would also have appeared with a wider window; and [41] itself notes a small H∥-dependent drift of the CPR which it attributes to chip tilt, which is relevant to the cross-talk question the paper raises for its own Fig. 2c (P-24). The novelty in F-01 over [41] depends on B-03 and B-05, not on any failure of the citation. Claims whose verdict changes: none.

Citation id in the citations table: C-003

## Sources opened

### C-003
- Citation id: C-003
- Full reference: D. Razmadze, R. Seoane Souto, L. Galletti, A. Maiani, Y. Liu, P. Krogstrup, C. Schrade, A. Gyenis, C. M. Marcus, S. Vaitiekėnas, Supercurrent reversal in ferromagnetic hybrid nanowire Josephson junctions, Phys. Rev. B 107, L081301 (2023)
- Identifier: doi:10.1103/PhysRevB.107.L081301; arXiv:2204.03202
- URL actually read: https://arxiv.org/pdf/2204.03202v3 (arXiv v3, 11 March 2023); record at https://export.arxiv.org/api/query?search_query=ti:%22Supercurrent+reversal+in+ferromagnetic+hybrid%22 ; Crossref record https://api.crossref.org/works/10.1103/PhysRevB.107.L081301
- Access level: full_text
- Status: confirmed
- Supporting quotation: "find an abrupt switch between π and 0 phases within the superconducting window. We attribute the 0 – π transition to the discrete flipping of the EuS domains"
