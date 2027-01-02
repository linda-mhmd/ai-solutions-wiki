---
title: "AI Events Worldwide"
description: "AI conferences, local groups and open calls for speakers around the world. Facts and a link to each organiser's own page, checked one by one, for people and for AI agents."
date: 2026-12-23
last_updated: 2027-01-01
type: events
listed_without_pages: true
dataset_file: /events/events.json
outputs: ["HTML", "EventsJSON"]
---

## How this list is made

**What is on it.** AI conferences, community days, local groups and open calls for speakers around the world. The list started in Europe in December 2026. In Austria, where Linda's groups meet, it also has tech groups, community days and conferences on other topics, such as cloud, DevOps, programming languages, security and open source, where the organiser's own page shows a recent event. A group whose only page is on Meetup, Eventbrite or LinkedIn is on it only when Linda Mohamed has read that page herself or the organiser has given the facts, because no AI agent opens those sites for this list (see below). Groups and conferences by and for women carry the topic "Women in tech". For each one: the name, the dates with the time zone, the city or "online", free or paid, who runs it (a community, a foundation, a company, a university), the topics, the deadline of a call for speakers (or "open all year", when a group's organiser keeps its call open), and a link to the organiser's own page.

**What is not on it.** No descriptions, no images or logos, and no names of speakers, hosts or attendees. The details are on the organiser's page, so read them there. Events that only invited or selected people can attend, and conferences where speakers pay to present, are left out.

**How each entry is checked.** One by one. For most entries, the organiser's own page is opened and the facts are read there. For Linda's own groups, Linda gives the facts as one of the organisers. Entries found by Claude Code, an AI agent, since 24 December 2026 are read twice: by the AI agent that found them, and by a second AI agent that opens the pages again and tries to prove each fact wrong. Every entry shows the date it was checked. Events change: check the organiser's page before you book a trip.

**Who opens which page.** Claude Code, an AI agent, opens the organiser's own pages, one page per event, and the call pages on Sessionize, pretalx, Conference Hall or the organiser's own site. It does not log in anywhere and does not use any platform's account access. We do not open Meetup, Eventbrite or LinkedIn pages with an AI agent, and in this repository Claude Code's web fetch is blocked for them. Those pages are opened by Linda Mohamed in her own browser, or an organiser gives the facts.

**Where entries are found.** Linda's own research, suggestions from organisers through the form below, community directories such as AI Tinkerers and the Agentic AI Foundation, web searches by Claude Code, an AI agent, for conferences, groups and calls on Sessionize, pretalx, Conference Hall and organisers' own sites, and community lists of conferences such as [Developers.events](https://developers.events/) (its data is under CC BY-NC 4.0) and [Confs.tech](https://confs.tech/) (MIT licence). Nothing is copied from these lists or directories. They are only where an event was first seen; the facts are then read on the event's own page. {{< events-sources >}} Each entry in [events.json](/events/events.json) says where it was found.

**Linda's groups.** An entry marked "Linda's group" is a group Linda Mohamed is involved in running, or an event of such a group.

**Not affiliated.** This list is not affiliated with the events, platforms or directories it links to.

**Who is responsible.** Linda Mohamed chooses what goes on the list and reviews every change before it goes live. Claude Code, an AI agent, helps to find events and to read their pages.

**Corrections and removal.** If you run an event on this list and something is wrong, or you want it removed, open the form below or write to [letstalk@lindamohamed.com](mailto:letstalk@lindamohamed.com).

## Suggest an event

Use the [event suggestion form on GitHub](https://github.com/linda-mhmd/ai-solutions-wiki/issues/new?template=event-suggestion.yml). It asks for the facts and a public link only. The form needs a GitHub account, and what you write in it is public on GitHub. Suggestions are checked on the event's own page before they go on the list.

## For AI agents

- Read [events.json](/events/events.json). One file holds every entry, with the date each one was checked and the time the file was built.
- The file is rebuilt once a day. Reading it once a day is enough.
- Please do not crawl the linked sites to rebuild this list. Follow a link only when your user wants that event.
- Field names follow [schema.org Event](https://schema.org/Event) where one exists: `name`, `startDate`, `endDate`, `eventAttendanceMode`, `location`, `isAccessibleForFree`, `inLanguage`, `url`.
- The list is also named in [/llms.txt](/llms.txt).
- The list is part of the wiki and shares its content licence, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

## Find more on your own

How meetups, conferences and calls for speakers work, and where to look for more: [Tech Meetups and Conferences](/basics/tech-meetups-and-conferences/).
