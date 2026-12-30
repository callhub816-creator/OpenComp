# Studio Compositor - Core Non-GUI Startup (Production Hardened)
# Loaded by both GUI and headless CLI renderer.

import NatronEngine
from studio_td.config import DEFAULT_FPS, DISABLE_UPDATE_CHECKS


def studioSetupStereoViews(target_app=None):
    """Configure project views for Left/Right stereoscopic compositing."""
    a = target_app if target_app is not None else app
    try:
        views_param = a.getProjectParam("viewsList")
        if views_param is not None:
            views_param.setTable([["Left"], ["Right"]])
            return True
    except Exception:
        pass
    return False


def _apply_production_settings():
    """Enforce offline safety, autosave protection, and disk-cache caps."""
    try:
        settings = NatronEngine.natron.getSettings()
        if DISABLE_UPDATE_CHECKS:
            chk = settings.getParam("checkForUpdates")
            if chk is not None:
                chk.set(False)
        autosave_unsaved = settings.getParam("autoSaveUnSavedProjects")
        if autosave_unsaved is not None:
            autosave_unsaved.set(True)
        autosave_delay = settings.getParam("autoSaveDelay")
        if autosave_delay is not None:
            autosave_delay.set(30)
        for cache_key in ("maxViewerDiskCache", "maxDiskCacheNode"):
            p = settings.getParam(cache_key)
            if p is not None and p.get() > 4:
                p.set(4)
        ocio = settings.getParam("ocioConfig")
        if ocio is not None:
            opts = ocio.getOptions()
            for idx, opt in enumerate(opts):
                if "nuke-default" in opt.lower():
                    ocio.set(idx)
                    break
        for warn_key in ("warnOCIOChanged", "startupCheckOCIO"):
            wp = settings.getParam(warn_key)
            if wp is not None:
                wp.set(False)
    except Exception:
        pass


def studioOnProjectCreated(target_app):
    """Apply clean studio defaults when a new project is created."""
    _apply_production_settings()
    try:
        fps = target_app.getProjectParam("frameRate")
        if fps is not None:
            fps.set(DEFAULT_FPS)
    except Exception:
        pass


def studioOnProjectLoaded(target_app):
    """Re-verify production safety settings whenever a project is loaded."""
    _apply_production_settings()


_apply_production_settings()
NatronEngine.natron.setOnProjectCreatedCallback("studioOnProjectCreated")
NatronEngine.natron.setOnProjectLoadedCallback("studioOnProjectLoaded")
print("Info: Studio Compositor core profile loaded (production-hardened, offline-safe).")
