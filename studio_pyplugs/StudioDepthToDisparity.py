# -*- coding: utf-8 -*-
# Studio Compositor - Depth to Disparity Converter (Phase 4C)

import NatronEngine


def getPluginID():
    return "studio.stereo.DepthToDisparity"


def getLabel():
    return "StudioDepthToDisparity"


def getVersion():
    return 1


def getGrouping():
    return "Stereo"


def getPluginDescription():
    return "Converts a 0..1 Depth map into signed horizontal disparity using Interaxial and Convergence (Zero-Parallax)."


def createInstance(app, group):
    in_depth = app.createNode("fr.inria.built-in.Input", -1, group)
    in_depth.setLabel("Depth")

    out_node = app.createNode("fr.inria.built-in.Output", -1, group)

    grade = app.createNode("net.sf.openfx.GradePlugin", -1, group)
    grade.setLabel("DisparityScale")
    grade.getParam("clampBlack").set(False)
    grade.getParam("clampWhite").set(False)

    grade.connectInput(0, in_depth)
    out_node.connectInput(0, grade)

    page = group.createPageParam("controlsPage", "Controls")
    p_io = group.createDoubleParam("interaxial", "Interaxial (px)")
    p_io.setDefaultValue(20.0)
    p_io.setMinimum(-200.0)
    p_io.setMaximum(200.0)
    p_io.restoreDefaultValue()
    page.addParam(p_io)

    p_conv = group.createDoubleParam("convergence", "Convergence (Zero Parallax)")
    p_conv.setDefaultValue(0.5)
    p_conv.setMinimum(0.0)
    p_conv.setMaximum(1.0)
    p_conv.restoreDefaultValue()
    page.addParam(p_conv)

    group.refreshUserParamsGUI()

    grade.getParam("blackPoint").setExpression("thisGroup.convergence.get()", False, 0)
    grade.getParam("blackPoint").setExpression("thisGroup.convergence.get()", False, 1)
    grade.getParam("blackPoint").setExpression("thisGroup.convergence.get()", False, 2)
    grade.getParam("multiply").setExpression("thisGroup.interaxial.get()", False, 0)
    grade.getParam("multiply").setExpression("thisGroup.interaxial.get()", False, 1)
    grade.getParam("multiply").setExpression("thisGroup.interaxial.get()", False, 2)
