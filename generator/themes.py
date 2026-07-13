THEMES = {
    "dark": {
        "background": "#030712",

        "panel": "#0F172A",

        "panel_secondary": "#111827",

        "text": "#F8FAFC",

        "muted_text": "#94A3B8",

        "border": "rgba(255,255,255,0.08)",

        "accent_start": "#7C3AED",

        "accent_middle": "#22D3EE",

        "accent_end": "#10B981",

        "ascii_start": "#22D3EE",

        "ascii_middle": "#8B5CF6",

        "ascii_end": "#06B6D4",

        "cursor": "#22D3EE",

        "glow_blue": "#2563EB",

        "glow_purple": "#7C3AED",

        "glow_emerald": "#10B981",

        "particle": "#94A3B8",

        "terminal_header": "#111827",

        "terminal_green": "#10B981",

        "terminal_yellow": "#F59E0B",

        "terminal_red": "#EF4444",

        "skill_background": "#111827",

        "skill_border": "#334155",

        "reflection": "#FFFFFF",
    },

    "light": {
        "background": "#FFFFFF",

        "panel": "#F8FAFC",

        "panel_secondary": "#F1F5F9",

        "text": "#0F172A",

        "muted_text": "#475569",

        "border": "rgba(15,23,42,0.08)",

        "accent_start": "#2563EB",

        "accent_middle": "#06B6D4",

        "accent_end": "#10B981",

        "ascii_start": "#2563EB",

        "ascii_middle": "#06B6D4",

        "ascii_end": "#10B981",

        "cursor": "#0891B2",

        "glow_blue": "#60A5FA",

        "glow_purple": "#A78BFA",

        "glow_emerald": "#6EE7B7",

        "particle": "#64748B",

        "terminal_header": "#E2E8F0",

        "terminal_green": "#16A34A",

        "terminal_yellow": "#D97706",

        "terminal_red": "#DC2626",

        "skill_background": "#FFFFFF",

        "skill_border": "#CBD5E1",

        "reflection": "#FFFFFF",
    },
}


def get_theme(theme_name: str) -> dict:
    """
    Return a theme configuration.

    Supported themes:
        dark
        light
    """

    if theme_name not in THEMES:
        raise ValueError(
            f"Unknown theme '{theme_name}'. "
            f"Available themes: {', '.join(THEMES.keys())}"
        )

    return THEMES[theme_name]