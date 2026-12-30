# Studio Compositor - Persistent White-Label Branding & Nuke-Style UI Polish
# Replaces visible "Natron" text across window titles, menus, tabs, and labels.

from qtpy import QtCore, QtWidgets
from studio_td.config import APP_BRAND_NAME

_branding_timer = None
_qss_applied = False
_saved_splitter_states = {}

_STUDIO_ACCENT_QSS = """
NodeSettingsPanel[_selected="true"] {
    border: 1px solid #e08b26;
    border-radius: 2px;
}
QTabBar::tab:selected {
    border-top: 2px solid #e08b26;
}
QPushButton:focus, QLineEdit:focus {
    border: 1px solid #e08b26;
}
"""


def _scrub_natron_text(widget):
    """Replace visible 'Natron' text in titles, menus, tabs, and labels."""
    title = widget.windowTitle()
    if title and "Natron" in title:
        widget.setWindowTitle(title.replace("Natron", APP_BRAND_NAME))
    for action in widget.findChildren(QtWidgets.QAction):
        txt = action.text()
        if txt and "Natron" in txt:
            action.setText(txt.replace("Natron", APP_BRAND_NAME))
    for menu in widget.findChildren(QtWidgets.QMenu):
        txt = menu.title()
        if txt and "Natron" in txt:
            menu.setTitle(txt.replace("Natron", APP_BRAND_NAME))
    for lbl in widget.findChildren(QtWidgets.QLabel):
        txt = lbl.text()
        if txt and "Natron" in txt:
            lbl.setText(txt.replace("Natron", APP_BRAND_NAME))
    for tab in widget.findChildren(QtWidgets.QTabBar):
        for i in range(tab.count()):
            txt = tab.tabText(i)
            if txt and "Natron" in txt:
                tab.setTabText(i, txt.replace("Natron", APP_BRAND_NAME))


def apply_studio_branding():
    """Apply white-label branding across all top-level windows and QSS accents."""
    global _qss_applied
    qapp = QtWidgets.QApplication.instance()
    if qapp is None:
        return
    qapp.setApplicationDisplayName(APP_BRAND_NAME)
    for w in qapp.topLevelWidgets():
        _scrub_natron_text(w)
    if not _qss_applied:
        current_qss = qapp.styleSheet() or ""
        if "#e08b26" not in current_qss:
            qapp.setStyleSheet(current_qss + "\n" + _STUDIO_ACCENT_QSS)
        _qss_applied = True


def toggle_maximize_active_pane():
    """Maximize or restore the currently focused pane (Spacebar artist workflow)."""
    qapp = QtWidgets.QApplication.instance()
    if qapp is None:
        return
    w = qapp.focusWidget()
    if w is None:
        return
    cur = w
    while cur is not None:
        parent = cur.parentWidget()
        if isinstance(parent, QtWidgets.QSplitter) and parent.count() > 1:
            idx = parent.indexOf(cur)
            if idx >= 0:
                sizes = parent.sizes()
                non_zero = sum(1 for s in sizes if s > 0)
                key = id(parent)
                if non_zero > 1:
                    _saved_splitter_states[key] = list(sizes)
                    total = sum(sizes) or 1000
                    parent.setSizes([total if i == idx else 0 for i in range(len(sizes))])
                elif key in _saved_splitter_states:
                    parent.setSizes(_saved_splitter_states.pop(key))
                else:
                    total = sum(sizes) or 1000
                    each = max(100, total // len(sizes))
                    parent.setSizes([each for _ in sizes])
        cur = parent


def start_branding_guard():
    """Install a lightweight periodic guard so UI branding stays active."""
    global _branding_timer
    apply_studio_branding()
    if _branding_timer is None:
        _branding_timer = QtCore.QTimer()
        _branding_timer.setInterval(2000)
        _branding_timer.timeout.connect(apply_studio_branding)
        _branding_timer.start()
