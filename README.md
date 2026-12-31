# Creative Coding Workbench

**13 creative coding repositories, curated by the kind of work they can help with.**

[日本語](README.ja.md) · [Full catalog](docs/CATALOG.en.md) · [Evaluation protocol](docs/REVIEW.md) · [Supplemental 20-title studio routes](docs/STUDIO_ROUTES.md)

This independent workbench resolves the supplied project titles and partial owner/repository links against GitHub, records the exact default-branch README commit, and records a pinned latest stable GitHub Release when available. All 13 titles matched an upstream project by title and owner. No upstream code, model, demo, audio or visual asset was run, installed or copied here.

| Creative route | Candidates |
|---|---|
| Cinematic / interactive web | MotionSites Claude Skill, Scroll World, Walk-In Skill |
| Stylized animation | Claymation, Papercraft, Stickman Video Director, Lemo Animi |
| Existing interactive experience | Tailfin, Abyssal Garden |
| Educational simulation | Teardown, Factory Skill |
| World model research | HY-World 2.0 |
| Reference only | Claude of Tanks (existing game) |

The list contains skills/kits, existing experiences and a research model, **not 13 interoperable creative engines**. For example, Scroll World produces connected clips rather than editable meshes, Papercraft is a visual style rather than a physical pattern generator, and existing demos do not necessarily generate arbitrary new worlds.

```mermaid
flowchart TD
  A[One creative brief] --> B[Select one output type]
  B --> C[Pick smallest suitable candidate]
  C --> D[Review exact license, dependencies, assets, data and budget]
  D --> E[Isolated original test]
  E --> F{Measured visual and functional quality?}
  F -->|No| G[Keep baseline or revise]
  F -->|Yes| H[Separate publication or integration review]
```

## Offline selector

Python 3.11+; standard library only. No network, account access, installs, generation or engine execution.

```sh
python3 workbench.py validate
python3 workbench.py list --category animation
python3 workbench.py show scroll-world
python3 workbench.py plan --profile landing-page
python3 workbench.py plan --profile silent-animation
python3 workbench.py plan --profile benign-education
python3 workbench.py plan --profile interactive-study
python3 workbench.py plan --profile world-research
python3 render_catalog.py --check
python3 -m unittest discover -s tests -v
```

Each plan is a list of alternative candidates and review gates, not an instruction to install or run them. World-model and Lemo Animi adoption are explicitly on hold pending exact license and environment review. The reference-only game is not selectable for an integration plan.

## Sources, license and actual limits

- [Pinned source records and release metadata](sources.lock.json): 6 latest stable releases and 7 sources with no GitHub latest stable release observed during the snapshot.
- [English catalog](docs/CATALOG.en.md) / [Japanese catalog](docs/CATALOG.ja.md)
- [Original evaluation/security checklist](docs/REVIEW.md)

MIT applies solely to this workbench's original code and text. Upstream terms are separate. In particular, MotionSites includes restricted example media/prompts, Lemo Animi has non-commercial and version-specific permissions, and HY-World 2.0 uses its custom community license with territorial/use conditions. No claim of compatibility, performance, commercial entitlement or creative quality is made. Nothing was benchmarked or generated here.
