import sys, tomllib
dry = "-n" in sys.argv
cfg = tomllib.load(open(sys.argv[1], "rb"))
limit = cfg.get("top", 10)
items = sorted(cfg.get("durations", {}).items(), key=lambda x: -x[1])[:limit]
for name, secs in items:
    prefix = "dry." if dry else ""
    print(f"{prefix}{name}={secs:.3f}")