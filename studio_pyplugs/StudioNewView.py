# -*- coding: utf-8 -*-
# Studio Compositor - Stereo NewView Synthesis (Phase 4C)

import NatronEngine


def getPluginID():
    return "studio.stereo.NewView"


def getLabel():
    return "StudioNewView"


def getVersion():
    return 1


def getGrouping():
    return "Stereo"


def getPluginDescription():
    return "Synthesizes a Left/Right stereo pair from a 2D Source and a Depth map using disparity warp and edge softening."


def createInstance(app, group):
    in_src = app.createNode("fr.inria.built-in.Input", -1, group)
    in_src.setLabel("Source")

    in_depth = app.createNode("fr.inria.built-in.Input", -1, group)
    in_depth.setLabel("Depth")

    out_node = app.createNode("fr.inria.built-in.Output", -1, group)

    depth_blur = app.createNode("net.sf.cimg.CImgBlur", -1, group)
    depth_blur.setLabel("DepthSoften")
    depth_blur.connectInput(0, in_depth)

    warp_left = app.createNode("net.sf.openfx.IDistort", -1, group)
    warp_left.setLabel("WarpLeft")
    warp_left.connectInput(0, in_src)
    warp_left.connectInput(1, depth_blur)

    warp_right = app.createNode("net.sf.openfx.IDistort", -1, group)
    warp_right.setLabel("WarpRight")
    warp_right.connectInput(0, in_src)
    warp_right.connectInput(1, depth_blur)

    join_v = app.createNode("fr.inria.built-in.JoinViews", -1, group)
    join_v.connectInput(0, warp_left)
    join_v.connectInput(1, warp_right)
    out_node.connectInput(0, join_v)

    page = group.createPageParam("controlsPage", "Controls")
    p_io = group.createDoubleParam("interaxial", "Interaxial (px)")
    p_io.setDefaultValue(18.0)
    p_io.setMinimum(-150.0)
    p_io.setMaximum(150.0)
    p_io.restoreDefaultValue()
    page.addParam(p_io)

    p_conv = group.createDoubleParam("convergence", "Convergence (Zero Parallax)")
    p_conv.setDefaultValue(0.5)
    p_conv.setMinimum(0.0)
    p_conv.setMaximum(1.0)
    p_conv.restoreDefaultValue()
    page.addParam(p_conv)

    p_soft = group.createDoubleParam("edgeSoftness", "Depth Edge Softness")
    p_soft.setDefaultValue(2.0)
    p_soft.setMinimum(0.0)
    p_soft.setMaximum(50.0)
    p_soft.restoreDefaultValue()
    page.addParam(p_soft)

    group.refreshUserParamsGUI()

    depth_blur.getParam("size").setExpression("thisGroup.edgeSoftness.get()", False, 0)
    depth_blur.getParam("size").setExpression("thisGroup.edgeSoftness.get()", False, 1)

    warp_left.getParam("uvOffset").setExpression("-thisGroup.convergence.get()", False, 0)
    warp_left.getParam("uvScale").setExpression("-0.5 * thisGroup.interaxial.get()", False, 0)
    warp_left.getParam("uvScale").set(0.0, 1)

    warp_right.getParam("uvOffset").setExpression("-thisGroup.convergence.get()", False, 0)
    warp_right.getParam("uvScale").setExpression("0.5 * thisGroup.interaxial.get()", False, 0)
    warp_right.getParam("uvScale").set(0.0, 1)
