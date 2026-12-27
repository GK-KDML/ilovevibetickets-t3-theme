import json, base64, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist" / "ilovevibetickets.json"
T = Path.home() / ".t3" / "userdata" / "themes" / "ilovevibetickets.json"
d = json.load(open(ROOT / "theme-v2-backup.json"))
b64 = lambda p: base64.b64encode((ROOT / p).read_bytes()).decode()
MONO='"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace'
DISP='"Space Grotesk", Inter, ui-sans-serif, system-ui, sans-serif'
INK='#0a0a0a'
L=':root:not(.dark)'
ACTIVE='[data-sidebar-row][aria-current]:not([aria-current="false"])'
SELECTED = '[data-sidebar-row][class~="bg-sidebar-row-selected"]'
AM='.chat-markdown:not(.user-message-markdown, [data-user-message-bubble] *)'
ONINK='''--background: #0a0a0a; --sidebar: #0a0a0a; --card: #0a0a0a; --popover: #0a0a0a; --muted: #333333; --foreground: #ffffff; --contrast-foreground: #ffffff; --card-foreground: #ffffff; --popover-foreground: #ffffff; --sidebar-foreground: #ffffff; --contrast-sidebar-foreground: #ffffff; --muted-foreground: rgb(255 255 255 / 72%); --contrast-muted-foreground: rgb(255 255 255 / 72%); --sidebar-muted-foreground: rgb(255 255 255 / 72%); --contrast-sidebar-muted-foreground: rgb(255 255 255 / 72%); --secondary-label: rgb(255 255 255 / 72%); --contrast-secondary-label: rgb(255 255 255 / 72%); --icon-muted: rgb(255 255 255 / 72%); --border: rgb(255 255 255 / 30%); --contrast-border: rgb(255 255 255 / 30%); --info: #86a7ff; --info-foreground: #86a7ff; --update-foreground: #86a7ff; --warning-foreground: #e3a83c; --error-foreground: #ff8088;'''
css=f'''@font-face {{ font-family: "Space Grotesk"; src: url(data:font/woff2;base64,{b64("fonts-sub2/space-grotesk-v22-latin-wght.woff2")}) format("woff2"); font-weight: 300 700; font-style: normal; }}
@font-face {{ font-family: "JetBrains Mono"; src: url(data:font/woff2;base64,{b64("fonts-sub2/jetbrains-mono-v24-latin-wght.woff2")}) format("woff2"); font-weight: 100 800; font-style: normal; }}
/* Type */
body, [data-slot="sidebar"], .chat-markdown, .composer-tiptap {{ font-family: Inter, ui-sans-serif, system-ui, sans-serif; -webkit-font-smoothing: antialiased; }}
.chat-markdown h1, .chat-markdown h2, .chat-markdown h3, .chat-markdown h4 {{ font-family: {DISP}; font-weight: 700; letter-spacing: -0.03em; }}
[data-chat-header] [data-slot="workspace-breadcrumb-text"] {{ font-family: {DISP}; font-weight: 700; letter-spacing: -0.01em; }}
code, pre, .chat-markdown-codeblock {{ font-family: {MONO}; }}
.chat-markdown a {{ color: #ff4d57 !important; text-decoration: underline; text-underline-offset: 3px; }}
.chat-markdown a:hover {{ color: #ff737b !important; }}
/* Assistant reading rhythm: airy prose, crisp code, headings and tables */
{AM} {{ line-height: 1.8; }}
{AM} :is(p, ul, ol, blockquote) {{ margin: 0.9rem 0; }}
{AM} li + li {{ margin-top: 0.45rem; }}
{AM} li > :is(p, ul, ol) {{ margin: 0.45rem 0; }}
{AM} > :first-child {{ margin-top: 0; }}
{AM} > :last-child {{ margin-bottom: 0; }}
{AM} :is(h1, h2, h3, h4, h5, h6) {{ line-height: 1.3; }}
{AM} table, {AM} > pre {{ line-height: 1.625; }}
/* Dark bold text and headings are pure white so they stand out from the prose */
.dark {AM} :is(strong, b, h1, h2, h3, h4, h5, h6):not(a *) {{ color: #ffffff; }}
[data-slot="sidebar"] {{ --primary: #ff4d57; --color-primary: #ff4d57; }}
.dark [data-slot="sidebar"], .dark [data-slot="sidebar"] [data-sidebar-row] {{ --info: #f4ff3d !important; --info-foreground: #f4ff3d !important; }}
html:root, html:root.dark {{ --color-violet-300: #ff4d57 !important; --color-violet-400: #ff4d57 !important; --color-violet-500: #ff4d57 !important; --color-violet-600: #ff4d57 !important; --color-violet-700: #ff4d57 !important; --color-purple-300: #ff4d57 !important; --color-purple-400: #ff4d57 !important; --color-purple-500: #ff4d57 !important; --color-purple-600: #ff4d57 !important; --color-purple-700: #ff4d57 !important; --color-indigo-300: #ff4d57 !important; --color-indigo-400: #ff4d57 !important; --color-indigo-500: #ff4d57 !important; --color-indigo-600: #ff4d57 !important; --color-indigo-700: #ff4d57 !important; }}
button[data-scroll-to-end] {{ background: #f4ff3d !important; color: {INK} !important; border: 2px solid {INK} !important; border-radius: 999px !important; height: auto !important; min-height: 0 !important; padding: 6px 14px 6px 10px !important; gap: 6px !important; font-family: {MONO} !important; font-size: 12px !important; line-height: 16px !important; font-weight: 700 !important; letter-spacing: 0 !important; box-shadow: 0 6px 16px rgb(10 10 10 / 14%) !important; backdrop-filter: none !important; -webkit-backdrop-filter: none !important; }}
button[data-scroll-to-end]::before, button[data-scroll-to-end]::after {{ display: none !important; }}
button[data-scroll-to-end]:hover {{ background: #e7f22f !important; }}
button[data-scroll-to-end] svg {{ color: {INK} !important; width: 14px !important; height: 14px !important; }}
button[data-scroll-to-end] .text-muted-foreground {{ color: rgb(10 10 10 / 60%) !important; font-weight: 400 !important; }}
:is([data-slot="sidebar"], [data-slot="tooltip-popup"], [data-model-picker-content], [data-chat-composer-form]) :is(svg, img):is(.opacity-50, .opacity-60, .opacity-70, .opacity-80, .opacity-90), :is([data-slot="sidebar"], [data-slot="tooltip-popup"], [data-model-picker-content], [data-chat-composer-form]) :is(svg, img) :is(.opacity-50, .opacity-60, .opacity-70, .opacity-80, .opacity-90), :is([data-slot="sidebar"], [data-slot="tooltip-popup"], [data-model-picker-content], [data-chat-composer-form]) :is(.opacity-60, .opacity-70, .opacity-80):has(> svg:only-child, > img:only-child) {{ opacity: 1 !important; filter: none !important; }}
@keyframes ilvt-lift {{ from {{ scale: 1; }} }}
li[data-thread-item][class~="z-20"] {{ content-visibility: visible !important; contain: none !important; overflow: visible !important; }}
li[data-thread-item][class~="z-20"] [data-sidebar-row] {{ rotate: 3deg; scale: 1.03; cursor: grabbing; transition: rotate 160ms cubic-bezier(0.2, 0.8, 0.2, 1) !important; animation: ilvt-lift 120ms cubic-bezier(0.2, 0.8, 0.2, 1); }}
[data-slot="sidebar"]:has(li[data-thread-item][class~="z-20"]) [data-slot="sidebar-inner"] {{ position: relative; }}
[data-slot="sidebar"]:has(li[data-thread-item][class~="z-20"]) [data-slot="sidebar-inner"]::after {{ content: ""; position: absolute; top: 0; bottom: 0; left: 34%; right: 0; z-index: 60; pointer-events: auto; cursor: grabbing; }}
[data-slot="sidebar"]:has(li[data-thread-item][class~="z-20"]) [data-slot="sidebar-container"]::after {{ content: ""; position: absolute; top: 0; bottom: 0; left: 66%; right: 0; z-index: 61; pointer-events: auto; cursor: grabbing; }}
[data-slot="sidebar-container"]:has([data-slot="sidebar-inner"]:hover) li[data-thread-item][class~="z-20"] [data-sidebar-row] {{ rotate: 0deg; }}
[data-slot="sidebar-container"] [data-slot="sidebar-inner"][data-sidebar]:has(> :hover) li[data-thread-item][class~="z-20"] [data-sidebar-row] {{ rotate: -3deg; }}
.sidebar-drag-boundary-label > span:first-child {{ font-family: {MONO} !important; text-transform: uppercase; letter-spacing: 0.08em; font-size: 12px !important; font-weight: 400 !important; }}
{L} li[data-thread-item][class~="z-20"] [data-sidebar-row] {{ box-shadow: 0 0 0 2px {INK}, 0 12px 32px rgb(10 10 10 / 12%) !important; }}
{L} li[data-thread-item][class~="z-20"] [data-sidebar-row]:not([aria-current]), {L} li[data-thread-item][class~="z-20"] [data-sidebar-row][aria-current="false"] {{ background: #ffffff !important; }}
.dark li[data-thread-item][class~="z-20"] [data-sidebar-row] {{ box-shadow: 0 12px 32px rgb(0 0 0 / 36%) !important; }}
[data-slot="sidebar"]:has(li[data-thread-item][class~="z-20"]) li[data-thread-item] {{ position: relative; content-visibility: visible !important; contain: none !important; overflow: visible !important; }}
[data-slot="sidebar"]:has(li[data-thread-item][class~="z-20"]) li[data-thread-item]:not([class~="z-20"])::before {{ content: "DROP HERE"; display: none; position: absolute; left: 0; right: 0; align-items: center; justify-content: center; border: 2px dashed {INK}; border-radius: 10px; font-family: {MONO}; font-size: 11px; letter-spacing: 0.08em; color: #666666; pointer-events: none; }}
.dark [data-slot="sidebar"]:has(li[data-thread-item][class~="z-20"]) li[data-thread-item]:not([class~="z-20"])::before {{ border-color: rgb(230 228 222 / 40%); color: #9c9993; }}
:not([data-testid$="divider"]):not([data-testid$="header"]):not([data-testid$="placeholder"]):not(li[data-thread-item]:not([class~="z-20"]):is([style*="translate3d(0px, 7"]:not([style*="translate3d(0px, 7px"]):not([style*="translate3d(0px, 7."]), [style*="translate3d(0px, 8"]:not([style*="translate3d(0px, 8px"]):not([style*="translate3d(0px, 8."]), [style*="translate3d(0px, 9"]:not([style*="translate3d(0px, 9px"]):not([style*="translate3d(0px, 9."]))) + li[data-thread-item]:not([class~="z-20"]):is([style*="translate3d(0px, 7"]:not([style*="translate3d(0px, 7px"]):not([style*="translate3d(0px, 7."]), [style*="translate3d(0px, 8"]:not([style*="translate3d(0px, 8px"]):not([style*="translate3d(0px, 8."]), [style*="translate3d(0px, 9"]:not([style*="translate3d(0px, 9px"]):not([style*="translate3d(0px, 9."]))::before, li[data-thread-item]:not([class~="z-20"]):is([style*="translate3d(0px, 7"]:not([style*="translate3d(0px, 7px"]):not([style*="translate3d(0px, 7."]), [style*="translate3d(0px, 8"]:not([style*="translate3d(0px, 8px"]):not([style*="translate3d(0px, 8."]), [style*="translate3d(0px, 9"]:not([style*="translate3d(0px, 9px"]):not([style*="translate3d(0px, 9."])):first-child::before {{ display: flex; top: calc(-100% + 8px); bottom: calc(100% + 8px); }}
li[data-thread-item]:not([class~="z-20"])[style*="translate3d(0px, -"]:not(:has(+ li[data-thread-item]:not([class~="z-20"])[style*="translate3d(0px, -"]))::before {{ display: flex; top: calc(100% + 8px); bottom: calc(-100% + 8px); }}
@media (prefers-reduced-motion: reduce) {{ li[data-thread-item][class~="z-20"] [data-sidebar-row] {{ rotate: none; scale: none; animation: none; }} }}
/* Mono uppercase labels, mono numbers */
[data-surface-subheader], [data-sidebar-row^="shelf:"] {{ font-family: {MONO} !important; text-transform: uppercase !important; letter-spacing: 0.08em !important; font-size: 12px !important; font-weight: 400 !important; }}
[data-sidebar-row] .tabular-nums, [data-thread-details-card] .tabular-nums {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0; }}
[data-sidebar-row^="shelf:"] .tabular-nums {{ border: 1.5px solid currentColor; border-radius: 999px; padding: 0 7px; line-height: 16px; }}
/* Sidebar as an outlined card */
.dark [data-slot="sidebar-container"] {{ background: #222326 !important; }}
.dark [data-slot="sidebar-inner"] {{ background-image: none !important; }}
[data-slot="sidebar-container"] {{ border: 0 !important; padding: 8px 0 8px 8px !important; box-sizing: border-box !important; }}
[data-slot="sidebar-inner"] {{ box-sizing: border-box; border-radius: 10px !important; overflow: hidden; }}
{L} [data-slot="sidebar-inner"] {{ border: 2px solid {INK} !important; }}
[data-slot="sidebar-inner"] > :first-child {{ margin-top: -8px; }}
html:root [data-slot="sidebar"] [data-slot="input"] {{ font-family: inherit !important; }}
[data-slot="sidebar-footer"] {{ border-top: 1px solid rgb(10 10 10 / 20%); padding-top: 8px !important; }}
.dark [data-slot="sidebar-footer"] {{ border-top-color: rgb(230 228 222 / 10%); }}
/* Rows: selected is ink-filled */
[data-thread-item], [data-sidebar-row] {{ border-radius: 10px !important; }}
{L} {ACTIVE} {{ background: {INK} !important; color: #ffffff !important; box-shadow: none !important; outline: 0 !important; }}
.dark {ACTIVE} {{ background: #393b3f !important; color: #f0eee9 !important; }}
/* Panels and cards */
[data-slot="composer-shell"]:has([data-chat-composer-main-surface])::before, [data-slot="composer-host"]:has([data-chat-composer-main-surface])::before, [data-slot="composer-host"]:has([data-chat-composer-main-surface])::after {{ display: none !important; }}
[data-slot="composer-host"]:has([data-chat-composer-main-surface]) {{ background: transparent !important; border: 0 !important; box-shadow: none !important; outline: none !important; overflow: visible !important; }}
.composer-tiptap {{ font-family: {MONO} !important; font-size: 13px; }}
[data-chat-composer-form] .text-placeholder, .composer-tiptap ~ .text-placeholder {{ font-family: {MONO} !important; font-size: 13px !important; }}
[data-chat-composer-main-surface] {{ position: relative !important; isolation: isolate !important; overflow: visible !important; border-radius: 10px !important; padding: 0 !important; background: transparent !important; backdrop-filter: none !important; -webkit-backdrop-filter: none !important; border: 0 !important; box-shadow: none !important; outline: none !important; transition: box-shadow 120ms ease; }}
[data-chat-composer-main-surface]::after {{ display: none !important; }}
{L} [data-chat-composer-main-surface]:focus-within {{ box-shadow: 0 0 0 4px #ffffff, 0 0 0 6px {INK} !important; }}
.dark [data-chat-composer-main-surface]:focus-within {{ box-shadow: 0 0 0 4px #222326, 0 0 0 6px #f4ff3d !important; }}
[data-chat-composer-form] :focus-visible {{ outline: none; }}
[data-chat-composer-main-surface] > * {{ position: relative; z-index: 2; }}
[data-chat-composer-surface="true"] {{ background-color: var(--ilvt-composer-bg) !important; border-radius: 10px !important; }}
{L} [data-chat-composer-surface="true"] {{ border: 2px solid {INK} !important; }}
.dark [data-chat-composer-surface="true"] {{ border: 1px solid var(--chat-composer-outline) !important; }}
:root {{ --ilvt-composer-bg: #ffffff; }}
.dark {{ --ilvt-composer-bg: #292a2d; }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker])::before {{ content: "" !important; display: block !important; position: absolute !important; inset: auto !important; top: -40px !important; right: -40px !important; width: 80px !important; height: 80px !important; border-radius: 0 !important; background: var(--ilvt-model-icon, none) center / contain no-repeat !important; z-index: 1 !important; pointer-events: none !important; border: 0 !important; box-shadow: none !important; background-color: transparent !important; backdrop-filter: none !important; -webkit-backdrop-filter: none !important; }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker][aria-label*="Claude" i], button[data-chat-provider-model-picker][aria-label*="Fable" i], button[data-chat-provider-model-picker][aria-label*="Opus" i], button[data-chat-provider-model-picker][aria-label*="Sonnet" i], button[data-chat-provider-model-picker][aria-label*="Haiku" i]) {{ --ilvt-model-icon: url(data:image/webp;base64,{b64("icon/claude.webp")}); }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker][aria-label*="GPT" i], button[data-chat-provider-model-picker][aria-label*=" Sol" i], button[data-chat-provider-model-picker][aria-label*=" Astra" i], button[data-chat-provider-model-picker][aria-label*=" Terra" i], button[data-chat-provider-model-picker][aria-label*=" Luna" i], button[data-chat-provider-model-picker][aria-label*="Codex" i]) {{ --ilvt-model-icon: url(data:image/webp;base64,{b64("icon/gpt.webp")}); }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker][aria-label*="Gemini" i], button[data-chat-provider-model-picker][aria-label*="Neon" i], button[data-chat-provider-model-picker][aria-label*="Carbon" i], button[data-chat-provider-model-picker][aria-label*="Argon" i], button[data-chat-provider-model-picker][aria-label*="Hydrogen" i], button[data-chat-provider-model-picker][aria-label*="Orchestrator" i]) {{ --ilvt-model-icon: url(data:image/webp;base64,{b64("icon/gemini.webp")}); }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker][aria-label*="Grok" i]) {{ --ilvt-model-icon: url(data:image/webp;base64,{b64("icon/grok.webp")}); }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker][aria-label*="GLM" i]) {{ --ilvt-model-icon: url(data:image/webp;base64,{b64("icon/zai.webp")}); }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker][aria-label*="Qwen" i]) {{ --ilvt-model-icon: url(data:image/webp;base64,{b64("icon/qwen.webp")}); }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker][aria-label*="Auto Model" i], button[data-chat-provider-model-picker][aria-label*="Droid" i]) {{ --ilvt-model-icon: url(data:image/webp;base64,{b64("icon/factory.webp")}); }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker] image[href*="CbhsVXXmWvucqst7AmpQwDmoDUgQpTtGmc"]) {{ --ilvt-model-icon: url(data:image/webp;base64,{b64("icon/antigravity.webp")}); }}
@keyframes ilvt-glitch {{
  0% {{ transform: none; filter: drop-shadow(-2px 0 0 #00d8ff) drop-shadow(2px -0.5px 0 #ff1f4b); }}
  2.4% {{ transform: translate(1px, 0); filter: drop-shadow(-5px 0 0 #00d8ff) drop-shadow(5px -1px 0 #ff1f4b) brightness(1.45) sepia(1) saturate(10) hue-rotate(12deg); }}
  4.7% {{ transform: none; filter: drop-shadow(-1px 0 0 #00d8ff) drop-shadow(1px 0 0 #ff1f4b); }}
  7.1% {{ transform: translate(-2px, 1px); filter: drop-shadow(-6px 0 0 #00d8ff) drop-shadow(6px -1.5px 0 #ff1f4b); }}
  9.5% {{ transform: translate(1px, -1px); filter: drop-shadow(-3px 0 0 #00d8ff) drop-shadow(3px -1px 0 #ff1f4b) brightness(1.45) sepia(1) saturate(10) hue-rotate(12deg); }}
  11.9% {{ transform: none; filter: none; }}
  14.3% {{ transform: translate(2px, 0); filter: drop-shadow(-8px 0 0 #00d8ff) drop-shadow(8px -2px 0 #ff1f4b); }}
  16.7% {{ transform: translate(-1px, 1px); filter: drop-shadow(-4px 0 0 #00d8ff) drop-shadow(4px -1px 0 #ff1f4b); }}
  19.1% {{ transform: translate(-1px, 0); filter: drop-shadow(-2px 0 0 #f4ff3d) drop-shadow(2px 0 0 #00d8ff) brightness(1.45) sepia(1) saturate(10) hue-rotate(12deg); }}
  21.4% {{ transform: translate(1px, 0); filter: drop-shadow(-6px 0 0 #00d8ff) drop-shadow(6px -1.5px 0 #ff1f4b); }}
  23.8% {{ transform: none; filter: drop-shadow(-3px 0 0 #00d8ff) drop-shadow(3px -1px 0 #ff1f4b); }}
  26.2% {{ transform: none; filter: drop-shadow(-1px 0 0 #00d8ff) drop-shadow(1px 0 0 #ff1f4b); }}
  28.6% {{ transform: translate(-1px, 0); filter: drop-shadow(-2px 0 0 #00d8ff) drop-shadow(2px 0 0 #ff1f4b); }}
  30.9%, 100% {{ transform: none; filter: none; }}
}}
@keyframes ilvt-glitch-slice {{
  0%, 4.7%, 11.9%, 26.2%, 30.9%, 100% {{ opacity: 0; }}
  2.4% {{ opacity: 1; clip-path: inset(14% -20px 64% -20px); transform: translateX(10px); filter: drop-shadow(-3px 0 0 #00d8ff) drop-shadow(3px 0 0 #ff1f4b); }}
  7.1% {{ opacity: 1; clip-path: inset(38% -20px 42% -20px); transform: translateX(-11px); filter: drop-shadow(-4px 0 0 #00d8ff) drop-shadow(4px 0 0 #ff1f4b); }}
  9.5% {{ opacity: 1; clip-path: inset(22% -20px 58% -20px); transform: translateX(8px); filter: drop-shadow(-3px 0 0 #f4ff3d) drop-shadow(3px 0 0 #00d8ff); }}
  14.3% {{ opacity: 1; clip-path: inset(28% -20px 48% -20px); transform: translateX(12px); filter: drop-shadow(-5px 0 0 #00d8ff) drop-shadow(5px -1px 0 #ff1f4b); }}
  16.7% {{ opacity: 1; clip-path: inset(10% -20px 72% -20px); transform: translateX(-9px); filter: drop-shadow(-3px 0 0 #00d8ff) drop-shadow(3px 0 0 #ff1f4b); }}
  19.1% {{ opacity: 1; clip-path: inset(46% -20px 38% -20px); transform: translateX(7px); filter: drop-shadow(-2px 0 0 #f4ff3d); }}
  21.4% {{ opacity: 1; clip-path: inset(18% -20px 60% -20px); transform: translateX(-12px); filter: drop-shadow(-4px 0 0 #00d8ff) drop-shadow(4px 0 0 #ff1f4b); }}
  23.8% {{ opacity: 1; clip-path: inset(34% -20px 50% -20px); transform: translateX(8px); filter: drop-shadow(-2px 0 0 #00d8ff) drop-shadow(2px 0 0 #ff1f4b); }}
  28.6% {{ opacity: 1; clip-path: inset(24% -20px 62% -20px); transform: translateX(-6px); filter: drop-shadow(-2px 0 0 #00d8ff); }}
}}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker]):has(button[class*="bg-destructive"])::before {{ animation: ilvt-glitch 2.1s steps(1, end) infinite; }}
[data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker]):has(button[class*="bg-destructive"])::after {{ content: "" !important; display: block !important; position: absolute !important; inset: auto !important; top: -40px !important; right: -40px !important; width: 80px !important; height: 80px !important; border-radius: 0 !important; background: var(--ilvt-model-icon, none) center / contain no-repeat !important; z-index: 1 !important; pointer-events: none !important; border: 0 !important; box-shadow: none !important; background-color: transparent !important; backdrop-filter: none !important; -webkit-backdrop-filter: none !important; animation: ilvt-glitch-slice 2.1s steps(1, end) infinite; }}
@media (prefers-reduced-motion: reduce) {{ [data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker]):has(button[class*="bg-destructive"])::before {{ animation: none !important; filter: drop-shadow(-3px 0 0 #00d8ff) drop-shadow(3px 0 0 #ff1f4b) !important; }} [data-chat-composer-main-surface]:has(button[data-chat-provider-model-picker]):has(button[class*="bg-destructive"])::after {{ animation: none !important; opacity: 0 !important; }} }}
[data-composer-command-drawer] {{ background: #ffffff !important; }}
.dark [data-composer-command-drawer] {{ background: #222326 !important; }}
[data-composer-command-drawer] [data-slot="command-list"]:not(:empty) {{ padding: 8px !important; }}
[data-composer-command-drawer] [data-slot="command-item"] {{ border-radius: 5px !important; min-height: 36px !important; padding-block: 8px !important; padding-inline: 12px !important; gap: 12px !important; font-size: 14px !important; line-height: 20px !important; }}
[data-composer-command-drawer] [data-slot="command-item"] {{ font-family: Inter, ui-sans-serif, system-ui, sans-serif !important; }}
[data-composer-command-drawer] [data-slot="command-item"] .font-sans.font-medium {{ font-family: {MONO} !important; font-weight: 700 !important; font-size: 13px !important; }}
[data-composer-command-drawer] [data-slot="command-item"] .text-secondary-label.flex-1 {{ font-family: Inter, ui-sans-serif, system-ui, sans-serif !important; font-weight: 400 !important; font-size: 13px !important; }}
[data-composer-command-drawer] [data-slot="command-item"] .text-muted-foreground, [data-composer-command-drawer] [data-slot="command-item"] .text-secondary-label {{ font-size: 13px !important; }}
{L} [data-composer-command-drawer] [data-slot="command-item"]:is([data-highlighted], [data-selected], [aria-selected="true"]) {{ background: #f4ff3d !important; color: {INK} !important; }}
{L} [data-composer-command-drawer] [data-slot="command-item"]:is([data-highlighted], [data-selected], [aria-selected="true"]) * {{ color: {INK} !important; }}
{L} [data-composer-command-drawer] [data-slot="command-group-label"] {{ color: #666666 !important; }}
[data-thread-details-card] {{ border-radius: 10px !important; }}
{L} [data-thread-details-card] {{ border: 2px solid {INK} !important; box-shadow: none !important; }}
.dark [data-thread-details-card] {{ border: 0 !important; }}
[data-user-message-bubble] {{ border-radius: 10px !important; }}
[data-user-message-bubble] {{ background: #f4ff3d !important; color: {INK} !important; }}
[data-user-message-bubble], [data-user-message-bubble] :not(svg, svg *) {{ font-family: {MONO} !important; }}
[data-user-message-bubble] {{ font-size: 13px !important; }}
{L} [data-user-message-bubble] {{ border: 2px solid {INK} !important; }}
.chat-markdown-codeblock {{ border-radius: 10px !important; }}
{L} .chat-markdown-codeblock {{ border: 2px solid {INK} !important; }}
[data-slot="dialog-popup"], [data-slot="alert-dialog-popup"], [data-slot="command-dialog-popup"], [data-slot="popover-popup"], [data-slot="menu-popup"], [data-slot="select-popup"], [data-slot="combobox-popup"], [data-slot="autocomplete-popup"], [data-slot="toast-popup"], [data-slot="preview-card-popup"] {{ border-radius: 10px !important; }}
[data-slot="sheet-popup"] {{ border-radius: 16px !important; }}
{L} [data-slot="dialog-popup"], {L} [data-slot="alert-dialog-popup"], {L} [data-slot="command-dialog-popup"], {L} [data-slot="toast-popup"] {{ border: 2px solid {INK} !important; box-shadow: none !important; background-color: #fff !important; }}
{L} [data-slot="popover-popup"], {L} [data-slot="menu-popup"], {L} [data-slot="select-popup"], {L} [data-slot="combobox-popup"], {L} [data-slot="autocomplete-popup"], {L} [data-slot="preview-card-popup"] {{ border: 2px solid {INK} !important; box-shadow: 0 12px 32px rgb(10 10 10 / 12%) !important; background-color: #fff !important; }}
html:root [data-slot="command-dialog-popup"][data-slot] :is([data-slot="input-group"], [data-slot="input-control"])[data-slot] {{ border: 0 !important; border-bottom: 1px solid rgb(10 10 10 / 20%) !important; border-radius: 0 !important; outline: 0 !important; box-shadow: none !important; }}
{L} [data-slot="dialog-backdrop"], {L} [data-slot="alert-dialog-backdrop"], {L} [data-slot="command-dialog-backdrop"], {L} [data-slot="sheet-backdrop"] {{ background: rgb(10 10 10 / 45%) !important; }}
[data-slot="dialog-title"], [data-slot="alert-dialog-title"], [data-slot="sheet-title"], [data-slot="popover-title"], [data-slot="empty-title"] {{ font-family: {DISP}; font-weight: 700; letter-spacing: -0.02em; }}
:is([data-slot="menu-item"], [data-slot="menu-radio-item"], [data-slot="menu-checkbox-item"], [data-slot="menu-sub-trigger"], [data-slot="select-item"], [data-slot="combobox-item"], [data-slot="autocomplete-item"], [data-slot="command-item"]) {{ border-radius: 5px !important; min-height: 40px !important; font-size: 15px !important; line-height: 20px !important; font-weight: 500; }}
:is([data-slot="menu-item"], [data-slot="combobox-item"], [data-slot="autocomplete-item"], [data-slot="command-item"]) {{ padding-inline: 12px !important; gap: 12px !important; }}
[data-slot$="-list"][class*="not-empty:p"]:not(:empty) {{ padding: 8px !important; }}
[data-slot="menu-separator"] {{ margin: 4px 0 !important; }}
[data-model-picker-content] :is([data-slot="combobox-item"], [data-slot="autocomplete-item"], [data-slot="command-item"], [data-slot="menu-item"]) {{ min-height: 32px !important; }}
:is([data-slot="popover-popup"], [data-slot="combobox-popup"], [data-slot="autocomplete-popup"]) [data-slot="input-group"] {{ border-color: transparent !important; box-shadow: none !important; outline: 0 !important; }}
[data-context-menu="true"] {{ border-radius: 10px !important; }}
{L} [data-context-menu="true"] {{ border: 2px solid {INK} !important; background: #fff !important; box-shadow: 0 12px 32px rgb(10 10 10 / 12%) !important; backdrop-filter: none !important; -webkit-backdrop-filter: none !important; }}
[data-context-menu="true"] > div {{ padding: 8px !important; }}
[data-context-menu="true"] [role^="menuitem"] {{ min-height: 40px !important; padding-inline: 12px !important; gap: 12px !important; border-radius: 5px !important; font-size: 15px !important; line-height: 20px !important; font-weight: 500 !important; }}
{L} [data-context-menu="true"] [role^="menuitem"]:hover:not(:disabled) {{ background: #eee !important; }}
[data-context-menu="true"] [role="separator"] {{ margin: 4px 0 !important; }}
:is([data-slot="menu-label"], [data-slot="select-group-label"], [data-slot="command-group-label"], [data-slot="autocomplete-group-label"]) {{ font-family: {MONO} !important; text-transform: uppercase; letter-spacing: 0.08em; font-size: 11px !important; line-height: 16px !important; font-weight: 400 !important; padding: 8px 12px 6px !important; }}
[data-slot="command-shortcut"], [data-slot="menu-shortcut"] {{ font-family: {MONO} !important; font-size: 12px !important; letter-spacing: 0 !important; font-weight: 400 !important; }}
[data-slot="command-dialog-popup"] {{ --command-shell-inset: 10px !important; --command-content-inset: 20px !important; }}
[data-slot="command-dialog-popup"] [class*="px-[var(--command-shell-inset)]"] {{ border-bottom: 1px solid rgb(10 10 10 / 20%); padding-block: 8px !important; }}
.dark [data-slot="command-dialog-popup"] [class*="px-[var(--command-shell-inset)]"] {{ border-bottom-color: rgb(230 228 222 / 10%); }}
[data-slot="command-footer"] {{ border-radius: 0 0 8px 8px !important; background: transparent !important; padding-block: 10px !important; font-size: 13px !important; }}
[data-slot="tooltip-popup"] {{ border-radius: 5px !important; }}
{L} [data-slot="tooltip-popup"] {{ background: {INK} !important; color: #ffffff !important; border: 0 !important; box-shadow: none !important; }}
{L} [data-slot="tooltip-popup"]::before {{ display: none !important; }}
[data-slot="tooltip-popup"]:has(> * > .max-w-80.flex-col, .max-w-80.flex-col) {{ border-radius: 10px !important; border: 0 !important; }}
[data-slot="tooltip-popup"]:has(> * > .max-w-80.flex-col, .max-w-80.flex-col) .max-w-80.flex-col {{ padding: 6px 6px !important; gap: 10px !important; }}
[data-slot="tooltip-popup"]:has(> * > .max-w-80.flex-col, .max-w-80.flex-col) .max-w-80.flex-col > div:first-child {{ font-family: {DISP} !important; font-weight: 700 !important; font-size: 15px !important; line-height: 20px !important; letter-spacing: -0.01em; }}
[data-slot="tooltip-popup"]:has(> * > .max-w-80.flex-col, .max-w-80.flex-col) .max-w-80.flex-col > .grid {{ font-family: Inter, ui-sans-serif, system-ui, sans-serif !important; font-size: 13px !important; line-height: 18px !important; font-weight: 500 !important; gap: 6px !important; padding-left: 0 !important; }}
[data-slot="tooltip-popup"]:has(> * > .max-w-80.flex-col, .max-w-80.flex-col) .max-w-80.flex-col > .grid * {{ font-family: inherit !important; }}
{L} [data-slot="settings-group"] {{ border: 2px solid {INK} !important; border-radius: 10px !important; box-shadow: none !important; }}
/* Controls */
[data-slot="button"] {{ border-radius: 999px !important; font-family: {MONO}; font-weight: 700; font-size: 0.92em; letter-spacing: 0; }}
{L} [data-slot="button"]:focus-visible, {L} [data-slot="select-trigger"]:focus-visible, {L} [data-slot="switch"]:focus-visible {{ outline: 2px solid {INK} !important; outline-offset: 3px; }}
[data-slot="select-trigger"], [data-slot="input-group"]:not([class*="rounded-2xl"]) {{ border-radius: 999px !important; }}
[data-slot="textarea"] {{ border-radius: 10px !important; }}
[data-slot="input"], [data-slot="textarea"], [data-slot="combobox-input"], [data-slot="autocomplete-input"] {{ font-family: {MONO}; }}
{L} [data-slot="select-trigger"] {{ border: 2px solid {INK} !important; box-shadow: none !important; }}
[data-slot="input-control"] {{ border-radius: 999px !important; }}
[data-slot="textarea-control"] {{ border-radius: 10px !important; }}
[data-slot="input-control"]::before, [data-slot="textarea-control"]::before, [data-slot="input-group"]::before {{ display: none !important; }}
{L} [data-slot="input-control"][class*="border-input"], {L} [data-slot="textarea-control"][class*="border-input"], {L} [data-slot="input-group"][class*="border-input"] {{ border: 2px solid {INK} !important; box-shadow: none !important; }}
[data-slot="input-group"] [data-slot="input-control"] {{ border: 0 !important; }}
html:root [data-slot="input"], html:root [data-slot="textarea"], html:root [data-slot="combobox-input"], html:root [data-slot="autocomplete-input"] {{ border: 0 !important; outline: 0 !important; box-shadow: none !important; }}
{L} [data-slot="input-control"][class*="border-input"]:has(:focus-visible), {L} [data-slot="textarea-control"][class*="border-input"]:has(:focus-visible), {L} [data-slot="input-group"][class*="border-input"]:has(:focus-visible) {{ outline: 2px solid {INK}; outline-offset: 3px; }}
{L} [data-slot="button"][class*="bg-primary"] {{ border: 2px solid {INK} !important; color: {INK} !important; box-shadow: none !important; }}
{L} [data-slot="button"][class*="bg-destructive"] {{ border: 2px solid {INK} !important; color: {INK} !important; box-shadow: none !important; }}
{L} [data-slot="button"][class*="border-input"] {{ border: 2px solid {INK} !important; box-shadow: none !important; }}
{L} [data-slot="button"][class*="border-input"]:hover:not(:disabled) {{ background: #f4ff3d !important; color: {INK} !important; }}
{L} [data-slot="button"][class*="bg-primary"]::before, {L} [data-slot="button"][class*="border-input"]::before {{ display: none !important; }}
{L} [data-slot="settings-group"] [data-slot="settings-group"] {{ border: 1px solid rgb(10 10 10 / 20%) !important; }}
[data-provider-detail] [data-slot="settings-group"] {{ margin-inline: 16px !important; border-radius: 10px !important; }}
[class*="grid-cols-[17rem_minmax(0,1fr)]"]:has(> [data-provider-detail]) {{ grid-template-columns: 15rem minmax(0, 1fr) !important; }}
[data-settings-page-scroll] h2, [data-settings-page-scroll] h3, [data-slot="dialog-popup"] h2, [data-slot="dialog-popup"] h3 {{ font-family: {DISP}; font-weight: 700; letter-spacing: -0.02em; }}
{L} {ACTIVE}, {L} {SELECTED}, {L} #sidebar-thread-search-results [role="option"]:is([aria-selected="true"], [aria-current]:not([aria-current="false"])):not([class~="bg-sidebar-row-hover"]), {L} [data-slot="tooltip-popup"], {L} [data-slot="toggle"][data-pressed], {L} [data-slot="button"][aria-pressed="true"], {L} [data-sidebar="menu-button"][data-active="true"] {{ {ONINK} --contrast-popover-foreground: #ffffff; --contrast-card-foreground: #ffffff; }}
[data-user-message-bubble], {L} {ACTIVE} :is([data-slot="preview-card-popup"], [data-slot="popover-popup"], [data-slot="menu-popup"]) {{ --background: #fff; --sidebar: #fff; --card: #fff; --popover: #fff; --muted: #eee; --foreground: {INK}; --contrast-foreground: {INK}; --card-foreground: {INK}; --popover-foreground: {INK}; --contrast-popover-foreground: {INK}; --contrast-card-foreground: {INK}; --sidebar-foreground: {INK}; --contrast-sidebar-foreground: {INK}; --muted-foreground: #666; --contrast-muted-foreground: #666; --sidebar-muted-foreground: #666; --contrast-sidebar-muted-foreground: #666; --secondary-label: #666; --contrast-secondary-label: #666; --icon-muted: #666; --border: rgb(10 10 10 / 20%); --contrast-border: rgb(10 10 10 / 20%); color: {INK}; }}
[data-testid="sidebar-row-card"] span[dir].text-start {{ font-family: {DISP} !important; font-weight: 700 !important; letter-spacing: -0.01em; font-size: 15px !important; }}
{L} [data-testid="sidebar-row-card"] span[dir].text-start {{ color: {INK} !important; }}
.dark [data-testid="sidebar-row-card"] span[dir].text-start {{ color: #e6e4de !important; }}
.dark {ACTIVE} span[dir].text-start {{ color: #f0eee9 !important; }}
[data-testid="sidebar-row-card"] span[dir]:not(.text-start) {{ font-size: 12px !important; font-weight: 400 !important; color: var(--muted-foreground) !important; }}
{L} :is({ACTIVE}, {SELECTED}) span[dir].text-start {{ color: #ffffff !important; }}
{L} {ACTIVE} :is([data-slot="preview-card-popup"], [data-slot="popover-popup"], [data-slot="menu-popup"]) span[dir] {{ color: {INK} !important; }}
{L} [data-slot="checkbox"], {L} [data-slot="radio"] {{ border: 2px solid {INK} !important; box-shadow: none !important; }}
{L} :is([data-slot="popover-popup"], [data-slot="menu-popup"], [data-slot="combobox-popup"], [data-slot="autocomplete-popup"]) [role="radiogroup"] > button[role="radio"][data-checked] {{ background: {INK} !important; color: #ffffff !important; }}
[data-slot="kbd"] {{ font-family: {MONO}; border-radius: 5px !important; }}
[data-slot="badge"] {{ border-radius: 999px !important; font-family: {MONO}; font-weight: 700; }}
[data-slot="switch"], [data-slot="toggle"] {{ border-radius: 999px !important; }}
[data-chat-composer-body="true"] {{ font-family: {MONO}; }}
[data-user-message-bubble] :is(a, button) {{ color: {INK} !important; }}
[data-user-message-bubble] a {{ text-decoration: underline; text-underline-offset: 3px; }}
{L} [data-slot="switch"] {{ box-shadow: 0 0 0 2px {INK} !important; }}
{L} [data-slot="switch"][data-unchecked] {{ background: #ffffff !important; }}
{L} [data-slot="switch"][data-unchecked] [data-slot="switch-thumb"] {{ background: {INK} !important; box-shadow: none !important; }}
{L} [data-slot="switch"][data-checked] {{ background: {INK} !important; }}
{L} [data-slot="switch"][data-checked] [data-slot="switch-thumb"] {{ background: #ffffff !important; box-shadow: none !important; }}
{L} [data-slot="toggle"][data-pressed], {L} [data-slot="button"][aria-pressed="true"] {{ background: {INK} !important; color: #ffffff !important; }}
[data-sidebar="menu-button"] {{ border-radius: 999px !important; }}
{L} [data-sidebar="menu-button"][data-active="true"] {{ background: {INK} !important; color: #ffffff !important; font-weight: 600; }}
.chat-markdown-codeblock-header {{ font-family: {MONO} !important; text-transform: uppercase; letter-spacing: 0.08em; font-size: 11px !important; border-bottom: 1px solid rgb(10 10 10 / 20%); }}
.dark .chat-markdown-codeblock-header {{ border-bottom-color: rgb(230 228 222 / 10%); }}
{L} [data-chat-composer-form] button[aria-label="Stop generation"] {{ background: #ff4d57 !important; border: 2px solid {INK} !important; box-shadow: none !important; }}
/* Send: the one highlight action */
{L} [data-chat-composer-form] button[type="submit"]:enabled {{ border: 2px solid {INK} !important; box-shadow: none !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) {{ gap: 6px !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button {{ width: 30px !important; height: 30px !important; min-width: 30px !important; padding: 0 !important; border-radius: 999px !important; border: 2px solid transparent !important; box-shadow: none !important; background: transparent !important; color: {INK} !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button::before, [data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button::after {{ display: none !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button svg {{ width: 15px !important; height: 15px !important; stroke-width: 2 !important; color: {INK} !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button:hover {{ background: #eeeeee !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"] {{ background: #f4ff3d !important; border-color: {INK} !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"]:hover {{ background: #e7f22f !important; }}
.dark [data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button {{ color: #e6e4de !important; }}
.dark [data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button svg {{ color: #e6e4de !important; }}
.dark [data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button:hover {{ background: #323336 !important; }}
.dark [data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"], .dark [data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"] svg {{ color: #0a0a0a !important; }}
.dark [data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"] {{ border-color: transparent !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"] {{ position: relative !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"] svg {{ display: none !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"]::before, [data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"]::after {{ content: "" !important; display: block !important; position: absolute !important; inset: 0 !important; margin: auto !important; background: #0a0a0a !important; border-radius: 999px !important; pointer-events: none !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"]::before {{ width: 12px !important; height: 2px !important; }}
[data-slot="sidebar"] .gap-1:has(button[aria-label^="New thread"]) button[aria-label^="New thread"]::after {{ width: 2px !important; height: 12px !important; }}
'''
c=d['colors']
c.update(messageSurface='#f4ff3d', messageForeground=INK, input='#d4d4d4', codeBackground='#ffffff', accentSurface='#eeeeee', accentSurfaceForeground=INK, messageAction='#f4ff3d', messageActionForeground=INK, messageActionHover='#e7f22f', sidebarControlSurface='#ffffff', toolbarControl='#ffffff', toolbarControlForeground=INK, toolbarControlHover='#eeeeee', secondaryLabel='#666666')
dk=d['variants']['dark']
dk.update(toolbar='#222326', chrome='#222326', sidebar='#2a2b2d', sidebarRowHover='#323336', messageSurface='#f4ff3d', messageForeground=INK, messageAction='#f4ff3d', messageActionForeground=INK, messageActionHover='#e7f22f')
d['css']=css
assert '\\' not in css
print('css chars', len(css))
if len(css) > 100000: sys.exit('too big')
DIST.parent.mkdir(parents=True, exist_ok=True)
with open(DIST, 'w') as f:
    json.dump(d, f, indent=2)
print('wrote', DIST)
if '--no-install' not in sys.argv:
    T.parent.mkdir(parents=True, exist_ok=True)
    with open(T, 'w') as f:
        json.dump(d, f, indent=2)
    print('installed', T)
