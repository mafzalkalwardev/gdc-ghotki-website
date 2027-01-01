# Design — Govt Degree College Ghotki

## Visual concept

The site is a corridor notice board for a government degree college: a deep green header like a painted board, a gold rule like a pinned strip, and dated notice slips stacked in a ledger rail beside the reading column. Home puts live notices in that rail and the principal’s message, programs, and gallery in the wider column, so a visitor recognizes a campus board before reading the title. Programs sit in a timetable grid; downloads read as a register of forms. On a narrow phone the rail drops under the header and the timetable becomes one column.

## Type

- Display: **Fraunces** (Google Fonts). A slightly old-style serif that reads as a college nameplate and notice heading, not a startup wordmark.
- Body: **Source Sans 3** (Google Fonts). Open counters and a large x-height stay readable on cheap phones and in long notice text.
- Fallback: `"Fraunces", "Palatino Linotype", Palatino, serif` for display; `"Source Sans 3", "Segoe UI", sans-serif` for body.
- Load both from a documented Google Fonts stylesheet. Do not make a banned family the only face.

## Color

Working tokens until the college confirms official colors:

| Token | Hex | Use |
| --- | --- | --- |
| Dominant | `#0f4d36` | Header, primary buttons, links |
| Dominant dark | `#0a3525` | Nav bar, footer |
| Accent | `#d9a62e` | Motto, heading rules, focus ring, admission banner |
| Neutral ink | `#1c2421` | Body text |
| Neutral muted | `#5b6b64` | Dates and meta |
| Neutral line | `#dde5e1` | Dividers |
| Neutral tint | `#f3f7f5` | Cards and message panels |
| Paper | `#ffffff` | Page background |

Tokens live in CSS variables on `:root`.

## Layout

Asymmetric editorial decision: a **notice ledger rail**. On wide screens the home page is two columns — a narrow dated-notice rail and a wider reading column. Inner pages keep a single reading column with the same heading rule and register lists. The rail collapses first: below 768px it stacks under the header, then the program timetable becomes one column. Touch targets stay at least 44px. No horizontal scroll at 320, 768, 1024, or 1440.

## Motion

- GSAP staggers the home notice slips into the rail on first paint. Reason: it follows the order a student scans a physical board, top slip first.
- GSAP draws the gold heading rule once when a section enters the viewport. Reason: it marks the start of a new notice block without moving body text.
- No Framer Motion. This stack is Django templates, not React.
- Content is in the HTML. Motion is enhancement only. `prefers-reduced-motion: reduce` skips GSAP and shows the final state immediately.

## Responsive

Build and check 320, 768, 1024, and 1440. Verify 320 and 1440 in the browser; check 768 and 1024 the same way. Images scale inside their frame. Text wraps. The skip link, nav, and form controls stay keyboard reachable.

## Logo

Until the college supplies its own mark, use a simple board-and-rule monogram: deep green field, gold rule, and the letters GDC. Same dominant and accent as the UI. Do not copy the girls college logo.
