import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame } from 'remotion';
import type { AspectShape, PaletteConfig, SubtitleCue } from '../lib/types';

interface SubtitlesProps {
  cues: SubtitleCue[];
  aspect: AspectShape;
  palette: PaletteConfig;
}

export const Subtitles: React.FC<SubtitlesProps> = ({ cues, aspect, palette }) => {
  const frame = useCurrentFrame();
  const active = cues.find((c) => frame >= c.startFrame && frame <= c.endFrame);
  if (!active) return null;

  const fadeIn = interpolate(frame, [active.startFrame, active.startFrame + 4], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fadeOut = interpolate(frame, [active.endFrame - 4, active.endFrame], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const opacity = Math.min(fadeIn, fadeOut);
  const bottomPct = aspect === '9:16' ? '16%' : '7%';
  const fontSize = aspect === '9:16' ? 44 : 42;
  const maxWidth = aspect === '9:16' ? '86%' : '78%';

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'flex-end',
        alignItems: 'center',
        paddingBottom: bottomPct,
        pointerEvents: 'none',
        opacity,
      }}
    >
      <div
        style={{
          maxWidth,
          padding: '14px 28px',
          borderRadius: 12,
          backgroundColor: palette.subtitleBg || 'rgba(14, 12, 22, 0.72)',
          border: `1.5px solid rgba(255, 255, 255, 0.16)`,
          textAlign: 'center',
          boxShadow: '0 8px 28px rgba(0,0,0,0.42)',
        }}
      >
        {active.speaker ? (
          <div
            style={{
              fontSize: Math.round(fontSize * 0.56),
              fontWeight: 700,
              letterSpacing: '0.08em',
              textTransform: 'uppercase',
              color: palette.accent,
              marginBottom: 4,
              fontFamily: '"Noto Sans", "Noto Sans Devanagari", system-ui, sans-serif',
            }}
          >
            {active.speaker}
          </div>
        ) : null}

        <div
          style={{
            fontSize,
            lineHeight: 1.32,
            fontWeight: 700,
            color: '#FFFDF7',
            textShadow: '0 2px 6px rgba(0,0,0,0.85)',
            fontFamily: '"Noto Sans Devanagari", "Noto Sans", system-ui, sans-serif',
          }}
        >
          {active.words && active.words.length > 0 ? (
            active.words.map((w, idx) => {
              const isSpoken = frame >= w.startFrame && frame <= w.endFrame;
              const alreadySpoken = frame > w.endFrame;
              return (
                <span
                  key={`${active.id}-w-${idx}`}
                  style={{
                    color: isSpoken ? palette.accent : alreadySpoken ? '#FFFFFF' : 'rgba(255,255,255,0.72)',
                    display: 'inline-block',
                    marginRight: '0.26em',
                    transform: isSpoken ? 'scale(1.06)' : 'scale(1)',
                  }}
                >
                  {w.word}
                </span>
              );
            })
          ) : (
            active.text
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};
