---
name: jet-lag-optimiser
description: >
  Build personalised, science-grounded jet-lag and circadian-adjustment plans for travel across
  time zones, shift work, or deliberate sleep-schedule changes. Use this whenever the user mentions
  jet lag, a long-haul or red-eye flight, crossing time zones, adjusting to a new time zone, being
  sharp or rested by a date after travel, melatonin or light timing, or sleep scheduling around a
  trip, even if they never say "jet lag". Produces a day-by-day light, dark, sleep, melatonin,
  caffeine and meal schedule, usually as an interactive HTML plan with selectable strategies.
  Prefer this skill over improvising: light on the wrong side of the body-temperature minimum
  shifts the clock the wrong way, so the encoded timing rules matter.
license: MIT
---

# Jet-Lag Optimiser

Travel misaligns the internal clock with the destination's day. You fix it by **shifting the clock**
with **light** (the dominant lever), **melatonin** and **sleep timing**. Every timing decision hinges
on the **core-temperature minimum (Tmin)**, because light and melatonin do *opposite* things on
either side of it. On the wrong side, a sensible-looking plan pushes the clock the wrong way.

Two things decide success:

1. **Phase**: move Tmin far enough, in the right direction, that the target wake time falls *after* it.
2. **Sleep quantity**: protect the main sleeps. One short night is mostly repaid within a day or two;
   misalignment lingers for days. Weight this more for people who are hit hard by lost sleep.

## Files

- `scripts/phase_calc.py`: time-zone, direction and daily Tmin arithmetic. Standard library only.
- `assets/plan-template.html`: the interactive plan. It ships filled with a fictional trip.
- `references/worked-example.md`: that trip reasoned through, plus a westward one. Read it before
  building your first plan in a conversation.
- `references/circadian-science.md`: response curves, dosing, safety, citations. Read it for
  melatonin questions, trips of 8+ zones, shift work, or when the user asks why.

## Workflow

### 1. Gather inputs

**Ask before you plan.** People rarely mention everything that matters, and one forgotten constraint can
undo a plan. Check the request against this list, then ask for everything missing in *one* short,
numbered message and wait for the answer. Never ask for what they already told you, and say that
"don't know" or "just assume" is fine for any item.

Needed for any plan:

1. **Trip**: origin, destination, departure and arrival dates and local times, connections, length of stay.
2. **Clock**: usual *unforced* wake and bed time (free days, no alarm). Tmin ≈ unforced wake − 3 h.
   Prefer this to a wearable's skin-temperature minimum, which is a noisy proxy.
3. **Goal**: when they must be sharp, and for what.

Changes the plan, so ask too:

4. **Constraints** from about 3 days before departure until the goal: anything that fixes when they must be
   awake, asleep, indoors, outdoors, eating or driving.
5. **Caffeine**: how much, how late, and how sensitive they are.
6. **Melatonin**: open to it or not; what they already take and when.
7. **Health**: whether anything in "Safety" below applies. Do not press for details.
8. **Effort**: how badly lost sleep hits them, whether they can sleep on planes, and whether they have a
   light box.

If they say to just assume, or cannot reply, use typical values, keep melatonin optional, and list the
assumptions in the plan, including a stay of more than 3 days. If they answer only partly, assume the rest instead of asking again, unless the
trip itself is unclear.

**Constraints can be anything**: work, family, religion, training, medical, money, hotel or airline rules,
personal dislikes. The list above is a prompt, not a limit, so when you ask questions, end with whether anything else matters.
Treat each constraint the same way:

1. Work out what it affects: sleep, light, darkness, caffeine, melatonin, meals, or being able to act at all.
2. Fixed or flexible? Assume fixed unless they say otherwise, and never plan over a fixed one.
3. Rearrange the other levers around it. If it pushes bedtime an hour or more past plan, or removes that
   day's key light or darkness, hold the shift: rerun the script with `--hold YYYY-MM-DD`, the date of the
   affected day or evening, or `--hold YYYY-MM-DD=0.5` to slow it to half an hour. It is repeatable. For
   smaller clashes keep the pace. For an advance with an earliest wake time, do not let Tmin move earlier
   than about 3 h before it until the flight. If time allows, start a day earlier to win back a lost step.
   After a short night, let them sleep in rather than keep an early wake time: sleep comes first.
4. Say in the plan what was changed and what it costs. If constraints make the goal unrealistic, say so and
   offer the best compromise.

**Short stays (about 3 days or fewer)**: consider not shifting at all. Keep close to home time,
place important events in the overlap, and say why.

### 2. Compute the shift

Run the script if you can execute code; it handles daylight saving and date changes:

```bash
python3 scripts/phase_calc.py --from Europe/Prague --to Asia/Dhaka \
  --depart 2027-02-05T15:00 --arrive 2027-02-06T09:00 --wake 07:30 --pre-days 2
```

For connections, enter the first departure and final arrival, then place each leg and layover on the
destination clock yourself.

Otherwise, by hand: use the UTC offsets *on the travel dates*. Let `E` = (destination − origin) mod 24.

- `E` < 8: **advance** by `E` hours (clock earlier).
- `E` ≥ 8: **delay** by `24 − E` hours (clock later). This covers all ordinary westward trips, and
  eastward trips long enough that delaying "the long way" is easier.
- 6–9 is a grey zone. Strong night owls may do better delaying from about 6. Pick one direction and
  keep to it, because mixed signals can cancel out.

Plan on about 1 h/day for advances (½ h for strong owls) and 1.5 h/day for delays
(up to 2 is possible; 1.5 is the safer assumption). Do not schedule
faster: sleep then outruns the clock and light lands on the wrong side of Tmin.

### 3. Place the levers, day by day

Always work from the *nearest* Tmin, in the local time of wherever the person is. In a delay it drifts
past midnight, so a calendar day may contain no Tmin; the script prints the real date of each one.

| | Advance (usually east) | Delay (usually west) |
|---|---|---|
| **Seek bright light** | in the ~3 h after Tmin, once awake | in the ~3 h before Tmin, while awake |
| **Avoid light** | in the ~3 h before Tmin | in the ~3 h after Tmin |
| **Clock-shifting melatonin** | ~0.5 mg, ~9 h before Tmin | rarely worth it; see the reference |
| **Bed and wake** | earlier each day | later each day |

- **Windows that fall in sleep**: use the nearest waking hours on the same side of Tmin. For an advance
  that is right after waking; for a delay, the last 2–3 h before bed.
- **Avoiding light matters as much as seeking it**: window shade, eye mask, dark glasses. Never
  suggest dark glasses while driving in poor light.
- **Outdoor light beats a light box**, which beats indoor lighting. Check that daylight exists at the
  time you schedule it; if not, say to use bright indoor light or a light box.
- **Melatonin has two jobs.** The clock dose above is small and early. A dose about 1 h before
  habitual bedtime mostly aids sleep and barely shifts the clock. Name which one you mean.
- **Plane sleep**: sleep when it is night at the destination; otherwise nap at most briefly. If
  destination night is not night for the body, sleep in the part where the two overlap, or late in the
  flight.
- **Caffeine** protects waking hours; it does not reset the clock. Stop at least 8 h before sleep,
  10 h if sensitive.
- **Evenings and bedtimes**: for an advance, dim lights for the last 2 h before bed. After landing, aim
  for a normal local bedtime, no earlier than about 21:30.
- **Naps**: up to 30 min, or one of up to 90 min on arrival day, finished by mid-afternoon.
- **Meals**: eat on destination time. This is a weak helper, and evidence for fasting is mixed.
- **Alcohol** fragments sleep. Advise against it around the flight and with any sedative.

### 4. Offer strategies

Offer all three when there are at least three days before departure, and recommend one, unless the user asks
for a single one. Do not drop the
strict one on the user's behalf; whether the effort is worth it is their call.

- **Balanced** (default): 1–2 days of pre-shift that respect existing commitments.
- **Maximum**: more pre-shift *days*, at the same safe daily rate. Best alignment, highest social cost.
- **Minimal**: no pre-shift; plane sleep plus correctly timed light after landing.

With less time, drop those that no longer fit. One is enough when the shift is under about 3 h.

### 5. Deliver the plan

Default to HTML. Copy `assets/plan-template.html`, replace only the `PLAN` object, and deliver it the
way the environment supports: an artifact, an output file, or a file in the working folder. The
schema is documented above the object. For a plan in another language, translate the fixed
labels too. Replace *all* of the example trip: nothing about its cities, dates or meeting should survive
unless it is the user's own. If files are not possible or the user wants text, give one table per day.

Before delivering, check that:

- each Tmin matches the script in date, time and displayed time zone (`null` on days without one);
- no "seek light" block sits on the wrong side of Tmin;
- sleep, light and flight blocks do not contradict each other, and every stated constraint is respected;
- caffeine stops at least 8 h before sleep.

Add a short message in the user's language: direction and size of the shift, the three moves that
matter most, your assumptions, and an **honest expectation**. If they will still be partly misaligned
on the day that matters, say so.

## Safety

Plans are educational estimates, not medical advice, and individual clocks vary widely. Say this once.

- **Never change the dose or timing of prescription medicines.** For time-critical ones (insulin,
  anti-epileptics, anticoagulants, contraceptives and so on), point the user to their clinician or
  pharmacist for the time-zone plan.
- **Leave melatonin out unless a clinician agrees** for children, pregnancy or breastfeeding,
  epilepsy, autoimmune disease, or people taking anticoagulants, sedatives or other interacting
  medicines. It is prescription-only in some countries. The light plan works without it.
- **Bipolar disorder, eye disease or photosensitising medicines**: check with a clinician before
  using bright light or deliberately losing sleep.
- **Do not plan driving** or other hazardous work after a short night or near Tmin.
