import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';

interface AtmosphereProps {
  mode?: 'none' | 'dust' | 'rain' | 'embers';
  accentColor?: string;
}

export const Atmosphere: React.FC<AtmosphereProps> = ({ mode = 'none', accentColor = '#FFB36B' }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();

  if (mode === 'none') return null;

  const count = mode === 'rain' ? 48 : 26;
  const items = Array.from({ length: count }, (_, i) => {
    const seedX = ((Math.sin(i * 12.9898) * 43758.5453) % 1 + 1) % 1;
    const seedY = ((Math.sin(i * 78.233) * 19341.123) % 1 + 1) % 1;
    const speed = 0.4 + (((Math.cos(i * 31.7) + 1) * 0.5) * 0.9);
    const size = mode === 'rain' ? 1.5 + (i % 2) : 2 + (i % 4) * 1.6;

    if (mode === 'rain') {
      const y = ((seedY * height + frame * (28 * speed)) % (height + 120)) - 60;
      const x = ((seedX * width - frame * (6 * speed)) % width + width) % width;
      return (
        <div
          key={i}
          style={{
            position: 'absolute',
            left: x,
            top: y,
            width: size,
            height: 36 + (i % 3) * 18,
            background: 'linear-gradient(to bottom, rgba(220,240,255,0), rgba(220,240,255,0.45))',
            transform: 'rotate(12deg)',
          }}
        />
      );
    }

    if (mode === 'embers') {
      const y = height - (((seedY * height + frame * (3.2 * speed)) % (height + 40)) - 20);
      const x = seedX * width + Math.sin(frame * 0.05 + i) * 26;
      const alpha = 0.35 + ((Math.sin(frame * 0.12 + i * 2) + 1) * 0.3);
      return (
        <div
          key={i}
          style={{
            position: 'absolute',
            left: x,
            top: y,
            width: size,
            height: size,
            borderRadius: '50%',
            backgroundColor: accentColor,
            opacity: alpha,
            boxShadow: `0 0 ${size * 3}px ${accentColor}`,
          }}
        />
      );
    }

    // dust motes
    const x = (seedX * width + frame * (0.45 * speed) + Math.sin(frame * 0.02 + i) * 14) % width;
    const y = (seedY * height + Math.cos(frame * 0.025 + i * 1.3) * 18 + height) % height;
    const alpha = 0.14 + ((Math.sin(frame * 0.06 + i * 1.7) + 1) * 0.14);
    return (
      <div
        key={i}
        style={{
          position: 'absolute',
          left: x,
          top: y,
          width: size,
          height: size,
          borderRadius: '50%',
          backgroundColor: '#FFF8E7',
          opacity: alpha,
        }}
      />
    );
  });

  return <AbsoluteFill style={{ pointerEvents: 'none', overflow: 'hidden' }}>{items}</AbsoluteFill>;
};
