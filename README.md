# Operations Dashboard

A simple operations performance tracker for delivery and branch operations, built by **Francis Onyeji**, Operations & Expansion Manager.

## What this project does

- Tracks weekly shipments, on-time delivery rate, delays and delivery cost by branch
- Flags branches falling below the 95% on-time target
- Summarises performance in a clean table managers can review in minutes

## Files

| File | Purpose |
|---|---|
| `delivery performance sample data.csv` | 12 weeks of sample branch delivery data |
| `dashboard summary.py` | Python script that reads the data and prints a branch performance summary |

## How to run

```bash
python "dashboard summary.py"
```

## Sample output

```
Branch performance summary (12 weeks)
Branch          Shipments   On-time %   Avg cost per shipment
Lagos Mainland  ...
```

## Why I built it

In my operations roles I managed 5,000+ monthly shipments and used daily tracking checks to cut delivery delays by 15% and vendor costs by 10%. This project turns that daily discipline into a small, repeatable tool: one data file, one script, one clear summary for decision making.

## Next steps

- Add charts for weekly on-time trends
- Add a vendor cost comparison view
- Connect to a live data source
