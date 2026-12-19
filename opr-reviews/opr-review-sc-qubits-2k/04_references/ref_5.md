# Reference [5]: Anferov et al., Superconducting qubits above 20 GHz operating over 200 mK, PRX Quantum 5, 030347 (2024)

**Why it is on the reading list.** High priority in Phase 1: basis of the T1 and T2* temperature models (C-02, C-03, C-04) and benchmark for H-03 and H-05.

## 1. Record

Record check: matches (doi:10.1103/PRXQuantum.5.030347; verify_citations.py).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv version 2402.03031v2). Read at: https://arxiv.org/abs/2402.03031

## 3. What the source reports

- System, material or population: transmons with Nb/Al/AlOx/Al/Nb trilayer junctions at 11-24 GHz (K band), plus a comparison Al-junction microwave qubit.
- Method: T1 and Ramsey T2* versus temperature to about 1 K.
- Conditions or regime: 18-27 GHz package; temperatures to 1 K.
- Main results: T1 and T2* of about 1 µs; "decoherence is unaffected by quasiparticles up to 1 K"; operation "up to approximately 250 mK while maintaining similar performance"; T1(T) decrease attributed to qubit heating from its environment; Appendix H Eq. (1) gives 1/T1 = [1 + coth(ħωq/2kT)]/(2T1,0) + 1/Tqp, and Eq. (2) the quasiparticle tunnelling term; quasiparticle contributions for Nb junctions expected "only above approximately 1.1 K". Dephasing modelled by a parameter-free readout thermal-photon formula (main-text Eq. 1).
- Limitations its authors state: the thermal model does not include quasiparticle loss in the readout resonator for the Al qubit.

Supporting quotation (within the rubric's limit): "find that decoherence is unaffected by quasiparticles up to 1 K" (Abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. 1, p. 3 | 11-24 GHz transmons maintain coherence above 200 mK | H-03 |
| Sec. 4, p. 11 | T1 model of Appendix H fits T1(T) | C-02 |
| Sec. 4, p. 11 | readout-dephasing model (Eq. 1 and Appendix H) fitted to T2* | C-04 |
| Sec. 4, p. 11 | (implicitly) quasiparticle-dominated T1 | C-03 |

## 5. Alignment

- Same system, material or population? Yes, the same junction platform; lower qubit frequency here (8.755 GHz).
- Same regime? Yes for 50-450 mK.
- Same quantity? Yes.
- Experiment or theory, and does the paper treat it as the right one? Experiment and phenomenological model; used appropriately for C-02. For C-04 the source's model is parameter-free, while this paper calls it a fit.
- Does the source report the opposite, or a null result? For the paper's interpretation C-03, yes in substance: the source concludes that quasiparticles do not affect T1 of Nb-trilayer qubits below about 1 K.

## 6. Citation verdict

Supports, for what the paper cites it for (H-03, the model used in C-02 and C-04). The paper's separate statement that T1(T) is quasiparticle-dominated (C-03) runs against this source's conclusion for the same platform.

## 7. Consequence

None beyond what Phase 3 already records: C-03 is Unsupported with this source in its basis.

Citation id in the citations table: C-001
