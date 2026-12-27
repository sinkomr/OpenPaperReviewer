# Reference [38]: K. Maki, Effect of Pauli Paramagnetism on Magnetic Properties of High-Field Superconductors, Phys. Rev. 148, 362 (1966)

**Why it is on the reading list.** Flagged in Phase 1 as "topic of the paper does not obviously match the use"; it is the only source for a statement in the TAFF discussion that bears on D-04 and D-06 (p. 21). It is not a registered claim on its own.

## 1. Record

Record check: matches. Crossref (doi:10.1103/PhysRev.148.362) gives the same title, author (K. Maki), journal (Physical Review), volume 148, pages 362-369, issued 5 August 1966. The paper's reference list omits the end page, which is a form point only.
Notices on the source: none found (Crossref `update-to` is empty). The abstract itself states that the author's earlier calculation of the parameter kappa_2(t) "was incorrect, as was recently point out by de Gennes and co-workers", which is a statement within the 1966 paper, not a notice on it.

## 2. Access

Level reached: abstract. Read at: https://journals.aps.org/pr/abstract/10.1103/PhysRev.148.362 (the APS abstract page, which returned the abstract text), and the same abstract text through the OpenAlex record https://api.openalex.org/works/doi:10.1103/PhysRev.148.362. The full text is behind the publisher's paywall and was not opened.

## 3. What the source reports

- System, material or population: a theoretical treatment of type-II superconductors with a large Pauli (spin-paramagnetic) term, with and without spin-orbit scattering. No sample, material or microstructure is considered in the abstract.
- Method: analytical calculation (microscopic theory); revised calculation of the magnetization parameter kappa_2(t); explicit expressions for kappa_1(t) = Hc2(t)/(sqrt(2) Hc(t)) and kappa_2(t) in the limit of short spin-orbit mean free path.
- Conditions or regime: temperature-dependent upper critical field and magnetization near Hc2; the Maki parameter alpha = 3 mu / (tau_tr v^2 e) >= 1 marks the change from a second-order to a first-order transition at low temperature when spin-orbit scattering is absent.
- Main results: for alpha >= 1 and no spin-orbit scattering the transition becomes first order at low temperatures; "in this limit the transition is always second order, independent of temperature" when spin-orbit scattering is strong.
- Limitations its authors state: it corrects the author's earlier calculation of kappa_2(t).

Supporting quotation: "We study the magnetic properties of type-II superconductivity having a large Pauli term." (abstract, APS page)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Although secondary phases and structural defects can provide vortex-pinning sites under some conditions, microstructural heterogeneity may also disrupt current paths through a porous polycrystalline network [38]." (Sec. III(d), p. 21, TAFF discussion of S5 versus S6) | that heterogeneity can break up current paths in a porous granular sample, used to explain why S6 (lower density, more secondary phase) has a lower U0 | D-04, D-06 (context); not a registered claim |

The paper does not mention Pauli limiting, the Maki parameter or paramagnetism anywhere else (search of the text: no hit), and [38] is cited once.

## 5. Alignment

- Same system, material or population? No. The abstract describes a general theory of a homogeneous superconductor; the cited sentence concerns a porous polycrystalline pellet.
- Same regime? No. Maki's subject is the Pauli-limited high-field regime near Hc2; the sentence concerns current percolation and flux motion in a network of grains and pores in a TAFF analysis.
- Same quantity? No. Kappa_1, kappa_2, order of the transition and Hc2(t) against current paths and activation energy.
- Experiment or theory, and does the paper treat it as the right one? Theory; the paper uses it as support for a microstructural, experimental statement. A microscopic calculation with no sample structure in its abstract cannot be the source of that statement.
- Does the source report the opposite, or a null result? No; it simply addresses a different question.

## 6. Citation verdict

Does not support. The abstract gives the whole scope of the paper (the Pauli term, the order of the transition, kappa_1 and kappa_2, spin-orbit scattering) and nothing on microstructure, porosity, granularity or current paths, so the abstract settles that [38] is not a source for the sentence. Residual caveat: only the abstract was read, the full text was not; a passage on current paths in a granular sample in a 1966 microscopic theory paper is not expected, but was not seen. The sentence itself ("heterogeneity may also disrupt current paths in a porous polycrystalline network") is a well-known idea in the granular-superconductor literature, and the paper cites grain-boundary and weak-link literature elsewhere; the point here is only that [38] is the wrong source for it. Citation error type if recorded: unsupported (the source exists and is cited correctly, but does not say what it is cited for). A likely explanation (a Maki-parameter reference carried over from the companion work, where the Maki parameter is discussed) is a guess and is not stated as a finding; [6] discusses the Maki parameter but does not cite Maki 1966.

## 7. Consequence

No Phase 3 file exists yet, so no change was made. Recommended consequences:
- D-04 and D-06: no change in verdict. The sentence is a hedged aside ("may also disrupt"), and the paper already says the U0 difference "cannot be interpreted as direct evidence of stronger intrinsic vortex pinning" and "cannot be assigned uniquely to intrinsic pinning". The verdict on these claims rests on Fig. 7, not on [38]. The finding is a Minor citation correction: the mechanism sentence in the S5-versus-S6 comparison has no valid source; replace [38] by a granular-connectivity source, or state it as the authors' suggestion.
- Phase 7: list [38] as a cited-but-unsupported reference (access: abstract), severity Minor.

Citation id in the citations table: C-016

## Citations used in this file

```json
[
  {
    "id": "C-016",
    "reference": "K. Maki, Effect of Pauli Paramagnetism on Magnetic Properties of High-Field Superconductors, Phys. Rev. 148, 362-369 (1966)",
    "identifier": "doi:10.1103/PhysRev.148.362",
    "url": "https://journals.aps.org/pr/abstract/10.1103/PhysRev.148.362 (abstract text also via https://api.openalex.org/works/doi:10.1103/PhysRev.148.362; record at https://api.crossref.org/works/10.1103/PhysRev.148.362)",
    "used_for": ["D-04", "D-06", "references"],
    "access": "abstract",
    "status": "confirmed",
    "error": null,
    "quote": "We study the magnetic properties of type-II superconductivity having a large Pauli term.",
    "note": "Record and abstract opened (confirmed as a bibliographic record and as to what the source is about). It does not support the sentence it is cited for (p. 21, porous polycrystalline network): citation verdict Does not support, from the abstract only; full text not opened."
  }
]
```
