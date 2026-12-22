#!/usr/bin/env python3
"""Time-zone and body-clock arithmetic for jet-lag plans (standard library only).

Model: Tmin = unforced wake - 3 h. It moves by a fixed amount per daily cycle,
except that it holds for the cycle in which the traveller departs.
Real clocks vary; treat the output as a planning estimate.
"""
import argparse
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def hhmm(hours):
    minutes = round(hours * 60) % 1440
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def clock(text):
    t = datetime.strptime(text, "%H:%M")
    return t.hour + t.minute / 60


def held_day(text):
    day, _, hours = text.partition("=")
    try:
        step = float(hours or 0)
        if not 0 <= step < 24:
            raise ValueError
        return date.fromisoformat(day), step
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not YYYY-MM-DD or YYYY-MM-DD=HOURS")


def zone(name):
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError):
        raise argparse.ArgumentTypeError(
            f"unknown zone {name!r}; use an IANA name such as Europe/Prague "
            "(if every name fails, the system lacks tzdata)")


def offset(dt):
    return dt.utcoffset().total_seconds() / 3600


def plan(origin, dest, depart, arrive, wake, pre_days=2, rate=None, direction="auto", hold=None):
    dep, arr = depart.replace(tzinfo=origin), arrive.replace(tzinfo=dest)
    duration = (arr.astimezone(timezone.utc) - dep.astimezone(timezone.utc)).total_seconds() / 3600
    if duration <= 0:
        raise ValueError("arrival is not after departure; check dates and zones")
    east = (offset(arr) - offset(dep)) % 24
    if direction == "auto":
        direction = "advance" if east < 8 else "delay"
    total = east if direction == "advance" else (24 - east) % 24
    sign = -1 if direction == "advance" else 1
    rate = rate or (1.0 if direction == "advance" else 1.5)
    # Follow Tmin as a sequence of real instants, so dates stay right across midnight.
    leave, land = dep.astimezone(timezone.utc), arr.astimezone(timezone.utc)
    base = wake - 3

    def baseline(day):
        midnight = datetime(day.year, day.month, day.day)
        return (midnight + timedelta(hours=base)).replace(tzinfo=origin).astimezone(timezone.utc)

    last = dep.date()
    if baseline(last) > leave:
        last -= timedelta(days=1)
    t, done, rows = baseline(last - timedelta(days=pre_days)), 0.0, []
    while True:
        place = "origin" if t < leave else "in flight" if t < land else "destination"
        rows.append((t.astimezone(origin if t < leave else dest), place, done))
        if done >= total and t >= land:
            break
        following = t + timedelta(days=1)
        local = t.astimezone(origin if t < leave else dest)
        noon = local.replace(hour=12, minute=0, second=0)
        if noon <= local:
            noon += timedelta(days=1)
        pace = 0 if t < leave <= following else min(rate, (hold or {}).get(noon.date(), rate))
        step = min(pace, total - done)
        done += step
        t = following + timedelta(hours=sign * step)
    return dict(east=east, direction=direction, total=total, rate=rate, duration=duration,
                dep_dest=dep.astimezone(dest), arr=arr, rows=rows)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="origin", type=zone, required=True, help="IANA zone")
    p.add_argument("--to", dest="dest", type=zone, required=True, help="IANA zone")
    p.add_argument("--depart", type=datetime.fromisoformat, required=True, help="origin local, YYYY-MM-DDTHH:MM")
    p.add_argument("--arrive", type=datetime.fromisoformat, required=True, help="destination local")
    p.add_argument("--wake", type=clock, required=True, help="unforced wake time, HH:MM")
    p.add_argument("--pre-days", type=int, default=2, help="days of shifting before departure")
    p.add_argument("--rate", type=float, help="hours per day (default 1 advance, 1.5 delay)")
    p.add_argument("--direction", choices=["auto", "advance", "delay"], default="auto")
    p.add_argument("--hold", type=held_day, action="append", default=[], metavar="DATE[=HOURS]",
                   help="no shift, or at most HOURS, from this local day and evening; repeatable")
    a = p.parse_args()
    if a.pre_days < 0 or (a.rate is not None and a.rate <= 0):
        p.error("--pre-days must be >= 0 and --rate > 0")
    try:
        r = plan(a.origin, a.dest, a.depart, a.arrive, a.wake, a.pre_days, a.rate, a.direction, dict(a.hold))
    except ValueError as e:
        p.error(str(e))
    print(f"Destination is {r['east']:g} h ahead (mod 24) on these dates")
    if r["total"] == 0:
        print("No clock shift needed.")
        return
    print(f"Strategy: {r['direction']} {r['total']:g} h at {r['rate']:g} h/day")
    if 6 <= r["east"] <= 9:
        print("Grey zone (6-9 h east): the other direction is also defensible")
    print(f"Travel time {r['duration']:.1f} h; on the destination clock: "
          f"{r['dep_dest']:%a %d %b %H:%M} to {r['arr']:%a %d %b %H:%M}\n")
    advance = r["direction"] == "advance"
    fmt = "%a %d %b %H:%M"
    print(f"{'Tmin (local date and time)':<27} {'clock':<12} {'3 h before':<12} {'3 h after':<12} shifted")
    for t, place, done in r["rows"]:
        h = t.hour + t.minute / 60
        print(f"{t.strftime(fmt):<27} {place:<12} {hhmm(h - 3)}-{hhmm(h)}  {hhmm(h)}-{hhmm(h + 3)}  "
              f"{done:g}/{r['total']:g} h")
    print("\n" + ("Seek light in the 3 h after Tmin, avoid it in the 3 h before." if advance else
                  "Seek light in the 3 h before Tmin, avoid it in the 3 h after."))
    print("While that falls in sleep, use the nearest waking hours on the same side "
          + ("(right after waking)." if advance else "(the last hours before bed)."))
    print("'in flight' rows use the destination clock. Tmin holds for the cycle in which you depart.")
    if advance:
        times = ", ".join((t - timedelta(hours=9)).strftime("%a %H:%M") for t, _, _ in r["rows"][1:])
        print(f"Clock-shifting melatonin (~0.5 mg, if appropriate), 9 h before each next Tmin, on that Tmin's clock: {times}")


if __name__ == "__main__":
    main()
