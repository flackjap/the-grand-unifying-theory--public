# Notice

## License

To the extent possible under law, the project owner has dedicated all copyright and related rights in the **original materials** of this repository to the public domain under **CC0 1.0 Universal**; see [`LICENSE`](LICENSE). Original materials include documents, research records, code, data, figures and reports written for this project by the owner or by AI agents working for the owner.

CC0 does not cover the exceptions below.

## Exceptions and provenance

- **Eigensolver routines.** `sim/f1_sorkin_entanglement.cpp`, `sim/replay_f1_h1_i1_fixed_tqli.cpp` and the historical phase H1 and I1 programs contain Householder tridiagonalization (`tred2`) and implicit-QL (`tqli`) routines. These algorithms come from EISPACK and Wilkinson & Reinsch's *Handbook for Automatic Computation* (1971). The code closely follows the widely published *Numerical Recipes* versions, whose source code is copyrighted and not freely redistributable. These routines are not covered by the CC0 dedication. They are kept unchanged only so that the historical results and Erratum 002 can be reproduced exactly. If you reuse them, use an independent implementation such as LAPACK `dsyev`.
- **AI-generated illustration.** `figures/dynamic-space-hero.jpg` is an AI-generated conceptual illustration. It depicts no data.
- **Cited literature.** Papers, data and results by other authors are cited, not reproduced. Their rights stay with their authors and publishers.
- **AI authorship.** Much of this repository was written by AI agents (Claude, Codex/GPT, Gemini/Antigravity) under the owner's direction, with records of provenance and review. Research records are provisional unless the claims register says otherwise.
