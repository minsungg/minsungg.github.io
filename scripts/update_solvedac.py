#!/usr/bin/env python3
"""Fetch the public solved.ac profile and write a small static JSON snapshot."""
import json
import os
import pathlib
import urllib.error
import urllib.parse
import urllib.request

client_id = os.environ["SOLVEDAC_CLIENT_ID"]
client_secret = os.environ["SOLVEDAC_CLIENT_SECRET"]
handle = os.environ.get("SOLVEDAC_HANDLE", "dbalstjd30")
url = "https://solved.ac/api/v4/users/" + urllib.parse.quote(handle, safe="")
request = urllib.request.Request(
    url,
    headers={
        "x-client-id": client_id,
        "x-client-secret": client_secret,
        "Accept": "application/json",
        "User-Agent": "minsungg.github.io profile card",
    },
)
with urllib.request.urlopen(request, timeout=20) as response:
    if response.status != 200:
        raise RuntimeError("solved.ac API returned HTTP " + str(response.status))
    profile = json.loads(response.read(65536))

fields = ("rating", "solvedCount", "class", "classPlus", "tier")
if not isinstance(profile, dict) or any(key not in profile for key in fields):
    raise ValueError("Unexpected solved.ac profile response")
if any(type(profile[key]) is not int or profile[key] < 0 for key in ("rating", "solvedCount", "class")):
    raise ValueError("Invalid numeric profile field")
if type(profile["classPlus"]) is not bool:
    raise ValueError("Invalid classPlus field")
if profile["tier"] is not None and (type(profile["tier"]) is not int or not 0 <= profile["tier"] <= 31):
    raise ValueError("Invalid tier")

output = {key: profile[key] for key in fields}
output["handle"] = handle
output["updatedAt"] = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat()
path = pathlib.Path("assets/data/solvedac.json")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(output, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
print("Updated solved.ac profile snapshot for", handle)
