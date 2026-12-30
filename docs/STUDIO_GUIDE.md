# Studio Compositor — Artist Quick-Start Guide

Launch directly using `Start_Studio_Compositor.bat` (no installation or admin rights required).

## 1. Essential Artist Hotkeys
| Key | Action |
|---|---|
| `Tab` | Search & create any node |
| `F2` | **Quick Node Search** (clean artist node names, zero OFX clutter) |
| `M` | Merge |
| `G` | Grade |
| `C` | ColorCorrect |
| `Shift+C` | Constant |
| `T` | Transform |
| `B` | Blur |
| `O` | Roto |
| `P` | RotoPaint |
| `R` | Read |
| `W` | Write |
| `.` | Dot |
| `K` | Shuffle |
| `I` | Invert |
| `N` | Rename selected node |
| `Y` | Connect selected nodes in chain |
| `L` | Auto-Layout (align selected nodes vertically) |
| `Shift+X` | Swap A/B inputs on selected node |
| `Ctrl+Shift+X` | Extract selected node from pipe |
| `Shift+P` / `Shift+U` | Premult / Unpremult |
| `Shift+D` | Toggle Disable on selected nodes |
| `Space` | Maximize / Restore active pane |
| `H` | Fit image to active Viewer |
| `Alt+Shift+S` | **Version Up Save** (`_v001` → `_v002`, never overwrites) |
| `;` | Toggle Left / Right Stereo View |
| `1` / `2` | Connect Viewer Input |

## 2. Stereo Workflow (`Studio/Stereo` Menu)
1. **Setup Stereo Views (L-R):** Configures project views to `Left` and `Right`.
2. **New Stereo Comp Template:** One-click starter graph (`Plate_In` + `Depth_In` → `StudioNewView` → `StudioOcclusionFill` → `StudioReConverge` → `StudioStereoQC` → `Viewer1`).
2. **StudioNewView (2D-to-3D):** Connect `Source` + `Depth` map, adjust `Interaxial (px)`, `Convergence`, and `Depth Edge Softness`.
3. **StudioDepthToDisparity:** Converts a 0–1 Depth map into signed horizontal disparity.
4. **StudioReConverge (HIT):** Shifts Left/Right views to adjust zero-parallax screen plane.
5. **StudioVerticalAligner:** Fixes vertical parallax, roll, and scale mismatch on Right eye.
6. **StudioColourMatcher:** Matches Right eye Gain, Gamma, and Offset to Left eye.
7. **Difference Alignment QC / Anaglyph / SideBySide:** Instant stereo inspection modes.
8. **Roto Parallax Offset:** Splits a Roto/source node into Left & Right with horizontal parallax offset.

## 3. Notes on Custom C++ / ML Modules
- Heavy unused `GMIC` filters were disabled (`Plugins/OFX_Disabled`) for fast startup and clean node search.
- Advanced Optical-Flow `DisparityGenerator`, 3D `CameraTracker`, and ML occlusion inpainting require compiled C++/OpenCV/ONNX OpenFX plugins when scaling up.
