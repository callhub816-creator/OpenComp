# OpenComp

Nuke-parity, lightweight Windows compositor built cleanly as a **patch + Python TD/Stereo overlay** on top of upstream [Natron (`RB-2.6`)](https://github.com/NatronGitHub/Natron).

## Why This Repo Layout?
- Keeps **only our custom OpenComp changes** (clean diffs, fast CI, zero submodule drift).
- GitHub Actions automatically checks out upstream `NatronGitHub/Natron@RB-2.6` with exact pinned submodules (`libs/OpenFX`, `libs/SequenceParsing`), applies `scripts/apply_patches.py`, bundles `studio_pyplugs/`, and builds a portable Windows x64 zip.

## What's Included
- **Phase 2 — Lightweight Core Build (`scripts/apply_patches.py`):**
  - `BUILD_ARENA=0` and `BUILD_GMIC=0` by default (opt-in via env vars).
  - Guards `Arena`, `GMIC`, and GPL `poppler-data` in `build-Windows-installer.sh`.
  - Updates `check-plugin-bundles.sh` to verify only requested bundles.
- **Phase 3 — Exact Nuke-Parity C++ UX (`scripts/apply_patches.py`):**
  - `Gui/Edge.cpp`: Compact 12px tucked side `mask` stub + 7px arrowhead, hides floating `"mask"` label when disconnected.
  - `Engine/Settings.cpp`: Nuke-parity default node category palette, `disconnectedArrowLength=20`, `maxPanelsOpened=4`, `autoWipe=false`, 4 GB disk cache defaults.
  - `Gui/NodeCreationDialog.cpp`: Auto-selects row 0 in native `Tab` quick node search.
- **Studio TD Modules & Stereo PyPlugs (`studio_pyplugs/`):**
  - `init.py`, `initGui.py`, `studio_td/` (6 modules), and 8 custom Stereo/2D PyPlugs (`StudioMerge2`, `StudioDepthToDisparity`, `StudioReConverge`, `StudioNewView`, `StudioOcclusionFill`, `StudioVerticalAligner`, `StudioColourMatcher`, `StudioStereoQC`).
- **Cloud Build (`/.github/workflows/build-windows.yml`):**
  - MSYS2 `UCRT64` Release build on `windows-latest`, bundles runtime DLLs + Qt plugins + Python/PySide/Shiboken + `OpenColorIO-Configs` + `studio_pyplugs/` → uploads `OpenComp-Windows-x64-portable.zip`.
- **Docs (`docs/`):**
  - `STUDIO_GUIDE.md`, `STUDIO_ROADMAP_WORKLOG.md`, `C_PLUS_PLUS_REBRAND_PLAN.md`.

## How to Build
1. Open the **Actions** tab on GitHub.
2. Select **Build OpenComp Windows Portable**.
3. Click **Run workflow** (Qt 5 Release recommended).
4. Download the `OpenComp-Windows-x64-portable` artifact zip when finished.

## License
Upstream Natron source code is licensed under GPL-2.0-or-later; packaged builds follow GPL-3.0.
