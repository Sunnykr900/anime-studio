import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from 'remotion';
import type { PaletteConfig, TitleCardCue } from '../lib/types';

interface TitleCardProps {
  cue?: TitleCardCue;
  palette: PaletteConfig;
}

export const TitleCard: React.FC<TitleCardProps> = ({ cue, palette }) => {
  const frame = useCurrentFrame();
  if (!cue || !cue.enabled) return null;

  const local = frame - cue.startFrame;
  if (local < 0 || local >= cue.durationInFrames) return null;

  const fadeIn = interpolate(local, [0, 8], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  const fadeOut = interpolate(local, [cue.durationInFrames - 10, cue.durationInFrames], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const lineWidth = interpolate(local, [2, 18], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  const opacity = Math.min(fadeIn, fadeOut);
  const rise = interpolate(local, [0, 12], [24, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'center',
        alignItems: 'center',
        background: `radial-gradient(circle at center, rgba(16,14,28,0.68), rgba(10,8,18,0.88))`,
        opacity,
        pointerEvents: 'none',
      }}
    >
      <div style={{ textAlign: 'center', transform: `translateY(${rise}px)`, maxWidth: '82%' }}>
        {cue.episodeLabel ? (
          <div
            style={{
              fontSize: 24,
              letterSpacing: '0.28em',
              textTransform: 'uppercase',
              color: palette.accent,
              fontWeight: 700,
              marginBottom: 14,
              fontFamily: '"Noto Sans", "Noto Sans Devanagari", system-ui, sans-serif',
            }}
          >
            {cue.episodeLabel}
          </div>
        ) : null}

        <div
          style={{
            fontSize: 82,
            lineHeight: 1.12,
            fontWeight: 900,
            color: '#FFF9F0',
            textShadow: `0 6px 0 ${palette.ink}, 0 0 32px rgba(0,0,0,0.6)`,
            fontFamily: '"Noto Sans Devanagari", "Noto Sans", system-ui, sans-serif',
          }}
        >
          {cue.title}
        </div>

        <div
          style={{
            width: `${lineWidth}%`,
            maxWidth: 420,
            height: 4,
            margin: '18px auto',
            backgroundColor: palette.accent,
            borderRadius: 2,
          }}
        />

        {cue.subtitle ? (
          <div
            style={{
              fontSize: 30,
              color: 'rgba(255,248,236,0.86)',
              fontWeight: 500,
              fontFamily: '"Noto Sans Devanagari", "Noto Sans", system-ui, sans-serif',
            }}
          >
            {cue.subtitle}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};
