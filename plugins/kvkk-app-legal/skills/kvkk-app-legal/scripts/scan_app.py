"""Scan an app's code for the personal data it collects and the services it sends data to.

Reads dependency manifests (package.json, requirements.txt, pyproject.toml,
pubspec.yaml, build.gradle, Podfile), Expo app config (app.json), iOS Info.plist,
AndroidManifest.xml, env example files and well-known config files, then matches
them against signatures.json. It never reads secrets: only the NAMES of env vars
in example/template env files, never their values, and never a real .env file.

Optionally compares the findings with an existing privacy policy (--policy) and
reports services the code uses but the policy doesn't mention, and the reverse.

Usage:
  python scan_app.py --root PATH [--root PATH2 ...] [--policy FILE] [--json]
Standard library only.
"""

import argparse
import io
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKIP_DIRS = {"node_modules", ".git", "build", "dist", ".next", ".expo", "Pods", ".venv", "venv",
             "__pycache__", ".gradle", "ios/build", "android/build", ".turbo", "coverage", ".dart_tool"}
ENV_FILES = re.compile(r"^\.env\.(example|sample|template|dist)$|^env\.example$|^\.env\.local\.example$", re.I)
MAX_FILES = 20000


def walk(root):
    count = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".") or d in (".claude-plugin",)]
        for name in filenames:
            count += 1
            if count > MAX_FILES:
                return
            yield Path(dirpath) / name


def rel(path, root):
    try:
        return str(Path(path).relative_to(root)).replace("\\", "/")
    except ValueError:
        return str(path)


def read(path):
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def collect(roots):
    """Return evidence: kind -> {value: [where, ...]}."""
    ev = {k: {} for k in ("npm", "pypi", "pub", "gradle", "pod", "env", "file", "expo_plugin", "ios_key", "android_perm")}
    usage_strings = {}

    def add(kind, value, where):
        ev[kind].setdefault(value, [])
        if where not in ev[kind][value]:
            ev[kind][value].append(where)

    for root in roots:
        root = Path(root).resolve()
        for p in walk(root):
            name, where = p.name, rel(p, root)
            if len(roots) > 1:
                where = f"{root.name}/{where}"
            add("file", name, where)
            if name == "package.json":
                try:
                    data = json.loads(read(p))
                except json.JSONDecodeError:
                    continue
                for sec in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
                    for dep in (data.get(sec) or {}):
                        add("npm", dep, where + ("" if sec == "dependencies" else f" ({sec})"))
            elif name == "requirements.txt" or (name.startswith("requirements") and name.endswith(".txt")):
                for line in read(p).splitlines():
                    m = re.match(r"\s*([A-Za-z0-9_.\-\[\]]+)", line)
                    if m and not line.strip().startswith(("#", "-")):
                        add("pypi", re.sub(r"\[.*\]", "", m.group(1)).lower(), where)
            elif name == "pyproject.toml":
                for m in re.finditer(r'^\s*"?([A-Za-z0-9_.\-]+)(?:\[[^\]]*\])?\s*(?:[<>=~!^]|"|$)', read(p), re.M):
                    add("pypi", m.group(1).lower(), where)
            elif name == "pubspec.yaml":
                txt = read(p)
                block = re.search(r"^dependencies:\s*\n((?:[ \t]+.*\n?)*)", txt, re.M)
                for m in re.finditer(r"^[ \t]{2}([a-z0-9_]+):", block.group(1) if block else "", re.M):
                    add("pub", m.group(1), where)
            elif name in ("build.gradle", "build.gradle.kts"):
                for m in re.finditer(r"['\"]([a-zA-Z0-9_.\-]+:[a-zA-Z0-9_.\-]+)(?::[^'\"]*)?['\"]", read(p)):
                    add("gradle", m.group(1), where)
            elif name == "Podfile":
                for m in re.finditer(r"pod\s+['\"]([^'\"]+)['\"]", read(p)):
                    add("pod", m.group(1), where)
            elif ENV_FILES.match(name):
                for line in read(p).splitlines():
                    m = re.match(r"\s*(?:export\s+)?([A-Z][A-Z0-9_]+)\s*=", line)
                    if m:
                        add("env", m.group(1), where)
            elif name in ("app.json", "app.config.json"):
                try:
                    data = json.loads(read(p))
                except json.JSONDecodeError:
                    continue
                expo = data.get("expo", data)
                for plug in expo.get("plugins") or []:
                    pname = plug[0] if isinstance(plug, list) else plug
                    if isinstance(pname, str):
                        add("expo_plugin", pname, where)
                        if isinstance(plug, list) and len(plug) > 1 and isinstance(plug[1], dict):
                            for k, v in plug[1].items():
                                if isinstance(v, str) and "ermission" in k:
                                    usage_strings[f"{pname}.{k}"] = v
                for k, v in ((expo.get("ios") or {}).get("infoPlist") or {}).items():
                    if k.startswith("NS") and k.endswith("UsageDescription"):
                        add("ios_key", k, where)
                        usage_strings[k] = v
                for perm in (expo.get("android") or {}).get("permissions") or []:
                    full = perm if perm.startswith("android.") else f"android.permission.{perm}"
                    add("android_perm", full, where)
            elif name == "Info.plist":
                txt = read(p)
                for m in re.finditer(r"<key>(NS\w+UsageDescription)</key>\s*<string>([^<]*)</string>", txt):
                    add("ios_key", m.group(1), where)
                    usage_strings[m.group(1)] = m.group(2)
            elif name == "AndroidManifest.xml":
                for m in re.finditer(r'uses-permission[^>]*android:name="([^"]+)"', read(p)):
                    add("android_perm", m.group(1), where)
    return ev, usage_strings


def match_entry(entry, ev):
    hits = []
    for kind, values in (entry.get("match") or {}).items():
        for v in values:
            if v in ev.get(kind, {}):
                hits.append(f"{kind}:{v} ({', '.join(ev[kind][v][:3])})")
    return hits


def policy_check(policy_text, services):
    text = policy_text.lower()
    names = {
        "openai": ["openai", "chatgpt"], "anthropic": ["anthropic", "claude"], "google-ai": ["gemini"],
        "groq": ["groq"], "mistral": ["mistral"], "supabase": ["supabase"], "render": ["render"],
        "vercel": ["vercel"], "sentry": ["sentry"], "posthog": ["posthog"], "mixpanel": ["mixpanel"],
        "amplitude": ["amplitude"], "stripe": ["stripe"], "iyzico": ["iyzico"], "revenuecat": ["revenuecat"],
        "resend": ["resend"], "sendgrid": ["sendgrid"], "twilio": ["twilio"], "netgsm": ["netgsm"],
        "admob": ["admob"], "meta-sdk": ["facebook", "meta"], "appsflyer": ["appsflyer"],
        "onesignal": ["onesignal"], "cloudinary": ["cloudinary"], "aws-s3": ["amazon", "aws"],
        "firebase-js": ["firebase"], "firestore": ["firebase", "firestore"], "firebase-analytics": ["firebase", "google analytics"],
        "crashlytics": ["crashlytics", "firebase"], "fcm": ["firebase cloud messaging", "fcm", "firebase"],
        "expo-push": ["expo", "push"], "apple-signin": ["apple"], "google-signin": ["google"],
        "clerk": ["clerk"], "auth0": ["auth0", "okta"], "google-maps": ["google maps", "harita"],
        "stream-chat": ["stream"], "fly": ["fly.io"], "railway": ["railway"], "netlify": ["netlify"],
    }
    # Only distinctive product names: generic words like "firebase" or "google" would cause false alarms.
    distinctive = {
        "openai": ["openai", "chatgpt"], "anthropic": ["anthropic"], "google-ai": ["gemini"], "groq": ["groq"],
        "mistral": ["mistral ai"], "supabase": ["supabase"], "sentry": ["sentry"], "posthog": ["posthog"],
        "mixpanel": ["mixpanel"], "amplitude": ["amplitude"], "stripe": ["stripe"], "iyzico": ["iyzico"],
        "revenuecat": ["revenuecat"], "resend": ["resend"], "sendgrid": ["sendgrid"], "twilio": ["twilio"],
        "netgsm": ["netgsm"], "admob": ["admob"], "appsflyer": ["appsflyer"], "onesignal": ["onesignal"],
        "cloudinary": ["cloudinary"], "crashlytics": ["crashlytics"], "clerk": ["clerk"], "auth0": ["auth0"],
        "firestore": ["firestore"], "firebase-analytics": ["google analytics", "firebase analytics"],
    }
    found_ids = {s["id"] for s in services}
    missing = [s for s in services if s["id"] in names and not any(n in text for n in names[s["id"]])]
    stale = [sid for sid, words in distinctive.items()
             if sid not in found_ids and any(re.search(r"\b" + re.escape(w) + r"\b", text) for w in words)]
    return missing, stale


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", action="append", required=True, help="project folder (repeat for app + backend)")
    ap.add_argument("--policy", help="existing privacy policy (Markdown/HTML/text) to compare against")
    ap.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    args = ap.parse_args()
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

    sig = json.loads((HERE / "signatures.json").read_text(encoding="utf-8"))
    ev, usage_strings = collect(args.root)

    services = []
    for s in sig["services"]:
        hits = match_entry(s, ev)
        if hits:
            services.append({**{k: v for k, v in s.items() if k != "match"}, "evidence": hits})
    perms = []
    for p in sig["permissions"]:
        hits = match_entry(p, ev)
        if hits:
            perms.append({**{k: v for k, v in p.items() if k != "match"}, "evidence": hits})

    warnings = []
    perm_ids = {p["id"] for p in perms}
    flags = {f for s in services for f in ("tracking", "needs_cookie_consent") if s.get(f)}
    flags |= {"tracking"} if any(p.get("tracking") for p in perms) else set()
    for w in sig["warnings"]:
        if ("if_android_perm" in w and w["if_android_perm"] in ev["android_perm"]) or \
           ("if_permission" in w and w["if_permission"] in perm_ids) or \
           ("if_flag" in w and w["if_flag"] in flags):
            warnings.append({"id": w["id"], "text": w["text"]})

    result = {"roots": [str(Path(r).resolve()) for r in args.root], "services": services,
              "permissions": perms, "permission_texts": usage_strings, "warnings": warnings}

    if args.policy:
        missing, stale = policy_check(read(args.policy), services)
        result["policy_check"] = {
            "policy": args.policy,
            "used_in_code_but_not_in_policy": [s["id"] for s in missing],
            "named_in_policy_but_not_found_in_code": stale,
        }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    out = ["# Data inventory (from code)", "", "Scanned: " + ", ".join(result["roots"]), ""]
    if not services and not perms:
        out.append("Nothing recognised. Check the folder, or the app may use services not in signatures.json.")
    cats = {}
    for s in services:
        cats.setdefault(s["category"], []).append(s)
    if services:
        out.append("## Services that receive data")
        for cat, items in cats.items():
            out.append(f"### {cat}")
            for s in items:
                abroad = {True: "yes", False: "no", None: "check"}[s.get("transfer_abroad")]
                out.append(f"- **{s['provider']}** [{s['id']}]: {s['data'].rstrip('.')}. Transfer abroad: {abroad}.")
                out.append(f"  - evidence: {'; '.join(s['evidence'][:4])}")
                if s.get("apple"):
                    out.append(f"  - App Store label hint: {', '.join(s['apple'])}")
                if s.get("play"):
                    out.append(f"  - Play Data safety hint: {', '.join(s['play'])}")
        out.append("")
    if perms:
        out.append("## Device permissions")
        for p in perms:
            out.append(f"- **{p['label']}** [{p['id']}]{' (SPECIAL CATEGORY)' if p.get('special_category') else ''}")
            out.append(f"  - evidence: {'; '.join(p['evidence'][:4])}")
        out.append("")
    if usage_strings:
        out.append("## Permission texts shown to users")
        for k, v in usage_strings.items():
            out.append(f"- `{k}`: {v}")
        out.append("")
    if warnings:
        out.append("## Warnings")
        for w in warnings:
            out.append(f"- **{w['id']}**: {w['text']}")
        out.append("")
    if "policy_check" in result:
        pc = result["policy_check"]
        out.append(f"## Policy check against {pc['policy']}")
        out.append("- Used in code but NOT mentioned in the policy: " + (", ".join(pc["used_in_code_but_not_in_policy"]) or "none"))
        out.append("- Named in the policy but NOT found in code: " + (", ".join(pc["named_in_policy_but_not_found_in_code"]) or "none"))
        out.append("")
    out.append("Note: a scan finds what the code can do, not how it is used. Confirm each item with the developer.")
    print("\n".join(out))


if __name__ == "__main__":
    main()
