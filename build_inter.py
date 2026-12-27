"""Copy the original I Love Vibe Tickets theme with Inter as its only text font. Never installs it."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLD_SANS = "Inter, ui-sans-serif, system-ui, sans-serif"
SANS = '"Inter Variable", ' + OLD_SANS
MONO = '"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace'
DISP = '"Space Grotesk", ' + OLD_SANS
CODE = f"code, pre, .chat-markdown-codeblock {{ font-family: {MONO}; }}"

# The chat thread, about 7% larger than the original. 1rem is 15px in T3 Code.
THREAD = """
[data-timeline-row-kind] { --text-sm: 0.9333rem; --text-xs: 0.8rem; }
[data-timeline-row-kind] .chat-markdown, [data-user-message-bubble] { font-size: 0.9333rem !important; }
.chat-markdown h1 { font-size: 1.4rem !important; }
.chat-markdown h2 { font-size: 1.2rem !important; }
.chat-markdown h3 { font-size: 1.0667rem !important; }
.chat-markdown :is(h4, h5, h6) { font-size: 0.9333rem !important; }
.chat-markdown :is(table, th, td) { font-size: 0.9333rem !important; }
.chat-markdown pre, .chat-markdown pre code { font-size: 0.9rem !important; line-height: 1.5 !important; }
.chat-markdown-codeblock-header, .chat-markdown-codeblock-header .truncate { font-size: 0.7667rem !important; }
.composer-tiptap, [data-chat-composer-form] .text-placeholder, .composer-tiptap ~ .text-placeholder { font-size: 0.9333rem !important; }
:root.dark .chat-markdown:not(.user-message-markdown, [data-user-message-bubble] *) { font-weight: 350; letter-spacing: 0.01em; }
:root.dark .chat-markdown pre { font-weight: 400; letter-spacing: normal; }
"""

# Sidebar cards: medium titles and roomier, even spacing, measured from the Paper design. Colours stay as they are.
CARDS = """[data-slot="sidebar"] { --sidebar-row-content-inset: 12px; }
li[data-thread-item] { padding-block: 2.5px !important; }
li[data-thread-item]:has(> * [data-testid="sidebar-row-card"], > [data-testid="sidebar-row-card"]) { margin-inline: -2.6px !important; }
[data-testid="sidebar-row-card"] > div { padding-block: 13px !important; }
[data-testid="sidebar-row-card"] > div > div:nth-child(1) { height: 16px !important; }
[data-testid="sidebar-row-card"] > div > div:nth-child(2) { margin-top: 5px !important; padding-top: 0 !important; min-height: 21px !important; }
[data-testid="sidebar-row-card"] > div > div:nth-child(3) { margin-top: 5px !important; padding-top: 0 !important; height: 16px !important; }
[data-testid="sidebar-row-card"] span[dir].text-start { font-weight: 500 !important; letter-spacing: -0.012em; line-height: 21px !important; }
[data-sidebar-row][aria-current]:not([aria-current="false"]) span[dir].text-start { font-weight: 600 !important; }
[data-testid="sidebar-row-card"] .tabular-nums, [data-testid="sidebar-row-card"] .font-medium:not([dir]) { font-size: 12px !important; line-height: 16px !important; }
"""

# Dark mode: the sidebar and the details panel sit just above the chat background (#222326).
PANEL = "#252629"
PANELS = f""":root.dark [data-thread-details-card] {{ background: {PANEL} !important; }}
"""

# Dark mode: reply text looks like the grey project names (#9c9993). It is a little lighter because its letters are thinner.
REPLY = """:root.dark .chat-markdown:not(.user-message-markdown, [data-user-message-bubble] *) { color: #a8a59f; }
"""

# Your own yellow messages are semi-bold, in light and dark. Bold words inside them go heavier so they still show.
MINE = """:root .chat-markdown.user-message-markdown { font-weight: 600; }
:root .chat-markdown.user-message-markdown :is(strong, b, h1, h2, h3, h4, h5, h6, th) { font-weight: 800; }
:root .chat-markdown.user-message-markdown pre { font-weight: 400; }
"""

# Dark mode: bold text is semi-bold and pure white. Text on yellow, links and status colours keep their colour.
BOLD = """:root.dark .chat-markdown :is(strong, b, h1, h2, h3, h4, h5, h6, th) { font-weight: 600; }
:root.dark .chat-markdown:not(.user-message-markdown, [data-user-message-bubble] *) th { color: #ffffff; }
:root.dark :is([data-slot="badge"], [data-slot="button"], [data-chat-header] [data-slot="workspace-breadcrumb-text"]) { font-weight: 600; }
:root.dark :is([data-slot="badge"], [data-slot="button"]):is([class~="text-foreground"], [class~="text-secondary-foreground"]) { color: #ffffff; }
:root.dark [data-chat-header] [data-slot="workspace-breadcrumb-text"] { color: #ffffff; }
:root.dark :is([data-slot="dialog-title"], [data-slot="alert-dialog-title"], [data-slot="sheet-title"], [data-slot="popover-title"], [data-slot="empty-title"]) { font-weight: 600; color: #ffffff; }
:root.dark :is([data-settings-page-scroll], [data-slot="dialog-popup"]) :is(h2, h3) { font-weight: 600; }
:root.dark :is([data-settings-page-scroll], [data-slot="dialog-popup"]) :is(h2, h3):not([class*="destructive"], [class*="warning"]) { color: #ffffff; }
:root.dark .font-semibold.text-foreground:not([data-user-message-bubble] *), :root.dark [data-slot="command-item"] .font-semibold { color: #ffffff; }
:root.dark [data-composer-command-drawer] [data-slot="command-item"] .font-sans.font-medium { font-weight: 600 !important; color: #ffffff !important; }
:root.dark [data-slot="tooltip-popup"]:has(> * > .max-w-80.flex-col, .max-w-80.flex-col) .max-w-80.flex-col > div:first-child { font-weight: 600 !important; color: #ffffff !important; }
:root.dark [data-sidebar-row][aria-current]:not([aria-current="false"]) span[dir].text-start { color: #ffffff !important; }
"""

# Dark mode: every dark grey background drops by the same amount, so the steps between them stay the same.
DARKER = {"#222326": "#16171a", "#252629": "#191a1d", "#292a2d": "#1d1e21", "#2a2c2f": "#1e2023", "#323336": "#26272a",
          "#35373b": "#292b2f", "#393b3f": "#2d2f33", "#141517": "#0b0c0d"}

def darken(theme):
    swap = lambda text: re.sub("|".join(DARKER), lambda m: DARKER[m[0]], text)
    dark = theme["variants"]["dark"]
    theme["variants"]["dark"] = {key: swap(value) for key, value in dark.items()}
    theme["css"] = "\n".join(swap(line) if ".dark" in line and ":not(.dark)" not in line else line for line in theme["css"].split("\n"))

def build(source):
    theme = json.loads(source)
    css = theme["css"]
    assert css.count(CODE) == 1
    css, fonts = re.subn(r'@font-face \{ font-family: "Space Grotesk";[^}]*\}\n', "", css)
    assert fonts == 1
    # Blocks of code keep a fixed-width font so columns and diffs line up. Everything else is Inter.
    css = css.replace(CODE, "@CODE@").replace(DISP, OLD_SANS).replace(OLD_SANS, SANS).replace(MONO, SANS)
    css = css.replace("@CODE@", f"code, .font-mono {{ font-family: {SANS}; }}\n[data-slot=\"command-footer\"], [data-slot=\"command-footer\"] * {{ font-family: {SANS} !important; }}\n.chat-markdown :not(pre) > code {{ font-size: 0.92em !important; }}\npre, pre code, .chat-markdown-codeblock {{ font-family: {MONO}; }}")
    # "Drop here" shows when a card slides by a whole card height. Taller cards slide further, so add 100px to 149px.
    at = lambda n: f'[style*="translate3d(0px, {n}"]'
    slide = lambda n: f'{at(n)}:not({at(f"{n}px")}):not({at(f"{n}.")})'
    assert slide(9) in css
    css = css.replace(slide(9), ", ".join(map(slide, (9, 10, 11, 12, 13, 14))))
    theme["name"], theme["css"] = "I Love Vibe Tickets Inter", css.rstrip() + THREAD + CARDS + BOLD + PANELS + REPLY + MINE
    theme["variants"]["dark"]["sidebar"] = PANEL
    darken(theme)
    return json.dumps(theme, indent=2)

if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist/ilovevibetickets.json"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "dist/ilovevibetickets-inter.json"
    out.write_text(build(src.read_text()))
    print(out, len(json.loads(out.read_text())["css"]))
