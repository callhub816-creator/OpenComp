# Studio Compositor - TD Stereo Helpers
# TDs can customize Stereo view setup, QC overlays, and Roto parallax offset here.


def toggle_stereo_view(app):
    """Toggle active viewer between Left (0) and Right (1) view (; key)."""
    try:
        views = app.getViewNames()
        if len(views) < 2:
            return
        cur = app.getCurrentView()
        app.setCurrentView(1 if cur == 0 else 0)
    except Exception:
        pass


def split_eyes(app):
    """Create Left and Right OneView nodes from selected node."""
    selected = app.getSelectedNodes()
    src = selected[0] if selected else None
    left_n = app.createNode("fr.inria.built-in.OneView")
    right_n = app.createNode("fr.inria.built-in.OneView")
    if left_n is not None:
        left_n.setLabel("LeftEye")
        if left_n.getParam("view") is not None:
            left_n.getParam("view").set(0)
        if src is not None:
            left_n.connectInput(0, src)
    if right_n is not None:
        right_n.setLabel("RightEye")
        if right_n.getParam("view") is not None:
            right_n.getParam("view").set(1)
        if src is not None:
            right_n.connectInput(0, src)


def preview_stereo_diff(app):
    """Create Left/Right Difference QC setup from selected stereo stream."""
    selected = app.getSelectedNodes()
    src = selected[0] if selected else None
    left_n = app.createNode("fr.inria.built-in.OneView")
    right_n = app.createNode("fr.inria.built-in.OneView")
    diff_n = app.createNode("net.sf.openfx.MergeDifference")
    if left_n and right_n and diff_n:
        left_n.setLabel("QC_Left")
        right_n.setLabel("QC_Right")
        diff_n.setLabel("Stereo_Diff_QC")
        if left_n.getParam("view") is not None:
            left_n.getParam("view").set(0)
        if right_n.getParam("view") is not None:
            right_n.getParam("view").set(1)
        if src is not None:
            left_n.connectInput(0, src)
            right_n.connectInput(0, src)
        diff_n.connectInput(0, left_n)
        diff_n.connectInput(1, right_n)


def roto_parallax_offset(app):
    """Split selected Roto/source into Left & Right with horizontal parallax offset."""
    selected = app.getSelectedNodes()
    src = selected[0] if selected else app.createNode("fr.inria.built-in.Roto")
    t_right = app.createNode("net.sf.openfx.TransformPlugin")
    join_v = app.createNode("fr.inria.built-in.JoinViews")
    if src and t_right and join_v:
        t_right.setLabel("RotoParallaxRight")
        t_right.getParam("translate").set(6.0, 0)
        t_right.connectInput(0, src)
        join_v.connectInput(0, src)
        join_v.connectInput(1, t_right)


def build_stereo_template(app, setup_views_fn=None):
    """Build a ready-to-use 2D-to-3D Stereo Conversion pipeline in the Node Graph."""
    if setup_views_fn is not None:
        setup_views_fn(app)
    src = app.createNode("net.sf.openfx.CheckerBoardPlugin")
    depth = app.createNode("net.sf.openfx.ConstantPlugin")
    new_view = app.createNode("studio.stereo.NewView")
    occ_fill = app.createNode("studio.stereo.OcclusionFill")
    reconv = app.createNode("studio.stereo.ReConverge")
    qc = app.createNode("studio.stereo.StereoQC")

    if src:
        src.setLabel("Plate_In")
        src.setPosition(0, 0)
    if depth:
        depth.setLabel("Depth_In")
        depth.setPosition(220, 0)
    if new_view:
        new_view.setPosition(80, 120)
        if src:
            new_view.connectInput(0, src)
        if depth:
            new_view.connectInput(1, depth)
    if occ_fill and new_view:
        occ_fill.setPosition(80, 220)
        occ_fill.connectInput(0, new_view)
    if reconv and occ_fill:
        reconv.setPosition(80, 320)
        reconv.connectInput(0, occ_fill)
    if qc and reconv:
        qc.setPosition(80, 420)
        qc.connectInput(0, reconv)
        try:
            viewer = app.getNode("Viewer1")
            if viewer is not None:
                viewer.connectInput(0, qc)
        except Exception:
            pass
    return qc
