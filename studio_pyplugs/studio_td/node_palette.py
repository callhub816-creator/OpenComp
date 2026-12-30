# Studio Compositor - Clean Nuke-Style Quick Node Palette (PySide2)
# Lets artists search clean node names (Merge2, Grade, Roto, StereoNewView, etc.) without OFX clutter.

from qtpy import QtCore, QtWidgets
from studio_td.nodes_2d import create_node_smart

_PALETTE_ITEMS = [
    ("Merge2 (2-Input)", "studio.2d.Merge2"),
    ("Grade", "net.sf.openfx.GradePlugin"),
    ("ColorCorrect", "net.sf.openfx.ColorCorrectPlugin"),
    ("Transform", "net.sf.openfx.TransformPlugin"),
    ("Blur", "net.sf.cimg.CImgBlur"),
    ("Roto", "fr.inria.built-in.Roto"),
    ("RotoPaint", "fr.inria.built-in.RotoPaint"),
    ("Read", "fr.inria.built-in.Read"),
    ("Write", "fr.inria.built-in.Write"),
    ("Dot", "fr.inria.built-in.Dot"),
    ("Shuffle", "net.sf.openfx.ShufflePlugin"),
    ("Constant", "net.sf.openfx.ConstantPlugin"),
    ("Premult", "net.sf.openfx.Premult"),
    ("Unpremult", "net.sf.openfx.Unpremult"),
    ("Keyer", "net.sf.openfx.KeyerPlugin"),
    ("ChromaKeyer", "net.sf.openfx.ChromaKeyerPlugin"),
    ("Despill", "net.sf.openfx.Despill"),
    ("Invert", "net.sf.openfx.Invert"),
    ("Clamp", "net.sf.openfx.Clamp"),
    ("Crop", "net.sf.openfx.CropPlugin"),
    ("CornerPin", "net.sf.openfx.CornerPinPlugin"),
    ("Tracker", "fr.inria.built-in.Tracker"),
    ("IDistort", "net.sf.openfx.IDistort"),
    ("STMap", "net.sf.openfx.STMap"),
    ("EdgeExtend", "eu.cimg.EdgeExtend"),
    ("Inpaint", "eu.cimg.Inpaint"),
    ("Denoise", "net.sf.cimg.CImgDenoise"),
    ("Grain", "net.sf.openfx.SeGrain"),
    ("LensDistortion", "net.sf.openfx.LensDistortion"),
    ("LightWrap", "fr.inria.LightWrap"),
    ("Glow", "fr.inria.Glow"),
    ("EdgeBlur", "fr.inria.EdgeBlur"),
    ("DropShadow", "fr.inria.DropShadow"),
    ("ZMask", "fr.inria.ZMask"),
    ("ZRemap", "fr.inria.ZRemap"),
    ("PIKColor", "fr.inria.PIKColor"),
    ("AngleBlur", "fr.inria.AngleBlur"),
    ("Switch", "net.sf.openfx.switchPlugin"),
    ("BackDrop", "fr.inria.built-in.BackDrop"),
    ("OneView", "fr.inria.built-in.OneView"),
    ("JoinViews", "fr.inria.built-in.JoinViews"),
    ("Anaglyph", "net.sf.openfx.anaglyphPlugin"),
    ("SideBySide", "net.sf.openfx.sideBySidePlugin"),
    ("StudioNewView (2D-to-3D)", "studio.stereo.NewView"),
    ("StudioOcclusionFill", "studio.stereo.OcclusionFill"),
    ("StudioDepthToDisparity", "studio.stereo.DepthToDisparity"),
    ("StudioReConverge (HIT)", "studio.stereo.ReConverge"),
    ("StudioVerticalAligner", "studio.stereo.VerticalAligner"),
    ("StudioColourMatcher", "studio.stereo.ColourMatcher"),
    ("StudioStereoQC", "studio.stereo.StereoQC"),
]


class _QuickNodeDialog(QtWidgets.QDialog):
    def __init__(self, app_instance, parent=None):
        super().__init__(parent)
        self._app = app_instance
        self.setWindowTitle("Quick Node")
        self.setWindowFlags(QtCore.Qt.Popup | QtCore.Qt.FramelessWindowHint)
        self.resize(320, 340)

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6)
        self.search = QtWidgets.QLineEdit(self)
        self.search.setPlaceholderText("Type node name (e.g. Merge2, Grade, NewView)...")
        self.list_w = QtWidgets.QListWidget(self)
        layout.addWidget(self.search)
        layout.addWidget(self.list_w)

        self._populate("")
        self.search.textChanged.connect(self._populate)
        self.search.returnPressed.connect(self._accept_current)
        self.search.installEventFilter(self)
        self.list_w.itemDoubleClicked.connect(lambda _: self._accept_current())
        self.search.setFocus()

    def eventFilter(self, obj, event):
        if obj is self.search and event.type() == QtCore.QEvent.KeyPress:
            key = event.key()
            if key in (QtCore.Qt.Key_Down, QtCore.Qt.Key_Up):
                row = self.list_w.currentRow()
                count = self.list_w.count()
                if count > 0:
                    step = 1 if key == QtCore.Qt.Key_Down else -1
                    self.list_w.setCurrentRow(max(0, min(count - 1, row + step)))
                return True
        return super().eventFilter(obj, event)

    def _populate(self, text):
        q = text.strip().lower()
        self.list_w.clear()
        for label, pid in _PALETTE_ITEMS:
            if not q or q in label.lower():
                item = QtWidgets.QListWidgetItem(label)
                item.setData(QtCore.Qt.UserRole, pid)
                self.list_w.addItem(item)
        if self.list_w.count() > 0:
            self.list_w.setCurrentRow(0)

    def _accept_current(self):
        item = self.list_w.currentItem()
        if item is not None:
            pid = item.data(QtCore.Qt.UserRole)
            self.accept()
            create_node_smart(self._app, pid)
        else:
            self.reject()


def open_quick_node_palette(app_instance):
    """Open clean Nuke-style quick node launcher popup (F2)."""
    dlg = _QuickNodeDialog(app_instance)
    from qtpy import QtGui
    dlg.move(QtGui.QCursor.pos())
    dlg.exec_()
