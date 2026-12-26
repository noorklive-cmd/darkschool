import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  staticFile,
  useCurrentFrame,
} from "remotion";
import timing from "./timing.json";

const unit = (n) => Math.min(1, Math.max(0, n));
function Weather({ sea, f }) {
  return (
    <svg width="1080" height="1920" style={{ position: "absolute" }}>
      <defs>
        <linearGradient id="beam">
          <stop stopColor="white" stopOpacity="0" />
          <stop offset="1" stopColor="white" stopOpacity=".58" />
        </linearGradient>
      </defs>
      {sea && (
        <path
          d="M1022 755 L-100 540 L-100 1000Z"
          fill="url(#beam)"
          transform={"rotate(" + 16 * Math.sin(f / 34) + " 1022 755)"}
          opacity={0.5 + 0.45 * Math.sin(f / 18)}
        />
      )}
      {Array.from({ length: 145 }, (_, i) => {
        const z = 1 + (i % 9) / 5;
        const y = (i * 379 + f * z * (sea ? 12 : -1.6) + 3840) % 1920;
        const x =
          (i * 613 + (sea ? -y * 0.18 : 36 * Math.sin(f / 30 + i)) + 1080) %
          1080;
        return (
          <line
            key={i}
            x1={x}
            y1={y}
            x2={x - (sea ? 4 * z : 1)}
            y2={y + (sea ? 22 * z : 2)}
            stroke="white"
            strokeLinecap="round"
            strokeWidth={sea ? 1 : z * 1.6}
            opacity={0.24 + 0.2 * Math.sin(i + f / 11)}
          />
        );
      })}
    </svg>
  );
}

export function Parable({ name }) {
  const f = useCurrentFrame(),
    sea = name === "Farol";
  const { duration, cues } = timing[name];
  const index = Math.max(
    0,
    cues.findLastIndex((c) => c.start <= f),
  );
  const { start, end, line } = cues[index];
  const enter = unit((f - start + 3) / 6),
    finish = unit((duration - 34 - f) / 12);
  const close = sea
    ? [1, 2, 3, 5].includes(index)
    : [2, 3, 4, 5, 6].includes(index);
  const scale = close ? (sea ? 1.32 : 1.46) : 1;
  const words = line.split(" ");
  const emphasis = words.pop();
  return (
    <AbsoluteFill
      style={{
        background: "#040404",
        color: "white",
        textAlign: "center",
        fontFamily: "Georgia,serif",
      }}
    >
      <Audio src={staticFile("series/" + name + ".wav")} />
      <AbsoluteFill style={{ opacity: finish, overflow: "hidden" }}>
        <Img
          src={staticFile("series/gravuras.png")}
          style={{
            position: "absolute",
            width: 2180 * scale,
            [sea ? "right" : "left"]: -5 - (close ? (sea ? 235 : 60) : 0),
            top: 960 - 1090 * scale,
          }}
        />
        <Weather sea={sea} f={f} />
        <AbsoluteFill
          style={{
            background:
              "linear-gradient(#000 1%,transparent 29%,#0003 36%,#000b 49%,transparent 63%,#0001 73%,#000 98%)",
          }}
        />
        <div
          style={{
            position: "absolute",
            top: 165,
            width: "100%",
            fontSize: 28,
            letterSpacing: 9,
          }}
        >
          DARK SCHOOL
        </div>
        <div
          style={{
            position: "absolute",
            left: 95,
            right: 95,
            top: 910,
            opacity: enter * unit((end + 5 - f) / 5),
            transform: "translateY(calc(-50% + " + 18 * (1 - enter) + "px))",
            fontSize: 72,
            fontWeight: 700,
            lineHeight: 1.04,
            textShadow: "0 3px 7px black, 0 0 25px black",
            textWrap: "balance",
          }}
        >
          {words.join(" ")}
          <div
            style={{
              fontStyle: "italic",
              fontSize: Math.min(115, 1400 / emphasis.length),
              letterSpacing: 3 * (1 - enter),
            }}
          >
            {emphasis}
          </div>
        </div>
        <div
          style={{
            position: "absolute",
            bottom: 206,
            width: "100%",
            fontSize: 27,
            letterSpacing: 7,
          }}
        >
          {sea ? "IV　·　O FAROL" : "III　·　O PORTÃO"}
        </div>
      </AbsoluteFill>
      <div style={{ margin: "auto", opacity: 1 - finish, fontSize: 92 }}>
        Alex Des1gner
        <div style={{ fontSize: 42, fontStyle: "italic", marginTop: 15 }}>
          — Produtos infinitos.
        </div>
      </div>
    </AbsoluteFill>
  );
}
