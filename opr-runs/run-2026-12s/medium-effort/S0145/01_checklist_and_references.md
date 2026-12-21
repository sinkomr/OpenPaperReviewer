# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: sputter deposition and EDXS composition; bending-strain application; SQUID-VSM; longitudinal MOKE; extraction of Ku and λ from magnetization loops; DFT+U (VASP); a Landau free-energy model. Ad hoc items were written for the bending-strain/magnetoelastic analysis and for the DFT-to-experiment link. None were needed for SEM/AFM/EDXS beyond the core cards.

No user concerns (standard review, automated run). Nothing was dropped from the core cards except where noted under P-17.

### Core-card items

- P-1 (C-AVAILABILITY 1): Are data for the main results available, and where? Whole paper.
- P-2 (C-AVAILABILITY 2): Is the analysis described precisely enough to repeat (Ku from saturation field, λ fit, DFT strain protocol)? pp. 2–5.
- P-3 (C-UNCERTAINTY 1): Is uncertainty stated for Ms, Ku, Mr/Ms, λ, EDXS composition? Figs. 3–4, p. 2.
- P-4 (C-UNCERTAINTY 2): Is uncertainty carried into λ and the Ms-vs-strain trend? Fig. 4.
- P-5 (C-UNCERTAINTY 3): Is calibration described (strain, stress, SQUID moment on bent samples, EDXS)? pp. 2–3.
- P-6 (C-CONTROLS 1): Is there a control in which the effect should be absent (stoichiometric film, unstrained repeat, bare substrate)? Fig. 4a.
- P-7 (C-CONTROLS 2): Protection against expectation (sample order, repeats)? Not applicable to blinding; relevant to whether strain states are separate samples. Fig. 4.
- P-8 (C-CONTROLS 3): Is each ordinary alternative to the Ms inversion tested by a measurement? Fig. 4a, p. 3.
- P-9 (C-PROCESSING 1): Is every processing step described (background subtraction, normalisation of Ms, extraction of Ku)? Figs. 2–4.
- P-10 (C-PROCESSING 2): Are unprocessed data available? Figs. 2–4.
- P-11 (C-PROCESSING 3): Is Ku robust to how the saturation field is defined? Fig. 4b.
- P-12 (C-EVIDENCE 1): Is evidence proportionate to claims of "fundamentally alter", "unconventional", "programmable"? Abstract.
- P-13 (C-EVIDENCE 2): Are there independent lines of evidence for the sublattice mechanism (XMCD, neutron, composition series)? pp. 4–6.
- P-14 (C-EVIDENCE 3): Do conclusions match results (DFT 1–5% on an ordered model vs experiment 0.25% on an amorphous film)? Conclusion.
- P-15 (C-EVIDENCE 4): Are values within established limits (Ms per atom, λ, Ku, stress, modulus)? Figs. 4, 5.
- P-16 (C-CONSISTENCY 1): Same samples and values everywhere (Al ≈ 52% vs 50% in model; Mr/Ms 0.22 vs Fig. 3a; Table I vs Fig. 5b)? pp. 3–5.
- P-17 (C-CONSISTENCY 2): Can derived numbers be recomputed (λ from Fig. 4c, Ku from loops)? Fig. 4. Core item 4 (duplicate images, C-CONSISTENCY 4): checked on Figs. 2–3 by eye; the panels differ; not applicable beyond that.
- P-18 (C-CONSISTENCY 3): Do figures show what the text says (axes, units; Fig. 4c stress units; Fig. 5 strain axis)? Figs. 2–5.
- P-19 (C-STATISTICS 1): Sample size and unit of replication (number of films, repeats)? Whole paper.
- P-20 (C-STATISTICS 2): Effect sizes with uncertainty, not only trends? Fig. 4.
- P-21 (C-STATISTICS 3): Analysis choices disclosed (linear fit through 3 points, choice of tensile points)? Fig. 4c.
- P-22 (C-STATISTICS 4): Does scatter match measurement noise (smooth curves with 3–5 points, no scatter)? Figs. 3–4.

### Ad hoc items

- P-23 (ad hoc, magnetoelastic analysis): With uniaxial anisotropy from magnetoelastic coupling, Kme = (3/2) λ σ, so the sign and size of Ku(σ) must be consistent with the reported λ, with σ = (effective modulus) × ε. Is it? Benchmark: B. D. Cullity and C. D. Graham, Introduction to Magnetic Materials (Wiley, 2008/2011) [C-001; record only, content not opened, so unverified judgement]. Fig. 4b,c.
- P-24 (ad hoc, magnetoelastic analysis): Is the anisotropy field implied by Ku (Bk = 2Ku/Ms) consistent with the hard-axis loops shown? Benchmark: Cullity and Graham [C-001], same status. Figs. 2, 4b.
- P-25 (ad hoc, magnetoelastic analysis): Does λ agree with published values for Co2FeAl films on polymer substrates measured by bending? Benchmark: ref. [47] Gueye et al., Appl. Phys. Lett. 105, 062409 [C-003]. p. 3.
- P-26 (ad hoc, DFT): Is the calculated moment consistent with the integer Slater–Pauling rule for the Heusler reference and with the measured Ms for the compound claimed? Benchmark: I. Galanakis, P. H. Dederichs, N. Papanikolaou, Phys. Rev. B 66, 174429 (2002) [C-002; record confirmed, content not opened]. pp. 4–5.
- P-27 (ad hoc, DFT): Is the strain range in the calculation comparable with the experimental strain, and is the strain-free reference on the same magnetic branch as the strained states? Benchmark: none beyond the paper itself (a matter of logic). Table I, Fig. 5.

## Part B: Reference triage

Record check was run with `verify_citations.py` on the references that carry or could be given an identifier; the others were looked up by title in Crossref. The extra sources the review opened are C-001 to C-007 in `citations.json`.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Ahmad, Srivastava, Das, J. Phys.: Condens. Matter 32, 415606 (2020) | One of three supports for "opposite to the behavior commonly reported in Heusler alloys" | p. 1 | matches (Crossref doi:10.1088/1361-648X/ab9f4f; no identifier in the paper) | none found | high |
| [25] Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026) | same | p. 1 | matches (doi:10.1002/aelm.70423) | none found | high |
| [26] Oh, Kim, Ha, npj Spintronics 4, 3 (2026) | same | p. 1 | matches (doi:10.1038/s44306-025-00122-y) | none found | high |
| [47] Gueye et al., Appl. Phys. Lett. 105, 062409 (2014) | Comparison for the value λ = 4.8×10^-6 | p. 3 | matches (doi:10.1063/1.4893157; the paper gives no title) | none found | high |
| [48] Mahfouzi, Carman, Kioussis, Phys. Rev. B 102, 094401 (2020) | Same | p. 3 | matches (doi:10.1103/PhysRevB.102.094401, arXiv:2008.03005) | none found | high |
| [41] Cullity and Graham | Basis of the magnetoelastic energy used | p. 3 | matches (title; year 2008 vs 2011 in the paper's entry; cosmetic) | none | medium |
| [37] Dudarev et al., Phys. Rev. B 57, 1505 (1998) | Basis of the DFT+U method | p. 2 | matches | none | medium |
| [38]–[40] U values | Justify U values | p. 2 | not checked | not checked | medium |
| [42]–[46] | Support the general statement that strain alters hybridisation and moments | p. 3 | not checked | not checked | low |

Background, low priority, not checked individually: [1]–[23], [28]–[36]. None found to mismatch, since only the references above were looked up. [27] is "Supplemental material" with no content or link.

Incomplete or placeholder citations: [27] is an unresolved supplement; [41] has no title in the printed list (the paper prints the DOI only). The text cites Fig. 2 (b) and (c) for compressive loops; the compressive panels are (b) and (d).

Relevant work not cited: ref. [47] is cited only by number, but it also reports a magnetostriction value for Co2FeAl on Kapton (λ ≈ 14×10^-6, abstract level); the paper calls its own 4.8×10^-6 "consistent with previous reports" without giving the reference value (see claim C-04).

Reading list for Phase 4: [24], [25], [26], [47], [48].
