"""Core of ARA 1838 Business Trip Planner: per-diem, receipts, schedule, budget."""
from collections import defaultdict

DEMO = {
    "trip": "Client visit (fictional)", "days": 4, "per_diem": 180, "budget": 2000,
    "schedule": [
        {"day": 1, "time": "09:00", "title": "Client kickoff", "kind": "meeting"},
        {"day": 1, "time": "09:00", "title": "Vendor call", "kind": "call"},
        {"day": 1, "time": "14:00", "title": "Site tour", "kind": "visit"},
        {"day": 2, "time": "10:00", "title": "Workshop", "kind": "meeting"},
        {"day": 3, "time": "11:00", "title": "Negotiation", "kind": "meeting"},
        {"day": 4, "time": "16:00", "title": "Flight home", "kind": "travel"},
    ],
    "receipts": [
        {"label": "Hotel", "amount": 620, "category": "hotel", "has_receipt": True},
        {"label": "Meals", "amount": 210, "category": "meals", "has_receipt": True},
        {"label": "Transport", "amount": 145, "category": "transport", "has_receipt": True},
        {"label": "Incidentals", "amount": 38, "category": "other", "has_receipt": False},
    ],
}

def analyze(data):
    days = max(0, int(data.get("days", 0)))
    per_diem_total = round(days * float(data.get("per_diem", 0)), 2)
    budget = float(data.get("budget", 0))
    receipts = data.get("receipts", []) or []
    by_cat = defaultdict(float); total = 0.0; reimbursable = 0.0; missing = 0.0
    items = []
    for r in receipts:
        amt = round(float(r.get("amount", 0)), 2)
        total += amt; by_cat[r.get("category", "other")] += amt
        if r.get("has_receipt"):
            reimbursable += amt
        else:
            missing += amt
        items.append(f"Receipt · {r.get('label','?')} ({r.get('category','other')}) · {amt:.2f} · "
                     + ("receipt ok" if r.get("has_receipt") else "NO RECEIPT"))
    schedule = sorted(data.get("schedule", []) or [], key=lambda s: (s.get("day", 0), s.get("time", "")))
    seen = {}; conflicts = []
    for s in schedule:
        key = (s.get("day"), s.get("time"))
        items.append(f"Day {s.get('day')} {s.get('time')} · {s.get('title','?')} ({s.get('kind','meeting')})")
        if key in seen:
            conflicts.append(f"Day {key[0]} {key[1]}: {seen[key]} × {s.get('title','?')}")
        else:
            seen[key] = s.get("title", "?")
    spent = round(per_diem_total + total, 2)
    remaining = round(budget - spent, 2)
    score = 100
    if missing > 0: score -= 15
    score -= min(30, 15 * len(conflicts))
    if remaining < 0: score -= 25
    if days == 0: score -= 20
    score = max(0, min(100, score))
    alerts = []
    if missing > 0: alerts.append("alert_missing")
    if conflicts: alerts.append("alert_conflict")
    if remaining < 0: alerts.append("alert_budget")
    if not alerts: alerts.append("alert_ok")
    cards = [{"k": "score", "v": str(score)},
             {"k": "per_diem_total", "v": f"{per_diem_total:.2f}"},
             {"k": "receipts", "v": f"{total:.2f}"},
             {"k": "reimbursable", "v": f"{reimbursable:.2f}"},
             {"k": "missing", "v": f"{missing:.2f}"},
             {"k": "conflicts", "v": str(len(conflicts))},
             {"k": "remaining", "v": f"{remaining:.2f}"}]
    return {"score": score, "days": days, "per_diem_total": per_diem_total,
            "receipts_total": round(total, 2), "reimbursable": round(reimbursable, 2),
            "missing_receipt": round(missing, 2),
            "by_category": {k: round(v, 2) for k, v in sorted(by_cat.items())},
            "conflicts": conflicts, "budget": budget, "remaining": remaining,
            "cards": cards, "items": items, "alerts": alerts}

def report(r):
    lines = ["ARA 1838 — Business Trip Planner (demo, 2026-12-18)"]
    lines += ["- " + it for it in r["items"]]
    lines.append(f"score {r['score']} · per-diem {r['per_diem_total']:.2f} · receipts {r['receipts_total']:.2f} "
                 f"(reimbursable {r['reimbursable']:.2f}, missing {r['missing_receipt']:.2f}) · "
                 f"conflicts {len(r['conflicts'])} · budget remaining {r['remaining']:.2f}")
    return "\n".join(lines) + "\n"

def chart_svg(r):
    bars = [("Per-diem", r["per_diem_total"]), ("Receipts", r["receipts_total"]),
            ("Reimbursable", r["reimbursable"]), ("Remaining", max(0.0, r["remaining"]))]
    mx = max([1.0] + [v for _, v in bars])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420" font-family="system-ui,sans-serif">',
           '<rect width="760" height="420" rx="24" fill="#070b14"/>',
           '<text x="36" y="52" fill="#f8fafc" font-size="24" font-weight="700">ARA 1838 — trip money</text>']
    for i, (label, v) in enumerate(bars):
        y = 96 + i * 76; wdt = 520 * v / mx
        out.append(f'<text x="36" y="{y}" fill="#cbd5e1" font-size="16">{label}</text>')
        out.append(f'<rect x="36" y="{y+10}" width="520" height="26" rx="13" fill="#ffffff" opacity="0.12"/>')
        out.append(f'<rect x="36" y="{y+10}" width="{wdt:.1f}" height="26" rx="13" fill="#94a3b8"/>')
        out.append(f'<text x="572" y="{y+30}" fill="#f8fafc" font-size="18" font-weight="700">{v:.0f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
