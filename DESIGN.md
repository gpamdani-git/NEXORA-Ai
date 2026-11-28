# NEXORA — Master Design Reference v8.0

## Identity
AI chat workspace for analysts and teams. Calm, precise, low-glare and data-first. Original geometric hexagon mark and NEXORA wordmark are white on dark surfaces. Logo belongs in desktop sidebar navigation only; never repeat it in chat messages or generated artifacts. Preserve the established project identity and conversation/analytics structure. Reference images inform visual language, not copied layout or content.

## Palette
| Token | Hex | Semantic role |
|---|---|---|
| Canvas | #14171C | Main workspace |
| Sidebar | #111419 | Navigation |
| Surface | #1A1E25 | Cards and composer |
| Raised | #242931 | User bubble, selected navigation |
| Border | #30363F | Card outlines, separators |
| Text | #F0F1F3 | Primary text |
| Muted | #A4ADBA | Secondary labels |
| White | #FFFFFF | Brand mark and wordmark |
| Primary | #A78BFA | Primary buttons, actionable links, keyboard focus only |
| Series | #B5BECA | Primary chart series and neutral meters |
| Positive | #78B6A8 | Positive changes and returning-user series |
| Secondary series | #8FA7BB | Additional data series |

Do not use violet on brand, selected nav, tabs, chart series, backgrounds, or decorative elements. No gradients or glow inside the UI.

## Typography
Inter, one sans-serif family. Metric numbers 28 px desktop and 24 px mobile, regular weight 400, tabular numerals; page title 24 px desktop and 22 px mobile, medium weight 500. Chat body 14 px desktop, 13 px mobile, relaxed line-height. Labels 11–12 px. Keep text clean, legible and consistent.

## Spacing and components
- Base unit 8 px. Layout gaps, section margins and paddings use 8/16/24/32 px; sidebar 16 px horizontal padding, desktop pane 24 px, card 8 px vertical / 16 px horizontal, grid gap 8 px. Mobile pane 16 px horizontal padding. Fine borders, icon details and compact corner radii may use smaller dimensions.
- Shared header 64 px desktop, 56 px mobile. Sidebar width 208 px, chat panel 400 px, analytics panel flexible.
- User reply: right-inset neutral bubble, 16 px radius (4 px trailing corner), readable copy. Assistant response: plain canvas with subtle text label and timestamp, no avatar or logo. Tool steps and artifact link have neutral borders. Reply controls use consistent line icons.
- Composer: neutral border, 16 px radius, violet send action only. Keep keyboard focus visible.
- Analytics cards: 8 px radius, thin neutral border; each KPI has one principal value and compact chart, meter or list. Use subdued grayscale/teal chart colors, not violet.
- Desktop 1440 × 900: three panes with 3-column KPI grid; all sample analytics fit the viewport. Mobile 390 × 844: chat-first, with a persistent composer; no inline analytics dashboard. Show a compact artifact card in the transcript, then open a dedicated full-screen artifact view with the same six KPIs in two columns and vertically scrollable charts and references. Back to chat restores the conversation, scroll and input draft. Desktop split-pane artifact preview is unchanged.
- All example figures labeled “Sample data”. Static UI prototype, not connected to live AI or real analytics.

## Density & dials (1–3)
High but readable density. ENERGY 1: calm neutral workspace. RHYTHM 3: compact repeated modular grid. MOTION 1: subtle 150 ms control transitions; no ornamental motion. Respect reduced motion.

## Anti-slop quality filter
Manual application; named antislop and antislop-ui skills were unavailable in this session. Avoid generic glowing gradients, decorative badges, redundant icons, excessive color, oversize headlines and inconsistent spacing. Check desktop/mobile screenshots for overflow and clipping. Present UI only on a clean 1600 × 1200 (4:3) canvas, without external captions or device frames.

## Responsive artifact pattern (v3)
- In chat, use a neutral card with 16 px padding, 8 px radius, thin border, 48 px neutral document/chart icon tile, title and type/sample-data metadata. No repeated AI brand mark.
- Single actionable Open artifact link-style button; violet is reserved for the action, not the card or data visualization.
- Dedicated mobile view: 56 px header with Back to chat, artifact label, scrollable content; hide chat composer in artifact view. Preserve same data, chart colors and typography as desktop.
- Restore transcript scroll and draft on return, support browser Back and Escape. Verify 390×844 chat and artifact states and 1440×900 desktop.
- Dribbble thumbnail: desktop + mobile chat state on 1600×1200 canvas; show full artifact state separately or as an additional showcase.

## Mobile chat header (v4)
- No brand mark or wordmark in the mobile chat header. Keep the existing desktop sidebar logo unchanged.
- Use the current conversation title from the conversation model (sample: Q3 product performance). Use Inter 14 px, weight 500, 24 px line height, normal letter spacing.
- Single line, flexible width, min-width: 0, white-space: nowrap, overflow: hidden, text-overflow: ellipsis. Keep the full title in the DOM and title attribute.
- Keep existing menu and overflow icons at fixed widths, 8/16 px gaps, 16 px horizontal header padding, 56 px header height.
- Do not alter the transcript, composer, desktop layout, or full-view artifact header.

## Workspace routes (v5)
- Preserve existing conversation and artifact preview. New pages share desktop sidebar, exact navigation labels, white brand mark and neutral palette. Active navigation uses neutral raised background. Mobile uses 56 px contextual title header with menu drawer; no logo in header or repeated avatar.
- New conversation: model selection, editable composer, neutral suggestion cards, attachment name preview and demo draft confirmation. No backend.
- Search chats: input, time filters, grouped recent conversations and empty state. Keep one-line text truncation for titles and excerpts. Only the Q3 conversation is fully implemented; other sample records open a summary.
- Artifacts: searchable and filterable library with dashboard/document thumbnails, consistent metadata and Sample data labels; 3 columns desktop, 2 columns mobile. Q3 opens original preview/full view; other artifacts show a sample summary.
- All layouts use 8 px rhythm, existing type and tokens, primary violet reserved for action/focus. No extra decorative elements. Render 1440×900 and 390×844. Thumbnail 1600×1200 with both real viewports, no outside text.

## AI Knowledge (v6)
- Shared Knowledge route links to AI Knowledge. Contextual mobile header, no logo.
- Tab order: Skills, MCP Connectors, Agents. Neutral active underline, 8px spacing.
- Search filters the active tab; installed items always precede trending marketplace.
- Desktop three-column card grid, mobile compact single-column list with clear 32px actions.
- Install and manage/uninstall update local demo state; no real MCP connections, external installs or marketplace data. Fictional install counts labeled Sample data.
- 1440×900 desktop and 390×844 mobile render, 1600×1200 thumbnail using actual screenshots.

## Conversation expansion and settings (v7)
- All six existing history titles now link to individual chat routes. Preserve Q3 layout and content; shared sidebar and account entry remain consistent. Search routes to real demo pages; library cards open the corresponding artifact.
- Feedback: research document; revenue: weekly dashboard; activation: visual funnel; competitor: simulated web research with fictional products and source records; sprint: playable synthetic audio and interactive checklist. Every dataset and source is illustrative. No real web research or AI service is connected.
- Mobile chat uses contextual single-line header with ellipsis, no logo, compact artifact card, dedicated full view and back navigation. Desktop retains split pane.
- Settings: profile, preferences, privacy and workspace. Form saves locally; preferences do not change the app theme/model or account on a server. Mobile scrolls vertically.
- Retain neutral surfaces, 8 px rhythm, regular metric numbers, restrained action color and existing typography.

## Authentication & onboarding (v8)
- Routes: signin.html, signup.html, verify.html, forgot.html, reset.html, welcome.html, workspace.html. Preserve existing app routes. Settings adds Sign out.
- Pre-auth exception: exact white NEXORA mark and wordmark appear once on desktop and mobile. Mobile chat headers stay logo-free.
- Mobile-first single-column form; 24px page padding; 8/16/24/32px rhythm; 48px field and primary action height; 8px radius; neutral surfaces and Inter. Violet only actions and focus. Desktop secondary panel displays sample product preview or progress.
- Native email/required/minlength validation, visibility toggle, verification and password mismatch messages. Demo code 123456. Never store passwords. No real identity, email, auth gate or AI backend. Workspace metadata is local demo state and does not replace existing sample account.
- Render 1440×900 and 390×844; 1600×1200 Dribbble thumbnail with real screenshots.

## Advanced Chat Composer (v9)
- Shared `composer.css` and `composer.js` replace the composer on New Conversation and all six existing chat pages. Keep navigation, artifacts and other page layouts intact. Preserve the white desktop sidebar logo and logo-free mobile chat headers; new local conversation titles use single-line ellipsis.
- One Inter family; neutral surfaces, 8px spacing rhythm, 16px composer radius and 8px controls. Violet reserved for primary send, action buttons, links and focus. No decorative gradients or repeated assistant logos.
- Toolbar order: attachment, tools, model, flexible space, voice input, send. Multiline input: Enter sends; Shift+Enter inserts a newline. Desktop anchored menu and mobile bottom popover use neutral selected rows and check marks; close via Escape, close control or outside click.
- Model selector: Analyst, Assistant, Research. Tool modes: Auto, Web search, Deep research, Data analysis, Code, Image generation. Mode selection and ratio controls are local state only. No real model routing or tool execution.
- Attachments: local file picker or drag-and-drop, multiple files, name, file size, thumbnail for image files, remove action, 20 MB per-file demo limit. Example attachments explicitly available from menu. No upload, parsing or storage service.
- Voice input: explicitly simulated recording timer and waveform, stop, editable sample transcript, insert into composer. No microphone access or speech recognition.
- Image generation mode: ratio options 1:1, 4:3, 16:9, 3:4 and 9:16; sample SVG result with download link. Built-in illustration is independent of the prompt; no live image model. New conversation transitions to a scrollable transcript and bottom composer upon first send. Messages, model selection and attachments are session-local and not saved to history.
- Render and test all seven composer routes at 1440×900 and 390×844. Dribbble screenshots remain 1600×1200, actual desktop and responsive mobile UI, neutral canvas, no text outside the UI. Older v8 screenshots are historical, not updated composer previews.

## Chat Interaction States (v10)
- Shared `interaction.css` and `interaction.js` integrate with the v9 composer on New Conversation and all six history routes. No navigation changes; retain desktop artifact panes and mobile full view. New messages only use the interactive lifecycle; preloaded messages remain sample history.
- Lifecycle: idle → thinking → streaming → complete. Stop cancels the timer during thinking or streaming and preserves any partial answer; regenerate replaces that turn with a new simulated attempt. Error preserves the user prompt and exposes Retry; retry reuses the prompt. A clearly labeled checkbox in Tools simulates a one-time connection error.
- Thinking uses a short status label and neutral spinner, not chain-of-thought. Streaming uses incrementally displayed sample text and a subtle cursor; respect reduced motion. Send control becomes Stop generating while active, then returns to Send. Prevent concurrent generation.
- Edit prompt opens an inline editor with Cancel and Save & resend. The first new conversation title follows the edited prompt. Response actions include Copy, Regenerate, thumbs up/down; negative feedback opens optional details and a reason selector. Feedback is session-local; it is not sent to an analytics service.
- Reuse Inter, dark neutral tokens, 8px rhythm, 8px radius, and violet for primary actions/focus only. Error uses a compact neutral card with a warning icon and a clear recovery action. Desktop and mobile use the same lifecycle, without repeated assistant logos.
- Demo responses are deterministic, not real model output; model/tools remain local UI choices. No server requests, persistent conversation storage, live reasoning, or real telemetry. Existing historical screenshots remain reference only. New shots are actual 1440×900 desktop and 390×844 mobile captures on a 1600×1200 canvas, without extra presentation text.

## Chat rhythm and icon QA (v10.1)
- 8 px base spacing: use 8 px internal gaps, 16 px padding where space allows and 24 px between user and assistant message groups. Existing sample transcripts follow the same separation. Never crowd a user bubble against an assistant label.
- Composer control gaps 8 px on desktop and mobile. Send and Stop use a fixed 40 × 40 px control and 20 × 20 px explicit SVG glyph, high contrast, no transition between action colors; neutral empty state retains a visible arrow.
- Verify actual rendered output, including SVG paths and control bounds, and re-render Dribbble images from the corrected HTML/CSS/JS. Scrollable transcript content may extend below the visible area; active composer must remain fully in view.


## v10.2 — Portable project and dependency integrity
- One complete project directory with all 18 app HTML pages at root, relative navigation, and START-HERE.html as a non-product demo launcher.
- Shared CSS/JS authoring files live in source/shared, page templates in source/pages. Run build.py after edits to generate the portable root HTML pages; never edit only generated files.
- Build embeds shared styles/scripts in distributed HTML so individually opening a page retains UI and interaction. Cross-page navigation requires the complete extracted folder.
- Always validate real distributed documents, dependency completeness, relative links, auth flow and composer lifecycle. Report actual test limitations.
- No unrelated UI redesign; v10.1 layout and spacing remain the master.
