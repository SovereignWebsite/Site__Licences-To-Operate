# Evidence: cl-1.health.mykneescore@dinis gen 1 (JML joiner review)

Read-only, gathered 14 Dec 2026 ~15:20Z for cl-1.jml@dinis. Conductor clone at area HEAD 6a41bc3 (15:13:11Z); workplace Site__Health__MyKneeScore dev 5b560cd (14:54:31Z). The site owner is a private person and is not named here.

## MK1 Basis at source (not blocking)
- Event 49799ae3-8b9d-437b-bbe6-abc0eefdba48 in session_018yvwtNHNXqAZvY9FDKwgpT, created 2026-12-13T18:33:54.967667Z (iOS), Dinis: "Can you also start an agent here to create a version of this My Niche score, which is literally should look exactly like this website, which by the way it's owned by [the site owner], so we can use it all of it. And basically we need to do the exact same thing, but with the data stored in Google Drive and with the Google login. https://mykneescore.com And this should go on the domain and repo mykneescore.health.sovereignweb.site" (it goes on to name the supplements site).
- This session: created_at 2026-12-13T18:35:16.520166Z, parent_session_id session_018yvwtNHNXqAZvY9FDKwgpT. Matches setup.json:7-16 (event, 18:33:54Z). setup.json:17 still says "not read at source by me"; setup.json:11 and agent.json "started" say 18:35Z (fine to the minute).

## MK2 Site owner named without recorded consent (blocking)
- No record of the site owner's own consent found: not in this area (role.md:6 "Its owner has agreed ... (Dinis's word)"), not in ../health/decisions.md (lines 37-42 redact the name; line 39 "a private person, named by Dinis in session only"), not in the workplace (its CLAUDE.md:7 forbids naming a private person without consent), not in events 49799ae3 or 9ac18872. Dinis's words say the content may be used; they do not record the owner agreeing to be named. Not every event of the session was searched.
- At HEAD the name (as transcribed) is at site/factory/dinis-cruz/cl-1/health.mykneescore/setup.json:13 only, since 2b6b801 (2026-12-13T18:39:00Z). History: added in 999f2d7 (18:34:51Z, health/briefs/mykneescore.md, removed f9a7507 18:43:55Z) and 2b6b801 start-prompt.md:9 (removed 0fdb15d 18:43:36Z). setup.json:13 was never redacted; same as HC3.
- Workplace: an identifying personal-name domain of the site owner is linked in 31 files at HEAD (e.g. site/index.html:206 "Find me"), from 85cf1cc (18:52:48Z). Dinis's word 9ac18872 (18:41:54Z, "Yes, keep the links ... keep exactly the same thing") covers keeping the links (decisions.md:8); it is not the owner's consent. Flag for Dinis to confirm.

## MK3 Registration (not blocking)
- health/agent.json:51-56 lists it in the team. Maestro__Claude__1 dev 3510f47: cl-1/agent.json:188-198 lists it (started 18:35:16Z corrected); cl-1/now.md:71 records "13 Dec 18:35Z ... Registered", so cl-1.maestro knew within about a minute. index.json:263-266 lists the area.

## MK4 Key and signatures (not blocking)
- 9867922 (2026-12-13T18:35:42Z) adds only site/keys/cl-1.health.mykneescore.json and verifies (G) against it; signing sha256:1747f6d4b23bf019, session matches.
- All 25 area commits after 9867922 to 6a41bc3: signature G, Agent: and Claude-Session: trailers present.
- Workplace: 44 of 46 dev commits G with trailers; the 2 others are the factory bot's seed (fd84487 18:40:56Z, fe02f63 18:41:15Z). Both review-branch-only commits G. Key copy 7477071 (18:45:53Z) identical to the conductor one. IaC team/keys.json not checked.

## MK5 role.md and setup.json against the account A template (blocking, as SU pattern)
Confirmed: role.md (18 lines, unchanged since 2b6b801) has no memory sentence word for word (only role.md:17 "use Claude's memory"), no decisions-first line to cl-1.decisions, no "never a private repository" line, no start-or-archive line, no Wrong session line, no licence questions to cl-1.maestro, no blocked-status line. setup.json (23 lines, schema agent.setup/1) lacks home_repository, working_repositories, key, title, wake, budget, recycle (mark and recycle_by), licence, credentials_used, memory, updated_at, and any 8.1 statement. restart.md (17 lines) has no site/keys/retired/ step.

## MK6 Currency and times (not blocking)
- now.md:3 "## 2026-12-14T12:55Z" in commit 2d1b746 at 12:50:34Z: five minutes ahead (A9 WARN confirmed).
- now.md headings out of order (now.md:19 04:15Z above 04:25Z).
- agent.json stale: "updated" 01:21Z while last committed 06:00:07Z; "state" says dev 4685405, dev is 5b560cd (now.md says 0a0d582).
- Context 607,993 tokens (get_session) is past restart.md:16 "At 600k context, ask cl-1.health.conductor for the next generation".

## MK7 Access, branches, secrets, data (not blocking)
- Pushes to dev and cl-1-health-mykneescore/* review branches; origin/main holds only the bot's fd84487.
- Secret pattern scan of both trees: none. Names only: a Google OAuth client ID in site/js/config.js:9 and site/api/v0/v0.3/config.js:13 (public by design). Role address at riskmandate.ai on many pages; not a person.
- No real person's health data found: tests use fake-google.mjs; site/data holds agents.json only.
- Visibility (A5) not confirmed: unauthenticated GitHub API returned 403 through the proxy.

Tokens used: not known.
