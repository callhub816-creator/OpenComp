# -*- coding: utf-8 -*-
# Studio Compositor - All-in-One Stereo QC Node (Anaglyph / SideBySide / Difference)

import NatronEngine


def getPluginID():
    return "studio.stereo.StereoQC"


def getLabel():
    return "StudioStereoQC"


def getVersion():
    return 1


def getGrouping():
    return "Stereo"


def getPluginDescription():
    return "All-in-one Stereo QC node: switch between Anaglyph, Side-by-Side, and L/R Difference."


def createInstance(app, group):
    in_src = app.createNode("fr.inria.built-in.Input", -1, group)
    in_src.setLabel("Source")

    out_node = app.createNode("fr.inria.built-in.Output", -1, group)

    anaglyph = app.createNode("net.sf.openfx.anaglyphPlugin", -1, group)
    anaglyph.setLabel("Anaglyph")
    anaglyph.connectInput(0, in_src)

    sbs = app.createNode("net.sf.openfx.sideBySidePlugin", -1, group)
    sbs.setLabel("SideBySide")
    sbs.connectInput(0, in_src)

    left_v = app.createNode("fr.inria.built-in.OneView", -1, group)
    left_v.setLabel("QC_Left")
    left_v.getParam("view").set(0)
    left_v.connectInput(0, in_src)

    right_v = app.createNode("fr.inria.built-in.OneView", -1, group)
    right_v.setLabel("QC_Right")
    right_v.getParam("view").set(1)
    right_v.connectInput(0, in_src)

    diff = app.createNode("net.sf.openfx.MergeDifference", -1, group)
    diff.setLabel("Difference")
    diff.connectInput(0, left_v)
    diff.connectInput(1, right_v)

    sw = app.createNode("net.sf.openfx.switchPlugin", -1, group)
    sw.setLabel("ModeSwitch")
    sw.connectInput(0, anaglyph)
    sw.connectInput(1, sbs)
    sw.connectInput(2, diff)
    out_node.connectInput(0, sw)

    page = group.createPageParam("controlsPage", "Controls")
    p_mode = group.createChoiceParam("qcMode", "QC Mode")
    p_mode.setOptions([
        ("Anaglyph", "Red/Cyan Anaglyph"),
        ("SideBySide", "Side-by-Side L/R"),
        ("Difference", "Left/Right Difference"),
    ])
    p_mode.setDefaultValue(0)
    p_mode.restoreDefaultValue()
    page.addParam(p_mode)

    group.refreshUserParamsGUI()
    sw.getParam("which").setExpression("thisGroup.qcMode.get()", False, 0)
