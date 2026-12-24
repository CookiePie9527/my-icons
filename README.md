# icon-subs — 图标库订阅（lige 格式）

把 Homarr Dashboard Icons 与 selfh.st Icons 转成 `{name, description, icons:[{name,url}]}` 订阅 JSON，并用 GitHub Actions 每天自动与上游同步。

## 订阅地址（把 `<user>/<repo>` 换成你自己的仓库）

国内推荐用 jsDelivr 镜像，访问更稳：

- Dashboard Icons：`https://cdn.jsdelivr.net/gh/<user>/<repo>@main/dashboard-icons.json`
- selfh.st Icons：`https://cdn.jsdelivr.net/gh/<user>/<repo>@main/selfhst-icons.json`

GitHub 原始地址（备用）：

- `https://raw.githubusercontent.com/<user>/<repo>/main/dashboard-icons.json`
- `https://raw.githubusercontent.com/<user>/<repo>/main/selfhst-icons.json`

## 怎么自动更新

仓库里的 `.github/workflows/sync.yml` 每天 UTC 04:23（北京 12:23）跑一次：

1. `python3 generate.py` 从上游索引（`homarr-labs/dashboard-icons` 的 `tree.json`、`selfhst/icons` 的 `index.json`）重新生成两个 JSON；
2. 有变化就自动 commit + push，订阅地址不变，客户端刷新即拿到新图标。

想立刻更新：仓库 → Actions → **Sync icon subscriptions** → Run workflow。

## 本地手动生成

```sh
python3 generate.py
```
