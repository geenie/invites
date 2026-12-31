# Wedding Invitation Web App: Specification

Nivedita & Zeel · 13–14 March 2027 · Kings Resort, Virpur, Gujarat
Hosting: GitHub Pages (static). Audience: about 500 guests, mobile first, desktop supported.

Use the checkboxes to track coverage. `[ ]` means not yet covered by the design or build. Tick an item only when it is designed and built.
Requirement IDs (e.g. `P1-03`) are referenced from `TASKS.md`.

## 0. Constraints

- [ ] **C-01** Images and videos in `img/` are never modified, renamed, compressed or replaced. Only layout, CSS, markup and script change.
- [ ] **C-02** One codebase serves all three versions and all three phases.
- [ ] **C-03** Works on mobile (360 px wide and up) and desktop. Mobile is the primary target.
- [ ] **C-04** Hosted on GitHub Pages. Anything dynamic runs on an external free-tier service.
- [ ] **C-05** Phased release: Phase 1 live on 1 Jan 2027. Phase 2 and Phase 3 are switched on later without redoing earlier work.
- [ ] **C-06** The site stays usable (invite, events, venue) when a phase 2 or 3 service is down or has no network.

## 1. Versions of the invitation

| Version | Sender | Audience | Language |
|---|---|---|---|
| **Bride** | Nivedita's family | Tamil side guests | English + Tamil for Tamil traditions |
| **Groom** | Zeel's family | Gujarati side guests | English + Gujarati for Gujarati traditions |
| **Colleagues** | Nivedita & Zeel together | Their colleagues | English only (to confirm) |

- [ ] **V-01** Bride and Groom versions share the same content except the tradition text. Bride shows Tamil + English. Groom shows Gujarati + English.
- [ ] **V-02** Colleagues version is sent by the couple. Tone, greeting and sender line are adapted. Colleagues can attend both days or either day, so the RSVP and event list match the other versions. Colleagues also get Phases 2 and 3.
- [ ] **V-03** Each version has its own link and its own WhatsApp/social link preview (title, description, preview image).
- [ ] **V-04** Each response records which version it came from.
- [ ] **V-05** Version content (text, sender line, languages, which sections are on) lives in data files, not scattered through the markup.
- [ ] **V-06** Tamil and Gujarati text renders correctly on iOS, Android and desktop browsers, with fonts that support both scripts.
- [ ] **V-07** Tamil and Gujarati text is machine translated, then validated by human reviewers before launch. Ceremony terms (e.g. Kannikadhanam, Hasta Milap) are checked closely.

## 2. Phase 1: Invitation and RSVP (live 1 Jan 2027)

### 2.1 Invitation content
- [ ] **P1-01** Hero with couple names, dates, venue and personalised guest greeting.
- [ ] **P1-02** Live countdown to 13 March 2027, 8:00 AM IST.
- [ ] **P1-03** Story section: two cultures, one celebration.
- [ ] **P1-04** Two-day event timeline (Day 1 and Day 2) with times, descriptions and traditional names.
- ~~**P1-05** Add-to-calendar for a single event and for all events.~~ Removed by request.
- [ ] **P1-06** "Happening now" and "Up next" markers on the day.
- [ ] **P1-07** Venue section with address and map link (Google Maps, Apple Maps).
- [ ] **P1-08** Share-this-invitation button (native share, with link-copy fallback).
- [ ] **P1-09** Section navigation: top bar on desktop, bottom dock on mobile.
- [ ] **P1-10** Dress guide per event (text only).
- [ ] **P1-11** Good to know / FAQ (weather, children, parking, food, photography).
- [ ] **P1-12** Footer with closing blessing and family sign-off.
- [ ] **P1-13** Bride version: a listen button next to each Tamil event name speaks it aloud (recorded file if provided, otherwise the device's Tamil voice; hidden if neither is available).
- [ ] **P1-14** Opening: a "tap to open" gate (maroon doors with a seal) reveals a one-screen hero on phones: blessing, names, couple, date and venue visible without scrolling. Shown once per browser session, skipped for deep links.
- [ ] **P1-15** Background music: "Ritha Dhamava" (YouTube video 8IYOV3REzs8) plays audio only, looping at 40% volume, started by the tap on the gate. A round button mutes or unmutes it and remembers the choice. It pauses when the tab is hidden and lowers while a Tamil name is spoken. Note: the hidden player goes against YouTube API terms (decision taken by the owner).

### 2.2 RSVP
- [ ] **P1-19** RSVP closes on **10 Jan 2027**. The form shows the deadline and a closed message afterwards (the couple can still add late responses by hand).
- [ ] **P1-20** Guest enters name and chooses: attending or not attending.
- [ ] **P1-21** Guest chooses which days they attend: Day 1, Day 2 or both.
- [ ] **P1-22** Guest enters the number of people in their party.
- [ ] **P1-23** Guest can leave a message for the couple (optional).
- [ ] **P1-24** Each RSVP is stored (timestamp, name, attending, party size, days, message, version, token).
- [ ] **P1-25** Guest sees a clear confirmation, or a clear error with a retry. A failed submission never shows as success.
- [ ] **P1-26** Guest can come back and see or change their earlier RSVP.
- [ ] **P1-27** Couple/admin can view all RSVPs, with totals per day and per version.
- [ ] **P1-28** Personalised link (`?guest=` or a guest token) pre-fills the guest name and greeting.
- [ ] **P1-29** Spam and duplicate protection on RSVP submission.
- [ ] **P1-31** RSVP messages are visible only to the family and admin team. No page of the site displays them.
- ~~**P1-30** Privacy note on the form.~~ Removed by request. Messages remain private to the family and team (P1-31).

## 3. Phase 2: Travel and guest care (release **10 Feb 2027**)

- [ ] **P2-01** Guest access: only invited guests see phase 2 content (personal link or access code).
- [ ] **P2-02** Transfer information for **Virpur railway station**: distance, drive time, pickup point and timings. The wedding team arranges the vehicles.
- [ ] **P2-03** Guest requests a commute to and from the station (arrival or departure, date, time, train name and number, passengers).
- [ ] **P2-04** Guest submits arrival and departure plan (mode, date, time, place), including guests who do not need a commute.
- [ ] **P2-05** Guest flags special assistance needs (elderly, wheelchair, medical, dietary, ground-floor room).
- [ ] **P2-06** Directory of the wedding team: name, role, area of help, tap-to-call and WhatsApp.
- [ ] **P2-07** Team contacts are grouped by need (arrival and transport, elderly care, rooms, food, emergencies).
- [ ] **P2-08** Admin view: all arrivals and departures by day and hour, commute requests, assistance needs.
- [ ] **P2-09** Admin can export arrival, departure and commute data (CSV).
- [ ] **P2-10** Guest can edit their travel plan until a cutoff date.
- [ ] **P2-11** Stay information: check-in and check-out times, what to bring, resort amenities.
- [ ] **P2-12** Announcements area for last-minute updates (e.g. schedule changes).
- [ ] **P2-13** Creative additions to be decided (placeholder for later discussion).

## 4. Phase 3: At the venue (release **12 Mar 2027**, one day before the wedding)

- [ ] **P3-01** Interactive venue map with halls, dining, parking, rooms and facilities.
- [ ] **P3-02** Wayfinding: guest finds their room and directions to it from the map.
- [ ] **P3-03** Nearby places to visit after the wedding (name, distance, short note, map link).
- [ ] **P3-04** Tamil traditions: short explanations with interesting facts.
- [ ] **P3-05** Gujarati traditions: short explanations with interesting facts.
- [ ] **P3-06** "From the couple": things they want to share (story, playlist, notes).
- [ ] **P3-07** Photo gallery is a shared **Google Drive** folder. The app shows a "Request access" form (name, Google email, phone). The wedding team grants access by hand.
- [ ] **P3-08** The app links to the Drive folder with a short how-to for uploading from a phone, organised by Day 1 and Day 2 subfolders.
- [ ] **P3-09** Wedding team has a list of pending and granted access requests.
- [ ] **P3-10** After the wedding the team downloads the Drive folder as the archive.
- [ ] **P3-10a** The room list is created and owned by this app (prepared before Phase 3). It holds room number, type, floor, capacity and status.
- [ ] **P3-11** Room check-in: guest (or the desk) marks arrival and records the room number.
- [ ] **P3-12** Admin view of room occupancy: occupied, vacant, allotted, checked-out.
- [ ] **P3-13** Admin can allot a room to a new or walk-in guest on arrival.
- [ ] **P3-14** Guest sees their allotted room and check-in status.
- [ ] **P3-15** Venue features work on weak or no network at the resort (cached map and content, queued uploads).

## 5. Cross-cutting requirements

### Design and UX
- [ ] **X-01** Keeps the maroon, gold and ivory visual identity and the existing animations.
- [ ] **X-02** Touch targets at least 44 px. Text readable without zoom.
- [ ] **X-03** Respects reduced-motion settings.
- [ ] **X-04** Accessible: contrast, keyboard use, labels, focus states, screen reader landmarks.
- [ ] **X-05** Loads fast on mobile data. Phase 2 and 3 code is loaded only when needed.
- [ ] **X-06** Navigation scales as phases add sections (grouped menu, not a longer dock).
- [ ] **X-07** Phase switches are controlled by one setting, so a section can be turned on or off without code edits.

### Data and security
- [ ] **X-10** No secrets, admin passwords or private phone numbers in the public repository, except contacts the family chooses to publish.
- [ ] **X-11** Admin pages are for the wedding team only and require authentication. Guest data is not readable through public URLs.
- [ ] **X-12** Guest data is deleted or archived after the wedding (date to confirm).
- [ ] **X-13** Backups or exports of RSVP, travel and room data before each phase launch.

### Operations
- [ ] **X-20** Monitoring of the data backend's free-tier quotas.
- [ ] **X-21** A test run on real phones (iPhone Safari, Android Chrome, in-app WhatsApp browser) before each phase.
- [ ] **X-22** A rollback path for each phase (turn the phase off, restore previous version).

## 6. Timeline (proposed)

| Date | Milestone |
|---|---|
| 1 Jan 2027 | Phase 1 live, invites sent to about 500 guests (3 versions) |
| About 6 Jan 2027 | RSVP reminder to non-responders |
| 10 Jan 2027 | Final RSVP date |
| 10 Feb 2027 | Phase 2 live (travel, team contacts) |
| 12 Mar 2027 | Phase 3 live (map, traditions, check-in, gallery link) |
| 13–14 Mar 2027 | Wedding. Gallery uploads and room check-in in use |
| 15 Mar 2027 | Project end. Data export, then archive or delete |

## 7. Decisions made

| Question | Answer |
|---|---|
| Colleagues attendance | Both days or either day, same as the other versions |
| Admin users | Wedding team only |
| Final RSVP date | 10 Jan 2027 |
| Phase 2 / Phase 3 release | 10 Feb 2027 / 12 Mar 2027 |
| Railway station and vehicles | Virpur railway station. The wedding team arranges the vehicles |
| Room list | Owned by this app, prepared for Phase 3 |
| Gallery | Google Drive folder. Guests request access. The team grants it by hand |
| Colleagues and Phases 2 and 3 | Colleagues get all phases, same as the other versions |
| Admin team size | 3–4 people, all with Google accounts (emails are kept outside the repository) |
| RSVP messages | Private to the family. Never shown on the site |
| Translations | Machine translation (Google Translate), then validated by human reviewers |
| Room count and floor plan | Ready by 5 Jan 2027 |

## 8. Open questions

1. **Venue network:** is there Wi-Fi or reliable mobile data at Kings Resort? (To be confirmed.)
2. **Domain:** `github.io` or a custom domain. Recommendation is in `TASKS.md` section 8. Needs your decision.
3. **Translations:** confirm the names of the human reviewers (one for Tamil, one for Gujarati) and a review date before 15 Dec 2026.
4. **Admin accounts:** collect the Google account emails of the 3–4 team members (keep them out of the repository).
