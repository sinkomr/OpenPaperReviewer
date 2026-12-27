# Reference [47]: Seoane Souto, Leijnse, Schrade, Phys. Rev. Lett. 129, 267702 (2022)

**Why it is on the reading list.** High priority in Phase 1 | sole outside support for D-02 and D-03, the p. 3 statement that the nonreciprocity of the isolated target junction "cannot arise from interference between two individually reciprocal junctions [47]"

## 1. Record

Record check: matches. Crossref (Phys. Rev. Lett., vol. 129, issue 26, article number 267702, published 22 December 2022) gives the same three authors and the same title as the paper's reference list. The arXiv preprint copy that was read has the title "The Josephson diode effect in supercurrent interferometers"; the title differs from the published one only in wording, and the version of record carries the title the paper cites.
Notices on the source: none found (the Crossref record has no update-to or relation entry).

## 2. Access

Level reached: full text, of the arXiv preprint (arXiv:2205.04469v1, 9 May 2022, 15 pages including the Supplemental Material), not the publisher's version of record. Read at: https://arxiv.org/pdf/2205.04469v1. Read through pdftotext; figures were not inspected visually. The published PRL may differ from v1 (the title differs); the conclusions about conditions below are taken from v1 only.

## 3. What the source reports

- System, material or population: theory only. A superconducting interferometer (two Josephson junctions in a loop, and arrays of such loops) whose junctions are individually reciprocal ("not diodes themselves") but have non-sinusoidal CPRs: quantum point contacts with transmission tau, and a quantum-dot junction near supercurrent reversal.
- Method: minimal model I_l(phi) = I_l^(1) sin(phi) + I_l^(2) sin(2 phi) for each junction; the total CPR is I(phi) = I_1(phi) + I_2(phi - 2 pi Phi/Phi_0), and I_c^(+/-) = max over phi of (+/-) I(phi). QPC CPR from the Beenakker formula; quantum-dot CPR from a zero-bandwidth model with exact diagonalisation; a resistively shunted model for Shapiro steps; Monte-Carlo optimisation for loop arrays. No loop-inductance or flux-screening term appears anywhere in the model (searched the text).
- Conditions or regime: the diode effect needs three conditions at once: "(1) The external flux should not be an integer multiple of the half flux quantum"; "(2) The junctions transmissions should not be equal"; "(3) At least one of the JJ needs to be highly transmitting", so that the total CPR has sizable higher-harmonic content. If the transmissions are equal, I(phi) = -I(-phi + 2 pi Phi/Phi_0) and the efficiency is zero. Efficiency about 40% for two junctions; upper bound 50% for two junctions, (N-1)/N for N.
- Main results: interference between the first and second harmonics of two asymmetric junctions at a flux that breaks time-reversal symmetry gives unequal critical currents for the two bias directions; "requiring neither Zeeman splitting nor spin-orbit coupling, only time-reversal breaking by a magnetic flux". The paper gives no result for a single junction, for an interferometer in which one arm carries a very small supercurrent, or for how the diode efficiency scales with the ratio of the two critical currents.
- Limitations its authors state: none on inductance or finite-size screening; the work is a proposal ("we propose and theoretically study").

What it says about the phase extracted from an interferometer when the CPR is nonsinusoidal: nothing about extracting a junction phase. It does show that, with higher harmonics, the interferometer critical currents I_c^(+) and I_c^(-) as functions of flux differ from each other and are not a single sinusoid (Fig. 1c, described in the text; at Phi = n Phi_0/2 they coincide). This bears on B-01 only in that the flux dependence of the switching current is not generally sinusoidal when the junctions have nonsinusoidal CPRs, and its two bias branches can be offset from each other.

Supporting quotation: "At least one of the JJ needs to be highly transmitting. This requirement ensures a sizable higher harmonic content in the total CPR." (Setup and minimal model section, condition 3)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3: "Since the nonreciprocity is observed in the isolated target junction, it cannot arise from interference between two individually reciprocal junctions [47], providing independent evidence for intrinsic symmetry breaking" | Interference between two reciprocal junctions can give nonreciprocity, so nonreciprocity measured with the reference junction depleted cannot come from that mechanism | D-02, D-03 |
| p. 4 conclusion: "The independent observation of a field-free Josephson diode effect provides additional evidence for intrinsic symmetry breaking" (via D-02) | same | D-03 |

## 5. Alignment

- Same system, material or population? Same type of object (interferometer with nanowire junctions) but not the same case. [47] treats two junctions that both carry supercurrent. The paper measures the target junction "with the reference junction depleted" and gives no value for any residual reference supercurrent. [47] does not discuss a depleted arm.
- Same regime (temperature, scale, geometry, dose, population)? Not stated in [47] for the paper's regime. [47] assumes a flux through the loop (it says the effect vanishes at integer multiples of half a flux quantum) and no loop inductance. The paper does not give the effective flux at zero applied field, and its interferometer shows pattern shifts that depend on the magnetic history of the target junction.
- Same quantity? Yes: the diode efficiency from critical currents of the two directions. The paper's switching currents are measured values (about 5 nA and 8 nA, efficiency (-21 +/- 2)%), and [47] uses equilibrium critical currents.
- Experiment or theory, and does the paper treat it as the right one? Theory. The paper uses it correctly as a statement of a known mechanism, but the step from "reference junction depleted" to "no interference contribution" is the paper's own, not [47]'s.
- Does the source report the opposite, or a null result? No. Its conditions are consistent with the paper's inference in the limit that the second junction carries no supercurrent (a single reciprocal junction has I(phi) = -I(-phi)); they do not say what happens when the second junction carries a small current.

## 6. Citation verdict

Supports in part. [47] establishes the conditions under which two individually reciprocal junctions in a loop show a diode effect (flux away from multiples of half a flux quantum, unequal junctions, higher-harmonic content). It does not address a single junction measured through a loop whose other arm is depleted but might keep a small supercurrent, so it supports the narrower statement that interference needs a second current-carrying junction; the paper's "cannot arise" holds in the limit of a fully off reference junction, which the paper does not quantify.

## 7. Consequence

D-02 and D-03: no change is made to the Phase 3 files in this phase. The citation verdict is "Supports in part", and the weakness is that D-02's evidence is the word "depleted" with no reference switching-current value, which [47] cannot supply. If the Phase 3 verdict for D-02 reads as a full citation support, the reviewer of Phase 3 should narrow it to "holds if the reference junction carries negligible supercurrent; not shown". For B-01: see the last paragraph of section 3 (flux dependence of switching current is not generally sinusoidal if junction CPRs are nonsinusoidal); [47] gives no method for extracting the phase, so this only supports the existing scrutiny.

Citation id in the citations table: C-007

## Sources opened

**C-007**
- Full reference: R. Seoane Souto, M. Leijnse, C. Schrade, Josephson diode effect in supercurrent interferometers, Phys. Rev. Lett. 129, 267702 (2022).
- Identifier: doi:10.1103/PhysRevLett.129.267702; arXiv:2205.04469
- URL read: https://arxiv.org/pdf/2205.04469v1
- Access level: full_text (arXiv v1 preprint)
- Status: confirmed (for the narrower statement in section 6)
- Supporting quotation: "At least one of the JJ needs to be highly transmitting. This requirement ensures a sizable higher harmonic content in the total CPR."

**C-171**
- Full reference: Crossref bibliographic record for Seoane Souto, Leijnse, Schrade, Phys. Rev. Lett. 129, 267702 (2022) (Crossref REST API).
- Identifier: doi:10.1103/PhysRevLett.129.267702
- URL read: https://api.crossref.org/works/10.1103/physrevlett.129.267702
- Access level: metadata
- Status: confirmed (record check only; says nothing about content)
- Supporting quotation: "Josephson Diode Effect in Supercurrent Interferometers"
