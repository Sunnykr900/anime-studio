import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame } from 'remotion';

interface FlashFrameProps {
  startFrameOffset?: number;
  durationInFrames?: number;
  color?: string;
  peakOpacity?: number;
}

export const FlashFrame: React.FC<FlashFrameProps> = ({
  startFrameOffset = 0,
  durationInFrames = 4,
  color = '#FFFFFF',
  peakOpacity = 0.85,
}) => {
  const frame = useCurrentFrame();
  const rel = frame - startFrameOffset;
  if (rel < 0 || rel >= durationInFrames) return null;

  const opacity = interpolate(rel, [0, 1, durationInFrames], [peakOpacity, peakOpacity * 0.7, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: color,
        opacity,
        pointerEvents: 'none',
        mixBlendMode: 'screen',
      }}
    />
  );
};
