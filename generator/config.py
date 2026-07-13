from pathlib import Path
from urllib.parse import urlparse


# ============================================================
# PROJECT PATHS
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = ROOT_DIR / "assets"
OUTPUT_DIR = ROOT_DIR / "output"

PORTRAIT_PATH = ASSETS_DIR / "portrait.png"

DARK_OUTPUT = OUTPUT_DIR / "dark.svg"
LIGHT_OUTPUT = OUTPUT_DIR / "light.svg"


# ============================================================
# SVG CANVAS
# ============================================================

CANVAS_WIDTH = 1180
CANVAS_HEIGHT = 610

OUTER_RADIUS = 26

PADDING = 28
PANEL_GAP = 24


# ============================================================
# PANEL LAYOUT
# ============================================================

LEFT_PANEL_X = PADDING

LEFT_PANEL_WIDTH = 430

RIGHT_PANEL_X = (
    LEFT_PANEL_X
    + LEFT_PANEL_WIDTH
    + PANEL_GAP
)

RIGHT_PANEL_WIDTH = (
    CANVAS_WIDTH
    - RIGHT_PANEL_X
    - PADDING
)

PANEL_Y = PADDING

PANEL_HEIGHT = (
    CANVAS_HEIGHT
    - PADDING * 2
)

PANEL_RADIUS = 22


# ============================================================
# ASCII PORTRAIT
# ============================================================

ASCII_COLS = 64

ASCII_FONT_SIZE = 10.0

ASCII_LINE_HEIGHT = 10.0

ASCII_CHAR_WIDTH = 6.0


ASCII_RAMP = (
    " .'`^\",:;Il!i~+_-?][}{1)(|/tfjrxnuvcz"
    "XYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
)


# ============================================================
# IMAGE PROCESSING
# ============================================================

GAMMA = 0.55

AUTOCONTRAST_CUTOFF = 3

CONTRAST = 1.40


# ============================================================
# ASCII ANIMATION
# ============================================================

ASCII_ROW_DURATION = 0.10

ASCII_REVEAL_DELAY = 0.025

ASCII_FLOAT_DURATION = 6.0

ASCII_GRADIENT_DURATION = 8.0

SCANLINE_DURATION = 4.5


# ============================================================
# ROLE TYPING ANIMATION
# ============================================================

# Role text font size.

ROLE_FONT_SIZE = 18.0


# Approximate width of one character in the monospace font.
#
# This value is used by:
#
# - role clip width
# - typing animation
# - deleting animation
# - cursor position
#
# Keep it synchronized with the rendered font.

ROLE_CHAR_WIDTH = 11.0


# Y position of role text.

ROLE_TEXT_Y = 198


# Cursor layout.

ROLE_CURSOR_Y = 181

ROLE_CURSOR_WIDTH = 9

ROLE_CURSOR_HEIGHT = 21

ROLE_CURSOR_GAP = 3


# Time required before the first role starts typing.

ROLE_INITIAL_DELAY = 1.75


# Time between consecutive typed characters.

ROLE_TYPE_STEP_DURATION = 0.085


# Time complete role remains visible.

ROLE_HOLD_DURATION = 1.35


# Time between deleted characters.

ROLE_DELETE_STEP_DURATION = 0.045


# Pause after deleting a complete role.

ROLE_EMPTY_PAUSE_DURATION = 0.35


# Cursor blinking speed.

CURSOR_BLINK_DURATION = 0.8


# ============================================================
# TERMINAL LAYOUT
# ============================================================

TERMINAL_X = RIGHT_PANEL_X + 36

TERMINAL_Y = 68

TERMINAL_CONTENT_X = RIGHT_PANEL_X + 38

TERMINAL_HEADER_HEIGHT = 52

TERMINAL_LINE_HEIGHT = 31


# ============================================================
# TERMINAL CONTENT POSITIONS
# ============================================================

GREETING_Y = 116

NAME_Y = 158

INFO_START_Y = 240

INFO_LINE_HEIGHT = 31

INFO_COLON_OFFSET = 105

INFO_VALUE_OFFSET = 125

SKILLS_TITLE_Y = 420

SKILLS_START_Y = 441

SKILL_ROW_HEIGHT = 40

SOCIAL_FOOTER_Y = 558


# ============================================================
# PROFILE INFORMATION
# ============================================================

PROFILE = {
    "name": "Anoop Prakash",

    "greeting": "Hi 👋",

    "roles": [
        "Frontend Developer",
        "Full Stack Developer",
        "React Developer",
        "UI Engineer",
        "Open Source Enthusiast",
    ],

    "location": "Jaipur, India",

    "education": "Bachelor of Computer Applications",

    "focus": "Building Modern Web Applications",


    # ========================================================
    # PORTFOLIO
    # ========================================================

    "portfolio": (
        "https://anoopdev.vercel.app/"
    ),

    "portfolio_display": (
        "anoopdev.vercel.app"
    ),


    # ========================================================
    # EMAIL
    # ========================================================

    "email": (
        "anoopprakash2208@gmail.com"
    ),

    "email_url": (
        "mailto:anoopprakash2208@gmail.com"
    ),


    # ========================================================
    # GITHUB
    # ========================================================

    "github": (
        "Anoop2208Prakash"
    ),

    "github_url": (
        "https://github.com/"
        "Anoop2208Prakash"
    ),

    "github_display": (
        "Anoop2208Prakash"
    ),


    # ========================================================
    # LINKEDIN
    # ========================================================

    "linkedin": (
        "https://www.linkedin.com/"
        "in/prakash-anoop/"
    ),

    "linkedin_display": (
        "prakash-anoop"
    ),
}


# ============================================================
# SKILLS
# ============================================================

SKILLS = [
    "React",
    "TypeScript",
    "JavaScript",
    "Node.js",
    "Python",
    "MySQL",
    "SCSS",
    "Git",
]


# ============================================================
# TERMINAL REVEAL ANIMATION
# ============================================================

TERMINAL_INITIAL_DELAY = 0.8

GREETING_DELAY = 0.8

NAME_DELAY = 1.2

ROLE_DELAY = ROLE_INITIAL_DELAY

INFO_START_DELAY = 2.4

INFO_ITEM_DELAY = 0.28

SKILLS_DELAY = 4.0

SKILL_ITEM_DELAY = 0.12

SOCIAL_DELAY = 5.4


# ============================================================
# BACKGROUND EFFECTS
# ============================================================

PARTICLE_COUNT = 20

PARTICLE_MIN_RADIUS = 0.8

PARTICLE_MAX_RADIUS = 2.2

PARTICLE_MIN_DURATION = 6.0

PARTICLE_MAX_DURATION = 14.0

BACKGROUND_GLOW_DURATION = 10.0

BORDER_SHIMMER_DURATION = 7.0

GLASS_REFLECTION_DURATION = 9.0


# ============================================================
# SVG FONT STACK
# ============================================================

MONOSPACE_FONT = (
    "'JetBrains Mono', "
    "'SFMono-Regular', "
    "Consolas, "
    "'Liberation Mono', "
    "Menlo, "
    "monospace"
)


# ============================================================
# CONFIGURATION HELPERS
# ============================================================


def is_positive_number(value) -> bool:
    """
    Return True when value is a positive integer or float.

    bool is explicitly rejected because bool is a subclass
    of int in Python.
    """

    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and value > 0
    )


def is_non_negative_number(value) -> bool:
    """
    Return True when value is a non-negative integer or float.
    """

    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and value >= 0
    )


def validate_http_url(
    value: str,
    field_name: str,
) -> None:
    """
    Validate an HTTP or HTTPS URL.
    """

    if not isinstance(value, str) or not value.strip():

        raise ValueError(
            f"{field_name} must be a non-empty string."
        )

    parsed = urlparse(value)

    if parsed.scheme not in {
        "http",
        "https",
    }:

        raise ValueError(
            f"{field_name} must use http:// or https://."
        )

    if not parsed.netloc:

        raise ValueError(
            f"{field_name} must contain a valid hostname."
        )


def validate_email_url(
    value: str,
) -> None:
    """
    Validate the mailto URL.
    """

    if (
        not isinstance(value, str)
        or not value.startswith("mailto:")
        or len(value) <= len("mailto:")
    ):

        raise ValueError(
            "PROFILE['email_url'] must be a valid mailto URL."
        )


# ============================================================
# CONFIG VALIDATION
# ============================================================


def validate_config() -> None:
    """
    Validate the complete project configuration.

    Checks:

    - project paths
    - assets directory
    - portrait image
    - output paths
    - canvas dimensions
    - panel layout
    - ASCII settings
    - image-processing settings
    - animation timings
    - typing animation settings
    - profile fields
    - profile URLs
    - roles
    - skills
    - output directory creation
    """

    # ========================================================
    # PROJECT PATHS
    # ========================================================

    if not ROOT_DIR.exists():

        raise FileNotFoundError(
            f"Project root does not exist: {ROOT_DIR}"
        )


    if not ASSETS_DIR.exists():

        raise FileNotFoundError(
            f"Assets directory does not exist: {ASSETS_DIR}"
        )


    # ========================================================
    # PORTRAIT IMAGE
    # ========================================================

    if not PORTRAIT_PATH.exists():

        raise FileNotFoundError(
            f"Portrait image does not exist: {PORTRAIT_PATH}"
        )


    if not PORTRAIT_PATH.is_file():

        raise ValueError(
            f"Portrait path is not a file: {PORTRAIT_PATH}"
        )


    supported_extensions = {
        ".png",
        ".jpg",
        ".jpeg",
        ".webp",
    }


    if (
        PORTRAIT_PATH.suffix.lower()
        not in supported_extensions
    ):

        raise ValueError(
            "Portrait image must use "
            "PNG, JPG, JPEG, or WebP."
        )


    # ========================================================
    # CANVAS
    # ========================================================

    canvas_values = {
        "CANVAS_WIDTH": CANVAS_WIDTH,
        "CANVAS_HEIGHT": CANVAS_HEIGHT,
        "OUTER_RADIUS": OUTER_RADIUS,
        "PADDING": PADDING,
        "PANEL_GAP": PANEL_GAP,
    }


    for name, value in canvas_values.items():

        if not is_positive_number(value):

            raise ValueError(
                f"{name} must be greater than zero."
            )


    # ========================================================
    # PANEL LAYOUT
    # ========================================================

    panel_values = {
        "LEFT_PANEL_WIDTH": LEFT_PANEL_WIDTH,
        "RIGHT_PANEL_X": RIGHT_PANEL_X,
        "RIGHT_PANEL_WIDTH": RIGHT_PANEL_WIDTH,
        "PANEL_Y": PANEL_Y,
        "PANEL_HEIGHT": PANEL_HEIGHT,
        "PANEL_RADIUS": PANEL_RADIUS,
    }


    for name, value in panel_values.items():

        if not is_positive_number(value):

            raise ValueError(
                f"{name} must be greater than zero."
            )


    if (
        LEFT_PANEL_X
        + LEFT_PANEL_WIDTH
        > CANVAS_WIDTH
    ):

        raise ValueError(
            "Left panel extends outside the SVG canvas."
        )


    if (
        RIGHT_PANEL_X
        + RIGHT_PANEL_WIDTH
        > CANVAS_WIDTH
    ):

        raise ValueError(
            "Right panel extends outside the SVG canvas."
        )


    if (
        PANEL_Y
        + PANEL_HEIGHT
        > CANVAS_HEIGHT
    ):

        raise ValueError(
            "Panels extend outside the SVG canvas vertically."
        )


    actual_panel_gap = (
        RIGHT_PANEL_X
        - (
            LEFT_PANEL_X
            + LEFT_PANEL_WIDTH
        )
    )


    if actual_panel_gap < 0:

        raise ValueError(
            "Left and right panels overlap."
        )


    # ========================================================
    # ASCII SETTINGS
    # ========================================================

    ascii_values = {
        "ASCII_COLS": ASCII_COLS,
        "ASCII_FONT_SIZE": ASCII_FONT_SIZE,
        "ASCII_LINE_HEIGHT": ASCII_LINE_HEIGHT,
        "ASCII_CHAR_WIDTH": ASCII_CHAR_WIDTH,
    }


    for name, value in ascii_values.items():

        if not is_positive_number(value):

            raise ValueError(
                f"{name} must be greater than zero."
            )


    if not isinstance(ASCII_RAMP, str):

        raise ValueError(
            "ASCII_RAMP must be a string."
        )


    if len(ASCII_RAMP) < 2:

        raise ValueError(
            "ASCII_RAMP must contain at least two characters."
        )


    # ========================================================
    # IMAGE PROCESSING
    # ========================================================

    if not is_positive_number(GAMMA):

        raise ValueError(
            "GAMMA must be greater than zero."
        )


    if not is_non_negative_number(
        AUTOCONTRAST_CUTOFF
    ):

        raise ValueError(
            "AUTOCONTRAST_CUTOFF cannot be negative."
        )


    if AUTOCONTRAST_CUTOFF >= 50:

        raise ValueError(
            "AUTOCONTRAST_CUTOFF must be less than 50."
        )


    if not is_positive_number(CONTRAST):

        raise ValueError(
            "CONTRAST must be greater than zero."
        )


    # ========================================================
    # ASCII / BACKGROUND ANIMATION
    # ========================================================

    animation_values = {
        "ASCII_ROW_DURATION":
            ASCII_ROW_DURATION,

        "ASCII_REVEAL_DELAY":
            ASCII_REVEAL_DELAY,

        "ASCII_FLOAT_DURATION":
            ASCII_FLOAT_DURATION,

        "ASCII_GRADIENT_DURATION":
            ASCII_GRADIENT_DURATION,

        "SCANLINE_DURATION":
            SCANLINE_DURATION,

        "CURSOR_BLINK_DURATION":
            CURSOR_BLINK_DURATION,

        "BACKGROUND_GLOW_DURATION":
            BACKGROUND_GLOW_DURATION,

        "BORDER_SHIMMER_DURATION":
            BORDER_SHIMMER_DURATION,

        "GLASS_REFLECTION_DURATION":
            GLASS_REFLECTION_DURATION,
    }


    for name, value in animation_values.items():

        if not is_positive_number(value):

            raise ValueError(
                f"{name} must be greater than zero."
            )


    # ========================================================
    # ROLE TYPING ANIMATION
    # ========================================================

    role_animation_values = {
        "ROLE_FONT_SIZE":
            ROLE_FONT_SIZE,

        "ROLE_CHAR_WIDTH":
            ROLE_CHAR_WIDTH,

        "ROLE_CURSOR_WIDTH":
            ROLE_CURSOR_WIDTH,

        "ROLE_CURSOR_HEIGHT":
            ROLE_CURSOR_HEIGHT,

        "ROLE_TYPE_STEP_DURATION":
            ROLE_TYPE_STEP_DURATION,

        "ROLE_HOLD_DURATION":
            ROLE_HOLD_DURATION,

        "ROLE_DELETE_STEP_DURATION":
            ROLE_DELETE_STEP_DURATION,

        "ROLE_EMPTY_PAUSE_DURATION":
            ROLE_EMPTY_PAUSE_DURATION,
    }


    for name, value in role_animation_values.items():

        if not is_positive_number(value):

            raise ValueError(
                f"{name} must be greater than zero."
            )


    if not is_non_negative_number(
        ROLE_INITIAL_DELAY
    ):

        raise ValueError(
            "ROLE_INITIAL_DELAY cannot be negative."
        )


    if not is_non_negative_number(
        ROLE_CURSOR_GAP
    ):

        raise ValueError(
            "ROLE_CURSOR_GAP cannot be negative."
        )


    # ========================================================
    # TERMINAL POSITIONS
    # ========================================================

    terminal_positions = {
        "TERMINAL_X":
            TERMINAL_X,

        "TERMINAL_Y":
            TERMINAL_Y,

        "TERMINAL_CONTENT_X":
            TERMINAL_CONTENT_X,

        "TERMINAL_HEADER_HEIGHT":
            TERMINAL_HEADER_HEIGHT,

        "TERMINAL_LINE_HEIGHT":
            TERMINAL_LINE_HEIGHT,

        "GREETING_Y":
            GREETING_Y,

        "NAME_Y":
            NAME_Y,

        "INFO_START_Y":
            INFO_START_Y,

        "INFO_LINE_HEIGHT":
            INFO_LINE_HEIGHT,

        "INFO_COLON_OFFSET":
            INFO_COLON_OFFSET,

        "INFO_VALUE_OFFSET":
            INFO_VALUE_OFFSET,

        "SKILLS_TITLE_Y":
            SKILLS_TITLE_Y,

        "SKILLS_START_Y":
            SKILLS_START_Y,

        "SKILL_ROW_HEIGHT":
            SKILL_ROW_HEIGHT,

        "SOCIAL_FOOTER_Y":
            SOCIAL_FOOTER_Y,
    }


    for name, value in terminal_positions.items():

        if not is_positive_number(value):

            raise ValueError(
                f"{name} must be greater than zero."
            )


    # ========================================================
    # REVEAL DELAYS
    # ========================================================

    reveal_delays = {
        "TERMINAL_INITIAL_DELAY":
            TERMINAL_INITIAL_DELAY,

        "GREETING_DELAY":
            GREETING_DELAY,

        "NAME_DELAY":
            NAME_DELAY,

        "ROLE_DELAY":
            ROLE_DELAY,

        "INFO_START_DELAY":
            INFO_START_DELAY,

        "INFO_ITEM_DELAY":
            INFO_ITEM_DELAY,

        "SKILLS_DELAY":
            SKILLS_DELAY,

        "SKILL_ITEM_DELAY":
            SKILL_ITEM_DELAY,

        "SOCIAL_DELAY":
            SOCIAL_DELAY,
    }


    for name, value in reveal_delays.items():

        if not is_non_negative_number(value):

            raise ValueError(
                f"{name} cannot be negative."
            )


    # ========================================================
    # PARTICLES
    # ========================================================

    if (
        not isinstance(PARTICLE_COUNT, int)
        or isinstance(PARTICLE_COUNT, bool)
        or PARTICLE_COUNT < 0
    ):

        raise ValueError(
            "PARTICLE_COUNT must be a non-negative integer."
        )


    particle_values = {
        "PARTICLE_MIN_RADIUS":
            PARTICLE_MIN_RADIUS,

        "PARTICLE_MAX_RADIUS":
            PARTICLE_MAX_RADIUS,

        "PARTICLE_MIN_DURATION":
            PARTICLE_MIN_DURATION,

        "PARTICLE_MAX_DURATION":
            PARTICLE_MAX_DURATION,
    }


    for name, value in particle_values.items():

        if not is_positive_number(value):

            raise ValueError(
                f"{name} must be greater than zero."
            )


    if PARTICLE_MIN_RADIUS > PARTICLE_MAX_RADIUS:

        raise ValueError(
            "PARTICLE_MIN_RADIUS cannot exceed "
            "PARTICLE_MAX_RADIUS."
        )


    if (
        PARTICLE_MIN_DURATION
        > PARTICLE_MAX_DURATION
    ):

        raise ValueError(
            "PARTICLE_MIN_DURATION cannot exceed "
            "PARTICLE_MAX_DURATION."
        )


    # ========================================================
    # PROFILE
    # ========================================================

    if not isinstance(PROFILE, dict):

        raise ValueError(
            "PROFILE must be a dictionary."
        )


    required_profile_fields = {
        "name",
        "greeting",
        "roles",
        "location",
        "education",
        "focus",
        "portfolio",
        "portfolio_display",
        "email",
        "email_url",
        "github",
        "github_url",
        "github_display",
        "linkedin",
        "linkedin_display",
    }


    missing_fields = (
        required_profile_fields
        - PROFILE.keys()
    )


    if missing_fields:

        raise ValueError(
            "Missing PROFILE fields: "
            + ", ".join(
                sorted(missing_fields)
            )
        )


    string_profile_fields = (
        required_profile_fields
        - {"roles"}
    )


    for field_name in string_profile_fields:

        field_value = PROFILE[field_name]

        if (
            not isinstance(field_value, str)
            or not field_value.strip()
        ):

            raise ValueError(
                f"PROFILE['{field_name}'] "
                "must be a non-empty string."
            )


    # ========================================================
    # PROFILE URLS
    # ========================================================

    validate_http_url(
        PROFILE["portfolio"],
        "PROFILE['portfolio']",
    )


    validate_http_url(
        PROFILE["github_url"],
        "PROFILE['github_url']",
    )


    validate_http_url(
        PROFILE["linkedin"],
        "PROFILE['linkedin']",
    )


    validate_email_url(
        PROFILE["email_url"]
    )


    # ========================================================
    # ROLES
    # ========================================================

    roles = PROFILE["roles"]


    if not isinstance(roles, list):

        raise ValueError(
            "PROFILE['roles'] must be a list."
        )


    if not roles:

        raise ValueError(
            "PROFILE roles cannot be empty."
        )


    for index, role in enumerate(roles):

        if (
            not isinstance(role, str)
            or not role.strip()
        ):

            raise ValueError(
                f"PROFILE['roles'][{index}] "
                "must be a non-empty string."
            )


    if len(roles) != len(set(roles)):

        raise ValueError(
            "PROFILE roles cannot contain duplicates."
        )


    # ========================================================
    # SKILLS
    # ========================================================

    if not isinstance(SKILLS, list):

        raise ValueError(
            "SKILLS must be a list."
        )


    if not SKILLS:

        raise ValueError(
            "SKILLS cannot be empty."
        )


    for index, skill in enumerate(SKILLS):

        if (
            not isinstance(skill, str)
            or not skill.strip()
        ):

            raise ValueError(
                f"SKILLS[{index}] "
                "must be a non-empty string."
            )


    if len(SKILLS) != len(set(SKILLS)):

        raise ValueError(
            "SKILLS cannot contain duplicates."
        )


    # ========================================================
    # OUTPUT PATHS
    # ========================================================

    if DARK_OUTPUT == LIGHT_OUTPUT:

        raise ValueError(
            "DARK_OUTPUT and LIGHT_OUTPUT "
            "must use different paths."
        )


    if DARK_OUTPUT.suffix.lower() != ".svg":

        raise ValueError(
            "DARK_OUTPUT must use the .svg extension."
        )


    if LIGHT_OUTPUT.suffix.lower() != ".svg":

        raise ValueError(
            "LIGHT_OUTPUT must use the .svg extension."
        )


    # ========================================================
    # CREATE OUTPUT DIRECTORY
    # ========================================================

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )