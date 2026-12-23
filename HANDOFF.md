# North Star handoff

Read this first in every new chat about North Star. Update it at the end of every build.

## Where things are (11 Dec 2026)

- **Live app:** https://lucasmcarter-code.github.io/yt_subs/ (GitHub Pages, served from `main`).
- **Source:** one file, `index.html` (about 490 KB). Edit it in place; never rebuild it from an older copy.
- **Current version:** V64 (23 Dec 2026): Today on phones is one scroll of creators (`ns2Scroll`, `ns2Groups`, `ns2Group`, `ns2More`, container `#nsScroll`, body class `ns-sc` hides the old `#feed`). Top band: date, "N creators posted today", circles that jump to that creator. Then day headings (Today, Yesterday, weekday) and, per creator per day, a full width header (blurred backdrop, whole picture, channel color edge, count chip) with their other videos that day listed under it. Every channel, favorites first within a day; more load as you scroll; watched ones are dimmed. Tap the picture to play, press and hold for Keep and Nah. Next, Watch and "Next up" are gone. "Something new" and "New music" left Today (Discover and Jukebox have them). Hide watched, Under 10 min, Over 30 min and Favorites apply to the scroll; typing in Filter shows the old list. Mac and TV keep the lead and grid layout. (`tools/v64/` holds the one-time patch.)
- **V63 (23 Dec 2026): the Today header on phones shows the whole video picture (16:9, rounded) with a soft blurred copy of it behind, and the title, Watch and Next under it. This replaced the tall cropped picture, which left empty space with some thumbnails. Jukebox gets the same framed picture and blurred backdrop (`--jkbg` on `.jk-win`). (`tools/v63/` holds the one-time patch.)
- **V62 (23 Dec 2026): "Big picture" on phones. Today opens with one favorite's newest video filling the top, with Watch and Next (Next skips for now), bars showing which favorite you are on, colored circles that switch the picture, a "Next up" row and a darker "Something new" zone. Each channel gets a color (automatic; change it on the channel's list of new videos; stored in `cfg.chCol`). Discover cards have bigger names and a "Like X" line. Jukebox shows the video picture full width with a large title. Mac and TV keep the V61 Today layout. (`tools/v62/` holds the one-time patch.)
- **V61 (22 Dec 2026): bottom menu pinned to the bottom edge on phones; Following is a list of rows with a favorite heart; Jukebox is flat with Keep and Nah buttons; Shorts has Keep and Nah side buttons; Today also shows on the Mac and TV. (`tools/v61/` holds the one-time patch, for reference only.)
- **V60 (22 Dec 2026): the new design (Forest colors, Today page, press and hold, Colors setting, Discover sample videos). The owner asked for it to go live the same day, before testing on a real iPhone.
- **To go back:** V59 is commit `adf28dd` (`git show adf28dd:index.html`).
- **Recent versions:** V58 Discover from a vetted channel pool, taste model learns phrases and channel traits. V57 Discover keeps English, drops test prep and lectures, established channels only. V56 favorite channels, Discover pull to refresh. V55 subscription list refreshes itself.
- **Not the live app:** the artifact "North Star Studio" (`82e14655-8653-4746-bf26-9213dbd4d84f`) is an older copy from 17 Nov.
- **Feature list:** `README.md` (keep "Current version" there in step with the app).

## Preview of the new design (22 Dec 2026)

- **Now live:** on 22 Dec 2026 the preview became `index.html` (V60). `preview.html` is a leftover copy of the same build. From here, edit `index.html` in place as usual; `tools/preview/build.py` was the one-time generator and no longer applies (its text swaps expect V59).
- **How it is made:** `preview.html` is generated. Run `python3 build.py` inside `tools/preview/`. It copies `index.html`, adds `ns2.css` and `ns2.js`, makes a few small text swaps and recomputes the script hash in the Content-Security-Policy line. Edit those three files, never `preview.html` by hand.
- **Shares data with the live app:** same browser storage and sync, so Keep, Nah and favorites made in the preview are real. New keys: `cfg.look` (colors, synced with settings) and `sf_pop` (each Discover channel's most popular video, kept 7 days).
- **In the preview:** Forest colors and the Figtree font; Today page on the Subs tab (favorite circles, big video, four more, New channels, New music, then the full list); press and hold (or right-click) for Keep, Nah, Watch later and favorite; Settings, Look: 12 color sets, make your own, day and night; Discover shows each suggested channel with its most popular video.
- **Not done yet:** Following, Jukebox and Shorts keep their old layout in the new colors. Mac and TV layouts are untouched apart from colors. "Follow" opens the channel on YouTube, because the app's sign-in is read-only.
- **Design mockups:** artifact "North Star redesign mockup" (`013a4bfb-108b-4019-8f3d-2d6f6eb2041d`), first page "The whole app".

## Facts

- 22 Dec 2026: owner picked the Daily edition layout, Forest by day and Graphite at night, the Clean (Figtree) font, press and hold for Keep and Nah on phones, real buttons on the TV, circles that open all of a channel's new videos, and Keep saving only the video shown.
- 22 Dec 2026: tested in a phone-size browser with sample data and no network: Today, press and hold, Keep, Nah, the channel list, Discover cards, the Colors setting and night colors worked with no script errors. Not tested: a real iPhone, real YouTube data, the most-popular-video lookup (it tries the `UULP` playlist first, then scans up to 200 uploads), sync of `cfg.look`, the Mac and TV.

- 22 Dec 2026, V61: tested in a browser with sample data at phone, Mac and TV sizes with no script errors: pinned menu, Following rows and heart, empty Jukebox, Shorts page, Today on Mac and TV. Not tested: Jukebox with songs in it, the Shorts player, a phone held sideways (Jukebox keeps its old look there), a real iPhone, Mac or LG TV, the TV remote on the Today page. Not done: Following is not grouped under topic headings (the topic chips still filter).

- 23 Dec 2026, V62: tested in a phone-size browser with sample data, no network, no script errors: big picture, Next, circles, "See all", channel color change, press and hold on the picture, Nah, Discover cards; Mac and TV sizes still load with the old Today layout. Not tested: real thumbnails (the picture asks for `hq720.jpg` and falls back to the small thumbnail), a real touch press-and-hold on the big picture, Jukebox with songs, a real iPhone.

- 23 Dec 2026, V63: tested in a phone-size browser with sample data, no network, no script errors: new header in day and night colors, Next, circles, press and hold; Mac size still loads the old Today layout. Not tested: Jukebox with songs (the sample songs did not load in the test), real thumbnails, the blur on a real iPhone.

- 23 Dec 2026, V64: tested in a phone-size browser with sample data (12 videos), no network, no script errors: band, circle jump, day headings, headers, lists under a header, press and hold on a header and on a list row, Nah, Hide watched, Favorites chip, loading more near the bottom, Discover still fine, Mac size keeps its layout. Not tested: a long real feed (scroll speed with many blurred headers), real thumbnails, a real iPhone, TV.
- 23 Dec 2026: the app already had a back-to-top button (`#topBtn`), so no second one was added.

## Working rules

- Push to `main` only after the owner's Go for that build; Pages redeploys from `main`.
- This repo is public: no keys, tokens, invite codes or personal details in any file.

## Backlog

Ideas the owner has mentioned but not built yet:

- (none recorded yet)

## Build log

Size, estimate and actual minutes for each build. Every five rows, copy them into the `build-estimate-log` skill.

| Version | What | Size | Est | Actual | Model |
|---|---|---|---|---|---|
| V60 preview | New design in preview.html: look, Today, press and hold, Colors, Discover sample videos | Large | 50 | 9 | Fable 5.2 |
| V60 | Made the preview the live app | Tiny | 2 | 2 | Fable 5.2 |
| V61 | Pinned menu, Following rows, flat Jukebox, Shorts buttons, Today on Mac and TV | Medium | 25 | 9 | Fable 5.2 |
| V62 | Big picture: Today hero, channel colors, Discover and Jukebox restyle | Medium | 20 | 8 | Fable 5.2 |
| V63 | Today header shows whole picture on blurred backdrop; Jukebox to match | Small | 8 | 6 | Fable 5.2 |
| V64 | Today as a scroll of creators with headers; two blocks moved out | Medium | 14 | 9 | Fable 5.2 |
