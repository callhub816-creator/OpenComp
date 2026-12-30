# C++ Deep Rebrand & Lightweight Nuke-Parity Plan

> **Rule:** Execute in strict order — **First: Complete Deep Branding**, then **Lightweight Build**, then **Nuke Node/UI Parity**.

---

## Phase 1: Complete Deep White-Label Branding (Zero "Natron" Trace)
1. **Application Identity (`Global/Macros.h`, `App/NatronApp_main.cpp`):**
   - Replace `NATRON_APPLICATION_NAME` and `NATRON_ORGANIZATION_NAME` with custom Studio Brand Name.
   - Rename output executable (`Natron.exe` → `<YourBrand>.exe`, `NatronRenderer.exe` → `<YourBrand>Renderer.exe`).
2. **Visual Assets (`Gui/Resources/Images/`, `Natron.rc`, `Resources/pixmaps/`):**
   - Replace startup **Splash Screen**, app **`.ico`**, project file icon, and About dialog banner/credits.
3. **Project Extension & Paths:**
   - Change `.ntp` project extension and `%APPDATA%` / cache folder paths to `<YourBrand>`.
   - Scrub remaining user-facing `"Natron"` strings in `Gui/` dialogs, menus, and logs.
   - *(Keep internal OpenFX host handshake & standard plugin IDs intact so plugins and renders remain 100% stable.)*

---

## Phase 2: Ultra-Lightweight Core Build
1. **Strip Unused OFX Bundles:**
   - Exclude `GMIC` and `Arena` (Sketch, Oilpaint, Polaroid, PDF/CDR/Krita/SVG readers) from the build.
2. **Keep Only Production Codecs:**
   - Retain `EXR`, `DPX`, `PNG`, `TIFF`, and `FFmpeg` (ProRes/MP4/MOV); strip unused document/legacy image decoders.
3. **Modular Heavy Plugins:**
   - Keep heavy Optical-Flow / ML nodes as separate optional `.ofx` plugins so Roto/Prep sessions stay lightweight and fast.

---

## Phase 3: Exact Nuke Node Arrows, Graph & UI Parity (`Gui/`)
1. **Clean 1-Input / 1-Output Node Visuals (`Gui/NodeGui.cpp`):**
   - **Why Natron looks cluttered:** Natron visibly draws optional `Mask` input arrows (and extra `A2`/`A3` arrows on `Merge`) at all times.
   - **Nuke-style Fix:** Hide disconnected optional `Mask` arrows by default (show only a tiny side mask tab on hover/drag, just like Nuke) so 2D nodes (`Grade`, `Blur`, `Transform`, `ColorCorrect`, `Roto`) cleanly show **1 input (top) + 1 output (bottom)**, and `Merge2` shows **`B`, `A` + tucked `mask`**.
2. **Node Graph & Properties Parity:**
   - Native `Tab` quick-create with clean node names & Nuke category colors (Merge blue, Color teal, Transform purple, Roto green).
   - `A`/`B` pipe labels on `Merge`, `Ctrl` pipe dot highlight, drag-drop node onto pipe auto-insert.
   - Visual `Shuffle` channel matrix, per-knob Split-View (L/R) button, and Viewer `1/2` wipe compare.

---

## Phase 4: Compiled Stereo & VFX `.ofx` Plugins (Optional Scale-Up)
- C++/OpenCV Optical-Flow `DisparityGenerator`
- ML / Optical-Flow occlusion-inpaint `NewView`
- Stereo Roto disparity-based auto-projection (`RotoGui`)
