# Studio Compositor - TD-Friendly GUI Entry Point
# All logic lives in Plugins/PyPlugs/studio_td/ for easy TD maintenance.

import NatronGui
from qtpy import QtCore
from studio_td.nk_importer import open_nk_import_dialog
from studio_td.node_palette import open_quick_node_palette
from studio_td.nodes_2d import (
    auto_layout_selected,
    connect_selected_chain,
    create_node_smart,
    extract_selected_node,
    fit_active_viewer,
    rename_selected_node,
    save_version_up,
    swap_ab_inputs,
    toggle_disable_selected,
)
from studio_td.stereo_tools import (
    build_stereo_template,
    preview_stereo_diff,
    roto_parallax_offset,
    split_eyes,
    toggle_stereo_view,
)
from studio_td.ui_branding import start_branding_guard, toggle_maximize_active_pane


def studioMerge():
    return create_node_smart(app, "studio.2d.Merge2")


def studioGrade():
    return create_node_smart(app, "net.sf.openfx.GradePlugin")


def studioColorCorrect():
    return create_node_smart(app, "net.sf.openfx.ColorCorrectPlugin")


def studioTransform():
    return create_node_smart(app, "net.sf.openfx.TransformPlugin")


def studioBlur():
    return create_node_smart(app, "net.sf.cimg.CImgBlur")


def studioRoto():
    return create_node_smart(app, "fr.inria.built-in.Roto")


def studioRotoPaint():
    return create_node_smart(app, "fr.inria.built-in.RotoPaint")


def studioRead():
    return create_node_smart(app, "fr.inria.built-in.Read")


def studioWrite():
    return create_node_smart(app, "fr.inria.built-in.Write")


def studioDot():
    return create_node_smart(app, "fr.inria.built-in.Dot")


def studioShuffle():
    return create_node_smart(app, "net.sf.openfx.ShufflePlugin")


def studioConstant():
    return app.createNode("net.sf.openfx.ConstantPlugin")


def studioPremult():
    return create_node_smart(app, "net.sf.openfx.Premult")


def studioUnpremult():
    return create_node_smart(app, "net.sf.openfx.Unpremult")


def studioKeyer():
    return create_node_smart(app, "net.sf.openfx.KeyerPlugin")


def studioChromaKeyer():
    return create_node_smart(app, "net.sf.openfx.ChromaKeyerPlugin")


def studioDespill():
    return create_node_smart(app, "net.sf.openfx.Despill")


def studioInvert():
    return create_node_smart(app, "net.sf.openfx.Invert")


def studioClamp():
    return create_node_smart(app, "net.sf.openfx.Clamp")


def studioCrop():
    return create_node_smart(app, "net.sf.openfx.CropPlugin")


def studioCornerPin():
    return create_node_smart(app, "net.sf.openfx.CornerPinPlugin")


def studioTracker():
    return create_node_smart(app, "fr.inria.built-in.Tracker")


def studioSwitch():
    return create_node_smart(app, "net.sf.openfx.switchPlugin")


def studioIDistort():
    return create_node_smart(app, "net.sf.openfx.IDistort")


def studioSTMap():
    return create_node_smart(app, "net.sf.openfx.STMap")


def studioEdgeExtend():
    return create_node_smart(app, "eu.cimg.EdgeExtend")


def studioInpaint():
    return create_node_smart(app, "eu.cimg.Inpaint")


def studioCard3D():
    return create_node_smart(app, "net.sf.openfx.Card3D")


def studioBackDrop():
    return app.createNode("fr.inria.built-in.BackDrop")


def studioOneView():
    return create_node_smart(app, "fr.inria.built-in.OneView")


def studioJoinViews():
    return create_node_smart(app, "fr.inria.built-in.JoinViews")


def studioAnaglyph():
    return create_node_smart(app, "net.sf.openfx.anaglyphPlugin")


def studioSideBySide():
    return create_node_smart(app, "net.sf.openfx.sideBySidePlugin")


def studioDepthToDisparity():
    return create_node_smart(app, "studio.stereo.DepthToDisparity")


def studioReConverge():
    return create_node_smart(app, "studio.stereo.ReConverge")


def studioNewView():
    return create_node_smart(app, "studio.stereo.NewView")


def studioVerticalAligner():
    return create_node_smart(app, "studio.stereo.VerticalAligner")


def studioColourMatcher():
    return create_node_smart(app, "studio.stereo.ColourMatcher")


def studioSetupStereo():
    studioSetupStereoViews(app)


def studioToggleStereoView():
    toggle_stereo_view(app)


def studioSplitEyes():
    split_eyes(app)


def studioPreviewStereoDiff():
    preview_stereo_diff(app)


def studioStereoRotoOffset():
    roto_parallax_offset(app)


def studioNewStereoTemplate():
    return build_stereo_template(app, studioSetupStereoViews)


def studioDenoise():
    return create_node_smart(app, "net.sf.cimg.CImgDenoise")


def studioGrain():
    return create_node_smart(app, "net.sf.openfx.SeGrain")


def studioLensDistortion():
    return create_node_smart(app, "net.sf.openfx.LensDistortion")


def studioRetime():
    return create_node_smart(app, "net.sf.openfx.Retime")


def studioVectorToColor():
    return create_node_smart(app, "net.sf.openfx.VectorToColorPlugin")


def studioToggleDisable():
    toggle_disable_selected(app)


def studioRenameNode():
    rename_selected_node(app)


def studioConnectChain():
    connect_selected_chain(app)


def studioSwapAB():
    swap_ab_inputs(app)


def studioExtractNode():
    extract_selected_node(app)


def studioAutoLayout():
    auto_layout_selected(app)


def studioFitViewer():
    fit_active_viewer(app)


def studioMaximizePane():
    toggle_maximize_active_pane()


def studioStereoQC():
    return create_node_smart(app, "studio.stereo.StereoQC")


def studioOcclusionFill():
    return create_node_smart(app, "studio.stereo.OcclusionFill")


def studioQuickPalette():
    open_quick_node_palette(app)


def studioVersionUp():
    save_version_up(app)


def studioImportNK():
    open_nk_import_dialog(app)


def studioShowGuide():
    """Show quick artist hotkey & stereo workflow cheat sheet."""
    from qtpy import QtWidgets
    msg = (
        "<b>Studio Compositor — Quick Artist Guide</b><br><br>"
        "<b>Node Hotkeys:</b><br>"
        "F2 : Quick Node Search (clean names)<br>"
        "M : Merge2 (2-input) | G : Grade | C : ColorCorrect | Shift+C : Constant<br>"
        "T : Transform | B : Blur | O : Roto | P : RotoPaint | R : Read | W : Write<br>"
        ". : Dot | K : Shuffle | I : Invert | Shift+P / Shift+U : Premult / Unpremult<br><br>"
        "<b>Graph & Viewer:</b><br>"
        "N : Rename | Y : Connect Chain | L : Auto-Layout | Shift+X : Swap A/B<br>"
        "Ctrl+Shift+X : Extract Node | Shift+D : Disable | H : Fit Viewer | Space : Maximize Pane<br>"
        "Alt+Shift+S : Version Up Save (_v001 -&gt; _v002)<br><br>"
        "<b>Stereo Workflow:</b><br>"
        "; : Toggle Left / Right View | Studio/Stereo/New Stereo Comp Template"
    )
    QtWidgets.QMessageBox.information(None, "Studio Compositor — Artist Guide", msg)


_NO_MOD = QtCore.Qt.KeyboardModifier.NoModifier
_SHIFT_MOD = QtCore.Qt.KeyboardModifier.ShiftModifier

_STUDIO_COMMANDS = [
    ("Studio/Nodes/Merge2 (2-Input)", "studioMerge", QtCore.Qt.Key.Key_M, _NO_MOD),
    ("Studio/Nodes/Grade", "studioGrade", QtCore.Qt.Key.Key_G, _NO_MOD),
    ("Studio/Nodes/ColorCorrect", "studioColorCorrect", QtCore.Qt.Key.Key_C, _NO_MOD),
    ("Studio/Nodes/Transform", "studioTransform", QtCore.Qt.Key.Key_T, _NO_MOD),
    ("Studio/Nodes/Blur", "studioBlur", QtCore.Qt.Key.Key_B, _NO_MOD),
    ("Studio/Nodes/Roto", "studioRoto", QtCore.Qt.Key.Key_O, _NO_MOD),
    ("Studio/Nodes/RotoPaint", "studioRotoPaint", QtCore.Qt.Key.Key_P, _NO_MOD),
    ("Studio/Nodes/Read", "studioRead", QtCore.Qt.Key.Key_R, _NO_MOD),
    ("Studio/Nodes/Write", "studioWrite", QtCore.Qt.Key.Key_W, _NO_MOD),
    ("Studio/Nodes/Dot", "studioDot", QtCore.Qt.Key.Key_Period, _NO_MOD),
    ("Studio/Nodes/Shuffle", "studioShuffle", QtCore.Qt.Key.Key_K, _NO_MOD),
    ("Studio/Nodes/Constant", "studioConstant", QtCore.Qt.Key.Key_C, _SHIFT_MOD),
    ("Studio/2D/Premult", "studioPremult", QtCore.Qt.Key.Key_P, _SHIFT_MOD),
    ("Studio/2D/Unpremult", "studioUnpremult", QtCore.Qt.Key.Key_U, _SHIFT_MOD),
    ("Studio/2D/Keyer", "studioKeyer", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/ChromaKeyer", "studioChromaKeyer", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/Despill", "studioDespill", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/Invert", "studioInvert", QtCore.Qt.Key.Key_I, _NO_MOD),
    ("Studio/2D/Clamp", "studioClamp", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/Crop", "studioCrop", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/CornerPin", "studioCornerPin", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/Tracker", "studioTracker", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/Switch", "studioSwitch", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/IDistort", "studioIDistort", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/STMap", "studioSTMap", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/EdgeExtend", "studioEdgeExtend", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/Inpaint", "studioInpaint", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/Card3D", "studioCard3D", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/2D/BackDrop", "studioBackDrop", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Setup Stereo Views (L-R)", "studioSetupStereo", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/New Stereo Comp Template", "studioNewStereoTemplate", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Toggle Left-Right View", "studioToggleStereoView", QtCore.Qt.Key.Key_Semicolon, _NO_MOD),
    ("Studio/Stereo/Split Left & Right Eyes", "studioSplitEyes", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/OneView", "studioOneView", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/JoinViews", "studioJoinViews", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Anaglyph", "studioAnaglyph", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/SideBySide", "studioSideBySide", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Difference Alignment QC", "studioPreviewStereoDiff", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Depth To Disparity", "studioDepthToDisparity", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/ReConverge (HIT)", "studioReConverge", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/NewView (2D-to-3D)", "studioNewView", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Occlusion Fill", "studioOcclusionFill", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Vertical Aligner", "studioVerticalAligner", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Colour Matcher", "studioColourMatcher", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/StereoQC (All-in-One)", "studioStereoQC", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Stereo/Roto Parallax Offset", "studioStereoRotoOffset", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Advanced/Denoise", "studioDenoise", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Advanced/Grain", "studioGrain", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Advanced/LensDistortion", "studioLensDistortion", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Advanced/Retime", "studioRetime", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Advanced/VectorToColor", "studioVectorToColor", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Edit/Toggle Disable", "studioToggleDisable", QtCore.Qt.Key.Key_D, _SHIFT_MOD),
    ("Studio/Edit/Rename Node", "studioRenameNode", QtCore.Qt.Key.Key_N, _NO_MOD),
    ("Studio/Edit/Connect Chain", "studioConnectChain", QtCore.Qt.Key.Key_Y, _NO_MOD),
    ("Studio/Edit/Swap A-B Inputs", "studioSwapAB", QtCore.Qt.Key.Key_X, _SHIFT_MOD),
    ("Studio/Edit/Extract Node", "studioExtractNode", QtCore.Qt.Key.Key_X, QtCore.Qt.KeyboardModifier.ControlModifier | _SHIFT_MOD),
    ("Studio/Edit/Auto Layout (Align)", "studioAutoLayout", QtCore.Qt.Key.Key_L, _NO_MOD),
    ("Studio/View/Fit Viewer", "studioFitViewer", QtCore.Qt.Key.Key_H, _NO_MOD),
    ("Studio/View/Maximize Active Pane", "studioMaximizePane", QtCore.Qt.Key.Key_Space, _NO_MOD),
    ("Studio/Quick Node Search", "studioQuickPalette", QtCore.Qt.Key.Key_F2, _NO_MOD),
    ("Studio/File/Version Up Save", "studioVersionUp", QtCore.Qt.Key.Key_S, QtCore.Qt.KeyboardModifier.AltModifier | _SHIFT_MOD),
    ("Studio/Import/Import Basic .nk Script", "studioImportNK", QtCore.Qt.Key.Key_0, _NO_MOD),
    ("Studio/Help/Artist Hotkey Guide", "studioShowGuide", QtCore.Qt.Key.Key_F1, _SHIFT_MOD),
]

for _menu_path, _fn_name, _key, _mod in _STUDIO_COMMANDS:
    if _key == QtCore.Qt.Key.Key_0:
        NatronGui.natron.addMenuCommand(_menu_path, _fn_name)
    else:
        NatronGui.natron.addMenuCommand(_menu_path, _fn_name, _key, _mod)

QtCore.QTimer.singleShot(1500, start_branding_guard)
print("Info: Studio Compositor TD-modular GUI loaded.")
