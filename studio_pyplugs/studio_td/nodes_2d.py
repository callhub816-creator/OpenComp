# Studio Compositor - TD 2D Node Helpers & Artist Hotkey Actions
# TDs can add or remap node creation helpers here.

from qtpy import QtWidgets
from studio_td.config import INTERACTIVE_OVERLAY_PLUGINS


def create_node_smart(app, plugin_id):
    """Create a node, auto-connect input 0, select it, and connect Viewer if interactive."""
    selected = app.getSelectedNodes()
    src = selected[0] if selected else None
    node = app.createNode(plugin_id)
    if node is None:
        return None
    if src is not None:
        try:
            node.connectInput(0, src)
        except Exception:
            pass
    try:
        app.selectNode(node, True)
    except Exception:
        pass
    try:
        viewer = app.getNode("Viewer1")
        if viewer is not None:
            v_in0 = viewer.getInput(0)
            if (
                v_in0 is None
                or (src is not None and v_in0.getScriptName() == src.getScriptName())
                or plugin_id in INTERACTIVE_OVERLAY_PLUGINS
            ):
                viewer.connectInput(0, node)
    except Exception:
        pass
    return node


def swap_ab_inputs(app):
    """Swap input 0 and input 1 on the selected node (Shift+X artist workflow)."""
    selected = app.getSelectedNodes()
    if not selected:
        return
    node = selected[0]
    if node.getMaxInputCount() < 2:
        return
    in0 = node.getInput(0)
    in1 = node.getInput(1)
    try:
        node.disconnectInput(0)
        node.disconnectInput(1)
        if in1 is not None:
            node.connectInput(0, in1)
        if in0 is not None:
            node.connectInput(1, in0)
    except Exception:
        pass


def toggle_disable_selected(app):
    """Toggle disable state on all selected nodes (Shift+D)."""
    for node in app.getSelectedNodes():
        param = node.getParam("disableNode")
        if param is not None:
            param.set(not param.get())


def rename_selected_node(app):
    """Rename the first selected node via dialog (N key)."""
    selected = app.getSelectedNodes()
    if not selected:
        return
    node = selected[0]
    current_name = node.getLabel()
    new_name, ok = QtWidgets.QInputDialog.getText(
        None, "Rename Node", "Node name:", QtWidgets.QLineEdit.Normal, current_name
    )
    if ok and new_name.strip():
        node.setLabel(new_name.strip())


def connect_selected_chain(app):
    """Connect selected nodes sequentially in selection order (Y key)."""
    selected = app.getSelectedNodes()
    if len(selected) < 2:
        return
    for i in range(1, len(selected)):
        try:
            selected[i].connectInput(0, selected[i - 1])
        except Exception:
            pass


def extract_selected_node(app):
    """Extract selected node from the pipe, reconnecting upstream to downstream (Ctrl+Shift+X)."""
    selected = app.getSelectedNodes()
    if not selected:
        return
    node = selected[0]
    upstream = node.getInput(0)
    node_name = node.getScriptName()
    for other in app.getChildren():
        if other.getScriptName() == node_name:
            continue
        for idx in range(other.getMaxInputCount()):
            inp = other.getInput(idx)
            if inp is not None and inp.getScriptName() == node_name:
                try:
                    other.disconnectInput(idx)
                    if upstream is not None:
                        other.connectInput(idx, upstream)
                except Exception:
                    pass
    try:
        node.disconnectInput(0)
    except Exception:
        pass


def auto_layout_selected(app):
    """Cleanly align selected nodes vertically in a neat column (L key)."""
    selected = app.getSelectedNodes()
    if len(selected) < 2:
        return
    base_x, base_y = selected[0].getPosition()
    for i, node in enumerate(selected):
        node.setPosition(base_x, base_y + i * 90.0)


def fit_active_viewer(app):
    """Fit image to active viewer (H key)."""
    try:
        viewer = app.getActiveViewer()
        if viewer is not None:
            viewer.fit()
    except Exception:
        pass


def save_version_up(app):
    """Save current project with incremented version (_v001 -> _v002) without overwriting (Alt+Shift+S)."""
    import os
    import re
    p_dir = app.getProjectParam("projectPath")
    p_name = app.getProjectParam("projectName")
    folder = p_dir.get() if p_dir is not None else ""
    name = p_name.get() if p_name is not None else ""
    if not folder or not name:
        QtWidgets.QMessageBox.information(
            None, "Version Up Save", "Please save the project once first (Ctrl+S) before versioning up."
        )
        return None
    stem, ext = os.path.splitext(name)
    if not ext:
        ext = ".ntp"
    m = re.search(r"([._-]?v)(\d+)$", stem, re.IGNORECASE)
    if m:
        prefix, num_str = m.group(1), m.group(2)
        base = stem[: m.start()]
        ver = int(num_str) + 1
        width = len(num_str)
    else:
        prefix, base, ver, width = "_v", stem, 1, 3
    while True:
        cand = os.path.join(folder, f"{base}{prefix}{ver:0{width}d}{ext}")
        if not os.path.exists(cand):
            break
        ver += 1
    app.saveProject(cand)
    return cand
