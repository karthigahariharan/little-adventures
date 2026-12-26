# Little Adventures

Run python3 -m http.server 8000 and open http://localhost:8000. Test with node test-weekend.cjs (Node 20+). Static deployment needs index.html and ideally weekend.json. No API tokens.

## Weekend discovery
A separate scheduled ChatGPT task researches public Washington events for Saturday and Sunday on Thursdays. The repository itself does not execute an LLM. A run needs web and GitHub access. Its only publication target is weekend.json. If a write fails, update the JSON manually from verified organizer listings. No private details belong in this public feed.

The client checks the GitHub raw file first, then same-origin JSON, with cached and embedded editions for offline use. A cached edition can outlive a failed refresh. The edition date is displayed. Only remaining weekend events are shown. Dates, times and availability should be confirmed with organizers. No tickets are reserved.

Keep the schema in weekend.json. Use Pacific dates (YYYY-MM-DD), 24-hour start and end (empty when missing), numeric adult admission in USD or null, zero only for confirmed free admission. Use one record per time per date. Classes are specific dated sessions. Flexible class suggestions live under Classes. The optional python3 refresh.py utility is a legacy basic calendar scanner for the Events tab and edits index.html. It is not the weekly agent.

## Selection
Filters apply before scoring. Travel is grouped by area from Kirkland, not computed driving time. Adult prices exclude taxes, fees, transport and group costs. Start time windows don't guarantee end times. The app uses Open-Meteo's Kirkland daily maximum precipitation probability as a local planning hint, not a destination forecast. At 50% or above it penalizes outdoor picks. City, topic, duplicate title and previously planned activity penalties encourage variety. A different indoor alternative is preferred. Plans and filters stay in browser storage. No calendar access, bookings or automatic invitations.
