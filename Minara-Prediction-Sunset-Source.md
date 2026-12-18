# Prediction markets sunset — editable source

[下载完整工程和素材（ZIP）](./Minara-Prediction-Sunset-Source.zip)

解压得到 `prediction-sunset/` 文件夹，包含可编辑 HTML / SVG、预览页、全部字体和品牌素材、GSAP 3.14.2 / CustomEase、许可证、锁定依赖和通用渲染脚本。

需要 **Node.js 22+、ffmpeg、ffprobe**。初次安装依赖及下载渲染浏览器需要联网。

```sh
cd prediction-sunset
npm ci
npm run preview
```

在 `index.html` 修改标题、日期、SVG 配色和动画参数，然后重新导出：

```sh
npm run render
```

输出为 `renders/Minara-Prediction-Sunset-2K-60fps-cover.mp4`：2560×1440、60fps、H.264、186帧、3.1秒，包含0.1秒封面。太阳只向下运动，完全落下后停留。

源码包已在独立目录安装依赖、运行包内脚本完整重渲染并校验视频规格，首中尾画面及独立预览均已检查。详见包内 `README.md`、`VERIFICATION.md`、`verification-output.json`、`SHA256SUMS`。没有本机绝对路径，也不需要原工作区。

PR 中的成片与工程日期均已更新为 **2026.12.15**。
