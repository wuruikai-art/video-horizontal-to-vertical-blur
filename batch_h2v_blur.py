# -*- coding: utf-8 -*-
"""
横屏视频批量转 9:16 竖屏（自动高斯模糊背景，零裁切不变形）
零第三方 Python 依赖（仅调用系统 ffmpeg），一键批量转换目录下所有视频
作者：瑞凯AI商业实战室 (https://ifdian.net/a/ruikaiai)
协议：MIT License
"""
import os
import shutil
import subprocess
import sys

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".avi", ".webm"}
TARGET_DIR = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(TARGET_DIR, "vertical_out")
TARGET_W, TARGET_H = 1080, 1920
BLUR_SIGMA = 20  # 高斯模糊强度（建议 15~30）


def convert_to_vertical(src_path, dst_path):
    # 底层：按比例放大铺满 1080x1920 并做高斯模糊；顶层：原视频等比缩放至宽 1080 居中叠加，零变形不裁切
    vf = (
        f"[0:v]scale={TARGET_W}:{TARGET_H}:force_original_aspect_ratio=increase,"
        f"crop={TARGET_W}:{TARGET_H},gblur=sigma={BLUR_SIGMA}[bg];"
        f"[0:v]scale={TARGET_W}:-2:force_original_aspect_ratio=decrease[fg];"
        f"[bg][fg]overlay=(W-w)/2:(H-h)/2"
    )
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", src_path,
        "-filter_complex", vf,
        "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        dst_path,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    return res.returncode == 0, res.stderr.strip()


def main():
    if not shutil.which("ffmpeg"):
        print("[提示] 未检测到 ffmpeg，请先安装 FFmpeg 并将其 bin 目录加入系统环境变量 PATH。")
        sys.exit(1)

    files = [
        f for f in sorted(os.listdir(TARGET_DIR))
        if os.path.splitext(f)[1].lower() in VIDEO_EXTS
    ]
    if not files:
        print(f"[提示] 目录 {TARGET_DIR} 下未找到视频文件。")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    ok_cnt = 0
    for idx, fname in enumerate(files, 1):
        src = os.path.join(TARGET_DIR, fname)
        stem = os.path.splitext(fname)[0]
        dst = os.path.join(OUTPUT_DIR, f"{stem}_9x16.mp4")
        print(f"[{idx}/{len(files)}] 正在转换: {fname} -> {os.path.basename(dst)} ...")
        ok, err = convert_to_vertical(src, dst)
        if ok:
            ok_cnt += 1
            print(f"  -> 成功")
        else:
            print(f"  -> 失败: {err}")

    print(f"\n全部处理完成！成功 {ok_cnt}/{len(files)} 条，输出目录：{OUTPUT_DIR}")


if __name__ == "__main__":
    main()
