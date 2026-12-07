# -*- coding: utf-8 -*-
'''星巴克 门店服务账号轮换。'''
import os
import sys

TENANT = "星巴克"
JOB_NAME = "sbux-store-svc-rotate"
CONF = os.path.join(os.path.dirname(__file__), "..", "conf", "store_service_accounts.env")

PILOT_STORES = ("SH-0412", "SH-0418", "BJ-1107", "SZ-2203", "HZ-3301")


def load_conf(path=None):
    conf = {}
    with open(path or CONF, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            conf[k.strip()] = v.strip()
    return conf


def rotate(conf, dry_run=True):
    stores = [k for k in conf if k.startswith("STORE_SVC_TOKEN_")]
    plan = []
    for key in sorted(stores):
        store = key.rsplit("_", 1)[-1]
        plan.append({
            "store": store,
            "wave": "pilot" if store in PILOT_STORES else "full",
            "old_len": len(conf[key]),
        })
    if not dry_run:
        for p in plan:
            print("rotate %s wave=%s" % (p["store"], p["wave"]))
    return plan


def main(argv):
    conf = load_conf()
    dry = "--dry-run" in argv
    plan = rotate(conf, dry_run=dry)
    print("%s tenant=%s stores=%d dry_run=%s" % (JOB_NAME, TENANT, len(plan), dry))
    for p in plan:
        print("  %-10s wave=%-7s" % (p["store"], p["wave"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
