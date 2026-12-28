# DriveAware | Product brief
*Ambient temperature awareness during active navigation · Independent concept · Dec 2026*

**Proposal:** Make the current local outside-air temperature glanceable beneath the speed limit, and suppress it when fresh, location-relevant data cannot be obtained.

## Problem and evidence
On a recent Seattle-to-Portland drive, the proposer encountered ice after starting the trip without icy road conditions. Pre-departure weather does not necessarily represent conditions throughout a trip. Switching to a weather app while driving would create unnecessary interaction.

FHWA estimates that approximately 12% of vehicle crashes occurred in adverse atmospheric weather conditions in 2019–2023 (annual average). This illustrates the broader relevance of weather awareness; it does not establish the effectiveness of this feature. A temperature indicator cannot detect ice, and roads can remain icy above freezing.

## MVP / requirements
- Show current estimated outside-air temperature directly below the speed limit in active navigation. Support °C and °F.
- Update with location and timely weather samples. Optionally use a small, non-blocking cold cue near or below freezing; distinguish it by symbol/text as well as color.
- Hide immediately if connectivity is lost, or if a required sample is missing, stale, invalid or no longer location-relevant. On reconnect, remain hidden until a new valid sample is received.
- Do not require gestures, prompts, pop-ups or switching apps. Preserve the priority of core navigation instructions.
- Evaluate the same behavior on phone, CarPlay and Android Auto, with platform-specific UX/safety review.
- Never imply that a road is safe or that the feature has detected ice.

## Acceptance criteria
| Input state | Required behavior |
|---|---|
| Valid, local, current sample | Show a labeled temperature |
| Near/below freezing | Optional subtle cue; no claim of ice |
| Offline or unavailable | Hide, even if cached sample exists |
| API failure, invalid, stale, or nonlocal sample | Hide |
| Reconnected but no fresh response | Stay hidden |
| New valid response | Restore immediately |
| Unit changes | Respect user preference without extra navigation interaction |

## Feasibility / safeguards
Apple WeatherKit and Google Weather API already expose location-based current weather data; no assumption is made about either app's internal systems. Production must validate observation timestamps, location relevance, uncertainty, refresh cadence, energy/data use, provider terms, privacy, and platform guidelines. Demo thresholds (10 min, 5 km, near-freezing cue ≤3°C) are not production specifications.

## Evaluation
Run a parked or simulated usability test comparing navigation with and without the indicator. Measure time to identify outside temperature; recognition of cooling; confusion between air and road temperature; missed navigation instructions; distraction/glance duration; and whether participants understand the missing indicator. Validate that invalid/stale samples are never rendered in deterministic and randomized transition tests. Do not claim crash reduction without appropriate outcome evidence. Recruit consenting drivers familiar with winter travel; avoid testing while actually driving.

**Non-goals:** weather forecasts along the entire route, road temperature sensing, ice detection, driving recommendations, turn-by-turn functionality, or replacement of existing road hazard alerts.

## Sources
- FHWA Road Weather Management Program, https://ops.fhwa.dot.gov/weather/roadimpact.htm
- NWS winter driving safety, https://www.weather.gov/media/aly/Safety/WinterDrivingSafety.pdf
- Apple Maps weather UI, https://support.apple.com/guide/iphone/get-weather-info-iphbe0a968ca/ios
- Apple WeatherKit, https://developer.apple.com/weatherkit/
- Google Maps Platform Weather API, https://developers.google.com/maps/documentation/weather/current-conditions
