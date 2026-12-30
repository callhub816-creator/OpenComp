# Studio Compositor - TD Configuration
# Edit this file to customize branding, default FPS, and pipeline paths.

APP_BRAND_NAME = "Studio Compositor"
DEFAULT_FPS = 24.0
DISABLE_UPDATE_CHECKS = True

# Nodes that should auto-connect to Viewer1 on creation so overlays appear immediately
INTERACTIVE_OVERLAY_PLUGINS = {
    "fr.inria.built-in.Roto",
    "fr.inria.built-in.RotoPaint",
    "net.sf.openfx.TransformPlugin",
    "net.sf.openfx.CornerPinPlugin",
    "net.sf.openfx.CropPlugin",
    "fr.inria.built-in.Tracker",
}
