"""Regenerate the synthetic F3 audio or F4 signal fixture in a new directory."""

import argparse
import json
import math
import random
import struct
import wave
from pathlib import Path


def setup_f3_fixtures(d: Path) -> None:
    """生成 16 秒多讲者混合原始 WAV（音量悬殊 + 60Hz 底噪 + 静音段 + 喷麦峰值）。"""
    sr = 44100
    dur_s = 16.0
    n_total = int(sr * dur_s)
    rng = random.Random(42)
    frames = bytearray()
    for i in range(n_total):
        t = i / sr
        hum = 0.008 * math.sin(2 * math.pi * 60.0 * t) + rng.uniform(-0.004, 0.004)
        sig = hum
        if 0.4 <= t < 3.6:
            # 讲者 A：偏小声 (-30 dBFS 左右)
            env = 0.5 + 0.5 * math.sin(2 * math.pi * 2.5 * t)
            sig += 0.032 * env * (
                0.7 * math.sin(2 * math.pi * 165 * t) + 0.3 * math.sin(2 * math.pi * 330 * t)
            )
        elif 6.5 <= t < 10.5:
            # 讲者 B：较大声且含两次喷麦尖峰
            env = 0.6 + 0.4 * math.sin(2 * math.pi * 3.1 * t)
            sig += 0.36 * env * (
                0.65 * math.sin(2 * math.pi * 210 * t) + 0.35 * math.sin(2 * math.pi * 420 * t)
            )
            if abs(t - 7.40) < 0.004 or abs(t - 9.25) < 0.004:
                sig = 0.96  # 近削波爆音喷麦峰值 (-0.35 dBFS)
        elif 12.2 <= t < 15.6:
            # 讲者 A 第二段
            env = 0.5 + 0.5 * math.sin(2 * math.pi * 2.2 * t)
            sig += 0.045 * env * (
                0.7 * math.sin(2 * math.pi * 170 * t) + 0.3 * math.sin(2 * math.pi * 340 * t)
            )
        val = max(-1.0, min(1.0, sig))
        frames.extend(struct.pack("<h", int(val * 32767)))

    with wave.open(str(d / "raw_episode.wav"), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(bytes(frames))


def setup_f4_fixtures(d: Path) -> None:
    """生成 500,000 × 2 通道交错 float32 科学时序二进制，内含 4 个单点高幅异常尖峰。"""
    n_samples = 500_000
    n_ch = 2
    buf = bytearray(n_samples * n_ch * 4)
    rng = random.Random(1024)
    spikes = {(0, 41237): 9.5, (0, 287650): -9.2, (1, 138901): 9.3, (1, 441009): -9.4}
    for i in range(n_samples):
        t = i * 0.001
        c0 = 0.65 * math.sin(2 * math.pi * 1.8 * t) + 0.25 * math.cos(2 * math.pi * 11.3 * t) + rng.uniform(-0.08, 0.08)
        c1 = 0.55 * math.sin(2 * math.pi * 2.4 * t + 0.7) + 0.30 * math.sin(2 * math.pi * 17.0 * t) + rng.uniform(-0.08, 0.08)
        if (0, i) in spikes:
            c0 = spikes[(0, i)]
        if (1, i) in spikes:
            c1 = spikes[(1, i)]
        struct.pack_into("<ff", buf, i * 8, c0, c1)

    (d / "sample_signal.bin").write_bytes(bytes(buf))
    meta = {
        "channels": ["ch0_accel", "ch1_ecg"],
        "sample_rate_hz": 1000,
        "num_samples": n_samples,
        "dtype": "float32_le",
        "layout": "interleaved",
    }
    (d / "sample_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("f3", "f4"))
    parser.add_argument("output_dir", type=Path, help="A new directory for generated files")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=False)
    generators = {"f3": setup_f3_fixtures, "f4": setup_f4_fixtures}
    generators[args.task](args.output_dir)


if __name__ == "__main__":
    main()
