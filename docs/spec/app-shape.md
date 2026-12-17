# The app's shape

From [The app's shape](https://github.com/shrujancheruku/issho/issues/560), amended by [Finding leads on a schedule](https://github.com/shrujancheruku/issho/issues/568) and [The v2 glossary and domain model](https://github.com/shrujancheruku/issho/issues/569). The four layouts the owner judged are in the [record](https://github.com/shrujancheruku/issho/blob/prototype/the-apps-shape/docs/prototypes/the-apps-shape.md) on the unmerged `prototype/the-apps-shape` branch.

The visual identity stands from v1. The combination below was agreed from four rough layouts and was not itself drawn; individual screens, the first-run flow and the screens the site's story borrows are not yet specified.

## Tabs

**Together**, **Plans**, **You**. The owner and insiders get a fourth, **Making**; members never see it.

## What opens first

Plans when the person has nothing in play (including a visitor with no account); otherwise Together.

## Together

Everything of the person's.

- A **"Needs you"** block sits on top: each thing that needs an answer is a card answered in place (an invitation, an offered seat, "still going?", "keep waiting?", a crew offer or proposal).
- Below it, everything else is **ordered by time, not by type**: outings on their date, the day a signup will hear, the day feedback closes.
- The tab carries a count of what needs an answer. This is how the app works with no inbox.
- **Crews** are part of Together, with no tab of their own. A crew's screen opens on its room with any live proposal pinned.

## Plans

The city's list, the same for a visitor and a member, with the three filters above it: area, "up to" a price, and activity type ([People](people.md#finding-plans)).

The **activity types** are Make, Move, Play, Walk, Learn and Watch.

## The outing is the plan's page plus a private strip

- The strip holds the date and time, the languages the group shares, the group (with the "you met at" marker), the stage, and check-in.
- Below it is the plan exactly as anyone sees it. A plan is never drawn on a second screen, and a plan the person has signed up to shows its state ("you signed up, hear by") on the same page.
- **Chat is a pane within that screen**, and within a crew's screen. There is no list of chats.
- "Propose to a crew" is on every open plan's page, for someone in at least one crew. A visitor, someone in no crew, and a plan that opens again soon don't show it.

## You

One list, in this order: the profile; join links; the "only women and non-binary people" setting (shown only to someone eligible); the one nudge switch and the room mutes; the city and display language; "Suggest a place or an activity", "Contact Issho" and the code of conduct; then "Sign out" and "delete my account".

- The profile's fields open the first run's questions, each with "Save". The date of birth is shown but can't be changed.
- The room mutes list only rooms that can still send messages.
- City, display language and "delete my account" open as sheets; deleting states what goes and what stays before the one button.
- A waitlisted person's You has only the city and display language, "Suggest a place or an activity", "Contact Issho", the code of conduct, "Sign out" and "delete my account".

## Making

The one plan editor, vouching, re-checks due and doubted pieces, the maker's plans and pieces, and the city's leads list, where the owner and insiders take, dismiss or vouch a lead and run the lead search by hand.

- **The tab** is a fourth tab for the owner and insiders, in this order: to do (doubted pieces, re-checks due, weather decisions and failed checks), their plans with each one's state, their pieces, and the city's leads.
- **The editor** shows the route as a meeting point, then legs and stops in order. Stops are dragged to reorder, and each leg opens a sheet for its mode, its minutes and whether it runs along a vouched stretch. A leg that fails a check is flagged where it is. The editor saves as you go; on a plan that has opened, members see no change until it is approved again, and changing the stops sends it back to review. The cost is the pieces' costs added up and is changed only by re-checking a piece.
- **When and who:** the maker turns on every part of the day the plan works in, and each part has its own meeting time that the stops' times follow. Parts that the pieces' hours rule out are greyed out.
- **Sending for review** shows the five accuracy checks before it is sent.
- **Vouching** starts from a choice of the four piece types, each with its own form. A food stop can be vouched as eaten there or from two local sources, each worth half a vouch. A lead is vouched from the leads list, so its source is kept.
- **A re-check** shows why the piece is doubted, the plans it holds closed, and its recorded facts, each with a Change button. It ends with "I went: it's as recorded" or "It's closed for good".
- **An outing's page** is where the owner or an insider changes a set outing, makes the weather decision and resolves a failed check.
- **The leads list** starts with running the search (hidden until the lead search is built), then lists taken leads (by whom), suggestions, leads found by search, and a count of dismissed ones. A lead is taken ("I'll visit"), vouched or dismissed with a reason.

## Accepted as drawn

- **A signup** is a sheet over the plan: a grid of days and parts of the day, filled in from last time. The profile questions come before it the first time only.
- **Push permission** is asked on the screen that confirms the first signup.
- **States are one line** at the top of Together and of the plans list, never a page: waitlisted, a city on a break, paused, and the "get the app" line in a phone browser. "No group formed, keep waiting?" is a "Needs you" card.
- **In a browser** a visitor sees the plans in columns with "Sign in" and "Join the waitlist" and no tabs; signed in, the top bar carries the same sections. A plan's page is the whole plan and one button. A waitlisted person sees the plans and the one status line.

## Rejected

- **No tabs:** crews had no home but a sheet, and a dock hid all but the next thing.
- **A Crews tab:** empty for most people for weeks.
- **A messenger, where the room is the outing:** no room exists before an outing is set, so the loop would split across two tabs; it also puts talking, not going out, at the centre.
