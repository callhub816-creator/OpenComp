# -*- coding: utf-8 -*-
# Studio Compositor - Stereo Vertical Aligner (Phase 5A)

import NatronEngine


def getPluginID():
    return "studio.stereo.VerticalAligner"


def getLabel():
    return "StudioVerticalAligner"


def getVersion():
    return 1


def getGrouping():
    return "Stereo"


def getPluginDescription():
    return "Aligns Right eye vertically, rotationally, and by scale against Left eye to remove vertical parallax."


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

    t_right = app.createNode("net.sf.openfx.TransformPlugin", -1, group)
    t_right.setLabel("AlignRight")

    join_v = app.createNode("fr.inria.built-in.JoinViews", -1, group)

    left_v.connectInput(0, in_src)
    right_v.connectInput(0, in_src)
    t_right.connectInput(0, right_v)
    join_v.connectInput(0, left_v)
    join_v.connectInput(1, t_right)
    out_node.connectInput(0, join_v)

    page = group.createPageParam("controlsPage", "Controls")

    p_vy = group.createDoubleParam("verticalOffset", "Right Vertical Offset (px)")
    p_vy.setDefaultValue(0.0)
    p_vy.setMinimum(-100.0)
    p_vy.setMaximum(100.0)
    p_vy.restoreDefaultValue()
    page.addParam(p_vy)

    p_rot = group.createDoubleParam("rotation", "Right Roll (deg)")
    p_rot.setDefaultValue(0.0)
    p_rot.setMinimum(-15.0)
    p_rot.setMaximum(15.0)
    p_rot.restoreDefaultValue()
    page.addParam(p_rot)

    p_sc = group.createDoubleParam("scale", "Right Scale")
    p_sc.setDefaultValue(1.0)
    p_sc.setMinimum(0.8)
    p_sc.setMaximum(1.2)
    p_sc.restoreDefaultValue()
    page.addParam(p_sc)

    group.refreshUserParamsGUI()

    t_right.getParam("translate").setExpression("thisGroup.verticalOffset.get()", False, 1)
    t_right.getParam("rotate").setExpression("thisGroup.rotation.get()", False, 0)
    t_right.getParam("scale").setExpression("thisGroup.scale.get()", False, 0)
    t_right.getParam("scale").setExpression("thisGroup.scale.get()", False, 1)
