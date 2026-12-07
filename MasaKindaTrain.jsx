import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

const W = 1080;
const H = 1920;
const FPS = 30;

/* Melody note schedule: notes start at frame 30, one every 15 frames. */
const NOTE0 = 30;
const NOTE_LEN = 15;

/* Mouth openness 0..1 at a global frame: opens on each note onset. */
const mouthOpen = (frame, delay = 0) => {
  const f = frame - delay;
  if (f < NOTE0 || f >= 870) return 0.12;
  const p = ((f - NOTE0) % NOTE_LEN) / NOTE_LEN;
  if (p < 0.2) return 0.12 + (p / 0.2) * 0.88;
  if (p < 0.75) return 1;
  return 1 - ((p - 0.75) / 0.25) * 0.88;
};

/* Karaoke lines: [startFrame, endFrame, text] */
const LINES = [
  [30, 135, "The wheels on the bus go round and round"],
  [135, 240, "round and round, round and round"],
  [240, 345, "The wheels on the bus go round and round"],
  [345, 450, "all through the town!"],
  [450, 555, "The wheels on the bus go round and round"],
  [555, 660, "round and round, round and round"],
  [660, 765, "The wheels on the bus go round and round"],
  [765, 870, "all through the town!"],
];

const Lyrics = ({ frame }) => {
  const line = LINES.find(([s, e]) => frame >= s && frame < e);
  if (!line) return null;
  const [s, e, text] = line;
  const opacity = interpolate(frame, [s, s + 6, e - 6, e], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const bounce = interpolate(frame, [s, s + 8], [12, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <div
      style={{
        position: "absolute",
        left: 40,
        right: 40,
        bottom: 90,
        display: "flex",
        justifyContent: "center",
        opacity,
        transform: `translateY(${bounce}px)`,
        zIndex: 5,
      }}
    >
      <div
        style={{
          backgroundColor: "rgba(20, 20, 40, 0.62)",
          borderRadius: 999,
          padding: "18px 34px",
          color: "#FFE9A8",
          fontSize: 52,
          fontWeight: 800,
          fontFamily: '"DejaVu Sans", Arial, sans-serif',
          textAlign: "center",
          lineHeight: 1.15,
          textShadow: "0 3px 0 rgba(0,0,0,0.35)",
        }}
      >
        {text}
      </div>
    </div>
  );
};

/* Animated anime mouth: a solid skin core (fully hides the painted mouth)
   + a feathered skin edge (blends into the face) + a dark red mouth that
   opens/closes with the song rhythm. */
const Mouth = ({ cx, cy, w, h, skin, open }) => {
  const scaleY = 0.15 + 0.85 * open;
  return (
    <div
      style={{
        position: "absolute",
        left: cx - (w * 1.7) / 2,
        top: cy - (h * 1.7) / 2,
        width: w * 1.7,
        height: h * 1.7,
        zIndex: 3,
      }}
    >
      <div
        style={{
          position: "absolute",
          inset: 0,
          borderRadius: "50%",
          background: `radial-gradient(ellipse at center, ${skin} 62%, rgba(0,0,0,0) 85%)`,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: "50%",
          width: w * 1.15,
          height: h * 1.15,
          transform: "translate(-50%, -50%)",
          borderRadius: "50%",
          backgroundColor: skin,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: "50%",
          width: w,
          height: h * scaleY,
          transform: "translate(-50%, -50%)",
          borderRadius: "50%",
          backgroundColor: "#6E2B26",
          overflow: "hidden",
        }}
      >
        <div
          style={{
            position: "absolute",
            left: "15%",
            right: "15%",
            bottom: "6%",
            height: "45%",
            borderRadius: "50%",
            backgroundColor: "#E87A7A",
            opacity: open,
          }}
        />
      </div>
    </div>
  );
};

/* Spinning train wheel: 8 spokes rotating over the painted wheel. */
const Wheel = ({ cx, cy, size, frame }) => {
  const angle = frame * 4;
  const spokes = [];
  for (let i = 0; i < 8; i++) {
    const a = (i * Math.PI) / 4;
    const x1 = 50 + 34 * Math.cos(a);
    const y1 = 50 + 34 * Math.sin(a);
    const x2 = 50 + 48 * Math.cos(a);
    const y2 = 50 + 48 * Math.sin(a);
    spokes.push(
      <line key={i} x1={x1} y1={y1} x2={x2} y2={y2} stroke="#2E2A26" strokeWidth="5" strokeLinecap="round" />
    );
  }
  return (
    <div
      style={{
        position: "absolute",
        left: cx - size / 2,
        top: cy - size / 2,
        width: size,
        height: size,
        opacity: 0.5,
        zIndex: 3,
      }}
    >
      <svg
        width={size}
        height={size}
        viewBox="0 0 100 100"
        style={{ transform: `rotate(${angle}deg)` }}
      >
        <circle cx="50" cy="50" r="48" fill="none" stroke="#2E2A26" strokeWidth="4" />
        {spokes}
        <circle cx="50" cy="50" r="10" fill="#2E2A26" />
      </svg>
    </div>
  );
};

/* One scene: Ken Burns zoom + slow pan + gentle train rock.
   The wrapper is exactly the frame size and the image exactly covers it
   (source is 1152x2048 = 9:16, same as the frame), so overlay positions
   measured in frame coordinates stay aligned with the image. */
const Scene = ({ img, frame, start, end, children }) => {
  const local = frame - start;
  const dur = end - start;
  const p = Math.max(0, Math.min(1, local / dur));
  const scale = 1.03 + 0.05 * p;
  const tx = -22 * p;
  const rock = Math.sin((frame * 2 * Math.PI) / 72) * 0.35;
  const opacity = interpolate(frame, [start, start + 10, end - 10, end], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ opacity, overflow: "hidden" }}>
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: W,
          height: H,
          transform: `scale(${scale}) translateX(${tx}px) rotate(${rock}deg)`,
        }}
      >
        <Img src={staticFile(img)} style={{ width: W, height: H, objectFit: "cover" }} />
        {children}
      </div>
    </AbsoluteFill>
  );
};

/* Diagonal speed lines drifting across the frame. */
const SpeedLines = ({ frame }) => {
  const lines = [];
  for (let i = 0; i < 5; i++) {
    const x = ((frame * 26 + i * 290) % 1500) - 220;
    lines.push(
      <div
        key={i}
        style={{
          position: "absolute",
          left: x,
          top: 180 + i * 300,
          width: 260,
          height: 7,
          borderRadius: 4,
          backgroundColor: "#FFFFFF",
          opacity: 0.1,
          transform: "rotate(-24deg)",
        }}
      />
    );
  }
  return <AbsoluteFill style={{ overflow: "hidden" }}>{lines}</AbsoluteFill>;
};

const TitleCard = ({ img, frame, start, end }) => {
  const opacity = interpolate(frame, [start, start + 8, end - 8, end], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const scale = interpolate(frame, [start, end], [1.06, 1.0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ opacity, transform: `scale(${scale})` }}>
      <Img src={staticFile(img)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
    </AbsoluteFill>
  );
};

export const MasaKindaTrain = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  return (
    <AbsoluteFill style={{ backgroundColor: "#1F3A5F" }}>
      <Audio src={staticFile("wheels-melody.wav")} />
      <TitleCard img="title-open.png" frame={frame} start={0} end={30} />

      <Scene img="mk-scene1.webp" frame={frame} start={30} end={240}>
        <SpeedLines frame={frame} />
      </Scene>

      <Scene img="mk-scene2.webp" frame={frame} start={240} end={450}>
        <Mouth cx={451} cy={923} w={103} h={75} skin="#FCC8A8" open={mouthOpen(frame)} />
        <Mouth cx={770} cy={1044} w={103} h={70} skin="#F5CDAA" open={mouthOpen(frame, 2)} />
      </Scene>

      <Scene img="mk-scene3.webp" frame={frame} start={450} end={660}>
        <Wheel cx={309} cy={1594} size={270} frame={frame} />
        <Wheel cx={778} cy={1594} size={270} frame={frame} />
        <Mouth cx={440} cy={782} w={100} h={80} skin="#FCC8A8" open={mouthOpen(frame)} />
        <Mouth cx={680} cy={831} w={98} h={75} skin="#F5CDAA" open={mouthOpen(frame, 2)} />
      </Scene>

      <Scene img="mk-scene4.webp" frame={frame} start={660} end={840}>
        <SpeedLines frame={frame} />
      </Scene>

      <TitleCard img="title-end.png" frame={frame} start={840} end={900} />
      <Lyrics frame={frame} />
    </AbsoluteFill>
  );
};
