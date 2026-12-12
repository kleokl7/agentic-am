"""Read-only age and follow-up checks. Opening dates survive edits and retirement."""

from argparse import ArgumentParser
from datetime import date
from sweep import registry
from workflow import OPEN, age, load


def report(since, today):
    clients, _ = registry()
    for key, r in load("commitments").items():
        if r["status"] not in OPEN:
            continue
        limit = clients.get(r["client"], [None, None, None])[1]
        if not limit:
            continue
        days = age(r["opened"], today)
        earlier = age(r["opened"], since)
        crossed = [x for x in (limit, 2 * limit, 3 * limit) if earlier < x <= days]
        due = r["review"] <= today.isoformat()
        if due or crossed:
            yield f"{r['client']} · {key} · {days} workdays · review {r['review']} · crossed {crossed} · {r['owner']}"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--since", type=date.fromisoformat, required=True)
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    args = parser.parse_args()
    print(
        "\n".join(report(args.since, args.today)) or "No new thresholds or due checks."
    )
