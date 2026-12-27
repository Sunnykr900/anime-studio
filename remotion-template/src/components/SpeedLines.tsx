import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';

interface SpeedLinesProps {
  color?: string;
  opacity?: number;
  density?: number;
  startFrameOffset?: number;
  durationInFrames?: number;
  shotDuration: number;
}

export const SpeedLines: React.FC<SpeedLinesProps> = ({
  color = '#FFFFFF',
  opacity = 0.65,
  density = 42,
  startFrameOffset = 0,
  durationInFrames,
  shotDuration,
}) => {
  const frame = useCurrentFrame();
  const end = startFrameOffset + (durationInFrames ?? shotDuration);
  if (frame < startFrameOffset || frame >= end) return null;

  // Frame-stepped jitter every 2 frames mimics classic hand-drawn anime shimmer
  const step = Math.floor(frame / 2);
  const lines = Array.from({ length: density }, (_, i) => {
    const angleDeg = (360 / density) * i + ((Math.sin(i * 13.7 + step * 5.3) * 0.5) * (360 / density));
    const innerR = 26 + ((Math.sin(i * 7.1 + step * 3.1) + 1) * 0.5) * 16;
    const width = 0.25 + ((Math.cos(i * 19.3 + step * 2.7) + 1) * 0.5) * 1.1;
    const rad = (angleDeg * Math.PI) / 180;
    const radLeft = ((angleDeg - width * 0.6) * Math.PI) / 180;
    const radRight = ((angleDeg + width * 0.6) * Math.PI) / 180;
    const outerR = 80;
    const cx = 50;
    const cy = 50;
    const x1 = cx + Math.cos(rad) * innerR;
    const y1 = cy + Math.sin(rad) * innerR;
    const x2 = cx + Math.cos(radLeft) * outerR;
    const y2 = cy + Math.sin(radLeft) * outerR;
    const x3 = cx + Math.cos(radRight) * outerR;
    const y3 = cy + Math.sin(radRight) * outerR;
    return `${x1.toFixed(2)},${y1.toFixed(2)} ${x2.toFixed(2)},${y2.toFixed(2)} ${x3.toFixed(2)},${y3.toFixed(2)}`;
  });

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', opacity }}>
      <svg viewBox="0 0 100 100" preserveAspectRatio="none" style={{ width: '100%', height: '100%' }}>
        {lines.map((pts, idx) => (
          <polygon key={idx} points={pts} fill={color} />
        ))}
      </svg>
    </AbsoluteFill>
  );
};
