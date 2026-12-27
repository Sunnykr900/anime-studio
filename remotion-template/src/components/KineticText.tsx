import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from 'remotion';
import { computeShakeOffset } from '../lib/cueMath';
import type { KineticTextCue } from '../lib/types';

interface KineticTextProps {
  cues: KineticTextCue[];
}

export const KineticText: React.FC<KineticTextProps> = ({ cues }) => {
  const frame = useCurrentFrame();

  return (
    <AbsoluteFill style={{ pointerEvents: 'none' }}>
      {cues.map((cue) => {
        const local = frame - cue.startFrame;
        if (local < 0 || local >= cue.durationInFrames) return null;

        const popScale = interpolate(local, [0, 4, 8], [1.9, 0.94, 1.0], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
          easing: Easing.out(Easing.back(1.8)),
        });
        const opacity = interpolate(
          local,
          [0, 2, Math.max(3, cue.durationInFrames - 6), cue.durationInFrames],
          [0, 1, 1, 0],
          { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' },
        );
        const jitter = cue.shake ? computeShakeOffset(local, 0, Math.min(18, cue.durationInFrames), 8) : { x: 0, y: 0 };
        const size = cue.sizePx ?? 88;

        return (
          <div
            key={cue.id}
            style={{
              position: 'absolute',
              left: `${cue.positionX}%`,
              top: `${cue.positionY}%`,
              transform: `translate(-50%, -50%) translate(${jitter.x}px, ${jitter.y}px) rotate(${cue.angleDeg ?? -4}deg) scale(${popScale})`,
              opacity,
              fontSize: size,
              fontWeight: 900,
              letterSpacing: '0.04em',
              color: cue.color ?? '#FFF6E0',
              WebkitTextStroke: `4px ${cue.strokeColor ?? '#1B1626'}`,
              textShadow: `6px 6px 0 ${cue.strokeColor ?? '#1B1626'}, 0 0 24px rgba(255,95,82,0.55)`,
              whiteSpace: 'nowrap',
              fontFamily: '"Noto Sans Devanagari", "Noto Sans", system-ui, sans-serif',
            }}
          >
            {cue.text}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
