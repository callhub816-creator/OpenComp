# Studio Compositor - Safe Basic .nk Script Importer
# Parses basic 2D nodes from a .nk text file without eval/exec.

import re
from qtpy import QtWidgets

_NK_NODE_MAP = {
    "Read": "fr.inria.built-in.Read",
    "Write": "fr.inria.built-in.Write",
    "Merge2": "studio.2d.Merge2",
    "Merge": "studio.2d.Merge2",
    "Grade": "net.sf.openfx.GradePlugin",
    "ColorCorrect": "net.sf.openfx.ColorCorrectPlugin",
    "Transform": "net.sf.openfx.TransformPlugin",
    "Blur": "net.sf.cimg.CImgBlur",
    "Roto": "fr.inria.built-in.Roto",
    "RotoPaint": "fr.inria.built-in.RotoPaint",
    "Premult": "net.sf.openfx.Premult",
    "Unpremult": "net.sf.openfx.Unpremult",
    "Shuffle": "net.sf.openfx.ShufflePlugin",
    "Shuffle2": "net.sf.openfx.ShufflePlugin",
    "Dot": "fr.inria.built-in.Dot",
    "Constant": "net.sf.openfx.ConstantPlugin",
    "Invert": "net.sf.openfx.Invert",
    "Crop": "net.sf.openfx.CropPlugin",
}

_NODE_HEADER_RE = re.compile(r"^\s*([A-Za-z0-9_]+)\s*\{\s*$")
_FILE_PARAM_RE = re.compile(r'^\s*file\s+"?([^"\n]+)"?\s*$')


def import_nk_file(app, nk_path):
    """Parse a .nk script safely and create matching 2D nodes in the active project."""
    created = []
    current_type = None
    current_file = None
    prev_node = None

    with open(nk_path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            if current_type is None:
                m = _NODE_HEADER_RE.match(line)
                if m and m.group(1) in _NK_NODE_MAP:
                    current_type = m.group(1)
                    current_file = None
            else:
                if line.strip() == "}":
                    pid = _NK_NODE_MAP[current_type]
                    node = app.createNode(pid)
                    if node is not None:
                        if current_file and node.getParam("filename") is not None:
                            try:
                                node.getParam("filename").set(current_file.strip())
                            except Exception:
                                pass
                        if prev_node is not None and current_type not in ("Read", "Constant"):
                            try:
                                node.connectInput(0, prev_node)
                            except Exception:
                                pass
                        node.setPosition(100.0, len(created) * 95.0)
                        created.append(node)
                        prev_node = node
                    current_type = None
                    current_file = None
                else:
                    fm = _FILE_PARAM_RE.match(line)
                    if fm:
                        current_file = fm.group(1)
    return created


def open_nk_import_dialog(app):
    """Prompt user to pick a .nk file and import its basic 2D nodes."""
    path, _ = QtWidgets.QFileDialog.getOpenFileName(
        None, "Import Basic .nk Script", "", "Nuke Scripts (*.nk);;All Files (*.*)"
    )
    if path:
        nodes = import_nk_file(app, path)
        QtWidgets.QMessageBox.information(
            None, "Import Complete", f"Imported {len(nodes)} node(s) from script."
        )
