# Jet-Lag Planner

Based on your constraints, plan the best possible sleep schedule and basic routine, grounded in the
scientific literature.

This is a skill for Claude that builds a personal, day-by-day jet-lag plan: when to seek light, avoid light,
sleep, and use caffeine and (optionally) melatonin. The result is an interactive page with a few
strategies to choose from.

Most advice says "get morning sun when you land". After a long eastward flight that can push your body
clock the *wrong* way. The skill works out which side of your body-temperature minimum you are on.

## Install

**Claude app or claude.ai**: download `jet-lag-planner.skill` from the
[latest release](https://github.com/strelda/jet-lag-optimiser/releases/latest) and upload it where you
manage your skills in Claude's settings. If the file type is refused, rename it to `.zip`.

**Claude Code**:

```
/plugin marketplace add strelda/jet-lag-optimiser
/plugin install jet-lag-planner@jet-lag-planner
```

Or copy `skills/jet-lag-planner` into `~/.claude/skills/`.

## Use

Just describe the trip:

> I fly from New York to Paris on Tuesday at 19:00, landing 08:30 on Wednesday. I give a talk on Friday
> at 9. I normally wake at 7:30 without an alarm. Help me be sharp for it.

Open [`plan-template.html`](skills/jet-lag-planner/assets/plan-template.html) in a browser to see the
plan for that example.

## Limits

Educational estimates, not medical advice. Body clocks vary a lot between people. Ask a clinician or
pharmacist about melatonin and about timing prescription medicines across time zones. Sources are in
[`circadian-science.md`](skills/jet-lag-planner/references/circadian-science.md).

## License

MIT
