#!/usr/bin/env python3
"""
HELLO WORLD - STANDARD GREETING PROTOCOL v99.0

Critical infrastructure. Do not modify without written approval
from the Department of Salutations.
"""

import curses
import random
import time
import math
import sys

# ============================================================
#  BIG ASCII ART LETTERS (5 lines tall)
# ============================================================
LETTERS = {
    'H': [
        "██  ██",
        "██  ██",
        "██████",
        "██  ██",
        "██  ██",
    ],
    'E': [
        "██████",
        "██    ",
        "████  ",
        "██    ",
        "██████",
    ],
    'L': [
        "██    ",
        "██    ",
        "██    ",
        "██    ",
        "██████",
    ],
    'O': [
        " ████ ",
        "██  ██",
        "██  ██",
        "██  ██",
        " ████ ",
    ],
    'W': [
        "██   ██",
        "██   ██",
        "██ █ ██",
        "███ ███",
        "██   ██",
    ],
    'R': [
        "█████ ",
        "██  ██",
        "█████ ",
        "██  ██",
        "██  ██",
    ],
    'D': [
        "█████ ",
        "██  ██",
        "██  ██",
        "██  ██",
        "█████ ",
    ],
    ' ': [
        "   ",
        "   ",
        "   ",
        "   ",
        "   ",
    ],
    '!': [
        "██",
        "██",
        "██",
        "  ",
        "██",
    ],
}

BOOT_MESSAGES = [
    "Validating alphabet integrity...",
    "Loading letter H from secure vault...",
    "Cross-referencing 'World' with GPS...",
    "Warming up vowels...",
    "Calibrating exclamation mark angle...",
    "Performing background check on user...",
    "Establishing TCP handshake with stdout...",
    "Consulting legal team about fair use of 'Hello'...",
    "Generating entropy from office microwave...",
    "Defragmenting the letter W...",
    "Requesting permission from kernel to exist...",
    "Verifying that World still exists...",
    "Indexing all known greetings (7.2 billion)...",
    "Spinning up dedicated greeting cluster...",
    "Allocating 64GB for string buffer...",
    "Running 847 unit tests...",
    "Waiting for code review approval...",
    "Containerizing individual letters...",
    "Deploying comma to production...",
    "Filing JIRA ticket for whitespace...",
]

STATUS_MSG = [
    "Greeting delivered to 0 of 8 billion recipients.",
    "Current budget: $4.7 million.  Words printed: 2.",
    "This output has been peer-reviewed and approved.",
    "No animals were harmed during this execution.",
    "Carbon footprint of this greeting: 0.3 kg CO2.",
    "Sponsored by the letter H.",
    "The World has been notified. No response yet.",
    "Estimated time to read output: 0.4 seconds.",
    "Compliance status: GDPR, SOC2, HIPAA, ISO 27001.",
    "This greeting is gluten-free and non-GMO.",
]

EARTH_FRAMES = [
    [
        "          .  *  .     ",
        "    *  .    🌍    .  *",
        "  .    *  .    .  *   ",
        "    .    *    .    *  ",
        "  *    .    *    .    ",
    ],
    [
        "    .    *    .    *  ",
        "  *  .    🌎    .  * ",
        "    .  *  .    .  *   ",
        "  .    *    .    *    ",
        "    *    .    *    .  ",
    ],
    [
        "  .    *    .    *    ",
        "    *  .  🌏    .  *  ",
        "  .    *  .    .  *   ",
        "    .    *    .    *  ",
        "  *    .    *    .    ",
    ],
]

PARTY_CHARS = "🎉🎊✨🌟💫⭐🔥💥🎵🎶🍕🚀🦄🌈🎸🎺🥁🎯🎪🎭"


def get_hello_world_art():
    """Build the big HELLO WORLD! text as a list of strings."""
    word = "HELLO WORLD!"
    lines = [""] * 5
    for ch in word:
        letter = LETTERS.get(ch, LETTERS[' '])
        for i in range(5):
            lines[i] += letter[i] + " "
    return lines


def init_colors():
    """Initialize color pairs for curses."""
    curses.start_color()
    curses.use_default_colors()
    # 1: green on black (matrix)
    curses.init_pair(1, curses.COLOR_GREEN, -1)
    # 2: bright green
    curses.init_pair(2, curses.COLOR_GREEN, -1)
    # 3: yellow
    curses.init_pair(3, curses.COLOR_YELLOW, -1)
    # 4: red
    curses.init_pair(4, curses.COLOR_RED, -1)
    # 5: cyan
    curses.init_pair(5, curses.COLOR_CYAN, -1)
    # 6: magenta
    curses.init_pair(6, curses.COLOR_MAGENTA, -1)
    # 7: white bold
    curses.init_pair(7, curses.COLOR_WHITE, -1)
    # 8: blue
    curses.init_pair(8, curses.COLOR_BLUE, -1)


def safe_addstr(stdscr, y, x, text, attr=0):
    """Safely add a string, ignoring out-of-bounds errors."""
    h, w = stdscr.getmaxyx()
    if y < 0 or y >= h:
        return
    if x < 0:
        text = text[-x:]
        x = 0
    if x >= w:
        return
    try:
        stdscr.addstr(y, x, text[:w - x], attr)
    except curses.error:
        pass


def safe_addch(stdscr, y, x, ch, attr=0):
    """Safely add a character."""
    h, w = stdscr.getmaxyx()
    if 0 <= y < h and 0 <= x < w:
        try:
            stdscr.addch(y, x, ch, attr)
        except curses.error:
            pass


# ============================================================
#  PHASE 1: MANDATORY BOOT SEQUENCE
# ============================================================
def phase_boot(stdscr):
    h, w = stdscr.getmaxyx()
    stdscr.clear()

    title = "╔══════════════════════════════════════════════╗"
    sub =   "║  STANDARD GREETING PROTOCOL v99.0 [LICENSED] ║"
    bot =   "╚══════════════════════════════════════════════╝"

    cx = w // 2
    safe_addstr(stdscr, 1, cx - len(title) // 2, title, curses.color_pair(5) | curses.A_BOLD)
    safe_addstr(stdscr, 2, cx - len(sub) // 2, sub, curses.color_pair(3) | curses.A_BOLD)
    safe_addstr(stdscr, 3, cx - len(bot) // 2, bot, curses.color_pair(5) | curses.A_BOLD)

    messages = random.sample(BOOT_MESSAGES, min(8, len(BOOT_MESSAGES)))

    bar_width = 40
    bar_y = 5
    bar_x = cx - bar_width // 2 - 1

    for i, msg in enumerate(messages):
        msg_y = bar_y + 3 + i
        # Clear previous message line
        safe_addstr(stdscr, msg_y, 2, " " * (w - 4))
        # Show current message with a spinner
        spinner = "⣾⣽⣻⢿⡿⣟⣯⣷"
        for spin_frame in range(12):
            s = spinner[spin_frame % len(spinner)]
            safe_addstr(stdscr, msg_y, 4, f" {s} {msg}", curses.color_pair(2))

            # Update progress bar
            progress = (i * 12 + spin_frame) / (len(messages) * 12)
            filled = int(progress * bar_width)
            bar = "█" * filled + "░" * (bar_width - filled)
            pct = f"{int(progress * 100):3d}%"
            safe_addstr(stdscr, bar_y, bar_x, f"[{bar}] {pct}", curses.color_pair(1) | curses.A_BOLD)

            stdscr.refresh()
            time.sleep(0.04)

        # Mark as done
        safe_addstr(stdscr, msg_y, 4, f" ✓ {msg}", curses.color_pair(1))

    # Complete the bar
    bar = "█" * bar_width
    safe_addstr(stdscr, bar_y, bar_x, f"[{bar}] 100%", curses.color_pair(3) | curses.A_BOLD)

    done_y = bar_y + 3 + len(messages) + 1
    safe_addstr(stdscr, done_y, cx - 18, "ALL SYSTEMS NOMINAL. GREETING IMMINENT.", curses.color_pair(4) | curses.A_BOLD | curses.A_BLINK)
    stdscr.refresh()
    time.sleep(1.0)


# ============================================================
#  PHASE 2: MATRIX RAIN
# ============================================================
def phase_matrix(stdscr):
    h, w = stdscr.getmaxyx()
    stdscr.clear()

    # Matrix rain columns
    drops = [random.randint(-h, 0) for _ in range(w)]
    speeds = [random.uniform(0.3, 1.0) for _ in range(w)]
    accum = [0.0] * w

    matrix_chars = "ﾊﾐﾋｰｳｼﾅﾓﾆｻﾜﾂｵﾘｱﾎﾃﾏｹﾒｴｶｷﾑﾕﾗｾﾈｽﾀﾇﾍ01234567890ABCDEF"

    frames = 60
    for frame in range(frames):
        for col in range(w):
            accum[col] += speeds[col]
            if accum[col] >= 1.0:
                accum[col] -= 1.0
                drops[col] += 1

            y = drops[col]
            if y >= h:
                drops[col] = random.randint(-5, 0)
                speeds[col] = random.uniform(0.3, 1.0)
                continue

            # Draw the head (bright)
            if 0 <= y < h:
                ch = random.choice(matrix_chars)
                safe_addstr(stdscr, y, col, ch, curses.color_pair(7) | curses.A_BOLD)

            # Draw trail
            for t in range(1, min(8, y + 1)):
                ty = y - t
                if 0 <= ty < h:
                    ch = random.choice(matrix_chars)
                    if t < 3:
                        safe_addstr(stdscr, ty, col, ch, curses.color_pair(2) | curses.A_BOLD)
                    else:
                        safe_addstr(stdscr, ty, col, ch, curses.color_pair(1))

            # Fade out old chars
            fade_y = y - 8
            if 0 <= fade_y < h:
                safe_addch(stdscr, fade_y, col, ord(' '))

        stdscr.refresh()
        time.sleep(0.035)


# ============================================================
#  PHASE 3: TEXT REVEAL (characters rain into position)
# ============================================================
def phase_text_reveal(stdscr):
    h, w = stdscr.getmaxyx()
    stdscr.clear()

    art = get_hello_world_art()
    art_h = len(art)
    art_w = max(len(line) for line in art) if art else 0

    start_y = h // 2 - art_h // 2
    start_x = w // 2 - art_w // 2

    # Collect all the character positions
    targets = []
    for row_i, line in enumerate(art):
        for col_i, ch in enumerate(line):
            if ch != ' ':
                targets.append((start_y + row_i, start_x + col_i, ch))

    # Shuffle for random reveal order
    random.shuffle(targets)

    # Each char starts at a random position at the top and falls to its target
    particles = []
    for i, (ty, tx, ch) in enumerate(targets):
        particles.append({
            'cx': random.randint(0, w - 1),
            'cy': random.randint(-10, -1),
            'tx': tx,
            'ty': ty,
            'ch': ch,
            'delay': i * 0.3 / len(targets),
            'landed': False,
            'speed': random.uniform(1.5, 4.0),
        })

    start_time = time.time()
    all_landed = False

    while not all_landed:
        elapsed = time.time() - start_time
        stdscr.erase()
        all_landed = True

        for p in particles:
            if elapsed < p['delay']:
                all_landed = False
                continue
            if p['landed']:
                # Draw in final position
                color = random.choice([3, 5, 6, 4]) if random.random() < 0.05 else 3
                safe_addstr(stdscr, p['ty'], p['tx'], p['ch'],
                            curses.color_pair(color) | curses.A_BOLD)
                continue

            all_landed = False
            t = elapsed - p['delay']

            # Lerp towards target
            progress = min(1.0, t * p['speed'] / max(abs(p['ty'] - p['cy']) + abs(p['tx'] - p['cx']), 1) * 3)
            progress = ease_out_bounce(progress)

            cy = int(p['cy'] + (p['ty'] - p['cy']) * progress)
            cx = int(p['cx'] + (p['tx'] - p['cx']) * progress)

            if progress >= 1.0:
                p['landed'] = True
                cy, cx = p['ty'], p['tx']

            safe_addstr(stdscr, cy, cx, p['ch'], curses.color_pair(3) | curses.A_BOLD)

        stdscr.refresh()
        time.sleep(0.02)

        if elapsed > 4.0:
            # Force-land everything
            for p in particles:
                p['landed'] = True

    # Final solid render
    stdscr.erase()
    for row_i, line in enumerate(art):
        safe_addstr(stdscr, start_y + row_i, start_x, line, curses.color_pair(3) | curses.A_BOLD)
    stdscr.refresh()
    time.sleep(0.5)


def ease_out_bounce(t):
    """Attempt a bouncy easing function."""
    if t < 1 / 2.75:
        return 7.5625 * t * t
    elif t < 2 / 2.75:
        t -= 1.5 / 2.75
        return 7.5625 * t * t + 0.75
    elif t < 2.5 / 2.75:
        t -= 2.25 / 2.75
        return 7.5625 * t * t + 0.9375
    else:
        t -= 2.625 / 2.75
        return 7.5625 * t * t + 0.984375


# ============================================================
#  PHASE 4: COLOR WAVE + EARTH
# ============================================================
def phase_color_wave(stdscr):
    h, w = stdscr.getmaxyx()

    art = get_hello_world_art()
    art_h = len(art)
    art_w = max(len(line) for line in art) if art else 0
    start_y = h // 2 - art_h // 2 - 2
    start_x = w // 2 - art_w // 2

    colors = [4, 3, 6, 5, 8, 1, 2]
    earth_x = w // 2 - 11

    frames = 80
    for frame in range(frames):
        stdscr.erase()

        # Draw text with rolling color wave
        for row_i, line in enumerate(art):
            for col_i, ch in enumerate(line):
                if ch != ' ':
                    wave = math.sin((col_i + frame) * 0.15 + row_i * 0.5)
                    ci = int((wave + 1) / 2 * (len(colors) - 1))
                    color = colors[ci]
                    safe_addstr(stdscr, start_y + row_i, start_x + col_i, ch,
                                curses.color_pair(color) | curses.A_BOLD)

        # Draw earth
        earth = EARTH_FRAMES[frame % len(EARTH_FRAMES)]
        earth_y = start_y + art_h + 2
        for ei, eline in enumerate(earth):
            safe_addstr(stdscr, earth_y + ei, earth_x, eline, curses.color_pair(5))

        # Status report
        if frame > 20:
            msg_idx = (frame - 20) // 8 % len(STATUS_MSG)
            msg = STATUS_MSG[msg_idx]
            safe_addstr(stdscr, earth_y + len(earth) + 2, w // 2 - len(msg) // 2, msg,
                        curses.color_pair(7))

        stdscr.refresh()
        time.sleep(0.05)


# ============================================================
#  PHASE 5: THE GRAND FINALE - GLITCH + PARTY
# ============================================================
def phase_finale(stdscr):
    h, w = stdscr.getmaxyx()

    art = get_hello_world_art()
    art_h = len(art)
    art_w = max(len(line) for line in art) if art else 0
    start_y = h // 2 - art_h // 2
    start_x = w // 2 - art_w // 2

    # Glitch effect
    for frame in range(30):
        stdscr.erase()
        offset_x = random.randint(-3, 3)
        offset_y = random.randint(-1, 1)
        color = random.choice([1, 2, 3, 4, 5, 6])

        for row_i, line in enumerate(art):
            y = start_y + row_i + offset_y
            x = start_x + offset_x
            safe_addstr(stdscr, y, x, line, curses.color_pair(color) | curses.A_BOLD)

        # Random glitch bars
        if random.random() < 0.4:
            glitch_y = random.randint(0, h - 1)
            glitch_str = ''.join(random.choice("█▓▒░▀▄▐▌") for _ in range(w))
            safe_addstr(stdscr, glitch_y, 0, glitch_str, curses.color_pair(random.randint(1, 6)))

        stdscr.refresh()
        time.sleep(0.05)

    # Party time - stable text with confetti
    for frame in range(60):
        stdscr.erase()

        # Stable rainbow text
        for row_i, line in enumerate(art):
            for col_i, ch in enumerate(line):
                if ch != ' ':
                    ci = (col_i + frame) % 6 + 1
                    safe_addstr(stdscr, start_y + row_i, start_x + col_i, ch,
                                curses.color_pair(ci) | curses.A_BOLD)

        # Confetti
        for _ in range(15):
            cy = random.randint(0, h - 1)
            cx = random.randint(0, w - 2)
            ch = random.choice("*+.oO°·.✦✧")
            safe_addstr(stdscr, cy, cx, ch, curses.color_pair(random.randint(1, 7)) | curses.A_BOLD)

        # Bottom message
        msg1 = "GREETING SUCCESSFULLY DEPLOYED"
        msg2 = "Press any key to file your experience report."
        safe_addstr(stdscr, h - 4, w // 2 - len(msg1) // 2, msg1,
                    curses.color_pair(3) | curses.A_BOLD)
        safe_addstr(stdscr, h - 2, w // 2 - len(msg2) // 2, msg2,
                    curses.color_pair(7))

        stdscr.refresh()
        time.sleep(0.07)

    # Final still frame
    stdscr.erase()
    for row_i, line in enumerate(art):
        safe_addstr(stdscr, start_y + row_i, start_x, line, curses.color_pair(3) | curses.A_BOLD)

    farewell = [
        "╔═══════════════════════════════════════════════════╗",
        "║                                                   ║",
        "║   STANDARD GREETING PROTOCOL v99.0                ║",
        "║   Session Report                                  ║",
        "║                                                   ║",
        "║   Words printed .............. 2                   ║",
        "║   CPU cores utilized ......... all of them         ║",
        "║   Compliance violations ...... 0                   ║",
        "║   Greetings remaining ........ 0 of 1              ║",
        "║                                                   ║",
        "║   Thank you. Your greeting has been logged.        ║",
        "║                                                   ║",
        "╚═══════════════════════════════════════════════════╝",
    ]

    fy = start_y + art_h + 2
    for i, line in enumerate(farewell):
        safe_addstr(stdscr, fy + i, w // 2 - len(farewell[0]) // 2, line,
                    curses.color_pair(5))

    stdscr.refresh()
    stdscr.nodelay(False)
    stdscr.getch()


# ============================================================
#  MAIN
# ============================================================
def main(stdscr):
    try:
        curses.curs_set(0)
    except curses.error:
        pass
    stdscr.nodelay(True)
    init_colors()

    try:
        phase_boot(stdscr)
        phase_matrix(stdscr)
        phase_text_reveal(stdscr)
        phase_color_wave(stdscr)
        phase_finale(stdscr)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    curses.wrapper(main)
