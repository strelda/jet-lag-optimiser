# Worked examples

A fictional traveller, there and back. Use them for the reasoning, not as defaults.

## 1. Eastward: Prague to Dhaka (the trip in the HTML template)

**Inputs.** Departs Fri 5 Feb 15:00, one stop in Istanbul, lands Sat 6 Feb 09:00. Unforced sleep
23:30–07:30. Important meeting on Mon 8 Feb at 10:00. One or two coffees a day, no medicines.

**Shift.** Dhaka is 5 h ahead, so advance 5 h at about 1 h/day. Tmin at home ≈ 07:30 − 3 h = 04:30,
which is **09:30 in Dhaka**.

**The trap.** "Get morning sun when you land" is wrong without a pre-shift. At 09:00 Dhaka time the body
is still *before* Tmin, so light then delays the clock. Avoid light until about 09:30, then seek it.
After two pre-days Tmin is 07:30 in Dhaka, and daylight on landing becomes right.

**Comparing strategies** (Tmin in local time):

| | Fri, home | Sat, Dhaka | Sun | Mon (meeting 10:00) |
|---|---|---|---|---|
| Balanced, 2 pre-days | 02:30 | 07:30 | 06:30 | 05:30 |
| Maximum, 3 pre-days | 01:30 | 06:30 | 05:30 | 04:30 |
| Minimal, 0 pre-days | 04:30 | 09:30 | 08:30 | 07:30 |

Two earlier nights at home put the sleepiest point well before Monday's alarm, so *balanced* is
recommended. *Maximum* can finish the shift by Monday, but costs a third day of light boxes and very early
evenings: worth it only if the meeting really matters.

**Plane.** Departure is 20:00 in Dhaka, so destination night falls mostly on the second leg. Stay awake
to Istanbul, eat there, then sleep on the flight to Dhaka.

**Melatonin.** 0.5 mg about 9 h before the next Tmin: 18:30 on Wednesday and 17:30 on Thursday at home.
On Saturday in Dhaka that works out as 21:30, so there it doubles as a bedtime dose.

**Honest expectation.** About 4 of 5 hours shifted by Monday: alert at 10:00, fading early that evening.
Plane sleep will be short, so Saturday will be tiring. Full adjustment around Tuesday.

## 2. Westward: Dhaka back to Prague

**Inputs.** Departs Sat 20 Feb 10:00, lands Sat 18:00. Now fully on Dhaka time, unforced wake 07:30.
Nothing important on the first days home.

**Shift.** Prague is 5 h behind, so (−5) mod 24 = 19 ≥ 8: delay 5 h at about 1.5 h/day. Tmin in Dhaka
≈ 04:30, which is **23:30 the previous evening in Prague**.

Successive Tmins in Prague are Sat 23:30, then **Mon** 01:00, Tue 02:30, Wed 04:00: Sunday has none,
because a delaying Tmin crosses midnight. Use `tmin: null` that day.

**What flips.** Seek light *before* Tmin: 20:30–23:30 on arrival. It is dark outside in February, so that
means bright indoor light or a light box. Stay up until about 22:30. Expect to wake far too early, and
stay in the dark when you do: that is after Tmin, and light there advances the clock, the wrong way.

**Plane.** 10:00–23:00 in Dhaka is 05:00–18:00 in Prague, destination daytime: stay mostly awake, with
one short nap.

**One strategy is enough.** The shift is a delay, the easier direction, and nothing depends on day one.
