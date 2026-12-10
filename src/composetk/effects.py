import ctypes
import platform


def apply_window_effects(root, alpha=1.0, blur=False, tint_hex="CC1E1E1E"):
    """Applies cross-platform window opacity and optional Windows Acrylic blur."""
    if alpha < 1.0:
        root.attributes("-alpha", max(0.0, min(1.0, alpha)))

    if blur and platform.system() == "Windows":
        _enable_windows_acrylic(root, tint_hex)


def _enable_windows_acrylic(root, tint_hex):
    root.update_idletasks()
    hwnd = ctypes.windll.user32.GetParent(root.winfo_id())

    root.config(bg="#000001")
    root.attributes("-transparentcolor", "#000001")

    class ACCENT_POLICY(ctypes.Structure):
        _fields_ = [
            ("AccentState", ctypes.c_int),
            ("AccentFlags", ctypes.c_int),
            ("GradientColor", ctypes.c_uint32),
            ("AnimationId", ctypes.c_int),
        ]

    class WINDOWCOMPOSITIONATTRIBDATA(ctypes.Structure):
        _fields_ = [
            ("Attribute", ctypes.c_int),
            ("Data", ctypes.POINTER(ACCENT_POLICY)),
            ("SizeOfData", ctypes.c_size_t),
        ]

    accent = ACCENT_POLICY()
    accent.AccentState = 4  # ACCENT_ENABLE_ACRYLICBLURBEHIND
    accent.GradientColor = int(tint_hex, 16)

    data = WINDOWCOMPOSITIONATTRIBDATA()
    data.Attribute = 19  # WCA_ACCENT_POLICY
    data.Data = ctypes.pointer(accent)
    data.SizeOfData = ctypes.sizeof(accent)

    ctypes.windll.user32.SetWindowCompositionAttribute(hwnd, ctypes.byref(data))