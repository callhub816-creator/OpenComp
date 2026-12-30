# -*- coding: utf-8 -*-
# Studio Compositor - Clean 2-Input Merge2 PyPlug (B, A, Mask)

import NatronEngine


def getPluginID():
    return "studio.2d.Merge2"


def getLabel():
    return "Merge2"


def getVersion():
    return 1


def getGrouping():
    return "Merge"


def getPluginDescription():
    return "Clean 2-input Merge node (B background, A foreground, Mask) with operation and mix controls."


def createInstance(app, group):
    in_b = app.createNode("fr.inria.built-in.Input", -1, group)
    in_b.setLabel("B")

    in_a = app.createNode("fr.inria.built-in.Input", -1, group)
    in_a.setLabel("A")

    in_mask = app.createNode("fr.inria.built-in.Input", -1, group)
    in_mask.setLabel("Mask")
    in_mask.getParam("optional").set(True)

    out_node = app.createNode("fr.inria.built-in.Output", -1, group)

    merge = app.createNode("net.sf.openfx.MergePlugin", -1, group)
    merge.setLabel("MergeCore")
    merge.connectInput(0, in_b)
    merge.connectInput(1, in_a)
    merge.connectInput(2, in_mask)
    out_node.connectInput(0, merge)

    page = group.createPageParam("controlsPage", "Controls")

    ops = merge.getParam("operation").getOptions()
    p_op = group.createChoiceParam("operation", "Operation")
    p_op.setOptions([(o, o) for o in ops])
    p_op.setDefaultValue(28)  # 'over'
    p_op.restoreDefaultValue()
    page.addParam(p_op)

    p_mix = group.createDoubleParam("mix", "Mix")
    p_mix.setDefaultValue(1.0)
    p_mix.setMinimum(0.0)
    p_mix.setMaximum(1.0)
    p_mix.restoreDefaultValue()
    page.addParam(p_mix)

    group.refreshUserParamsGUI()
    merge.getParam("operation").setExpression("thisGroup.operation.get()", False, 0)
    merge.getParam("mix").setExpression("thisGroup.mix.get()", False, 0)
