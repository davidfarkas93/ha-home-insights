"""Project outstanding maintenance work from the canonical attention journal."""


def maintenance_counts(db, policy_id, rows, home_rules, now):
    updates = set()
    older_issues = set()
    for row in rows:
        if row["status"] != "active" or (row.get("snoozedUntil") or 0) > now:
            continue
        if row["kind"] == "update":
            updates.add(row["source"])
            continue
        if row["scope"] == "system" or row["rule"] in home_rules:
            continue
        episode = row.get("episodeId")
        if not episode:
            continue
        opened = db.execute(
            "SELECT opened FROM attention_episodes WHERE id=? AND policy=? AND closed IS NULL",
            (episode, policy_id),
        ).fetchone()
        if opened and opened[0] <= now - 7 * 86400:
            older_issues.add(row["key"])
    return {"updates": len(updates), "older_issues": len(older_issues)}
