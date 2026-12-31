# Task List, Feasibility, Problem Areas and Cost

Companion to `SPEC.md`. Spec IDs are in brackets. Costs are rough estimates in INR for about 500 guests between 1 Jan and 15 Mar 2027. Prices of third-party services change, so check each provider's current pricing page before committing.

Feasibility: 🟢 easy on the free stack · 🟡 doable with caveats · 🔴 hard or needs a paid or managed service.

## 1. Key architecture decision

GitHub Pages only serves static files. It cannot store RSVPs, uploads or room data. Phase 1 already works around this with a Google Apps Script web app that writes to a Google Sheet.

| Option | Good for | Limits and risks | Cost |
|---|---|---|---|
| **Google Sheets + Apps Script** (current) | Phase 1 RSVP, simple lists, admin view in a Sheet | Slow (1–3 s). Quotas on daily runs. No real login. Weak for photos and concurrent room edits | Free |
| **Supabase** (Postgres, auth, storage) | Phases 2 and 3: guest login, travel plans, room table, photo uploads, admin | Free project pauses after a week of inactivity (keep active or upgrade). Free storage is about 1 GB | Free, or about ₹2,100/month for Pro if needed |
| **Firebase** (Firestore, auth, storage) | Same as above, offline-friendly | Storage on new projects may need the pay-as-you-go plan. Costs grow with reads | Free to low (under ₹500) |
| **Cloudflare R2** (photo storage only) | Large photo volume | Needs a small worker for upload links. More setup | 10 GB free, then very low |

**Recommendation:** keep Google Sheets for Phase 1 (already built, no cost, easy for the family to read). Move to **Supabase** for Phases 2 and 3, using the same Sheet-style admin through its dashboard. Re-use Supabase for Phase 1 too only if you want one system from day one. Decide before 15 Dec 2026.

## 2. Cross-cutting problem areas

| Area | Problem | Mitigation |
|---|---|---|
| **Public repo and private data** | GitHub Pages on a free account needs a public repo. Anyone can read the source, the Apps Script URL and any contact numbers in it | Keep Phase 2 and 3 data in the backend, delivered only after a guest token check. Use `CONFIG` only for non-sensitive values |
| **Guest identity** | `?guest=Name` is easy to guess and fake | Issue each guest or family a short random token (e.g. `?g=k7x2`). Generate 500 links from a guest list |
| **Three versions and link previews** | A query parameter gives the same WhatsApp preview for all versions | Use separate paths: `/bride/`, `/groom/`, `/colleagues/`, each with its own meta tags, built from shared files |
| **RSVP success detection** | Current `no-cors` fetch cannot read the response, so a failed save can look like success | Return JSON from Apps Script with CORS, check the result, show an error on failure |
| **Spam and abuse** | The Apps Script URL is public | Honeypot field, guest token check, rate limit, and simple server-side validation |
| **Tamil and Gujarati text** | Cinzel and Cormorant fonts have no Tamil or Gujarati glyphs. Missing fonts show boxes | Add Noto Serif Tamil and Noto Serif Gujarati. Load them only on the matching version. Review text with a native speaker |
| **Venue connectivity** | Rural venues often have poor data. Phase 3 relies on it | Cache the map and content (service worker), queue uploads, ask the resort about Wi-Fi |
| **Image rule** | Existing images are fixed. Maps and wayfinding normally use images | Build the venue map as inline SVG, so no image files change |
| **In-app browsers** | WhatsApp and Instagram browsers limit uploads, calendar and share features | Test in the WhatsApp browser. Offer "open in browser" when a feature fails |
| **Data privacy** | Names, phones, travel details and photos of about 500 people | Collect the minimum. Add a privacy note. Delete or archive after the wedding |

## 3. Tasks by workstream

### A. Foundation (before 1 Jan)

| ID | Task | Spec | Feasibility | Problems | Cost |
|---|---|---|---|---|---|
| A1 | Split inline CSS and JS into `css/style.css` and `js/app.js`. Images untouched | C-01, C-02 | 🟢 | Risk of breaking the page. Test after the split | ₹0 |
| A2 | Move content to data files (events, copy, contacts, FAQ) | V-05 | 🟢 | None | ₹0 |
| A3 | Version system: `/bride/`, `/groom/`, `/colleagues/` from one codebase, each with its own meta tags | V-01 to V-05 | 🟡 | GitHub Pages has no server-side templates. Use a small build script or three thin HTML files that load shared JS | ₹0 |
| A4 | Phase switch: one setting turns Phase 2 and 3 sections on or off | C-05, X-07 | 🟢 | None | ₹0 |
| A5 | Guest token and personalised link generator | P1-28, P2-01 | 🟢 | Needs the guest list. Tokens must be unguessable | ₹0 |
| A6 | Tamil and Gujarati fonts and text blocks. Google Translate first draft, then human review | V-06, V-07 | 🟡 | Machine translation of ceremony terms can be wrong or awkward. Reviewers need the English source and context. Font loading adds weight | ₹0 |
| A7 | Domain decision and setup (see section 8) | Q2 | 🟢 | DNS setup and HTTPS wait of up to a day | ₹0 (github.io) or about ₹700–1,500 per year |

### B. Phase 1: Invitation and RSVP

| ID | Task | Spec | Feasibility | Problems | Cost |
|---|---|---|---|---|---|
| B1 | Restyle existing sections, mobile and desktop polish | X-01 to X-05 | 🟢 | Keep animations light on older phones | ₹0 |
| B2 | Add Dress guide, FAQ, footer sections (text only) | P1-10 to P1-12 | 🟢 | Needs content from the family | ₹0 |
| B3 | Navigation redesign that scales to later phases | P1-09, X-06 | 🟢 | Dock fits about 4 to 5 items. Use a "More" sheet | ₹0 |
| B4 | RSVP: confirmed success or error, retry | P1-25 | 🟢 | Requires Apps Script change (JSON and CORS) | ₹0 |
| B5 | RSVP: version and token fields, duplicate handling | P1-24, P1-28, P1-29 | 🟢 | Duplicate rule needed: update existing vs add new | ₹0 |
| B6 | Guest can view and edit their RSVP | P1-26 | 🟡 | Needs lookup by token on the backend. localStorage alone fails across devices | ₹0 |
| B7 | Admin view of RSVPs with totals per day and version | P1-27 | 🟢 | Sheet formulas or a pivot sheet is enough | ₹0 |
| B8 | Per-version link previews | V-03 | 🟢 | Preview image must be one of the existing images | ₹0 |
| B9 | Privacy note on form | P1-30 | 🟢 | Wording | ₹0 |
| B10 | Real-phone test (iOS, Android, WhatsApp browser) | X-21 | 🟢 | Needs devices | ₹0 |
| B11 | Send links to 500 guests | n/a | 🟡 | WhatsApp broadcast has limits (list of 256, recipients must save your number). Personal sending in batches works, or use a free bulk-sender tool | ₹0 (manual) |

**Phase 1 cost:** ₹0 on the free stack. Optional domain about ₹1,000.

### C. Phase 2: Travel and guest care

| ID | Task | Spec | Feasibility | Problems | Cost |
|---|---|---|---|---|---|
| C1 | Backend for guests, travel and assistance data (Supabase or Sheets) | C-04, X-11 | 🟡 | Sheets works for 500 rows but has no real login. Supabase is cleaner | ₹0 |
| C2 | Guest access gate by token | P2-01 | 🟢 | Token leaks if a link is forwarded. Accept for a wedding, or add a short code | ₹0 |
| C3 | Station transfer info page | P2-02 | 🟢 | Needs station name, timings and pickup points | ₹0 |
| C4 | Commute request form | P2-03 | 🟢 | Train delays. Include a note and a contact number | ₹0 |
| C5 | Arrival and departure plan form for all guests | P2-04, P2-10 | 🟢 | Guests may not fill it in. Reminders by the family | ₹0 |
| C6 | Special assistance flags | P2-05 | 🟢 | Sensitive health data. Keep minimal and visible to the team only | ₹0 |
| C7 | Wedding team directory with tap-to-call and WhatsApp | P2-06, P2-07 | 🟢 | Phone numbers must not sit in the public repo. Serve after token check | ₹0 |
| C8 | Admin dashboard: arrivals and departures by hour, commute list | P2-08, P2-09 | 🟡 | In Sheets it is a pivot view. A custom page needs admin login | ₹0 |
| C9 | Stay info and announcements | P2-11, P2-12 | 🟢 | Announcements need an easy edit path (Sheet row or JSON file) | ₹0 |
| C10 | Reminders to guests to submit plans | n/a | 🟡 | WhatsApp Business API is paid and needs approval. Use manual WhatsApp or SMS | ₹0 manual. SMS about ₹0.15–0.25 per message, so about ₹100–150 for 500 guests (verify) |
| C11 | Creative additions (to be discussed) | P2-13 | 🟡 | Scope creep | TBD |

**Phase 2 cost:** ₹0 on free tiers. Up to about ₹150 if you send SMS reminders.

### D. Phase 3: At the venue

| ID | Task | Spec | Feasibility | Problems | Cost |
|---|---|---|---|---|---|
| D1 | Interactive venue map as inline SVG (no new image files) | P3-01 | 🟡 | Needs a floor plan or site layout from the resort, and someone to draw it. Largest design effort | ₹0 (time), or about ₹3,000–10,000 if you hire a designer |
| D2 | Room wayfinding from map | P3-02 | 🟡 | Needs the resort's room numbers and layout | ₹0 |
| D3 | Nearby places page | P3-03 | 🟢 | Text and map links only. No photos allowed under the image rule, so use icons | ₹0 |
| D4 | Tamil and Gujarati tradition pages | P3-04, P3-05 | 🟢 | Content writing and translation review | ₹0 |
| D5 | "From the couple" section | P3-06 | 🟢 | Content from the couple | ₹0 |
| D6 | Gallery: Drive folder link, access request form, upload how-to, request list for the team | P3-07 to P3-10 | 🟢 | Manual approval by the team. Drive storage cap. Guests need a Google account. See section 4 | ₹0, or about ₹130 per month if extra Drive storage is needed (verify) |
| D7 | Room list, check-in and occupancy admin | P3-10a, P3-11 to P3-14 | 🟡 | Needs a real database with concurrent writes. Sheets can double-book. Needs a rooms table from the resort. Admin login required | ₹0 on Supabase free tier |
| D8 | Walk-in guest room allotment | P3-13 | 🟡 | Admin must be able to add a guest who has no token | ₹0 |
| D9 | Offline support (service worker, upload queue) | P3-15 | 🟡 | iOS Safari background upload is limited. Queue only works while the page is open | ₹0 |
| D10 | Load test and dry run at the venue | X-21 | 🟡 | Needs a visit or a remote test with a few guests | ₹0 |

### E. Operations (all phases)

| ID | Task | Spec | Feasibility | Problems | Cost |
|---|---|---|---|---|---|
| E1 | Backups and CSV export before each phase | X-13 | 🟢 | Easy to forget. Add to checklist | ₹0 |
| E2 | Quota monitoring | X-20 | 🟢 | Check weekly | ₹0 |
| E3 | Rollback plan per phase | X-22 | 🟢 | Use git tags and the phase switch | ₹0 |
| E4 | Post-wedding export and delete or archive | X-12 | 🟢 | Download the photos first | ₹0 |

## 4. Gallery (D6): decision made

The gallery is a Google Drive folder. Guests request access in the app, and the wedding team approves each request by hand. The app does not store or process photos.

**What this removes:** in-app uploads, storage and bandwidth cost, photo moderation code, and the dependence on the venue network for queued uploads. D6 moves from 🔴 to 🟢.

**What remains**
- Drive's own upload works on weak networks (the Drive app retries in the background).
- Free Google accounts hold 15 GB, shared with Gmail and Photos. Estimated volume is about 10–20 GB, so use a dedicated account and, if needed, a Google One plan (about ₹130 per month for 100 GB, verify).
- Access requests go through the same backend as the RSVP (a Sheet is enough). The team adds the emails to the folder's sharing list. Granting 100+ individually is slow, so ask the team to batch it, or use a Google Group.
- Guests need a Google account. Those without one cannot upload, so offer a fallback such as sending photos to the team on WhatsApp.
- Day 1 and Day 2 subfolders keep photos organised. Drive gives uploaders the Editor role, which also lets them delete or move files. If the team is uneasy about that, use a Google Form with a file-upload question instead. It lets guests add photos but not delete any, and files land in the owner's Drive. Guests must sign in to Google either way.
- The app shows a gallery link only after the guest's access request, and the folder itself is private.

## 5. Cost summary

Assumes 500 guests, 1 Jan to 15 Mar 2027, current free tiers hold.

| Item | Low | Likely | High |
|---|---|---|---|
| GitHub Pages hosting | ₹0 | ₹0 | ₹0 |
| Google Sheets + Apps Script (Phase 1) | ₹0 | ₹0 | ₹0 |
| Custom domain (1 year) | ₹0 (use github.io) | ₹1,000 | ₹1,500 |
| Supabase or Firebase (Phases 2 and 3 data) | ₹0 | ₹0 | ₹4,200 (Pro for 2 months) |
| Photo storage (Google Drive) | ₹0 | ₹0 | ₹400 (3 months of Google One) |
| SMS reminders (optional) | ₹0 | ₹150 | ₹500 |
| Map designer (optional) | ₹0 | ₹0 | ₹10,000 |
| **Total** | **₹0** | **about ₹1,000–1,500** | **about ₹16,000** |

Main cost drivers: whether you pay a designer for the venue map and whether you need extra Drive storage. Everything else stays free at this scale. Traffic is small: 500 guests visiting several times is a few thousand page views, far below any free-tier limit.

## 6. Suggested build order

1. **By 15 Dec 2026:** A1–A6, B1–B10. Finalise the backend decision. Test links with 10 family members.
2. **1 Jan 2027:** Send Phase 1 (B11). Send a reminder around 6 Jan. RSVP closes **10 Jan**.
3. **Jan 2027:** Build C1–C9. Collect the room list and floor plan for D1, D2, D7.
4. **10 Feb 2027:** Release Phase 2. Collect travel plans and commute requests.
5. **Feb to early Mar:** Build D1–D9. Prepare the room list. Dry-run check-in with the team.
6. **By 8 Mar 2027:** Phase 3 feature-complete and tested. **Release 12 Mar.**
7. **13–14 Mar 2027:** Wedding. Team handles check-in and Drive access requests.
8. **15 Mar 2027:** E4, export and archive.

## 7. Risks to track

- Resort floor plan and room list may arrive late, which blocks D1, D2, D7.
- Content (translations, contacts, FAQ) is the usual cause of delay, more than code.
- Free-tier quota or pause rules change. Check the provider pages in December.
- Guests forwarding personal links to people who were not invited.
- Poor network at the venue on the busiest days (not yet confirmed).
- Phase 3 goes live on 12 Mar, one day before the wedding. Guests will have little time to open it, and room check-in must work on the first try. Build and test by 8 Mar, and send the Phase 3 link to the team earlier.
- The RSVP window is 10 days (1–10 Jan). Plan reminders and a manual way to add late replies.
- Granting Drive access by hand can pile up during the wedding days. Assign one team member.

## 8. Domain decision: `github.io` or a custom domain

Hosting is free either way. GitHub Pages charges nothing for either option, so the only cost is the domain registration.

| | `username.github.io/repo` | Custom domain (e.g. `nivedita-zeel.in`) |
|---|---|---|
| Cost | ₹0 | About ₹700–1,500 for one year. Check the registrar's renewal price, which is often higher than the first year |
| Link shared with 500 guests | Long and shows your GitHub username and repo name | Short and easy to type, remember and read out |
| Privacy of identity | Your GitHub username is visible in every link | No GitHub name shown. Registrars usually hide your WHOIS details for free (check) |
| Protection of guest data | No difference | No difference |
| Moving host later | Links break | Links keep working. Only DNS changes |
| Extra work | None | About 30 minutes of DNS setup. HTTPS is free through GitHub Pages |
| After 15 Mar | Stays online | Lapses unless renewed. Guests may want the photos link, so keep it for a few months |

**Privacy:** a domain does not protect guest data. Privacy comes from three things:
1. Keep contacts, travel, room and RSVP data in the backend, behind guest tokens, not in the repository.
2. A free GitHub Pages site requires a public repository. Anyone can read the code. A private repo with Pages needs a paid GitHub plan. Another free host (such as Cloudflare Pages) can serve a private repo, if you want the source hidden.
3. Public pages mean anyone with the link sees the invitation, event times and venue. The guest-only content (Phases 2 and 3) must be gated.

**Recommendation:** buy a custom domain for one year if about ₹1,000 is acceptable. It gives a cleaner, more trusted link in WhatsApp, hides your GitHub username, and lets you change hosting without breaking sent links. If you prefer ₹0, use `github.io` but create the site under a neutral GitHub account or organisation, since the username shows in every link. Both options are equal for privacy of guest data.

The domain must be bought before **15 Dec 2026**, because the links go to guests on 1 Jan and cannot change afterwards.

## 9. Repository note

If `docs/` is pushed to the public repo, `SPEC.md` and `TASKS.md` become public pages too. They hold no guest data, but they do describe plans and contain internal notes. Either keep them out of the repo (add `docs/` to `.gitignore`) or accept that they are public. Never put team emails, phone numbers or guest lists in them.
