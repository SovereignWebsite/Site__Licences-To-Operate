#!/usr/bin/env python3
"""Write the static API of this site from the signed account ledgers (proposal.md section 9).
Usage: python3 tools/sync-ledgers.py <path to a clone of Site__Agent__Licence-to-Operate> <its commit>
Reads site/factory/<owner>/<account>/licence-to-operate/ledger.json there; writes site/halt.json, site/index.json,
site/<account>/ledger.json, site/<account>/revocations.json and site/<account>/licences/ (the decision folders,
copied byte for byte, with site/<account>/licences/index.json) here. No secret, no network. Signature checks of the
ledger commits run in CI once the build workflow is wired (section 9.3); until then the keeper checks them before a sync."""
import glob, json, os, shutil, sys
src, commit = sys.argv[1], sys.argv[2]
out = "site"
accounts, halts = [], []
for p in sorted(glob.glob(f"{src}/site/factory/*/*/licence-to-operate/ledger.json")):
    owner, account = p.split("/")[-4], p.split("/")[-3]
    led = json.load(open(p))
    led["mirrored_from"] = {"repo": "SovereignWebsite/Site__Agent__Licence-to-Operate", "commit": commit,
                            "path": os.path.relpath(p, src)}
    os.makedirs(f"{out}/{account}", exist_ok=True)
    json.dump(led, open(f"{out}/{account}/ledger.json", "w"), indent=2, ensure_ascii=False)
    revoked = [l for l in led.get("licences", []) if l.get("state") in ("revoked", "suspended")]
    json.dump({"account": account, "revocations": revoked, "mirrored_from": led["mirrored_from"]},
              open(f"{out}/{account}/revocations.json", "w"), indent=2, ensure_ascii=False)
    folders = []
    lsrc = os.path.join(os.path.dirname(p), "licences")
    ldst = f"{out}/{account}/licences"
    if os.path.isdir(ldst):
        shutil.rmtree(ldst)
    if os.path.isdir(lsrc):
        shutil.copytree(lsrc, ldst)
        for m in sorted(glob.glob(f"{ldst}/*/gen*/manifest.json")):
            d = os.path.dirname(m)
            folders.append({"agent": d.split("/")[-2], "generation": d.split("/")[-1],
                            "folder": "/" + os.path.relpath(d, out) + "/",
                            "files": sorted(os.path.relpath(f, d) for f in glob.glob(f"{d}/**/*", recursive=True) if os.path.isfile(f)),
                            "decided": os.path.exists(f"{d}/decision.json"), "licensed": os.path.exists(f"{d}/licence.json")})
        json.dump({"account": account, "decision_folders": folders, "mirrored_from": led["mirrored_from"]},
                  open(f"{ldst}/index.json", "w"), indent=2, ensure_ascii=False)
    n = led.get("licences", [])
    accounts.append({"account": account, "owner": owner, "ledger": f"/{account}/ledger.json",
                     "revocations": f"/{account}/revocations.json",
                     "decision_folders": f"/{account}/licences/index.json" if folders else None, "issuer_now": led.get("issuer_now"),
                     "licences": len(n), "issued": sum(1 for l in n if l.get("state") == "issued")})
    if led.get("halt"):
        halts.append({"account": account, "halt": led["halt"]})
json.dump({"halt": bool(halts), "halts": halts, "read_first": "every licence check reads this file first (proposal 7.5)",
           "mirrored_from": {"repo": "SovereignWebsite/Site__Agent__Licence-to-Operate", "commit": commit}},
          open(f"{out}/halt.json", "w"), indent=2)
json.dump({"schema": "licences-site/0.1", "accounts": accounts, "halt": "/halt.json",
           "mirrored_from": {"repo": "SovereignWebsite/Site__Agent__Licence-to-Operate", "commit": commit}},
          open(f"{out}/index.json", "w"), indent=2, ensure_ascii=False)
print(json.dumps(accounts, indent=1))
