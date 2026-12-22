# Jet-Lag Optimiser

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
`jet-lag-optimiser.skill` from the [latest release](https://github.com/strelda/jet-lag-optimiser/releases/latest)
and upload it where you manage your skills.

**Claude Code**:

```
/plugin marketplace add strelda/jet-lag-optimiser
/plugin install jet-lag-optimiser@jet-lag-optimiser
```

Or copy `skills/jet-lag-optimiser` into `~/.claude/skills/`.

## Use

Just describe the trip:

> I'm flying from Prague to Dhaka via Istanbul, leaving Friday 5 February at 15:00 and landing Saturday
> at 09:00. I have an important meeting on Monday at 10:00. I normally wake at 7:30 without an alarm and
> go to bed at 23:30. Make me a plan.

You can add any constraint in your own words, and the plan is built around it. Some ideas:

- **Fixed times** before or after the flight: work, children, a late call, a dinner, training, prayer, driving
- **Caffeine**: how many coffees, how late, how sensitive you are
- **Melatonin**: whether you want to use it, or what you already take
- **Sleep**: whether you can sleep on planes, how badly a short night hits you
- **Effort**: how strict you are willing to be, and whether you own a light box
- **Health**: anything that affects sleep, light or melatonin use
- **Length of stay**: for a few days, it may be better not to shift at all
- **Anything else**: "no daylight at work", "shared bedroom", "I won't get up before 6"

Forgot something? Claude should ask about missing details before it plans. Say "just assume" to skip the
questions.

The images above come from [an example plan for this trip](docs/example-prague-dhaka.html). To try it, download
the file and open it in a browser.

## Limits

Educational estimates, not medical advice. Body clocks vary a lot between people. Ask a clinician or
pharmacist about melatonin and about timing prescription medicines across time zones. Sources are in
[`circadian-science.md`](skills/jet-lag-optimiser/references/circadian-science.md).

## License

MIT
