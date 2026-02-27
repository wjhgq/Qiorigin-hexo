# 漆源 QI ORIGIN

> 封存千年光阴，只为这一刻显影
> 现代大漆DIY与非遗生活美学

本项目是「漆源 QI ORIGIN」的官方展示网站源码。基于 [Hexo](https://hexo.io/) 框架构建，并使用定制化的 [NexT](https://theme-next.js.org/) 主题。

🌐 在线预览: [http://lacquersource.com](http://lacquersource.com)

## 📁 核心目录结构

- `source/`: 网站稿件与页面源码（包含 Markdown 的文章、产品展示、图片资料等）
- `themes/next/`: 网站主题模块（定制的深色 Bento Grid 布局与特效）
- `_config.yml`: Hexo 站点全局配置
- `_config.next.yml`: NexT 主题专项配置与数据

## 🛠 本地环境与运行

### 1. 依赖安装
确保电脑上已安装好 [Node.js](https://nodejs.org/) 后，在项目根目录执行：
```bash
npm install
```

### 2. 本地开发预览
启动本地开发服务器：
```bash
npm run server
```
启动后，浏览器访问 `http://localhost:4000` 即可实时预览修改效果。

### 3. 构建发布
生成静态文件：
```bash
npm run build
```

一键部署到 GitHub Pages（由 `_config.yml` 控制）：
```bash
npm run deploy
```

如果修改样式或配置没有生效，可以先清理缓存结构：
```bash
npm run clean
npm run server
```
