import React from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import films from "./timing.json";

const range = (n) => Array.from({ length: n }, (_, i) => i);
const unit = (x) => Math.max(0, Math.min(1, x));
const ease = (x) => 1 - (1 - unit(x)) ** 3;
function Sculpture({ f, scene, steps }) {
  const t = f / 24;
  const angle = steps ? 0.58 + 0.28 * Math.sin(t * 0.52) : 0.4 + t * 0.17;
  const c = Math.cos(angle),
    s = Math.sin(angle);
  const tilt = 0.43 + 0.19 * Math.cos(t * 0.65);
  const scale = [1, 1.42, 0.85, 1.26, 1, 0.79, 1.14][scene];
  const walk = Math.max(0, (f - 155) / 32);
  const hop = walk % 1;
  const height = 4 * hop * (1 - hop);
  const project = (x, z, y) => [
    540 + scale * (x * c - z * s),
    1090 + scale * ((x * s + z * c) * tilt - y),
  ];
  const blocks = steps
    ? range(23).map((i) => {
        const x = i - 7 - walk;
        return [x * 170, 0, x * 148, 82, 246, false];
      })
    : range(81).map((i) => {
        const x = (i % 9) - 4,
          z = Math.floor(i / 9) - 4,
          d = Math.hypot(x, z);
        const lift = ease((f - 103) / 32);
        return [
          x * 142,
          z * 142,
          d === 0
            ? lift * 265
            : -60 - lift * 190 + Math.cos(d * 2 - t * 3) * 65,
          64,
          64,
          d === 0,
        ];
      });
  blocks.sort(([x, z], [a, b]) => (x - a) * s + (z - b) * c);
  const nearest = Math.round(walk) - walk;
  const [sx, sy] = project(nearest * 170, 0, nearest * 148);
  const [bx, by] = project(0, 0, 64 + height * 132);
  return (
    <svg width="1080" height="1920" style={{ position: "absolute" }}>
      <defs>
        <linearGradient id="side" x2="0" y2="1">
          <stop stopColor="#555" />
          <stop offset=".45" stopColor="#161616" />
          <stop offset="1" stopColor="#030303" />
        </linearGradient>
        <radialGradient id="pearl" cx=".33" cy=".2" r=".85">
          <stop stopColor="white" />
          <stop offset=".47" stopColor="#eee" />
          <stop offset="1" stopColor="#444" />
        </radialGradient>
        <radialGradient id="halo">
          <stop stopColor="white" stopOpacity=".62" />
          <stop offset="1" stopColor="white" stopOpacity="0" />
        </radialGradient>
      </defs>
      {blocks.map(([x, z, y, w, l, lit], i) => {
        const corners = [
          [-w, -l],
          [w, -l],
          [w, l],
          [-w, l],
        ];
        const face = (h) => corners.map(([a, b]) => project(x + a, z + b, h));
        const top = face(y),
          bottom = face(y - 920);
        const light = 145 + 75 * Math.sin(t * 2 + x * 0.004 + z * 0.003);
        return (
          <g key={i} stroke="#999" strokeOpacity=".22">
            {[s > 0 ? 1 : 3, c > 0 ? 2 : 0].map((a, j) => {
              const b = (a + 1) % 4;
              return (
                <polygon
                  key={a}
                  points={[top[a], top[b], bottom[b], bottom[a]].join(" ")}
                  fill={lit ? "#ccc" : j ? "url(#side)" : "#111"}
                />
              );
            })}
            <polygon
              points={top.join(" ")}
              fill={
                lit ? "white" : "rgb(" + [light, light, light].join(",") + ")"
              }
            />
          </g>
        );
      })}
      {steps && (
        <ellipse
          cx={sx}
          cy={sy}
          rx={70 * scale}
          ry={19 * scale}
          opacity={0.65 * (1 - height)}
          fill="black"
        />
      )}
      <circle
        cx={bx}
        cy={steps ? by : project(0, 0, 265 * ease((f - 103) / 32))[1]}
        r={218 * scale}
        fill="url(#halo)"
      />
      {steps && <circle cx={bx} cy={by} r={64 * scale} fill="url(#pearl)" />}
      {range(90).map((i) => (
        <circle
          key={i}
          cx={(i * 433 + Math.sin(t + i) * 32) % 1080}
          cy={1600 - ((i * 367 + t * 26) % 1450)}
          r={(i % 3) + 0.4}
          fill="white"
          opacity={0.23 + 0.2 * Math.cos(t + i)}
        />
      ))}
    </svg>
  );
}
export function Series({ name }) {
  const f = useCurrentFrame(),
    { cues, duration } = films[name];
  const scene = Math.max(
    0,
    cues.findLastIndex((q) => q.start <= f),
  );
  const { start, end, line } = cues[scene];
  const words = line.split(" "),
    last = words.pop().toUpperCase();
  const age = f - start;
  const fade = unit((duration - 48 - f) / 10);
  return (
    <AbsoluteFill
      style={{
        background: "#050505",
        color: "white",
        fontFamily: "Arial,sans-serif",
        textAlign: "center",
      }}
    >
      <Audio src={staticFile("series/" + name + ".wav")} />
      <AbsoluteFill
        style={{
          opacity: fade,
          background:
            "radial-gradient(ellipse at 49% 54%,#888,#202020 38%,#050505 68%)",
        }}
      >
        <Sculpture f={f} scene={scene} steps={name === "Degrau"} />
        <AbsoluteFill
          style={{
            background:
              "linear-gradient(#050505 6%,rgba(5,5,5,.94) 28%,transparent 46%,transparent 62%,#050505 84%)",
          }}
        />
        <div style={{ marginTop: 198, fontSize: 24, letterSpacing: 10 }}>
          DARK SCHOOL　/　0{name === "Degrau" ? 1 : 2}
        </div>
        <div
          style={{
            position: "absolute",
            top: 359,
            left: 105,
            right: 105,
            opacity: unit((age + 2) / 5) * unit((end + 4 - f) / 5),
            transform: "translateY(" + 32 * (1 - ease(age / 9)) + "px)",
          }}
        >
          <div style={{ fontSize: 54, fontWeight: 600, lineHeight: 1.13 }}>
            {words.join(" ")}
          </div>
          <div
            style={{
              marginTop: 8,
              fontWeight: 900,
              fontSize: Math.min(164, 1140 / last.length),
              letterSpacing: -4,
              textShadow: "0 0 36px #ffffff66",
              transform: "scale(" + (0.8 + 0.2 * ease((age - 2) / 10)) + ")",
            }}
          >
            {last}
          </div>
        </div>
        <div
          style={{
            position: "absolute",
            top: 1550,
            left: 240,
            right: 240,
            display: "flex",
            gap: 12,
          }}
        >
          {cues.map((_, i) => (
            <div
              key={i}
              style={{
                flex: 1,
                height: 4,
                background: i <= scene ? "white" : "#444",
              }}
            />
          ))}
        </div>
      </AbsoluteFill>
      <div
        style={{
          position: "absolute",
          top: 867,
          width: "100%",
          opacity: 1 - fade,
          transform: "scale(" + (1 + (f - duration) * 0.001) + ")",
        }}
      >
        <strong style={{ fontSize: 92, letterSpacing: -4 }}>
          Alex Des1gner
        </strong>
        <div style={{ fontSize: 39, letterSpacing: 5, marginTop: 16 }}>
          — Produtos infinitos.
        </div>
      </div>
    </AbsoluteFill>
  );
}
