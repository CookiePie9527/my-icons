# my-icons — 自托管面板图标订阅

把 Homarr Dashboard Icons 与 selfh.st Icons 整理成统一的图标订阅 JSON（`{name, description, icons:[{name, url}]}`），并用 GitHub Actions 每天自动与上游同步。订阅地址固定不变，客户端刷新即可拿到最新图标清单。

## 订阅地址

推荐使用 jsDelivr CDN（国内访问更稳）：

- Dashboard Icons：`https://cdn.jsdelivr.net/gh/CookiePie9527/my-icons@main/dashboard-icons.json`
- selfh.st Icons：`https://cdn.jsdelivr.net/gh/CookiePie9527/my-icons@main/selfhst-icons.json`

GitHub 原始地址（备用）：

- `https://raw.githubusercontent.com/CookiePie9527/my-icons/main/dashboard-icons.json`
- `https://raw.githubusercontent.com/CookiePie9527/my-icons/main/selfhst-icons.json`

## 包含的图标库

| 文件 | 图标库 | 图标数 | 来源 |
|---|---|---:|---|
| `dashboard-icons.json` | Dashboard Icons | 4,779 | github.com/homarr-labs/dashboard-icons |
| `selfhst-icons.json` | selfh.st Icons | 3,158 | github.com/selfhst/icons |

每个条目的 `url` 指向 jsDelivr 上对应上游仓库的 PNG 文件，图标本身随上游实时更新，只有清单需要同步。

## 自动更新

`.github/workflows/sync.yml` 每天 UTC 04:23（北京时间 12:23）运行一次：

1. `python3 generate.py` 从上游索引（`homarr-labs/dashboard-icons` 的 `tree.json`、`selfhst/icons` 的 `index.json`）重新生成两个 JSON；
2. 有变化时自动 commit + push，订阅地址不变。

想立刻更新：仓库 → Actions → **Sync icon subscriptions** → Run workflow。

## 本地手动生成

```sh
python3 generate.py
```

脚本只依赖 Python 3 标准库。
