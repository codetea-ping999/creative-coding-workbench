# Evaluation protocol / 導入評価・安全性

## Evidence boundary

Only upstream repository metadata, fixed README text, and selected license files were inspected. Release tags identify a snapshot, not an audited package or artifact. No stable release means GitHub's latest-release API did not return one at the review time, not that a project never had a release. The project title/owner links were resolved to a matching repository; this is not evidence of authorship by the original post's author. No models, samples, media, demos or engines were run or downloaded.

## Before enabling one candidate

1. Choose one measurable deliverable, not every tool. Compare against a minimal baseline.
2. Verify source, dependencies and release integrity, actual host/browser/engine version, license, usage terms, external services and costs.
3. Use isolated workspace and original fictional/synthetic assets. Neither access to private files nor sending media or personal data to hosted services is implied.
4. Require permission for any installation, image/video generation service, account, network request, cost, source change or publication. Hosted connectors, telemetry and uploads are not part of this kit.
5. Record actual test outputs, failures and visual review; never infer quality from a showcase.
6. Retain or discard a candidate according to the evidence. An integrated pipeline is a separate decision.

| Route | Small test | Evidence required |
|---|---|---|
| Web | Single original product hero with non-sensitive dummy assets | screenshots across breakpoints; keyboard/reduced-motion behavior; network and console review |
| Animation | Original simple character, silent 2-second loop | Actual decoded frames, first/last seam, consistent form and visual review; no soundtrack acquisition/reproduction |
| Interactive study | Inspect a benign existing browser scene in isolation (when separately authorized) | browser/GPU compatibility, frame times, input responsiveness, network/resource scope |
| Benign educational simulation | Synthetic toy mechanism or process queue | known dimensions or hand-calculated outputs, assumptions, failure modes; not a physical safety certification |
| World research | First assess device fit and licenses before any inference | exact checkpoint/environment, GPU/memory/storage budget, geometry/point cloud or other actual editable output |

## Risk-specific considerations

- MotionSites code and many prompts have MIT terms, but Web Builder examples/media have separate conditions at the pinned license. Walk-In examples are not evidence that every page is a general 3D model.
- Scroll World uses third-party image/video pipelines with costs; no automatic translation of prompts into paid requests. Video chains are not mesh worlds.
- Claymation can operate through code; its published examples and timings are not our benchmark. Papercraft's visual style does not imply real printable construction patterns.
- Stickman and Lemo may use models, generated assets, online voices or audio resource downloads. This workbench does not fetch or generate audio; use silent evaluation and original or authorized visual assets. Lemo's main and latest stable terms differ: its base license is CC BY-NC 4.0 with version-specific additional permissions. Keep commercial use on hold until the exact intended version is reviewed.
- Tailfin and Abyssal Garden are existing experiences, not arbitrary-world generators. Tailfin is not flight instruction or real navigation guidance. The listed tank game is a title/URL reference only, no development or execution assistance.
- Factory Skill describes discrete-event modeling with limitations; use synthetic inputs, do not upload real factory data or use it for safety-critical decisions. Teardown is an educational visualization, not validated engineering output.
- HY-World uses a custom Tencent community license with territorial/use restrictions. Distinct components, checkpoints and third-party terms need review; CUDA recommendation is not evidence that a particular machine works. No weight download, API call or inference has been made.

## Rollback & update

Before a separately authorized trial, record its environment, dependencies, settings and generated artifacts. Keep original assets unchanged, use a disposable workspace, stop trial processes and remove only trial-owned files/credential scopes on rollback. Catalog updates require explicit source verification, new pinned metadata, regenerated tables and passing local tests; never auto-install on catalog refresh.
