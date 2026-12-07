# 全球音乐双榜日报

`music-rise-monitor/` 是 Codex Skill。手机网页应用在 `docs/`，支持双榜切换、搜索和离线查看最近一次成功加载的日报。

## 预览与安装

本地预览可运行 `python3 -m http.server 8000 --directory docs`。GitHub Pages 的发布来源选 `main` 分支的 `/docs`。在手机用 HTTPS 地址打开，iPhone 在 Safari 的分享菜单选择「添加到主屏幕」，Android 在 Chrome 菜单选择「安装应用」或「添加到主屏幕」。

## 更新日报

以已核实的日报 JSON 或 Skill 渲染的 HTML 为输入，运行 `python3 build_mobile.py <日报文件>`，提交新的 `docs/index.html`。初始页在发布首份正式日报前显示空状态。定时聊天日报和站点发布各自独立。
