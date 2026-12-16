# The first run's edges, error states and the second clock (#686)

These are the build files for the 19 boards in the canvas row titled "Edges, errors and the second clock". The canvas holds the source, so these files are kept only as a record of how the boards were made.

- `patch.py` adds the props that draw the new states:
  - `First.dc.html`: an `ended` step for a join link that expired, was used or was cancelled, and a `web` first run with no push ask.
  - `Together.dc.html`: a `mode` prop for an error, offline or the second clock.
  - `Plan.dc.html`: a `mode` prop for offline or the second clock.
- Each new board is a small wrapper that `dc-import`s one of those components with the props set. `Email-code` and `Plans-errors` are drawn on their own.

After sign-off, the owner made three changes. They were applied straight to the canvas, not through `patch.py`:

- The second clock reads "19:00 ICT (12:00 WET)": the city's time and zone first, the device's time in brackets.
- A check-in tapped offline is saved and sent once there is signal.
- "Try again" is a full button.
