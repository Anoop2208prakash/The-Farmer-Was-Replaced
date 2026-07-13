import html
import random
from urllib.parse import quote_plus

from .config import (
    ASCII_CHAR_WIDTH,
    ASCII_FLOAT_DURATION,
    ASCII_FONT_SIZE,
    ASCII_GRADIENT_DURATION,
    ASCII_LINE_HEIGHT,
    ASCII_REVEAL_DELAY,
    ASCII_ROW_DURATION,
    BACKGROUND_GLOW_DURATION,
    BORDER_SHIMMER_DURATION,
    CANVAS_HEIGHT,
    CANVAS_WIDTH,
    DARK_OUTPUT,
    GLASS_REFLECTION_DURATION,
    LEFT_PANEL_WIDTH,
    LIGHT_OUTPUT,
    MONOSPACE_FONT,
    OUTER_RADIUS,
    PANEL_HEIGHT,
    PANEL_RADIUS,
    PANEL_Y,
    PARTICLE_COUNT,
    PARTICLE_MAX_DURATION,
    PARTICLE_MAX_RADIUS,
    PARTICLE_MIN_DURATION,
    PARTICLE_MIN_RADIUS,
    PROFILE,
    RIGHT_PANEL_WIDTH,
    RIGHT_PANEL_X,
    SCANLINE_DURATION,
    SKILLS,
)

from .themes import get_theme


LEFT_PANEL_X = 28


def esc(value: str) -> str:
    """Escape text before inserting it into SVG/XML."""
    return html.escape(str(value), quote=True)


# ============================================================
# SVG DEFINITIONS
# ============================================================


def build_defs(theme: dict) -> str:
    return f"""
    <defs>

        <linearGradient
            id="borderGradient"
            x1="0%"
            y1="0%"
            x2="100%"
            y2="100%"
        >
            <stop offset="0%" stop-color="{theme['accent_start']}" />
            <stop offset="50%" stop-color="{theme['accent_middle']}" />
            <stop offset="100%" stop-color="{theme['accent_end']}" />

            <animateTransform
                attributeName="gradientTransform"
                type="rotate"
                from="0 .5 .5"
                to="360 .5 .5"
                dur="{BORDER_SHIMMER_DURATION}s"
                repeatCount="indefinite"
            />
        </linearGradient>


        <linearGradient
            id="asciiGradient"
            x1="0%"
            y1="0%"
            x2="100%"
            y2="100%"
        >
            <stop
                offset="0%"
                stop-color="{theme['ascii_start']}"
            >
                <animate
                    attributeName="stop-color"
                    values="
                        {theme['ascii_start']};
                        {theme['ascii_middle']};
                        {theme['ascii_end']};
                        {theme['ascii_start']}
                    "
                    dur="{ASCII_GRADIENT_DURATION}s"
                    repeatCount="indefinite"
                />
            </stop>

            <stop
                offset="50%"
                stop-color="{theme['ascii_middle']}"
            >
                <animate
                    attributeName="stop-color"
                    values="
                        {theme['ascii_middle']};
                        {theme['ascii_end']};
                        {theme['ascii_start']};
                        {theme['ascii_middle']}
                    "
                    dur="{ASCII_GRADIENT_DURATION}s"
                    repeatCount="indefinite"
                />
            </stop>

            <stop
                offset="100%"
                stop-color="{theme['ascii_end']}"
            >
                <animate
                    attributeName="stop-color"
                    values="
                        {theme['ascii_end']};
                        {theme['ascii_start']};
                        {theme['ascii_middle']};
                        {theme['ascii_end']}
                    "
                    dur="{ASCII_GRADIENT_DURATION}s"
                    repeatCount="indefinite"
                />
            </stop>
        </linearGradient>


        <radialGradient id="blueGlow">
            <stop
                offset="0%"
                stop-color="{theme['glow_blue']}"
                stop-opacity=".22"
            />

            <stop
                offset="100%"
                stop-color="{theme['glow_blue']}"
                stop-opacity="0"
            />
        </radialGradient>


        <radialGradient id="purpleGlow">
            <stop
                offset="0%"
                stop-color="{theme['glow_purple']}"
                stop-opacity=".18"
            />

            <stop
                offset="100%"
                stop-color="{theme['glow_purple']}"
                stop-opacity="0"
            />
        </radialGradient>


        <radialGradient id="emeraldGlow">
            <stop
                offset="0%"
                stop-color="{theme['glow_emerald']}"
                stop-opacity=".14"
            />

            <stop
                offset="100%"
                stop-color="{theme['glow_emerald']}"
                stop-opacity="0"
            />
        </radialGradient>


        <filter
            id="asciiGlow"
            x="-50%"
            y="-50%"
            width="200%"
            height="200%"
        >
            <feGaussianBlur
                stdDeviation="2.2"
                result="blur"
            />

            <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
            </feMerge>
        </filter>


        <filter
            id="panelShadow"
            x="-20%"
            y="-20%"
            width="140%"
            height="140%"
        >
            <feDropShadow
                dx="0"
                dy="16"
                stdDeviation="24"
                flood-color="#000000"
                flood-opacity=".28"
            />
        </filter>


        <clipPath id="leftPanelClip">
            <rect
                x="{LEFT_PANEL_X}"
                y="{PANEL_Y}"
                width="{LEFT_PANEL_WIDTH}"
                height="{PANEL_HEIGHT}"
                rx="{PANEL_RADIUS}"
            />
        </clipPath>


        <clipPath id="rightPanelClip">
            <rect
                x="{RIGHT_PANEL_X}"
                y="{PANEL_Y}"
                width="{RIGHT_PANEL_WIDTH}"
                height="{PANEL_HEIGHT}"
                rx="{PANEL_RADIUS}"
            />
        </clipPath>

    </defs>
    """


# ============================================================
# BACKGROUND
# ============================================================


def build_background(theme: dict) -> str:
    return f"""
    <rect
        width="{CANVAS_WIDTH}"
        height="{CANVAS_HEIGHT}"
        rx="{OUTER_RADIUS}"
        fill="{theme['background']}"
    />


    <ellipse
        cx="180"
        cy="100"
        rx="360"
        ry="300"
        fill="url(#blueGlow)"
    >
        <animate
            attributeName="cx"
            values="180;270;180"
            dur="{BACKGROUND_GLOW_DURATION}s"
            repeatCount="indefinite"
        />
    </ellipse>


    <ellipse
        cx="970"
        cy="170"
        rx="390"
        ry="330"
        fill="url(#purpleGlow)"
    >
        <animate
            attributeName="cy"
            values="170;250;170"
            dur="{BACKGROUND_GLOW_DURATION + 2}s"
            repeatCount="indefinite"
        />
    </ellipse>


    <ellipse
        cx="670"
        cy="600"
        rx="430"
        ry="230"
        fill="url(#emeraldGlow)"
    >
        <animate
            attributeName="cx"
            values="670;780;670"
            dur="{BACKGROUND_GLOW_DURATION + 4}s"
            repeatCount="indefinite"
        />
    </ellipse>
    """


# ============================================================
# PARTICLES
# ============================================================


def build_particles(theme: dict) -> str:
    rng = random.Random(2208)

    parts = ['<g opacity=".45">']

    for _ in range(PARTICLE_COUNT):
        x = rng.randint(25, CANVAS_WIDTH - 25)
        y = rng.randint(20, CANVAS_HEIGHT - 20)

        radius = rng.uniform(
            PARTICLE_MIN_RADIUS,
            PARTICLE_MAX_RADIUS,
        )

        duration = rng.uniform(
            PARTICLE_MIN_DURATION,
            PARTICLE_MAX_DURATION,
        )

        distance = rng.randint(15, 55)

        parts.append(
            f"""
            <circle
                cx="{x}"
                cy="{y}"
                r="{radius:.2f}"
                fill="{theme['particle']}"
            >
                <animate
                    attributeName="cy"
                    values="{y};{y - distance};{y}"
                    dur="{duration:.2f}s"
                    repeatCount="indefinite"
                />

                <animate
                    attributeName="opacity"
                    values=".1;.65;.1"
                    dur="{duration:.2f}s"
                    repeatCount="indefinite"
                />
            </circle>
            """
        )

    parts.append("</g>")

    return "".join(parts)


# ============================================================
# PANELS
# ============================================================


def build_panels(theme: dict) -> str:
    return f"""
    <g filter="url(#panelShadow)">

        <rect
            x="{LEFT_PANEL_X}"
            y="{PANEL_Y}"
            width="{LEFT_PANEL_WIDTH}"
            height="{PANEL_HEIGHT}"
            rx="{PANEL_RADIUS}"
            fill="{theme['panel']}"
            fill-opacity=".78"
            stroke="url(#borderGradient)"
            stroke-opacity=".45"
        />


        <rect
            x="{RIGHT_PANEL_X}"
            y="{PANEL_Y}"
            width="{RIGHT_PANEL_WIDTH}"
            height="{PANEL_HEIGHT}"
            rx="{PANEL_RADIUS}"
            fill="{theme['panel']}"
            fill-opacity=".82"
            stroke="url(#borderGradient)"
            stroke-opacity=".45"
        />

    </g>
    """


# ============================================================
# ASCII CONTENT BOUNDS
# ============================================================


def get_ascii_content_bounds(
    rows: list[str],
) -> tuple[int, int, int, int]:

    if not rows:
        return 0, 0, 0, 0

    column_count = max(len(row) for row in rows)

    normalized_rows = [
        row.ljust(column_count)
        for row in rows
    ]

    top = len(normalized_rows)
    bottom = -1

    left = column_count
    right = -1

    for row_index, row in enumerate(normalized_rows):

        for column_index, character in enumerate(row):

            if not character.isspace():

                top = min(top, row_index)

                bottom = max(bottom, row_index)

                left = min(left, column_index)

                right = max(right, column_index)

    if bottom == -1:
        return 0, 0, 0, 0

    return (
        top,
        bottom,
        left,
        right,
    )


def crop_ascii_content(
    rows: list[str],
) -> list[str]:

    if not rows:
        return []

    top, bottom, left, right = (
        get_ascii_content_bounds(rows)
    )

    cropped_rows = []

    for row in rows[top:bottom + 1]:

        normalized_row = row.ljust(right + 1)

        cropped_rows.append(
            normalized_row[left:right + 1]
        )

    return cropped_rows


# ============================================================
# ASCII PORTRAIT
# ============================================================


def build_ascii(
    rows: list[str],
    theme: dict,
) -> str:

    if not rows:
        return ""

    rows = crop_ascii_content(rows)

    if not rows:
        return ""

    row_count = len(rows)

    column_count = max(
        len(row)
        for row in rows
    )

    normalized_rows = [
        row.ljust(column_count)
        for row in rows
    ]

    horizontal_padding = 20
    vertical_padding = 20

    available_width = (
        LEFT_PANEL_WIDTH
        - horizontal_padding * 2
    )

    available_height = (
        PANEL_HEIGHT
        - vertical_padding * 2
    )

    base_width = (
        column_count
        * ASCII_CHAR_WIDTH
    )

    base_height = (
        (row_count - 1)
        * ASCII_LINE_HEIGHT
        + ASCII_FONT_SIZE
    )

    width_scale = (
        available_width
        / base_width
    )

    height_scale = (
        available_height
        / base_height
    )

    scale = min(
        width_scale,
        height_scale,
        1.25,
    )

    font_size = (
        ASCII_FONT_SIZE
        * scale
    )

    char_width = (
        ASCII_CHAR_WIDTH
        * scale
    )

    line_height = (
        ASCII_LINE_HEIGHT
        * scale
    )

    portrait_width = (
        column_count
        * char_width
    )

    portrait_height = (
        (row_count - 1)
        * line_height
        + font_size
    )

    ascii_x = (
        LEFT_PANEL_X
        + (
            LEFT_PANEL_WIDTH
            - portrait_width
        )
        / 2
    )

    ascii_y = (
        PANEL_Y
        + (
            PANEL_HEIGHT
            - portrait_height
        )
        / 2
        + font_size
    )

    parts = [
        '<g clip-path="url(#leftPanelClip)">',

        f"""
        <g filter="url(#asciiGlow)">

            <animateTransform
                attributeName="transform"
                type="translate"
                values="0 3;0 -3;0 3"
                dur="{ASCII_FLOAT_DURATION}s"
                repeatCount="indefinite"
            />
        """
    ]

    for index, row in enumerate(normalized_rows):

        y = (
            ascii_y
            + index * line_height
        )

        delay = (
            index
            * ASCII_REVEAL_DELAY
        )

        reveal_width = (
            column_count
            * char_width
        )

        clip_id = (
            f"asciiRowClip{index}"
        )

        parts.append(
            f"""
            <clipPath id="{clip_id}">

                <rect
                    x="{ascii_x:.2f}"
                    y="{y - font_size:.2f}"
                    width="0"
                    height="{line_height + 3:.2f}"
                >
                    <animate
                        attributeName="width"
                        from="0"
                        to="{reveal_width:.2f}"
                        begin="{delay:.3f}s"
                        dur="{ASCII_ROW_DURATION}s"
                        fill="freeze"
                    />
                </rect>

            </clipPath>


            <text
                x="{ascii_x:.2f}"
                y="{y:.2f}"
                fill="url(#asciiGradient)"
                font-size="{font_size:.2f}"
                clip-path="url(#{clip_id})"
                xml:space="preserve"
            >{esc(row)}</text>
            """
        )

    parts.append("</g>")

    scan_x = LEFT_PANEL_X + 6

    scan_width = (
        LEFT_PANEL_WIDTH - 12
    )

    scan_start = PANEL_Y + 8

    scan_end = (
        PANEL_Y
        + PANEL_HEIGHT
        - 8
    )

    parts.append(
        f"""
        <rect
            x="{scan_x}"
            y="{scan_start}"
            width="{scan_width}"
            height="2"
            fill="{theme['ascii_middle']}"
            opacity=".14"
        >
            <animate
                attributeName="y"
                values="{scan_start};{scan_end};{scan_start}"
                dur="{SCANLINE_DURATION}s"
                repeatCount="indefinite"
            />
        </rect>

        </g>
        """
    )

    return "".join(parts)


# ============================================================
# TERMINAL HEADER
# ============================================================


def build_terminal_header(theme: dict) -> str:

    x = RIGHT_PANEL_X

    return f"""
    <g clip-path="url(#rightPanelClip)">

        <rect
            x="{x}"
            y="{PANEL_Y}"
            width="{RIGHT_PANEL_WIDTH}"
            height="52"
            fill="{theme['terminal_header']}"
            fill-opacity=".72"
        />


        <circle
            cx="{x + 24}"
            cy="{PANEL_Y + 26}"
            r="6"
            fill="{theme['terminal_red']}"
        />


        <circle
            cx="{x + 44}"
            cy="{PANEL_Y + 26}"
            r="6"
            fill="{theme['terminal_yellow']}"
        />


        <circle
            cx="{x + 64}"
            cy="{PANEL_Y + 26}"
            r="6"
            fill="{theme['terminal_green']}"
        />


        <text
            x="{x + 92}"
            y="{PANEL_Y + 32}"
            fill="{theme['muted_text']}"
            font-size="13"
        >anoop@github: ~</text>

    </g>
    """


# ============================================================
# REVEAL HELPER
# ============================================================


def reveal_group(
    content: str,
    begin: float,
    duration: float = 0.45,
) -> str:

    return f"""
    <g opacity="0">

        {content}

        <animate
            attributeName="opacity"
            from="0"
            to="1"
            begin="{begin}s"
            dur="{duration}s"
            fill="freeze"
        />

        <animateTransform
            attributeName="transform"
            type="translate"
            from="0 8"
            to="0 0"
            begin="{begin}s"
            dur="{duration}s"
            fill="freeze"
        />

    </g>
    """


# ============================================================
# ROLE TYPING HELPER
# ============================================================


def append_animation_frame(
    times: list[float],
    values: list[float],
    time_value: float,
    width_value: float,
) -> None:

    epsilon = 0.000001

    if times and time_value <= times[-1]:
        time_value = times[-1] + epsilon

    times.append(time_value)
    values.append(width_value)


# ============================================================
# CHARACTER-BY-CHARACTER ROLE TYPING
# ============================================================


def build_typing_roles(
    theme: dict,
    x: float,
) -> str:

    roles = PROFILE["roles"]

    if not roles:
        return ""

    font_size = 18

    char_width = 11.0

    role_y = 198

    cursor_y = 181

    cursor_width = 9

    cursor_height = 21

    cursor_gap = 3

    type_step_duration = 0.085

    hold_duration = 1.35

    delete_step_duration = 0.045

    empty_pause_duration = 0.35

    current_time = 0.0

    role_intervals = []

    for role_index, role in enumerate(roles):

        role_start = current_time

        character_count = len(role)

        current_time += (
            character_count
            * type_step_duration
        )

        typing_end = current_time

        current_time += hold_duration

        hold_end = current_time

        current_time += (
            character_count
            * delete_step_duration
        )

        delete_end = current_time

        current_time += empty_pause_duration

        role_end = current_time

        role_intervals.append(
            {
                "index": role_index,
                "start": role_start,
                "typing_end": typing_end,
                "hold_end": hold_end,
                "delete_end": delete_end,
                "end": role_end,
            }
        )

    total_duration = current_time

    if total_duration <= 0:
        return ""

    parts = [
        '<g class="typing-roles">'
    ]

    # ========================================================
    # ROLE TEXT ELEMENTS
    # ========================================================

    for role_index, role in enumerate(roles):

        interval = role_intervals[role_index]

        role_start = interval["start"]

        role_end = interval["end"]

        character_count = len(role)

        role_times: list[float] = [0.0]

        role_widths: list[float] = [0.0]

        if role_start > 0:

            append_animation_frame(
                role_times,
                role_widths,
                role_start,
                0.0,
            )

        local_time = role_start

        for character_index in range(
            1,
            character_count + 1,
        ):

            local_time += type_step_duration

            append_animation_frame(
                role_times,
                role_widths,
                local_time,
                character_index * char_width,
            )

        local_time += hold_duration

        append_animation_frame(
            role_times,
            role_widths,
            local_time,
            character_count * char_width,
        )

        for character_index in range(
            character_count - 1,
            -1,
            -1,
        ):

            local_time += delete_step_duration

            append_animation_frame(
                role_times,
                role_widths,
                local_time,
                character_index * char_width,
            )

        append_animation_frame(
            role_times,
            role_widths,
            role_end,
            0.0,
        )

        if role_end < total_duration:

            append_animation_frame(
                role_times,
                role_widths,
                total_duration,
                0.0,
            )

        role_times_string = ";".join(
            f"{time_value / total_duration:.8f}"
            for time_value in role_times
        )

        role_widths_string = ";".join(
            f"{value:.2f}"
            for value in role_widths
        )

        clip_id = (
            f"roleClip{role_index}"
        )

        parts.append(
            f"""
            <clipPath id="{clip_id}">

                <rect
                    x="{x}"
                    y="{cursor_y - 3}"
                    width="0"
                    height="30"
                >
                    <animate
                        attributeName="width"
                        values="{role_widths_string}"
                        keyTimes="{role_times_string}"
                        dur="{total_duration:.3f}s"
                        calcMode="discrete"
                        repeatCount="indefinite"
                    />
                </rect>

            </clipPath>


            <text
                x="{x}"
                y="{role_y}"
                fill="url(#asciiGradient)"
                font-size="{font_size}"
                font-weight="600"
                clip-path="url(#{clip_id})"
                xml:space="preserve"
            >{esc(role)}</text>
            """
        )

    # ========================================================
    # CURSOR
    # ========================================================

    cursor_times: list[float] = [0.0]

    cursor_positions: list[float] = [
        x + cursor_gap
    ]

    current_time = 0.0

    for role in roles:

        character_count = len(role)

        append_animation_frame(
            cursor_times,
            cursor_positions,
            current_time,
            x + cursor_gap,
        )

        for character_index in range(
            1,
            character_count + 1,
        ):

            current_time += type_step_duration

            append_animation_frame(
                cursor_times,
                cursor_positions,
                current_time,
                x
                + character_index * char_width
                + cursor_gap,
            )

        current_time += hold_duration

        append_animation_frame(
            cursor_times,
            cursor_positions,
            current_time,
            x
            + character_count * char_width
            + cursor_gap,
        )

        for character_index in range(
            character_count - 1,
            -1,
            -1,
        ):

            current_time += delete_step_duration

            append_animation_frame(
                cursor_times,
                cursor_positions,
                current_time,
                x
                + character_index * char_width
                + cursor_gap,
            )

        current_time += empty_pause_duration

        append_animation_frame(
            cursor_times,
            cursor_positions,
            current_time,
            x + cursor_gap,
        )

    cursor_times_string = ";".join(
        f"{time_value / total_duration:.8f}"
        for time_value in cursor_times
    )

    cursor_positions_string = ";".join(
        f"{position:.2f}"
        for position in cursor_positions
    )

    parts.append(
        f"""
        <rect
            x="{x + cursor_gap}"
            y="{cursor_y}"
            width="{cursor_width}"
            height="{cursor_height}"
            rx="2"
            fill="{theme['cursor']}"
        >
            <animate
                attributeName="x"
                values="{cursor_positions_string}"
                keyTimes="{cursor_times_string}"
                dur="{total_duration:.3f}s"
                calcMode="discrete"
                repeatCount="indefinite"
            />

            <animate
                attributeName="opacity"
                values="1;1;0;0"
                keyTimes="0;.48;.48;1"
                dur=".8s"
                repeatCount="indefinite"
            />
        </rect>
        """
    )

    parts.append("</g>")

    return "".join(parts)


# ============================================================
# TERMINAL CONTENT
# ============================================================


def build_terminal_content(theme: dict) -> str:

    x = RIGHT_PANEL_X + 38

    parts = [
        '<g clip-path="url(#rightPanelClip)">'
    ]

    # ========================================================
    # GREETING
    # ========================================================

    greeting = f"""
    <text
        x="{x}"
        y="116"
        fill="{theme['muted_text']}"
        font-size="17"
    >{esc(PROFILE['greeting'])}</text>
    """

    parts.append(
        reveal_group(
            greeting,
            0.8,
        )
    )

    # ========================================================
    # NAME
    # ========================================================

    name = f"""
    <text
        x="{x}"
        y="158"
        fill="{theme['text']}"
        font-size="31"
        font-weight="700"
    >I'm {esc(PROFILE['name'])}</text>
    """

    parts.append(
        reveal_group(
            name,
            1.2,
        )
    )

    # ========================================================
    # TYPING ROLES
    # ========================================================

    parts.append(
        build_typing_roles(
            theme,
            x,
        )
    )

    # ========================================================
    # CLICKABLE PROFILE INFORMATION
    # ========================================================

    location_url = (
        "https://www.google.com/maps/search/?api=1&query="
        + quote_plus(str(PROFILE["location"]))
    )

    info_rows = [
        {
            "label": "Location",
            "value": PROFILE["location"],
            "url": location_url,
            "new_tab": True,
            "aria_label": (
                f"Open {PROFILE['location']} in Google Maps"
            ),
        },
        {
            "label": "Education",
            "value": PROFILE["education"],
            "url": None,
            "new_tab": False,
            "aria_label": None,
        },
        {
            "label": "Current Focus",
            "value": PROFILE["focus"],
            "url": None,
            "new_tab": False,
            "aria_label": None,
        },
        {
            "label": "Portfolio",
            "value": PROFILE["portfolio_display"],
            "url": PROFILE["portfolio"],
            "new_tab": True,
            "aria_label": (
                "Open Anoop Prakash portfolio website"
            ),
        },
        {
            "label": "Email",
            "value": PROFILE["email"],
            "url": f"mailto:{PROFILE['email']}",
            "new_tab": False,
            "aria_label": (
                "Send email to Anoop Prakash"
            ),
        },
    ]

    info_x = x

    info_y = 240

    colon_x = (
        info_x + 105
    )

    value_x = (
        info_x + 125
    )

    info_char_width = 8.4

    for index, info in enumerate(info_rows):

        label = info["label"]

        value = info["value"]

        url = info["url"]

        new_tab = info["new_tab"]

        aria_label = info["aria_label"]

        y = (
            info_y
            + index * 31
        )

        label_content = f"""
        <text
            x="{info_x}"
            y="{y}"
            fill="{theme['muted_text']}"
            font-size="14"
        >{esc(label)}</text>


        <text
            x="{colon_x}"
            y="{y}"
            fill="{theme['accent_middle']}"
            font-size="14"
        >:</text>
        """

        if url:

            text_width = max(
                24.0,
                len(str(value))
                * info_char_width,
            )

            target_attributes = ""

            if new_tab:
                target_attributes = """
                target="_blank"
                rel="noopener noreferrer"
                """

            value_content = f"""
            <a
                href="{esc(url)}"
                {target_attributes}
                aria-label="{esc(aria_label)}"
            >
                <g class="profile-link">

                    <rect
                        class="profile-hitbox"
                        x="{value_x - 4}"
                        y="{y - 18}"
                        width="{text_width + 8:.2f}"
                        height="25"
                        rx="5"
                    />


                    <text
                        x="{value_x}"
                        y="{y}"
                        fill="{theme['text']}"
                        font-size="14"
                    >{esc(value)}</text>


                    <line
                        class="profile-underline"
                        x1="{value_x}"
                        y1="{y + 5}"
                        x2="{value_x + text_width:.2f}"
                        y2="{y + 5}"
                        stroke="{theme['accent_middle']}"
                        stroke-width="1.3"
                        pathLength="1"
                    />

                </g>
            </a>
            """

        else:

            value_content = f"""
            <text
                x="{value_x}"
                y="{y}"
                fill="{theme['text']}"
                font-size="14"
            >{esc(value)}</text>
            """

        content = f"""
        <g class="profile-info-row">

            {label_content}

            {value_content}

        </g>
        """

        parts.append(
            reveal_group(
                content,
                2.4 + index * 0.28,
            )
        )

    # ========================================================
    # SKILLS TITLE
    # ========================================================

    skill_title = f"""
    <text
        x="{x}"
        y="420"
        fill="{theme['muted_text']}"
        font-size="13"
        font-weight="600"
    >SKILLS</text>
    """

    parts.append(
        reveal_group(
            skill_title,
            4.0,
        )
    )

    # ========================================================
    # SKILL PILLS
    # ========================================================

    skill_x = x

    skill_y = 441

    max_x = (
        RIGHT_PANEL_X
        + RIGHT_PANEL_WIDTH
        - 35
    )

    for index, skill in enumerate(SKILLS):

        width = (
            len(skill)
            * 8.3
            + 28
        )

        if skill_x + width > max_x:

            skill_x = x

            skill_y += 40

        content = f"""
        <g>

            <rect
                x="{skill_x:.2f}"
                y="{skill_y:.2f}"
                width="{width:.2f}"
                height="29"
                rx="14.5"
                fill="{theme['skill_background']}"
                stroke="{theme['skill_border']}"
            >
                <animate
                    attributeName="stroke-opacity"
                    values=".4;1;.4"
                    dur="{2.2 + index * .1}s"
                    repeatCount="indefinite"
                />
            </rect>


            <text
                x="{skill_x + 14:.2f}"
                y="{skill_y + 19:.2f}"
                fill="{theme['text']}"
                font-size="12"
            >{esc(skill)}</text>

        </g>
        """

        parts.append(
            reveal_group(
                content,
                4.2 + index * 0.12,
            )
        )

        skill_x += (
            width + 10
        )

    # ========================================================
    # CLICKABLE SOCIAL FOOTER
    # ========================================================

    footer_y = 558

    github_x = x

    linkedin_x = (
        github_x + 72
    )

    portfolio_x = (
        linkedin_x + 92
    )

    github_value = str(PROFILE["github"])

    if github_value.startswith(
        (
            "http://",
            "https://",
        )
    ):
        github_url = github_value

    else:
        github_url = (
            f"https://github.com/{github_value}"
        )

    linkedin_url = PROFILE["linkedin"]

    portfolio_url = PROFILE["portfolio"]

    footer = f"""
    <g class="social-footer">


        <a
            href="{esc(github_url)}"
            target="_blank"
            rel="noopener noreferrer"
            aria-label="Open Anoop Prakash GitHub profile"
        >
            <g class="social-link">

                <rect
                    class="social-hitbox"
                    x="{github_x - 5}"
                    y="{footer_y - 19}"
                    width="58"
                    height="28"
                    rx="6"
                />


                <text
                    x="{github_x}"
                    y="{footer_y}"
                    fill="{theme['accent_middle']}"
                    font-size="13"
                >GitHub</text>


                <line
                    class="social-underline"
                    x1="{github_x}"
                    y1="{footer_y + 5}"
                    x2="{github_x + 46}"
                    y2="{footer_y + 5}"
                    stroke="{theme['accent_middle']}"
                    stroke-width="1.5"
                    pathLength="1"
                />

            </g>
        </a>


        <text
            x="{github_x + 58}"
            y="{footer_y}"
            fill="{theme['muted_text']}"
            font-size="13"
            pointer-events="none"
        >•</text>


        <a
            href="{esc(linkedin_url)}"
            target="_blank"
            rel="noopener noreferrer"
            aria-label="Open Anoop Prakash LinkedIn profile"
        >
            <g class="social-link">

                <rect
                    class="social-hitbox"
                    x="{linkedin_x - 5}"
                    y="{footer_y - 19}"
                    width="72"
                    height="28"
                    rx="6"
                />


                <text
                    x="{linkedin_x}"
                    y="{footer_y}"
                    fill="{theme['accent_middle']}"
                    font-size="13"
                >LinkedIn</text>


                <line
                    class="social-underline"
                    x1="{linkedin_x}"
                    y1="{footer_y + 5}"
                    x2="{linkedin_x + 62}"
                    y2="{footer_y + 5}"
                    stroke="{theme['accent_middle']}"
                    stroke-width="1.5"
                    pathLength="1"
                />

            </g>
        </a>


        <text
            x="{linkedin_x + 77}"
            y="{footer_y}"
            fill="{theme['muted_text']}"
            font-size="13"
            pointer-events="none"
        >•</text>


        <a
            href="{esc(portfolio_url)}"
            target="_blank"
            rel="noopener noreferrer"
            aria-label="Open Anoop Prakash portfolio website"
        >
            <g class="social-link">

                <rect
                    class="social-hitbox"
                    x="{portfolio_x - 5}"
                    y="{footer_y - 19}"
                    width="78"
                    height="28"
                    rx="6"
                />


                <text
                    x="{portfolio_x}"
                    y="{footer_y}"
                    fill="{theme['accent_middle']}"
                    font-size="13"
                >Portfolio</text>


                <line
                    class="social-underline"
                    x1="{portfolio_x}"
                    y1="{footer_y + 5}"
                    x2="{portfolio_x + 70}"
                    y2="{footer_y + 5}"
                    stroke="{theme['accent_middle']}"
                    stroke-width="1.5"
                    pathLength="1"
                />

            </g>
        </a>

    </g>
    """

    parts.append(
        reveal_group(
            footer,
            5.4,
        )
    )

    parts.append("</g>")

    return "".join(parts)


# ============================================================
# GLASS REFLECTION
# ============================================================


def build_glass_reflection(theme: dict) -> str:

    return f"""
    <g
        opacity=".08"
        pointer-events="none"
    >
        <path
            d="
                M -200 20
                L 100 20
                L 580 590
                L 280 590
                Z
            "
            fill="{theme['reflection']}"
        >
            <animateTransform
                attributeName="transform"
                type="translate"
                values="-500 0;1600 0"
                dur="{GLASS_REFLECTION_DURATION}s"
                repeatCount="indefinite"
            />
        </path>
    </g>
    """


# ============================================================
# COMPLETE SVG
# ============================================================


def build_svg(
    rows: list[str],
    theme_name: str,
) -> str:

    theme = get_theme(
        theme_name
    )

    return f"""<svg
    xmlns="http://www.w3.org/2000/svg"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    width="{CANVAS_WIDTH}"
    height="{CANVAS_HEIGHT}"
    viewBox="0 0 {CANVAS_WIDTH} {CANVAS_HEIGHT}"
    role="img"
    aria-labelledby="title description"
>

    <title id="title">
        Anoop Prakash GitHub Profile Banner
    </title>

    <desc id="description">
        Animated developer profile banner with an ASCII portrait,
        terminal profile information, character-by-character
        typing roles, skills, and clickable profile links.
    </desc>


    <style>

        text {{
            font-family: {MONOSPACE_FONT};
        }}


        a {{
            text-decoration: none;
            cursor: pointer;
        }}


        /* ===================================================
           SOCIAL LINKS
        =================================================== */


        .social-link {{
            opacity: 0.86;
            cursor: pointer;
        }}


        .social-hitbox {{
            fill: transparent;
            pointer-events: all;
        }}


        .social-link text {{
            transition:
                opacity 0.25s ease,
                filter 0.25s ease;
        }}


        .social-underline {{
            stroke-dasharray: 1;
            stroke-dashoffset: 1;
            opacity: 0;

            transition:
                stroke-dashoffset 0.3s ease,
                opacity 0.3s ease;
        }}


        .social-link:hover {{
            opacity: 1;
        }}


        .social-link:hover text {{
            filter:
                drop-shadow(
                    0 0 5px
                    {theme['accent_middle']}
                );
        }}


        .social-link:hover
        .social-underline {{
            stroke-dashoffset: 0;
            opacity: 1;
        }}


        /* ===================================================
           CLICKABLE PROFILE VALUES
        =================================================== */


        .profile-link {{
            opacity: 0.92;
            cursor: pointer;
        }}


        .profile-hitbox {{
            fill: transparent;
            pointer-events: all;
        }}


        .profile-link text {{
            transition:
                opacity 0.25s ease,
                filter 0.25s ease;
        }}


        .profile-underline {{
            stroke-dasharray: 1;
            stroke-dashoffset: 1;
            opacity: 0;

            transition:
                stroke-dashoffset 0.3s ease,
                opacity 0.3s ease;
        }}


        .profile-link:hover {{
            opacity: 1;
        }}


        .profile-link:hover text {{
            filter:
                drop-shadow(
                    0 0 5px
                    {theme['accent_middle']}
                );
        }}


        .profile-link:hover
        .profile-underline {{
            stroke-dashoffset: 0;
            opacity: 1;
        }}

    </style>


    {build_defs(theme)}

    {build_background(theme)}

    {build_particles(theme)}

    {build_panels(theme)}

    {build_ascii(rows, theme)}

    {build_terminal_header(theme)}

    {build_terminal_content(theme)}

    {build_glass_reflection(theme)}

</svg>
"""


# ============================================================
# WRITE DARK + LIGHT SVG FILES
# ============================================================


def write_svg_files(
    rows: list[str],
) -> None:

    dark_svg = build_svg(
        rows,
        "dark",
    )

    light_svg = build_svg(
        rows,
        "light",
    )

    DARK_OUTPUT.write_text(
        dark_svg,
        encoding="utf-8",
    )

    LIGHT_OUTPUT.write_text(
        light_svg,
        encoding="utf-8",
    )