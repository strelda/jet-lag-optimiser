# Worked examples

Fictional travellers. Use them for the reasoning, not as defaults.

## 1. Eastward: New York to Paris (the trip in the HTML template)

**Inputs.** Departs Tue 13 Apr 19:00, lands Wed 14 Apr 08:30. Unforced sleep 23:30–07:30. Gives a talk
on Fri 16 Apr at 09:00. Two coffees a day, no medicines, happy to use melatonin.

**Shift.** Paris is 6 h ahead, so advance 6 h at about 1 h/day. Tmin at home ≈ 07:30 − 3 h = 04:30,
which is **10:30 in Paris**.

**The trap.** "Get morning sun when you land" is wrong without a pre-shift. At 08:30 Paris time the body
is still *before* Tmin, so sunlight delays the clock. Avoid light until about 10:30, then seek it.

**Comparing strategies** (Tmin in local time):

| | Tue, home | Wed, Paris | Thu | Fri (talk 09:00) |
|---|---|---|---|---|
| Balanced, 2 pre-days | 02:30 | 08:30 | 07:30 | 06:30 |
| Maximum, 3 pre-days | 01:30 | 07:30 | 06:30 | 05:30 |
| Minimal, 0 pre-days | 04:30 | 10:30 | 09:30 | 08:30 |

With the minimal plan the talk starts half an hour after the sleepiest point. Two easy pre-days move
that point to before the alarm, so *balanced* is recommended.

**Plane.** 19:00–08:30 is 01:00–08:30 in Paris: destination night. Skip the meal service, sleep.

**Melatonin.** 0.5 mg about 9 h before the next Tmin: 18:30 on Sunday and 17:30 on Monday at home.
On Wednesday in Paris that works out as 22:30, so there it doubles as a bedtime dose.

**Honest expectation.** About 4 of 6 hours shifted by Friday: functional and awake for the talk, with
some afternoon or evening sleepiness. Full adjustment takes until about Sunday.

## 2. Westward: London to Los Angeles

**Inputs.** Departs Sat 11:00, lands Sat 14:00. Unforced wake 07:00. Ten-day holiday.

**Shift.** Los Angeles is 8 h behind, so (−8) mod 24 = 16 ≥ 8: delay 8 h at about 1.5 h/day. Tmin at
home ≈ 04:00, which is **20:00 the previous evening in Los Angeles**.

Without a pre-shift, successive Tmins in Los Angeles are Sat 20:00, Sun 21:30, Mon 23:00, then
**Wed** 00:30: Tuesday has none, because a delaying Tmin crosses midnight. Use `tmin: null` that day.

**What flips.** Seek light *before* Tmin: 17:00–20:00 on arrival, so go outside in the late afternoon.
Then keep evenings dim after Tmin until bed. Stay up to about 21:30, and expect to wake far too early.
On the early waking stay in the dark at first: that part of the night is after Tmin, and light there
advances the clock, which is the wrong way.

**Plane.** 11:00–22:00 at home is 03:00–14:00 in Los Angeles. Destination night falls right after a full
night's sleep at home, so sleep is unlikely: nap early in the flight if at all, then stay awake.

**One strategy is enough.** Two pre-days of staying up 1–1.5 h later, with bright evening light, is a
pleasant option rather than a requirement, since nothing important happens on day one.
