# Jet-Lag Planner

Based on your constraints, plan the best possible sleep schedule and basic routine, grounded in the
scientific literature.

This is a skill for Claude that builds a personal, day-by-day jet-lag plan: when to seek light, avoid light,
sleep, and use caffeine and (optionally) melatonin. The result is an interactive page with a few
strategies to choose from.

Most advice says "get morning sun when you land". After a long eastward flight that can push your body
clock the *wrong* way. The skill works out which side of your body-temperature minimum you are on.

<p>
  <img src="docs/images/overview.png" width="49%" alt="Example plan for Prague to Dhaka: when to seek and avoid light, and three strategies to choose from">
  <img src="docs/images/days.png" width="49%" alt="Two days of the plan, with bars for sleep, light and darkness and a timed list of what to do">
</p>

*Example: Prague to Dhaka, with a meeting two days after landing. The trip is made up.*

## Install

**Claude app or claude.ai**: open [the plugins page](https://claude.ai/customize/plugins), choose
**Add > Add marketplace**, enter `strelda/jet-lag-optimiser`, then add the plugin. Or download
`jet-lag-planner.skill` from the [latest release](https://github.com/strelda/jet-lag-optimiser/releases/latest)
and upload it where you manage your skills.

**Claude Code**:

```
/plugin marketplace add strelda/jet-lag-optimiser
/plugin install jet-lag-planner@jet-lag-planner
```

Or copy `skills/jet-lag-planner` into `~/.claude/skills/`.

## Use

Just describe the trip:

> I'm flying from Prague to Dhaka via Istanbul, leaving Friday 5 February at 15:00 and landing Saturday
> at 09:00. I have an important meeting on Monday at 10:00. I normally wake at 7:30 without an alarm and
> go to bed at 23:30. Make me a plan.

The images above come from [an example plan for this trip](docs/example-prague-dhaka.html). To try it, download
the file and open it in a browser.

## Limits

Educational estimates, not medical advice. Body clocks vary a lot between people. Ask a clinician or
pharmacist about melatonin and about timing prescription medicines across time zones. Sources are in
[`circadian-science.md`](skills/jet-lag-planner/references/circadian-science.md).

## License

MIT
