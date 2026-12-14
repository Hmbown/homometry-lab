"""Check what viewers download, including the pitches in the encoded soundtrack."""

import json
from pathlib import Path
import shutil
import subprocess
import unittest

import numpy as np

FILMS = Path(__file__).resolve().parents[1] / "films"
VIDEOS = [FILMS / f"homometry-{language}-1080.mp4" for language in ("en", "zh")]


class Delivery(unittest.TestCase):
    def test_captions(self):
        timings = []
        for video in VIDEOS:
            path = video.with_name(video.name.replace("-1080.mp4", ".srt"))
            blocks = path.read_text(encoding="utf-8").strip().split("\n\n")
            self.assertEqual(len(blocks), 34)
            start = "00:00:00,000"
            times = []
            for index, block in enumerate(blocks, 1):
                number, interval, text = block.split("\n", 2)
                self.assertEqual(int(number), index)
                self.assertTrue(text.strip())
                a, b = interval.split(" --> ")
                self.assertEqual(a, start)
                self.assertLess(a, b)
                times.append(b)
                start = b
            self.assertEqual(start, "00:04:46,000")
            timings.append(times)
        self.assertEqual(*timings)

    @unittest.skipUnless(shutil.which("ffprobe"), "Requires ffprobe")
    def test_streams(self):
        for video in VIDEOS:
            streams = json.loads(
                subprocess.check_output(
                    ["ffprobe", "-v", "error", "-show_streams", "-of", "json", video]
                )
            )["streams"]
            v, a = streams
            self.assertEqual(
                (v["codec_name"], v["width"], v["height"]), ("h264", 1080, 1080)
            )
            self.assertEqual((v["nb_frames"], v["r_frame_rate"]), ("8580", "30/1"))
            self.assertEqual((a["codec_name"], a["channels"]), ("aac", 2))
            for stream in streams:
                self.assertAlmostEqual(float(stream["duration"]), 286, delta=0.03)

    @unittest.skipUnless(shutil.which("ffmpeg"), "Requires ffmpeg")
    def test_soundtrack(self):
        hashes = [
            subprocess.check_output(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-i",
                    video,
                    "-map",
                    "0:a",
                    "-c",
                    "copy",
                    "-f",
                    "hash",
                    "-hash",
                    "sha256",
                    "-",
                ]
            )
            for video in VIDEOS
        ]
        self.assertEqual(*hashes)
        for time, pitches in [
            (242.65, {60, 61, 64, 66}),
            (244.65, {60, 61, 63, 67}),
            (281.8, {60, 64, 67}),
        ]:
            raw = subprocess.check_output(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-ss",
                    str(time),
                    "-i",
                    VIDEOS[0],
                    "-t",
                    "0.47",
                    "-ac",
                    "1",
                    "-ar",
                    "12000",
                    "-f",
                    "f32le",
                    "-",
                ]
            )
            samples = np.frombuffer(raw, dtype="<f4")
            spectrum = abs(np.fft.rfft(samples * np.hanning(len(samples)), 12000))

            # Compare peaks in the register shown, ignoring bass and higher overtones.
            def amplitude(key):
                hz = round(440 * 2 ** ((key - 69) / 12))
                return max(spectrum[hz - 4 : hz + 5])

            strongest = sorted(range(60, 69), key=amplitude, reverse=True)[
                : len(pitches)
            ]
            self.assertEqual(set(strongest), pitches)
