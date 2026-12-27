# Reference [14]: Yokoyama, Eto, Nazarov, PRB 89, 195407 (2014)

**Why it is on the reading list.** High priority in Phase 1 | main outside support for claim E-09, and the cited theoretical basis for E-04 and B-05

## 1. Record

Record check: matches. Cited as T. Yokoyama, M. Eto, Y. V. Nazarov, "Anomalous josephson effect induced by spin-orbit interaction and zeeman effect in semiconductor nanowires", Phys. Rev. B 89, 195407 (2014). Crossref and the arXiv record (arXiv:1402.0305) give the same three authors, the same title (capitalisation of "Josephson" and "Zeeman" differs, which is immaterial), Physical Review B, volume 89, article number 195407, issued 2014 (Crossref date 2014-05-08), DOI 10.1103/PhysRevB.89.195407. No differing field.
Notices on the source: none found. A Crossref query for records that update this DOI (filter `updates:10.1103/PhysRevB.89.195407`) returned 0 results; the Crossref record carries no `update-to` or relation entries.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/1402.0305v2 (arXiv v2, 7 March 2014, 14 pages, converted with `pdftotext`; figures 5, 6, 8, 11 and 12 were viewed as images). The published PRB typeset version was not opened; the arXiv version carries the journal reference "Phys. Rev. B 89, 195407 (2014)". Text differences between v2 and the published version, if any, were not checked.

## 3. What the source reports

- System, material or population: theory only. A quasi-one-dimensional semiconductor nanowire along x (modelled as a hard-wall strip of width W = 60 nm in y, length of the normal region L = 1000 nm, 2D tight-binding lattice) between two s-wave superconductors; strong Rashba coupling, H_SO = (α/ħ)(p_y σ_x − p_x σ_y) from an electric field along z; Zeeman energy E_Z = |gμ_B B|/2 from an applied field (InSb-like, large g); a few conduction channels N = 1, 2, 4; random on-site impurity potential (mean free path l0/L = 1 or 0.5); orbital effect of the field neglected. The paper's Zeeman field is an applied magnetic field; no ferromagnetic exchange field is modelled.
- Method: Andreev levels from a scattering-matrix BdG formulation with a recursive-Green's-function tight-binding calculation, short-junction limit (L much smaller than the coherence length), Josephson current from the ground-state energy; random averaging over 400 samples. A simple "single scatterer" model from the authors' earlier paper (their Ref. 52) is summarised in Appendix B.
- Conditions or regime: SO strength k_α/k_F = 0.15 (stated to correspond to α = 5.7 × 10⁻¹¹ eV·m = 57 meV nm for m* = 0.014 m_e, λ_F = 90 nm); the Zeeman phase parameter θ_B = |g|μ_B B L/(ħ v̄_F) is swept to about 3π, with the first 0–π-like cusp at θ_B near π/2 (stated to correspond to B of about 0.2 T for their InSb parameters). Magnetic field applied in y in the main calculations (Figs. 5–9), and in x in Appendix C (Figs. 11b, 12), single channel only.
- Main results:
  - Orientation that gives a finite φ0. A field along y, "almost parallel to the spin quantization axis due to the Rashba interaction" for the longitudinal p_xσ_y term, gives a φ0-state with I(φ = 0) ≠ 0. Single channel (N = 1, k_α/k_F = 0.15): φ0 rises roughly linearly with the field, jumps to about π at a "0–π-like" transition near θ_B ≈ 0.7π, and keeps rising with the same slope (Fig. 6a). Read from Fig. 6a, the deviation from 0 or π is about 0.1π before the first jump and about 0.1π to 0.3π afterwards (reading uncertainty about ±0.05π). The anomalous current I(0) reaches about 0.7 eΔ0/ħ (Fig. 6b). Multichannel (N = 4, field along y): the anomalous current, φ0 and a difference between positive and negative critical currents all appear; the maximum |I(0)| is smaller than for N = 1 and the random-averaged |⟨I(0)⟩| is up to about 0.4 eΔ0/ħ (Figs. 7–9). N = 2 is treated only without spin–orbit coupling.
  - Orientation that does not. For a single channel with the field along x (the wire axis), described as "almost perpendicular to the spin quantization axis due to the Rashba interaction" (Appendix C), the phase diagram in the plane of field and k_α/k_F contains only 0 and π states (Fig. 11b), and φ0 versus θ_B in Fig. 12a is a step function between 0 and π. No φ0-state appears. The multichannel case with the field along x is not calculated ("we consider only a single conduction channel").
  - Role of the transverse spin–orbit term. The longitudinal p_xσ_y term splits the spins along ±y; the transverse p_yσ_x term mixes the lowest branch of spin σ with the second-lowest of −σ, so the Fermi velocity becomes spin-dependent. In the single-scatterer model the anomalous phase is φ0 = E_Z L (1/ħv_{F,+} − 1/ħv_{F,−}) (their Eq. 24), proportional to the field and to L. "If the py σ x term in Eq. (2) is disregarded, we find no anomalous Josephson effect even when N > 1 (not shown)." A finite I(φ = 0) is found even for N = 1, which the authors say "points out a role of the spin-dependent Fermi velocity".
  - Dependence on k_α. Fig. 11a (field along y, N = 1) shows that the φ0-state region, and the field at which the 0–π-like jump occurs, move with k_α/k_F in an oscillating way ("oscillation of critical points as a function of k_α"). The source does not report a monotonic growth of φ0 with spin–orbit strength.
  - Direction dependence of the critical current (Ic,+ ≠ Ic,−) appears for N > 1 with SO and a y field.
  - The authors state that the longitudinal field case of an InSb-nanowire experiment (their Ref. 30, a private communication) shows direction-dependent critical current in a field along the nanowire, that "This situation disagrees with our results considering the Rashba interaction", and conclude that the actual spin–orbit interaction in the nanowire "is not expressed as Eq. (2)"; they add that the discussion "can be extended" to a general SO interaction because the effect appears when the field has a component parallel to the spin quantization axis, and conjecture (without showing it) that φ0 should be present "for arbitrary direction of magnetic field" if the quantization axis is not fixed.
- Limitations its authors state: short-junction limit although the estimated experimental length L is comparable to or longer than the coherence length (they say the long-junction condition is not essential); model nanowire is a 2D strip, and the SO form may not be Rashba in real wires; the x-field result is flagged as disagreeing with an unpublished experiment; several statements are "(not shown)".

Supporting quotation: "the anomalous Josephson effect is observed when an applied magnetic field has a parallel component to the spin quantization axis." (Sec. IV, Conclusions and Discussion)

Further exact short quotations: "In Fig. 11(b), only white and black regions are found." (Appendix C, field along x). "We stress that the spin-dependent channel mixing due to SO interaction plays an important role on the anomalous Josephson effect." (Sec. I)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3, left column before "Orbital effects": "Microscopically, transverse Rashba spin–orbit coupling mixes spin-polarized subbands, making the Fermi velocity spin-dependent. An exchange-field component along the spin–orbit axis then produces an electron–hole phase imbalance and hence an anomalous Josephson phase [14]." | The microscopic mechanism of φ0 in a Rashba nanowire: spin-dependent Fermi velocity from subband mixing, plus a Zeeman/exchange component along the spin–orbit axis. The sentence does not say how the field is oriented relative to the wire axis. | E-09 (cited statement); E-04 and B-05 (the interpretation that rests on it); E-06 (the End Matter condition "a finite exchange-field component along y ... is required") |
| p. 1 (list [12–16]): the φ0 current-phase offset arises "when magnetic exchange is combined with spin–orbit coupling and broken spatial symmetries" | [14] is one of five general references for φ0 junctions | B-05 |

## 5. Alignment

- Same system, material or population? Partly. Both are Rashba nanowire Josephson junctions with a Zeeman-type term; [14] models an InSb-like wire with an applied Zeeman field and L = 1000 nm, ballistic with disorder, no ferromagnetic insulator, no proximitised-lead hybrid cross-section. The paper's device is InAs/EuS/Al with a roughly 100 nm junction and an exchange field from EuS. The mechanism sentence is generic and carries over formally; the source does not test an exchange field.
- Same regime? Partly. [14] is short-junction and a few channels (N = 1, 2, 4), with Zeeman phases θ_B of order 1 to 3π reached at about 0.1 to 0.3 T for the quoted parameters; the paper's device is at 40 mT with a ferromagnetic exchange field of unknown size in the junction.
- Same quantity? Yes for the cited sentence (a φ0 offset arising from SOC plus a field component along the spin quantization axis, through spin-dependent velocities). The magnitude is not the same: [14] gives φ0 offsets of a few tenths of π at most (about 0.1π to 0.3π away from 0 or π, N = 1, k_α/k_F = 0.15), not an excursion of about 2π. The paper does not cite [14] for a magnitude.
- Experiment or theory, and does the paper treat it as the right one? Theory; the paper treats it as the theoretical basis of the mechanism, which is appropriate for the sentence. The paper's sentence omits the field orientation relative to the wire, which is the decisive condition in [14]: in [14]'s Rashba wire (axis x, electric field z), the spin-orbit vector for longitudinal motion points along y, and a finite φ0 requires a field component along y (transverse to the wire, in the plane of the strip). A field along the wire axis x, which is the field the experiment sweeps (axial H∥) and the direction in which the EuS is polarised, gives only 0 and π states in the single-channel model of [14] (Figs. 11b, 12). For several channels with an axial field [14] reports nothing. Within the paper, End Matter Appendix C (E-06) states the y-component requirement correctly and invokes local noncollinearity of the EuS [43, 44] to supply it; the main text sentence at p. 3 does not.
- Does the source report the opposite, or a null result? Not for the sentence as written. It does report a null result (no φ0) for the axial-field single-channel case that matches the paper's experimental geometry, and it records that its Rashba results disagree with an unpublished longitudinal-field experiment. It does not report that φ0 grows monotonically with the spin–orbit strength; its Fig. 11a is oscillatory in k_α.

## 6. Citation verdict

Supports. The sentence at p. 3 states the mechanism of [14] (spin-dependent Fermi velocity from transverse Rashba mixing; a field component along the spin quantization axis gives φ0) and [14] reports exactly that; the limits noted in section 5 (Zeeman rather than exchange field, a field orientation transverse to the wire, no monotonic dependence on α) lie outside the sentence itself and bear on the interpretation claims E-04 and B-05 rather than on this citation.

## 7. Consequence

No claim file was edited. For the Phase 3 verdicts: E-09 stands as a citation statement (the source reports it). E-06 is supported by [14] (the y-component requirement matches). E-04 and B-05, which rest on this mechanism, should carry the finding that [14]'s Rashba model gives a finite φ0 only for a field component transverse to the wire along the spin–orbit axis, gives only 0 and π for an axial field in the single-channel case, has no multichannel result for an axial field, and does not show φ0 growing monotonically with α; the experiment sweeps an axial field, so the link from the cited mechanism to the measured axial-field phase rests on the paper's own assumption of a noncollinear EuS component (E-06, E-07), which [14] does not supply. [14] also gives no φ0 as large as the measured excursion of about 2π.

Citation id in the citations table: C-001

## Sources opened

**C-001**
- Citation id: C-001
- Full reference: T. Yokoyama, M. Eto, Y. V. Nazarov, Anomalous Josephson effect induced by spin-orbit interaction and Zeeman effect in semiconductor nanowires, Phys. Rev. B 89, 195407 (2014)
- Identifier: doi:10.1103/PhysRevB.89.195407; arXiv:1402.0305
- URL actually read: https://arxiv.org/pdf/1402.0305v2
- Access level: full_text
- Status: confirmed
- Supporting quotation: "the anomalous Josephson effect is observed when an applied magnetic field has a parallel component to the spin quantization axis."

**C-101**
- Citation id: C-101
- Full reference: Crossref bibliographic record for T. Yokoyama, M. Eto, Y. V. Nazarov, Phys. Rev. B 89, 195407 (2014)
- Identifier: doi:10.1103/PhysRevB.89.195407
- URL actually read: https://api.crossref.org/works/10.1103/PhysRevB.89.195407 (and the query https://api.crossref.org/works?filter=updates:10.1103/PhysRevB.89.195407&rows=3, which returned 0 results)
- Access level: metadata
- Status: confirmed
- Supporting quotation: "Anomalous Josephson effect induced by spin-orbit interaction and Zeeman effect in semiconductor nanowires"

**C-102**
- Citation id: C-102
- Full reference: arXiv record for T. Yokoyama, M. Eto, Y. V. Nazarov, arXiv:1402.0305v2 (cond-mat.mes-hall), journal reference Phys. Rev. B 89, 195407 (2014)
- Identifier: arXiv:1402.0305
- URL actually read: https://export.arxiv.org/api/query?search_query=ti:%22Anomalous+Josephson+effect+induced+by+spin-orbit+interaction+and+Zeeman+effect%22 (arXiv API record of https://arxiv.org/abs/1402.0305v2)
- Access level: abstract
- Status: confirmed
- Supporting quotation: "In the presence of SO interaction, the coexistence of SO interaction and Zeeman effect results in E_n(-\varphi) \ne E_n(\varphi), where the anomalous Josephson current flows even at \varphi =0."
