# Studio Compositor — Master Roadmap & Worklog

> Reference document for all completed work, current status, and upcoming C++ / OpenFX phases.

## Completed Baseline (Python Hooks, TD Architecture & Stereo PyPlugs on `Natron-2.5.0-Windows-x86_64`)
- **Security & Data-Leak Audit (`Natron-RB-2.6` + Custom `Plugins/PyPlugs/`):**
  - Audited `Engine/`, `Gui/`, `App/` for `telemetry`, `analytics`, `CrashReporter`, `QNetworkAccessManager`, `checkForUpdates`.
  - Audited all custom Python files (`init.py`, `initGui.py`, `studio_td/*.py`, `Studio*.py`) for `http://`, `https://`, `urllib`, `requests`, `socket`, `subprocess`, `os.system`, `eval`, `exec`, and hardcoded personal identifiers (`0` matches).
  - **Result:** Zero telemetry, zero analytics, zero crash-upload reporter, zero data leaks. `checkForUpdates` is explicitly locked to `False` in `init.py` + `--setting checkForUpdates=false` in `Start_Studio_Compositor.bat`.
- **Production Bug Fixes Verified:**
  - `StudioMerge2.py`: Added missing `Operation` (`over`, `plus`, `multiply`, `screen`, `stencil`, `mask`, etc.) dropdown alongside `Mix`.
  - `studio_td/nodes_2d.py`: Added `< 2` input guard in `swap_ab_inputs` and `try/except` guards in `extract_selected_node`.
  - `studio_td/nk_importer.py` — Safe non-`eval` basic `.nk` script importer (`Studio/Import/Import Basic .nk Script`).
  - `nodes_2d.py`: `save_version_up` (`Alt+Shift+S`) auto-increments `_v001 → _v002` safely without overwriting.
  - `init.py`: Enforces `checkForUpdates=False`, `autoSaveUnSavedProjects=True`, `autoSaveDelay=30s`, `ocioConfig=nuke-default`, and caps `maxViewerDiskCache` / `maxDiskCacheNode` to `4` GB (`onProjectCreated` + `onProjectLoaded`).
  - `Start_Studio_Compositor.bat`: Exports `NATRON_PLUGIN_PATH` to `Plugins/PyPlugs` so custom PyPlugs always resolve cleanly.
- **TD-Friendly Modular Architecture (`Plugins/PyPlugs/studio_td/`):**
  - `studio_td/config.py` — Branding (`APP_BRAND_NAME`), `DEFAULT_FPS`, `DISABLE_UPDATE_CHECKS`, `INTERACTIVE_OVERLAY_PLUGINS`.
  - `studio_td/nodes_2d.py` — `create_node_smart`, `swap_ab_inputs` (`Shift+X`), `toggle_disable_selected` (`Shift+D`), `rename_selected_node` (`N`), `connect_selected_chain` (`Y`).
  - `studio_td/stereo_tools.py` — `toggle_stereo_view` (`;`), `split_eyes`, `preview_stereo_diff`, `roto_parallax_offset`, `build_stereo_template` (`New Stereo Comp Template`).
  - `studio_td/ui_branding.py` — Persistent white-label window title guard, Nuke-style `#e08b26` amber QSS accents, & `Space` pane maximize/restore (`toggle_maximize_active_pane`).
  - `StudioStereoQC.py` (`studio.stereo.StereoQC`) — All-in-one Stereo QC node (Anaglyph / Side-by-Side / Difference).
  - `StudioOcclusionFill.py` (`studio.stereo.OcclusionFill`) — Disocclusion hole/edge-fill PyPlug (`eu.cimg.EdgeExtend`).
  - `studio_td/node_palette.py` — Clean PySide2 Quick Node Search (`F2`) with artist-friendly names (`Merge2`, `Grade`, `Roto`, `StudioNewView`, etc.).
  - Additional hotkeys: `Ctrl+Shift+X` Extract Node, `L` Auto-Layout, `H` Fit Viewer, `Shift+P`/`Shift+U` Premult/Unpremult, `F2` Quick Node Search.
- **Clean 2-Input Merge & Branding:**
  - `StudioMerge2.py` (`studio.2d.Merge2`) — Clean `B`, `A`, `Mask` (3 inputs total, replacing multi-input clutter on `M`).
  - `Start_Studio_Compositor.bat` — One-click portable launcher (no admin/install needed, offline update check disabled).
  - `STUDIO_GUIDE.md` — Artist quick-start & hotkey reference.
- **Artist Hotkeys & Auto-Connect (`Plugins/PyPlugs/initGui.py`):**
  - `M` Merge2, `G` Grade, `C` ColorCorrect, `Shift+C` Constant, `T` Transform, `B` Blur, `O` Roto, `P` RotoPaint, `R` Read, `W` Write, `.` Dot, `K` Shuffle, `I` Invert, `N` Rename, `Y` Connect Chain, `Shift+D` Toggle Disable, `Shift+X` Swap A/B, `;` Toggle L/R View.
  - Auto-select + auto-connect `Viewer1` on interactive overlay nodes (`Roto`, `RotoPaint`, `Transform`, `CornerPin`, `Crop`, `Tracker`).
- **Lightweight Core:**
  - Disabled heavy `GMIC.ofx.bundle` → moved to `Plugins/OFX_Disabled/GMIC.ofx.bundle` (219 active plugins).
- **Stereo PyPlugs (`Plugins/PyPlugs/`):**
  - `StudioDepthToDisparity.py` (`studio.stereo.DepthToDisparity`)
  - `StudioReConverge.py` (`studio.stereo.ReConverge`)
  - `StudioNewView.py` (`studio.stereo.NewView`)
  - `StudioVerticalAligner.py` (`studio.stereo.VerticalAligner`)
  - `StudioColourMatcher.py` (`studio.stereo.ColourMatcher`)
  - `init.py` — `studioSetupStereoViews()` + 24 fps default callback.

---

## C++ Parity Phases (Natron-RB-2.6 Source)

### Phase 1: Deep White-Label Rebrand & Windows Build Pipeline
- [x] **1A:** Checked Windows C++ build toolchain (`MSYS2` `pacman.exe` blocked locally by **Windows Application Control policy**; Admin/UAC unavailable). Created GitHub Actions cloud build workflow: `Natron-RB-2.6/.github/workflows/build-windows.yml` (MSYS2 UCRT64, portable `.zip` artifact, Qt5/Qt6 selectable).
- [ ] **1B (Waiting on final brand name/icon):** Replace `NATRON_APPLICATION_NAME`, `NATRON_ORGANIZATION_NAME`, executable names, `.ntp` extension, `%APPDATA%` paths, splash screen, `.ico`, About dialog, and remaining user-facing `"Natron"` strings in `Natron-RB-2.6/`.

### Phase 2: Ultra-Lightweight Core Build (`Natron-RB-2.6/tools/jenkins/`)
- [x] **2A:** Updated `build-plugins.sh` to default `BUILD_ARENA=0` and `BUILD_GMIC=0` (opt-in via env vars); core `IO`, `Misc`, `CImg`, `Shadertoy` remain enabled.
- [x] **2B:** Updated `build-Windows-installer.sh` to guard `Arena`, `GMIC`, and GPL `poppler-data` behind `BUILD_ARENA=1` / `BUILD_GMIC=1`, and updated `check-plugin-bundles.sh` to verify only requested bundles.
- [ ] **2C (Optional):** Strip unused legacy decoders in `openfx-io` if further size reduction is needed.

### Phase 3: Exact Nuke Node Arrows, Graph, `Tab` Menu, Properties & UX Parity (`Natron-RB-2.6/`)
- [x] **3A (Clean Node Arrows — `Gui/Edge.cpp`):** Disconnected side `mask` inputs now draw as compact 12px tucked stubs with a 7px arrowhead and hidden floating `"mask"` label (connected masks still display normally).
- [x] **3B (Nuke Palette & Compact Defaults — `Engine/Settings.cpp`):** Updated default node category colors to Nuke-parity palette (Transform purple, Draw/Roto sage green, Merge blue, Color teal, Filter orange, Keyer green, Channel plum, Time olive-gold, Reader grey-beige, Writer amber-gold), `disconnectedArrowLength=20`, `maxPanelsOpened=4`, `autoWipe=false`, and 4 GB disk cache defaults.
- [x] **3C (Native `Tab` Search — `Gui/NodeCreationDialog.cpp`):** Auto-selects row 0 in `CompleterLineEdit::filterText()` so typing + `Enter` immediately highlights & creates the top match like Nuke.
- [x] **3D (Verified already built-in to `Natron-RB-2.6`):** Auto-active Roto Bezier / RotoPaint Brush (`Engine/RotoPaint.cpp:1143-1154`), `Space` pane maximize, `Shift+X` swap inputs, `Ctrl+Shift+X` extract node, `Tab` create node, drag-drop node onto pipe highlight (`NodeGraph20.cpp`), Viewer `W` wipe & `R/G/B/A/Luminance/Matte` channels (`ViewerTab.cpp`).
- [ ] **3E (Cloud Build & QA Verification):** Push `Natron-RB-2.6/` to GitHub to run `build-windows.yml`, verify compiled binary, fix any compile/runtime/UX issues.

### Phase 4: Compiled C++ / OpenCV / ONNX Stereo & VFX Nodes (Optional Scale-Up)
- [ ] **4A:** Native `.ofx` plugins (`DisparityGenerator`, occlusion-inpaint `NewView`, `PlanarTracker`/`Denoise`)
- [ ] **4B:** End-to-end Stereo shot stress test + performance benchmark
- [ ] **4C:** Fix artifacts/bugs and generate final production report
