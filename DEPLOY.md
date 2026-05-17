# Lawn Guard Web 发布说明

这个目录是完整的 Godot HTML 静态站点，可部署到 GitHub Pages、Netlify、Cloudflare Pages、Vercel 或任意静态服务器。

## 已发布地址

https://xinyaowang0126-coder.github.io/lawn-guard-web/

## 推荐方式：GitHub Pages

1. 新建一个公开 GitHub 仓库。
2. 将本目录 `exports/web/` 内所有文件上传到仓库根目录。
3. 在仓库 Settings -> Pages 中选择从 `main` 分支根目录发布。
4. 等待部署完成后访问 GitHub Pages 给出的链接。

## 推荐方式：Netlify Drop

1. 打开 https://app.netlify.com/drop
2. 将 `exports/web/` 文件夹拖入页面。
3. Netlify 会生成一个可公开访问的 HTTPS 链接。

## 注意

不要让玩家直接双击 `index.html` 打开。浏览器会以 `file://` 协议运行并阻止加载 `index.wasm` / `index.pck`。必须通过 HTTP 或 HTTPS 访问。

本目录已包含：

- `.nojekyll`：避免 GitHub Pages 对静态文件做 Jekyll 处理。
- `_headers`：供 Netlify / Cloudflare Pages 设置 Godot Web 运行所需的响应头。
- `run_web.bat` / `serve.py`：本地测试用，不影响线上部署。
