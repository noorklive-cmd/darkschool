import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";

const name = process.argv[2];
const { duration, cues } = JSON.parse(readFileSync("src/timing.json"))[name];
const file = "out/master/" + name + ".mp4";
const { streams } = JSON.parse(
  execFileSync("ffprobe", [
    "-v",
    "error",
    "-show_streams",
    "-of",
    "json",
    file,
  ]),
);
const [video, audio] = streams;
assert.deepEqual(
  [
    video.codec_name,
    video.width,
    video.height,
    video.pix_fmt,
    video.avg_frame_rate,
    +video.nb_frames,
  ],
  ["h264", 1080, 1920, "yuv420p", "24/1", duration],
);
assert.equal(audio.codec_name, "aac");
assert.ok(Math.abs(audio.duration - duration / 24) < 0.1);
let previous = 0;
for (const { start, end } of cues) {
  assert.ok(start >= previous && end > start && end <= duration);
  previous = end;
}
execFileSync(
  "ffmpeg",
  ["-v", "error", "-xerror", "-i", file, "-f", "null", "-"],
  { stdio: "inherit" },
);
console.log(name, duration, "frames OK");
