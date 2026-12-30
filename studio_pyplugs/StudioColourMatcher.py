# -*- coding: utf-8 -*-
# Studio Compositor - Stereo Colour Matcher (Phase 5A)

import NatronEngine


def getPluginID():
    return "studio.stereo.ColourMatcher"


def getLabel():
    return "StudioColourMatcher"


def getVersion():
    return 1


def getGrouping():
    return "Stereo"


def getPluginDescription():
    return "Matches Right eye gain, gamma, and offset to Left eye for balanced stereo color."


def createInstance(app, group):
    in_src = app.createNode("fr.inria.built-in.Input", -1, group)
    in_src.setLabel("Source")

    out_node = app.createNode("fr.inria.built-in.Output", -1, group)

    left_v = app.createNode("fr.inria.built-in.OneView", -1, group)
    left_v.setLabel("Left")
    left_v.getParam("view").set(0)

    right_v = app.createNode("fr.inria.built-in.OneView", -1, group)
    right_v.setLabel("Right")
    right_v.getParam("view").set(1)

    grade_r = app.createNode("net.sf.openfx.GradePlugin", -1, group)
    grade_r.setLabel("MatchRight")

    join_v = app.createNode("fr.inria.built-in.JoinViews", -1, group)

    left_v.connectInput(0, in_src)
    right_v.connectInput(0, in_src)
    grade_r.connectInput(0, right_v)
    join_v.connectInput(0, left_v)
    join_v.connectInput(1, grade_r)
    out_node.connectInput(0, join_v)

    page = group.createPageParam("controlsPage", "Controls")

    p_gain = group.createDoubleParam("rightGain", "Right Gain")
    p_gain.setDefaultValue(1.0)
    p_gain.setMinimum(0.0)
    p_gain.setMaximum(4.0)
    p_gain.restoreDefaultValue()
    page.addParam(p_gain)

    p_gamma = group.createDoubleParam("rightGamma", "Right Gamma")
    p_gamma.setDefaultValue(1.0)
    p_gamma.setMinimum(0.2)
    p_gamma.setMaximum(4.0)
    p_gamma.restoreDefaultValue()
    page.addParam(p_gamma)

    p_off = group.createDoubleParam("rightOffset", "Right Offset")
    p_off.setDefaultValue(0.0)
    p_off.setMinimum(-1.0)
    p_off.setMaximum(1.0)
    p_off.restoreDefaultValue()
    page.addParam(p_off)

    group.refreshUserParamsGUI()

    for ch in (0, 1, 2):
        grade_r.getParam("multiply").setExpression("thisGroup.rightGain.get()", False, ch)
        grade_r.getParam("gamma").setExpression("thisGroup.rightGamma.get()", False, ch)
        grade_r.getParam("offset").setExpression("thisGroup.rightOffset.get()", False, ch)
