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

# Reply text: more room. Lines in paragraphs and lists are 28px apart (the original has 1.8, about 25px). Headings, tables and
# code keep their own line spacing. Paragraphs, list items and headings need clearly bigger gaps than a line gap to read as
# separate. A heading sits close to the text it introduces.
TEXT = ".chat-markdown:not(.user-message-markdown, [data-user-message-bubble] *)"
HEAD = ":is(h1, h2, h3, h4, h5, h6)"
BOXES = ":where(.chat-markdown-codeblock, .chat-markdown-table-container)"
RHYTHM = f"""{TEXT} {{ line-height: 2; }}
{TEXT} :is(p, ul, ol, blockquote), {TEXT} {BOXES}, {TEXT} > pre {{ margin: 1.25rem 0; }}
{TEXT} li + li {{ margin-top: 0.7rem; }}
{TEXT} li > :is(p, ul, ol), {TEXT} li > {BOXES} {{ margin: 0.6rem 0; }}
{TEXT} {HEAD} {{ margin: 2rem 0 0.75rem; }}
{TEXT} {HEAD} + * {{ margin-top: 0.75rem; }}
{TEXT} hr {{ margin: 2rem 0; }}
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

# The right panel, where subagent threads and side chats open. Dark mode: it takes the same step above the chat as the sidebar,
# so it needs no dividing line. Its header shows the sidebar's yellow for work in progress, and its title is as heavy as the
# chat header's. A side thread's header is the first of two children; a workflow's thread has no header and is left alone.
SIDE_HEAD = '[data-side-chat-pane][data-testid="side-thread-pane"] > :first-child:not(:only-child)'
SIDE = f""":root.dark [data-workspace-area="panel"] {{ --background: {PANEL}; background-color: {PANEL} !important; border-color: transparent !important; }}
:root.dark [data-workspace-area="panel"] [data-chat-composer-main-surface]:focus-within {{ box-shadow: 0 0 0 4px {PANEL}, 0 0 0 6px #f4ff3d !important; }}
:root.dark {SIDE_HEAD} {{ --info: #f4ff3d !important; --info-foreground: #f4ff3d !important; }}
{SIDE_HEAD} h2 {{ font-weight: 700 !important; letter-spacing: -0.01em; }}
:root.dark {SIDE_HEAD} h2 {{ font-weight: 600 !important; color: #ffffff !important; }}
"""

# Dark mode: scrollbars are faint until you point at them. T3 Code's own are the brightest grey on the screen.
SCROLL = """:root.dark { --app-scrollbar-thumb: rgb(230 228 222 / 14%) !important; --app-scrollbar-thumb-hover: rgb(230 228 222 / 32%) !important; }
"""

# Dark mode: reply text looks like the grey project names (#9c9993). It is a little lighter because its letters are thinner.
REPLY = """:root.dark .chat-markdown:not(.user-message-markdown, [data-user-message-bubble] *) { color: #a8a59f; }
"""

# Your own yellow messages are semi-bold, in light and dark. Bold words inside them go heavier so they still show.
MINE = """:root .chat-markdown.user-message-markdown { font-weight: 600; }
:root .chat-markdown.user-message-markdown :is(strong, b, h1, h2, h3, h4, h5, h6, th) { font-weight: 800; }
:root .chat-markdown.user-message-markdown pre { font-weight: 400; }
"""

# Pictures. In a reply they go wider than the text, up to 1040px, centred on it, and shrink to fit the room there is.
# Nothing is ever cropped or enlarged. The room leaves space for the details panel while it is open, except in the right
# panel, which that panel does not cover. A picture that cannot be shown takes an ordinary tile, not the missing picture's shape.
# Pictures the agent opens while working get the same size. Two or more sit side by side.
# Pictures you send sit above your message, whole, up to the width of the text.
REPLY_IMG = '.chat-markdown:not(.user-message-markdown) > p > :is(img, span[class~="aspect-video"])'
VIEW = '[data-timeline-row-kind] [data-image-gallery].flex'
SENT = '[data-timeline-row-kind] .grid:has(> div > button[class~="cursor-zoom-in"] > img)'
IMAGES = f"""@property --ilvt-text {{ syntax: "<length>"; inherits: true; initial-value: 0px; }}
@property --ilvt-room {{ syntax: "<length>"; inherits: true; initial-value: 0px; }}
.messages-timeline-row-frame:has({REPLY_IMG}, {VIEW}) {{ container-type: inline-size; --ilvt-side: 24px; }}
:root:has([data-thread-details-card]) .messages-timeline-row-frame:not([data-workspace-area="panel"] *):has({REPLY_IMG}, {VIEW}) {{ --ilvt-side: 245px; }}
.messages-timeline-row-frame > .chat-content-lane:has({REPLY_IMG}, {VIEW}) {{ overflow-x: visible; --ilvt-text: calc(min(100cqw, var(--chat-content-max-width)) - 0.5rem); --ilvt-room: calc(100cqw - 2 * var(--ilvt-side)); }}
:root[data-chat-width="full"] .messages-timeline-row-frame > .chat-content-lane:has({REPLY_IMG}, {VIEW}) {{ --ilvt-text: calc(100cqw - 0.5rem); }}
{REPLY_IMG}, {VIEW} > :only-child {{ max-width: max(var(--ilvt-text), min(1040px, var(--ilvt-room))) !important; max-height: 80vh; border-radius: 14px; translate: min(0px, calc((var(--ilvt-text) - 100%) / 2)); }}
.chat-markdown:not(.user-message-markdown) li > img, .chat-markdown:not(.user-message-markdown) li > p > img {{ max-width: 100% !important; max-height: 80vh; }}
{VIEW} {{ padding-inline: 0.25rem; }}
{VIEW} > * {{ flex: none; max-height: 80vh; border-radius: 14px; }}
{VIEW}:has(> :nth-child(2)) {{ justify-content: center; width: max(var(--ilvt-text), min(1040px, var(--ilvt-room))); translate: calc((var(--ilvt-text) - 100%) / 2); }}
{VIEW} > :not(:only-child) {{ max-width: calc(50% - 4px) !important; max-height: 60vh; }}
{VIEW} > span[role="alert"] {{ width: 320px !important; aspect-ratio: 16 / 10 !important; }}
{VIEW} > img, .chat-markdown:not(.user-message-markdown) :is(p, li) > img[style*="aspect-ratio"] {{ width: auto !important; }}
[data-timeline-row-kind] .justify-end:has(> .grid > div > button[class~="cursor-zoom-in"] > img) {{ width: 100%; max-width: 100% !important; margin-bottom: 6px; }}
[data-user-message-bubble]:has(> div > div > .grid:only-child > div > button[class~="cursor-zoom-in"] > img):not([class~="bg-message"]) {{ max-width: 100%; }}
{SENT} {{ display: flex !important; flex-wrap: wrap; justify-content: flex-end; align-items: flex-end; gap: 10px !important; width: 100% !important; max-width: 100% !important; overflow: visible !important; background: transparent !important; border-radius: 0 !important; }}
{SENT}::after {{ display: none; }}
{SENT} > div {{ flex: none; aspect-ratio: auto !important; max-width: 100%; border-radius: 12px !important; overflow: hidden; }}
{SENT} > div:not(:only-child) {{ max-width: calc(50% - 5px); }}
{SENT} > div > button {{ width: auto !important; height: auto !important; }}
{SENT} > div > button > img {{ width: auto !important; height: auto !important; min-width: 0 !important; min-height: 0 !important; max-width: 100% !important; max-height: min(500px, 65vh) !important; aspect-ratio: auto !important; object-fit: contain !important; outline: 1px solid rgb(128 128 128 / 20%); outline-offset: -1px; border-radius: 12px; }}
{SENT} > div:not(:only-child) > button > img {{ max-height: min(460px, 60vh) !important; }}
:root:not([data-html-preview-width="wide"], [data-html-preview-width="full"]) {{ --html-preview-max-width: calc(1040px + 0.5rem); }}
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

# Light mode: panels and boxes get a thin grey line in place of the thick black one. Filled yellow and coral shapes get no line.
# Checkboxes, switches and keyboard focus rings stay dark so they are easy to see.
LINE = "1px solid #e1e1e1"
FILLED = ("[data-user-message-bubble]", '"bg-primary"', '"bg-destructive"', '"Stop generation"', 'button[type="submit"]')

def soften(css):
    thick, lines = "border: 2px solid #0a0a0a", []
    for line in css.split("\n"):
        if ":not(.dark)" in line and thick in line and '[data-slot="checkbox"]' not in line:
            line = line.replace(thick, "border: 2px solid transparent" if any(key in line for key in FILLED) else f"border: {LINE}")
        lines.append(line)
    css = "\n".join(lines)
    for old, new in (
        ("box-shadow: 0 0 0 2px #0a0a0a, 0 12px 32px", "box-shadow: 0 0 0 1px #e1e1e1, 0 12px 32px"),
        ("border: 2px dashed #0a0a0a;", "border: 1px dashed #b5b5b5;"),
        ("box-shadow: 0 0 0 4px #ffffff, 0 0 0 6px #0a0a0a !important;", "border-radius: 10px; box-shadow: 0 0 0 1px #8a8a8a !important;"),
        ("background: #f4ff3d !important; border-color: #0a0a0a !important;", "background: #f4ff3d !important; border-color: transparent !important;"),
    ):
        assert css.count(old) == 1, old
        css = css.replace(old, new)
    return css + ":root:not(.dark) button[data-scroll-to-end] { border-color: transparent !important; }\n"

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
    theme["name"], theme["css"] = "I Love Vibe Tickets Design", css.rstrip() + THREAD + RHYTHM + CARDS + BOLD + PANELS + SIDE + SCROLL + REPLY + MINE + IMAGES
    theme["variants"]["dark"]["sidebar"] = PANEL
    darken(theme)
    theme["css"] = soften(theme["css"])
    theme["colors"].update(toolbarBorder="#e1e1e1", sidebarBorder="#e1e1e1")
    return json.dumps(theme, indent=2)

if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist/ilovevibetickets.json"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "dist/ilovevibetickets-inter.json"
    out.write_text(build(src.read_text()))
    print(out, len(json.loads(out.read_text())["css"]))
