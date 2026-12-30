# Batch Horizontal-to-Vertical Video Converter（横屏视频批量转 9:16 竖屏 · 高斯模糊背景）

> **不会装 Python / FFmpeg？不想敲黑框命令？**
> 已打包好 **Windows 绿色免装可视化工具箱 v1.0**（合二为一：**批量视频质检 + 16:9 横屏转 9:16 竖屏高斯模糊**，内置 FFmpeg，解压双击 `.exe` 直接用）：
> **[👉 点此获取 Windows 双击即用免装版（¥9.9 买断）](https://ifdian.net/item/60662bf803f511f2883052540083324c)**

零第三方 Python 依赖（纯标准库 + 系统 `ffmpeg`），1 秒批量把 `16:9` 横屏视频转成抖音 / TikTok / 视频号 / 小红书通用的 **`1080×1920` 9:16 竖屏成片**：
- **主体零裁切、零拉伸变形**：保留原画完整构图并自动居中；
- **高级高斯模糊背景**：自动取原画面放大做 `gblur` 柔和虚化铺底，告别生硬大黑边；
- **无损级清晰度 + 流媒体快启**：默认 `H.264 (CRF 20)` + `AAC 192k` + `+faststart`，导出直接上传不发糊。

## 快速运行
```bash
# 批量转换当前目录下所有视频（输出至 ./vertical_out/）
python batch_h2v_blur.py

# 或指定任意横屏视频文件夹
python batch_h2v_blur.py "D:\raw_videos\youtube_clips"
```
> 前置要求：本机安装 Python 3.8+ 与 FFmpeg（确保命令行可直接运行 `ffmpeg`）。

## 核心 FFmpeg 滤镜原理
```text
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=20[bg];
[0:v]scale=1080:-2:force_original_aspect_ratio=decrease[fg];
[bg][fg]overlay=(W-w)/2:(H-h)/2
```

## 更多商业实战工具与支持作者
如果你需要 **批量烧录双语字幕、自定义上下标题栏模板、短视频上线前批量质检脚本、多平台电商表格清洗脚本**，或对 **1:1 保真 AI 商业产品大片工作流** 感兴趣，欢迎访问我的爱发电创作者主页交流与支持：

- **爱发电主页（瑞凯AI商业实战室）**：https://ifdian.net/a/ruikaiai
- **商业视觉与视频作品集**：https://ruikai-video-studio.pages.dev/?lang=zh
