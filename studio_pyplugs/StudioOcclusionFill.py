# -*- coding: utf-8 -*-
# Studio Compositor - Stereo Occlusion / Disocclusion Edge-Fill PyPlug

import NatronEngine


def getPluginID():
    return "studio.stereo.OcclusionFill"


def getLabel():
    return "StudioOcclusionFill"


def getVersion():
    return 1


def getGrouping():
    return "Stereo"


def getPluginDescription():
    return "Fills disocclusion tears and edge stretching on synthesized stereo views using EdgeExtend."


def createInstance(app, group):
    in_src = app.createNode("fr.inria.built-in.Input", -1, group)
    in_src.setLabel("Source")

    out_node = app.createNode("fr.inria.built-in.Output", -1, group)

    edge_ext = app.createNode("eu.cimg.EdgeExtend", -1, group)
    edge_ext.setLabel("OcclusionExtend")
    edge_ext.connectInput(0, in_src)
    out_node.connectInput(0, edge_ext)

    page = group.createPageParam("controlsPage", "Controls")
    p_slices = group.createIntParam("slices", "Fill Radius (slices)")
    p_slices.setDefaultValue(4)
    p_slices.setMinimum(1)
    p_slices.setMaximum(32)
    p_slices.restoreDefaultValue()
    page.addParam(p_slices)

    group.refreshUserParamsGUI()
    if edge_ext.getParam("slices") is not None:
        edge_ext.getParam("slices").setExpression("thisGroup.slices.get()", False, 0)
