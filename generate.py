#!/usr/bin/env python3
"""从上游图标库索引生成图标订阅 JSON。

输出：dashboard-icons.json / selfhst-icons.json（与本脚本同目录）
格式：{"name": ..., "description": ..., "icons": [{"name": ..., "url": ...}]}

用法： python3 generate.py
"""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (icon-subscription-sync)"}

SOURCES = [
    {
        "file": "dashboard-icons.json",
        "name": "Dashboard Icons (Homarr)",
        "index": "https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/tree.json",
        "index_fallback": "https://raw.githubusercontent.com/homarr-labs/dashboard-icons/main/tree.json",
        "kind": "tree",
        "base": "https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/",
        "desc": "Homarr Dashboard Icons, {n} icons, source: github.com/homarr-labs/dashboard-icons",
    },
    {
        "file": "selfhst-icons.json",
        "name": "selfh.st Icons",
        "index": "https://cdn.jsdelivr.net/gh/selfhst/icons/index.json",
        "index_fallback": "https://raw.githubusercontent.com/selfhst/icons/main/index.json",
        "kind": "selfhst",
        "base": "https://cdn.jsdelivr.net/gh/selfhst/icons/png/",
        "desc": "selfh.st Self-Hosted & Cloud Icons, {n} icons, source: github.com/selfhst/icons",
    },
]


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)


def get_index(src):
    try:
        return fetch(src["index"])
    except Exception as e:  # jsDelivr 偶尔抽风时回退 GitHub 原始地址
        print(f"  jsDelivr 失败({e})，改用 raw.githubusercontent.com")
        return fetch(src["index_fallback"])


def build(src):
    data = get_index(src)
    if src["kind"] == "tree":
        icons = [{"name": f[:-4], "url": src["base"] + f} for f in data.get("png", [])]
    else:
        icons = [
            {"name": i["Reference"], "url": src["base"] + i["Reference"] + ".png"}
            for i in data
            if i.get("Reference")
        ]
    icons.sort(key=lambda x: x["name"].lower())
    return {
        "name": src["name"],
        "description": src["desc"].format(n=len(icons)),
        "icons": icons,
    }


def main():
    for src in SOURCES:
        print(f"处理 {src['name']} ...")
        out = build(src)
        path = os.path.join(HERE, src["file"])
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print(f"  -> {src['file']} ({len(out['icons'])} 个图标)")


if __name__ == "__main__":
    main()
