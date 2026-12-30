# -*- coding: utf-8 -*-
# Studio Compositor - Stereo ReConverge (Phase 4C)

import NatronEngine


def getPluginID():
    return "studio.stereo.ReConverge"


def getLabel():
    return "StudioReConverge"


def getVersion():
    return 1


def getGrouping():
    return "Stereo"


def getPluginDescription():
    return "Shifts Left and Right views horizontally in opposite directions to adjust screen convergence (HIT)."


def createInstance(app, group):
    in_src = app.createNode("fr.inria.built-in.Input", -1, group)
    in_src.setLabel("Source")

    out_node = app.createNode("fr.inria.built-in.Output", -1, group)

    left_view = app.createNode("fr.inria.built-in.OneView", -1, group)
    left_view.setLabel("Left")
    left_view.getParam("view").set(0)

    right_view = app.createNode("fr.inria.built-in.OneView", -1, group)
    right_view.setLabel("Right")
    right_view.getParam("view").set(1)

    t_left = app.createNode("net.sf.openfx.TransformPlugin", -1, group)
    t_left.setLabel("ShiftLeft")

    t_right = app.createNode("net.sf.openfx.TransformPlugin", -1, group)
    t_right.setLabel("ShiftRight")

    join_v = app.createNode("fr.inria.built-in.JoinViews", -1, group)

    left_view.connectInput(0, in_src)
    right_view.connectInput(0, in_src)
    t_left.connectInput(0, left_view)
    t_right.connectInput(0, right_view)
    join_v.connectInput(0, t_left)
    join_v.connectInput(1, t_right)
    out_node.connectInput(0, join_v)

    page = group.createPageParam("controlsPage", "Controls")
    p_shift = group.createDoubleParam("convergenceShift", "Convergence Shift (px)")
    p_shift.setDefaultValue(0.0)
    p_shift.setMinimum(-200.0)
    p_shift.setMaximum(200.0)
    p_shift.restoreDefaultValue()
    page.addParam(p_shift)

    group.refreshUserParamsGUI()

    t_left.getParam("translate").setExpression("-0.5 * thisGroup.convergenceShift.get()", False, 0)
    t_right.getParam("translate").setExpression("0.5 * thisGroup.convergenceShift.get()", False, 0)
