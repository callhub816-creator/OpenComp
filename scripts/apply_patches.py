#!/usr/bin/env python3
"""Apply OpenComp surgical patches onto upstream Natron RB-2.6 source tree.

Each replacement verifies exact match count == 1 so upstream drift fails loudly
instead of silently producing broken C++ or shell scripts.
"""

from pathlib import Path
import sys


PATCHES: list[tuple[str, str, str, str]] = [
    # --- Phase 1: Deep White-Label Rebrand (OpenComp) ---
    # Keep NATRON_ORGANIZATION_DOMAIN_{TOPLEVEL,SUB} as fr/inria so built-in plugin IDs
    # (fr.inria.built-in.Roto, RotoPaint, Read, Write, Dot, Tracker, ...) stay 100%
    # compatible with all PyPlugs, initGui.py hotkeys, and OpenFX hosts.
    (
        "Global/Macros.h",
        "Rebrand application identity and org to OpenComp (keep plugin ID domain)",
        """#define NATRON_APPLICATION_DESCRIPTION "Open-source, cross-platform, nodal video compositing software."
#define NATRON_COPYRIGHT "(C) 2018-2027 The Natron developers. (C) 2013-2018 INRIA and Alexandre Gauthier-Foichat."
#define NATRON_ORGANIZATION_NAME "INRIA"
#define NATRON_ORGANIZATION_DOMAIN_TOPLEVEL "fr"
#define NATRON_ORGANIZATION_DOMAIN_SUB "inria"
#define NATRON_ORGANIZATION_DOMAIN NATRON_ORGANIZATION_DOMAIN_SUB "." NATRON_ORGANIZATION_DOMAIN_TOPLEVEL
#define NATRON_APPLICATION_NAME "Natron" """,
        """#define NATRON_APPLICATION_DESCRIPTION "OpenComp — Lightweight nodal VFX & stereo compositing software."
#define NATRON_COPYRIGHT "(C) 2026 OpenComp. Based on Natron (GPL-2.0+)."
#define NATRON_ORGANIZATION_NAME "OpenComp"
#define NATRON_ORGANIZATION_DOMAIN_TOPLEVEL "fr"
#define NATRON_ORGANIZATION_DOMAIN_SUB "inria"
#define NATRON_ORGANIZATION_DOMAIN NATRON_ORGANIZATION_DOMAIN_SUB "." NATRON_ORGANIZATION_DOMAIN_TOPLEVEL
#define NATRON_APPLICATION_NAME "OpenComp" """,
    ),
    (
        "Global/Macros.h",
        "Rebrand project/cache/mime extensions to OpenComp (.opc / .occ)",
        """#define NATRON_PROJECT_FILE_EXT "ntp"
// The extension of Python scripts, PyPlugs and projects saved as a Python script (eProjectFileFormatPython):
// Project::isProjectFile() tells a Python project from the others by its content.
#define NATRON_PYTHON_FILE_EXT "py"
#define NATRON_PROJECT_FILE_MIME_TYPE "application/vnd.natron.project"
#define NATRON_PROJECT_UNTITLED "Untitled." NATRON_PROJECT_FILE_EXT
#define NATRON_CACHE_FILE_EXT "ntc"
#define NATRON_LAYOUT_FILE_EXT "nl"
#define NATRON_LAYOUT_FILE_MIME_TYPE "application/vnd.natron.layout"
#define NATRON_PRESETS_FILE_EXT "nps"
#define NATRON_PRESETS_FILE_MIME_TYPE "application/vnd.natron.nodepresets" """,
        """#define NATRON_PROJECT_FILE_EXT "opc"
// The extension of Python scripts, PyPlugs and projects saved as a Python script (eProjectFileFormatPython):
// Project::isProjectFile() tells a Python project from the others by its content.
#define NATRON_PYTHON_FILE_EXT "py"
#define NATRON_PROJECT_FILE_MIME_TYPE "application/vnd.opencomp.project"
#define NATRON_PROJECT_UNTITLED "Untitled." NATRON_PROJECT_FILE_EXT
#define NATRON_CACHE_FILE_EXT "occ"
#define NATRON_LAYOUT_FILE_EXT "nl"
#define NATRON_LAYOUT_FILE_MIME_TYPE "application/vnd.opencomp.layout"
#define NATRON_PRESETS_FILE_EXT "nps"
#define NATRON_PRESETS_FILE_MIME_TYPE "application/vnd.opencomp.nodepresets" """,
    ),
    (
        "App/CMakeLists.txt",
        "Output GUI executable as OpenComp.exe",
        """add_executable(Natron ${Natron_SOURCES})
natron_set_main_thread_stack_size(Natron)""",
        """add_executable(Natron ${Natron_SOURCES})
set_target_properties(Natron PROPERTIES OUTPUT_NAME "OpenComp")
natron_set_main_thread_stack_size(Natron)""",
    ),
    (
        "Renderer/CMakeLists.txt",
        "Output CLI renderer executable as OpenCompRenderer.exe",
        """add_executable(NatronRenderer ${NatronRenderer_SOURCES})
natron_set_main_thread_stack_size(NatronRenderer)""",
        """add_executable(NatronRenderer ${NatronRenderer_SOURCES})
set_target_properties(NatronRenderer PROPERTIES OUTPUT_NAME "OpenCompRenderer")
natron_set_main_thread_stack_size(NatronRenderer)""",
    ),
    # --- Phase 2: Lightweight Core Build (skip Arena & GMIC by default) ---
    (
        "tools/jenkins/build-plugins.sh",
        "Default BUILD_ARENA=0 and BUILD_GMIC=0",
        """BUILD_IO=1
BUILD_MISC=1
BUILD_ARENA=1
BUILD_GMIC=1""",
        """BUILD_IO="${BUILD_IO:-1}"
BUILD_MISC="${BUILD_MISC:-1}"
BUILD_ARENA="${BUILD_ARENA:-0}"
BUILD_GMIC="${BUILD_GMIC:-0}" """,
    ),
    (
        "tools/jenkins/build-Windows-installer.sh",
        "Guard Arena and GMIC plugin install",
        """installPlugin Arena ARENA_DLL
# openfx-gmic's bundle, GMIC<G'MIC major>.ofx.bundle (GMIC4.ofx.bundle, #2671)
for b in "${TMP_BINARIES_PATH}"/OFX/Plugins/GMIC*.ofx.bundle; do
    installPlugin "$(basename "$b" .ofx.bundle)" GMIC_DLL
done
# installPlugin skips a missing bundle: the package must have them all (#2281)
"$CWD"/check-plugin-bundles.sh "${TMP_PORTABLE_DIR}/Plugins/OFX/Natron"
# the one G'MIC bundle (check-plugin-bundles.sh), which Natron.iss installs (GmicBundle)
GMIC_BUNDLE="$(basename "${TMP_PORTABLE_DIR}"/Plugins/OFX/Natron/GMIC*.ofx.bundle)" """,
        """if [ "${BUILD_ARENA:-0}" = "1" ]; then
    installPlugin Arena ARENA_DLL
fi
GMIC_BUNDLE=""
if [ "${BUILD_GMIC:-0}" = "1" ]; then
    # openfx-gmic's bundle, GMIC<G'MIC major>.ofx.bundle (GMIC4.ofx.bundle, #2671)
    for b in "${TMP_BINARIES_PATH}"/OFX/Plugins/GMIC*.ofx.bundle; do
        installPlugin "$(basename "$b" .ofx.bundle)" GMIC_DLL
    done
    # the one G'MIC bundle (check-plugin-bundles.sh), which Natron.iss installs (GmicBundle)
    GMIC_BUNDLE="$(basename "${TMP_PORTABLE_DIR}"/Plugins/OFX/Natron/GMIC*.ofx.bundle)"
fi
# installPlugin skips a missing bundle: the package must have all requested bundles (#2281)
"$CWD"/check-plugin-bundles.sh "${TMP_PORTABLE_DIR}/Plugins/OFX/Natron" """,
    ),
    (
        "tools/jenkins/build-Windows-installer.sh",
        "Guard poppler-data copy behind BUILD_ARENA=1",
        """# poppler-data, for Arena's ReadPDF, which only GPL builds have (poppler-data's cidToUnicode,
# nameToUnicode and unicodeMap are GPL-2.0 or GPL-3.0, its COPYING; its cMap is Adobe's)
if [ "$NATRON_LICENSE" = "GPL" ]; then""",
        """# poppler-data, for Arena's ReadPDF, which only GPL builds with Arena enabled need (poppler-data's cidToUnicode,
# nameToUnicode and unicodeMap are GPL-2.0 or GPL-3.0, its COPYING; its cMap is Adobe's)
if [ "$NATRON_LICENSE" = "GPL" ] && [ "${BUILD_ARENA:-0}" = "1" ]; then""",
    ),
    (
        "tools/jenkins/check-plugin-bundles.sh",
        "Verify only requested OFX bundles",
        """for b in IO Misc CImg Shadertoy Arena 'GMIC*'; do""",
        """BUNDLES="IO Misc CImg Shadertoy"
if [ "${BUILD_ARENA:-0}" = "1" ]; then
    BUNDLES="$BUNDLES Arena"
fi
if [ "${BUILD_GMIC:-0}" = "1" ]; then
    BUNDLES="$BUNDLES GMIC*"
fi
for b in $BUNDLES; do""",
    ),
    # --- Phase 3: Exact Nuke-Parity Node Arrows, Palette & Tab Search ---
    (
        "Gui/Edge.cpp",
        "Tucked 12px side stub for disconnected mask input (hide floating label)",
        """            distToCenter += TO_DPIY( appPTR->getCurrentSettings()->getDisconnectedArrowLength() );

            srcpt = QPointF( dst.x() + (std::cos(_imp->angle) * distToCenter * sc),
                             dst.y() - (std::sin(_imp->angle) * distToCenter * sc) );
            setLine( dst.x(), dst.y(), srcpt.x(), srcpt.y() );

            if (_imp->label) {
                QFontMetrics fm(_imp->label->font(), 0);
                double cosinus = std::cos(_imp->angle);
                int yOffset = 0;
                if (cosinus < 0) {
                    yOffset = -fm.horizontalAdvance( _imp->label->text() );
                } else if ( (cosinus >= -0.01) && (cosinus <= 0.01) ) {
                    yOffset = +5;
                } else {
                    yOffset = +10;
                }

                /*adjusting dst to show label at the middle of the line*/

                QPointF labelDst = dstIntersection; //QPointF( destBBOX.x(),destBBOX.y() ) + QPointF(dstNodeSize.width() / 2.,0);

                _imp->label->setPos( ( ( labelDst.x() + srcpt.x() ) / 2. ) + yOffset, ( labelDst.y() + srcpt.y() ) / 2. - 20 );
            }""",
        """            double arrowLength = _imp->isMask
                                 ? 12.
                                 : appPTR->getCurrentSettings()->getDisconnectedArrowLength();
            distToCenter += TO_DPIY(arrowLength);

            srcpt = QPointF( dst.x() + (std::cos(_imp->angle) * distToCenter * sc),
                             dst.y() - (std::sin(_imp->angle) * distToCenter * sc) );
            setLine( dst.x(), dst.y(), srcpt.x(), srcpt.y() );

            if (_imp->label) {
                if (_imp->isMask) {
                    // Nuke-style tucked side mask stub: hide floating text label when disconnected
                    _imp->label->hide();
                    _imp->enoughSpaceToShowLabel = false;
                } else {
                    _imp->label->show();
                    _imp->enoughSpaceToShowLabel = true;
                    QFontMetrics fm(_imp->label->font(), 0);
                    double cosinus = std::cos(_imp->angle);
                    int yOffset = 0;
                    if (cosinus < 0) {
                        yOffset = -fm.horizontalAdvance( _imp->label->text() );
                    } else if ( (cosinus >= -0.01) && (cosinus <= 0.01) ) {
                        yOffset = +5;
                    } else {
                        yOffset = +10;
                    }

                    /*adjusting dst to show label at the middle of the line*/

                    QPointF labelDst = dstIntersection; //QPointF( destBBOX.x(),destBBOX.y() ) + QPointF(dstNodeSize.width() / 2.,0);

                    _imp->label->setPos( ( ( labelDst.x() + srcpt.x() ) / 2. ) + yOffset, ( labelDst.y() + srcpt.y() ) / 2. - 20 );
                }
            }""",
    ),
    (
        "Gui/Edge.cpp",
        "Compact 7px arrowhead on disconnected side mask stub",
        """    qreal arrowSize;
    if (source && dest) {
        arrowSize = TO_DPIX(ARROW_SIZE_CONNECTED) * sc;
    } else {
        arrowSize = TO_DPIX(ARROW_SIZE_DISCONNECTED) * sc;
    }""",
        """    qreal arrowSize;
    if (source && dest) {
        arrowSize = TO_DPIX(ARROW_SIZE_CONNECTED) * sc;
    } else if (_imp->isMask) {
        // Compact tucked triangle tab for disconnected side mask input (Nuke-style)
        arrowSize = TO_DPIX(7) * sc;
    } else {
        arrowSize = TO_DPIX(ARROW_SIZE_DISCONNECTED) * sc;
    }""",
    ),
    (
        "Engine/Settings.cpp",
        "Compact maxPanelsOpened=4",
        "_maxPanelsOpened->setDefaultValue(10, 0);",
        "_maxPanelsOpened->setDefaultValue(4, 0);",
    ),
    (
        "Engine/Settings.cpp",
        "Cap default disk caches at 4 GB",
        """    _maxViewerDiskCacheGB->setDefaultValue(5, 0);
    _maxDiskCacheNodeGB->setDefaultValue(10, 0);""",
        """    _maxViewerDiskCacheGB->setDefaultValue(4, 0);
    _maxDiskCacheNodeGB->setDefaultValue(4, 0);""",
    ),
    (
        "Engine/Settings.cpp",
        "Disable autoWipe by default (wipe only on W)",
        "_autoWipe->setDefaultValue(true);",
        "_autoWipe->setDefaultValue(false);",
    ),
    (
        "Engine/Settings.cpp",
        "Compact disconnectedArrowLength=20",
        "_disconnectedArrowLength->setDefaultValue(30);",
        "_disconnectedArrowLength->setDefaultValue(20);",
    ),
    (
        "Engine/Settings.cpp",
        "Nuke-parity default node category palette",
        """    _defaultNodeColor->setDefaultValue(0.7, 0);
    _defaultNodeColor->setDefaultValue(0.7, 1);
    _defaultNodeColor->setDefaultValue(0.7, 2);
    _defaultBackdropColor->setDefaultValue(0.45, 0);
    _defaultBackdropColor->setDefaultValue(0.45, 1);
    _defaultBackdropColor->setDefaultValue(0.45, 2);
    _defaultGeneratorColor->setDefaultValue(0.3, 0);
    _defaultGeneratorColor->setDefaultValue(0.5, 1);
    _defaultGeneratorColor->setDefaultValue(0.2, 2);
    _defaultReaderColor->setDefaultValue(0.7, 0);
    _defaultReaderColor->setDefaultValue(0.7, 1);
    _defaultReaderColor->setDefaultValue(0.7, 2);
    _defaultWriterColor->setDefaultValue(0.75, 0);
    _defaultWriterColor->setDefaultValue(0.75, 1);
    _defaultWriterColor->setDefaultValue(0., 2);
    _defaultColorGroupColor->setDefaultValue(0.48, 0);
    _defaultColorGroupColor->setDefaultValue(0.66, 1);
    _defaultColorGroupColor->setDefaultValue(1., 2);
    _defaultFilterGroupColor->setDefaultValue(0.8, 0);
    _defaultFilterGroupColor->setDefaultValue(0.5, 1);
    _defaultFilterGroupColor->setDefaultValue(0.3, 2);
    _defaultTransformGroupColor->setDefaultValue(0.7, 0);
    _defaultTransformGroupColor->setDefaultValue(0.3, 1);
    _defaultTransformGroupColor->setDefaultValue(0.1, 2);
    _defaultTimeGroupColor->setDefaultValue(0.7, 0);
    _defaultTimeGroupColor->setDefaultValue(0.65, 1);
    _defaultTimeGroupColor->setDefaultValue(0.35, 2);
    _defaultDrawGroupColor->setDefaultValue(0.75, 0);
    _defaultDrawGroupColor->setDefaultValue(0.75, 1);
    _defaultDrawGroupColor->setDefaultValue(0.75, 2);
    _defaultKeyerGroupColor->setDefaultValue(0., 0);
    _defaultKeyerGroupColor->setDefaultValue(1, 1);
    _defaultKeyerGroupColor->setDefaultValue(0., 2);
    _defaultChannelGroupColor->setDefaultValue(0.6, 0);
    _defaultChannelGroupColor->setDefaultValue(0.24, 1);
    _defaultChannelGroupColor->setDefaultValue(0.39, 2);
    _defaultMergeGroupColor->setDefaultValue(0.3, 0);
    _defaultMergeGroupColor->setDefaultValue(0.37, 1);
    _defaultMergeGroupColor->setDefaultValue(0.776, 2);
    _defaultViewsGroupColor->setDefaultValue(0.5, 0);
    _defaultViewsGroupColor->setDefaultValue(0.9, 1);
    _defaultViewsGroupColor->setDefaultValue(0.7, 2);
    _defaultDeepGroupColor->setDefaultValue(0., 0);
    _defaultDeepGroupColor->setDefaultValue(0., 1);
    _defaultDeepGroupColor->setDefaultValue(0.38, 2);""",
        """    // OpenComp: Nuke-parity default node category palette
    _defaultNodeColor->setDefaultValue(0.7, 0);
    _defaultNodeColor->setDefaultValue(0.7, 1);
    _defaultNodeColor->setDefaultValue(0.7, 2);
    _defaultBackdropColor->setDefaultValue(0.45, 0);
    _defaultBackdropColor->setDefaultValue(0.45, 1);
    _defaultBackdropColor->setDefaultValue(0.45, 2);
    _defaultGeneratorColor->setDefaultValue(0.3, 0);
    _defaultGeneratorColor->setDefaultValue(0.5, 1);
    _defaultGeneratorColor->setDefaultValue(0.2, 2);
    _defaultReaderColor->setDefaultValue(0.72, 0);
    _defaultReaderColor->setDefaultValue(0.72, 1);
    _defaultReaderColor->setDefaultValue(0.64, 2);
    _defaultWriterColor->setDefaultValue(0.80, 0);
    _defaultWriterColor->setDefaultValue(0.69, 1);
    _defaultWriterColor->setDefaultValue(0., 2);
    _defaultColorGroupColor->setDefaultValue(0.48, 0);
    _defaultColorGroupColor->setDefaultValue(0.66, 1);
    _defaultColorGroupColor->setDefaultValue(0.87, 2);
    _defaultFilterGroupColor->setDefaultValue(0.80, 0);
    _defaultFilterGroupColor->setDefaultValue(0.50, 1);
    _defaultFilterGroupColor->setDefaultValue(0.25, 2);
    _defaultTransformGroupColor->setDefaultValue(0.65, 0);
    _defaultTransformGroupColor->setDefaultValue(0.48, 1);
    _defaultTransformGroupColor->setDefaultValue(0.66, 2);
    _defaultTimeGroupColor->setDefaultValue(0.69, 0);
    _defaultTimeGroupColor->setDefaultValue(0.64, 1);
    _defaultTimeGroupColor->setDefaultValue(0.34, 2);
    _defaultDrawGroupColor->setDefaultValue(0.60, 0);
    _defaultDrawGroupColor->setDefaultValue(0.76, 1);
    _defaultDrawGroupColor->setDefaultValue(0.44, 2);
    _defaultKeyerGroupColor->setDefaultValue(0., 0);
    _defaultKeyerGroupColor->setDefaultValue(0.85, 1);
    _defaultKeyerGroupColor->setDefaultValue(0., 2);
    _defaultChannelGroupColor->setDefaultValue(0.62, 0);
    _defaultChannelGroupColor->setDefaultValue(0.24, 1);
    _defaultChannelGroupColor->setDefaultValue(0.39, 2);
    _defaultMergeGroupColor->setDefaultValue(0.29, 0);
    _defaultMergeGroupColor->setDefaultValue(0.36, 1);
    _defaultMergeGroupColor->setDefaultValue(0.72, 2);
    _defaultViewsGroupColor->setDefaultValue(0.5, 0);
    _defaultViewsGroupColor->setDefaultValue(0.9, 1);
    _defaultViewsGroupColor->setDefaultValue(0.7, 2);
    _defaultDeepGroupColor->setDefaultValue(0., 0);
    _defaultDeepGroupColor->setDefaultValue(0., 1);
    _defaultDeepGroupColor->setDefaultValue(0.38, 2);""",
    ),
    (
        "Gui/NodeCreationDialog.cpp",
        "Auto-select top match in Tab quick node search",
        """    if ( _imp->listView->isWindow() ) {
        _imp->listView->move(p);
    }
    _imp->listView->show();""",
        """    _imp->listView->setCurrentIndex( _imp->model->index(0, 0) );
    if ( _imp->listView->isWindow() ) {
        _imp->listView->move(p);
    }
    _imp->listView->show();""",
    ),
]


def main() -> int:
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <upstream-natron-dir> [--dry-run]", file=sys.stderr)
        return 2
    root = Path(sys.argv[1])
    dry_run = "--dry-run" in sys.argv[2:]
    failed = 0

    for rel_path, desc, old, new in PATCHES:
        old = old.rstrip(" ")
        new = new.rstrip(" ")
        # Allow flat scratch directory lookup if needed during dry-run
        target = root / rel_path
        if not target.exists():
            print(f"[FAIL] Missing file: {target} ({desc})")
            failed += 1
            continue
        text = target.read_text(encoding="utf-8")
        count = text.count(old)
        if count != 1:
            print(f"[FAIL] Expected 1 match, got {count}: {rel_path} — {desc}")
            failed += 1
            continue
        if not dry_run:
            target.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")
        print(f"[OK]   {rel_path} — {desc}")

    if failed:
        print(f"\n{failed} patch(es) failed!", file=sys.stderr)
        return 1
    print(f"\nAll {len(PATCHES)} patches applied successfully ({'dry-run' if dry_run else 'written'}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
