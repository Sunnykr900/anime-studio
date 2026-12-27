import React from 'react';
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, Video } from 'remotion';
import { computeCameraTransform, computeShakeOffset } from '../lib/cueMath';
import type { PaletteConfig, ShotCue } from '../lib/types';
import { Atmosphere } from './Atmosphere';
import { FlashFrame } from './FlashFrame';
import { SpeedLines } from './SpeedLines';

interface AnimeShotProps {
  shot: ShotCue;
  palette: PaletteConfig;
}

export const AnimeShot: React.FC<AnimeShotProps> = ({ shot, palette }) => {
  const frame = useCurrentFrame();
  const transitionFrames = shot.transitionInFrames ?? 8;

  const cam = computeCameraTransform(
    shot.cameraMove,
    frame,
    shot.durationInFrames,
    shot.cameraStrength ?? 0.5,
    shot.cameraTiltDeg ?? 0,
  );
  const focalX = shot.focalPoint ? Math.max(0, Math.min(100, shot.focalPoint.x)) : 50;
  const focalY = shot.focalPoint ? Math.max(0, Math.min(100, shot.focalPoint.y)) : 50;
  const origin = `${focalX}% ${focalY}%`;

  const shake =
    shot.shake?.enabled
      ? computeShakeOffset(
          frame,
          shot.shake.startFrameOffset ?? 0,
          shot.shake.durationInFrames ?? 10,
          shot.shake.intensityPx ?? 12,
        )
      : { x: 0, y: 0 };

  // Subtle rack-focus pull into sharp clarity over the first 10 frames
  const blurPx = shot.rackFocus
    ? interpolate(frame, [0, Math.min(12, Math.max(6, Math.floor(shot.durationInFrames * 0.2)))], [6, 0], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    : 0;

  // Transition-in opacity / clip / overlay
  const tIn = shot.transitionIn ?? 'cut';
  const shotOpacity =
    tIn === 'crossfade' || tIn === 'dip-black'
      ? interpolate(frame, [0, transitionFrames], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        })
      : 1;
  const wipePct =
    tIn === 'wipe-left'
      ? interpolate(frame, [0, transitionFrames], [100, 0], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        })
      : 0;

  // Smooth widescreen cinema letterbox bars for dramatic beats
  const barPct = shot.cinemaBars
    ? interpolate(frame, [0, 8, Math.max(9, shot.durationInFrames - 8), shot.durationInFrames], [0, 8.5, 8.5, 0], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    : 0;

  return (
    <AbsoluteFill
      data-camera-angle={shot.cameraAngle ?? 'eye-level'}
      style={{
        backgroundColor: palette.ink || '#12101A',
        opacity: shotOpacity,
        clipPath: tIn === 'wipe-left' ? `inset(0 ${wipePct}% 0 0)` : undefined,
        overflow: 'hidden',
      }}
    >
      {/* Base media or multi-layer parallax */}
      {shot.layers && shot.layers.length > 0 ? (
        shot.layers.map((layer, idx) => {
          const depthFactor = 0.25 + layer.depth * 0.95;
          const layerTransform = `translate(${cam.translateX * depthFactor}%, ${cam.translateY * depthFactor}%) translate(${shake.x * depthFactor}px, ${shake.y * depthFactor}px) scale(${1 + (cam.scale - 1) * depthFactor}) rotate(${cam.rotateDeg * depthFactor}deg)`;
          return (
            <AbsoluteFill key={`${shot.id}-layer-${idx}`} style={{ opacity: layer.opacity ?? 1 }}>
              <Img
                src={staticFile(layer.src)}
                style={{
                  width: '100%',
                  height: '100%',
                  objectFit: layer.objectFit ?? 'cover',
                  transform: layerTransform,
                  transformOrigin: origin,
                  filter: blurPx > 0.05 ? `blur(${blurPx.toFixed(2)}px)` : undefined,
                }}
              />
            </AbsoluteFill>
          );
        })
      ) : (
        <AbsoluteFill
          style={{
            transform: `translate(${cam.translateX}%, ${cam.translateY}%) translate(${shake.x}px, ${shake.y}px) scale(${cam.scale}) rotate(${cam.rotateDeg}deg)`,
            transformOrigin: origin,
            filter: blurPx > 0.05 ? `blur(${blurPx.toFixed(2)}px)` : undefined,
          }}
        >
          {shot.mediaType === 'video' ? (
            <Video
              src={staticFile(shot.src)}
              style={{ width: '100%', height: '100%', objectFit: 'cover' }}
            />
          ) : (
            <Img
              src={staticFile(shot.src)}
              style={{ width: '100%', height: '100%', objectFit: 'cover' }}
            />
          )}
        </AbsoluteFill>
      )}

      {/* Optional mood tint */}
      {shot.tint ? (
        <AbsoluteFill
          style={{ backgroundColor: shot.tint, pointerEvents: 'none', mixBlendMode: 'soft-light' }}
        />
      ) : null}

      {/* Subtle anime vignette for focus */}
      <AbsoluteFill
        style={{
          pointerEvents: 'none',
          background:
            'radial-gradient(ellipse at center, rgba(0,0,0,0) 58%, rgba(12,10,20,0.42) 100%)',
        }}
      />

      {/* Ambient motion (dust / rain / embers) */}
      <Atmosphere mode={shot.atmosphere ?? 'none'} accentColor={palette.accent} />

      {/* Action speed lines */}
      {shot.speedLines?.enabled ? (
        <SpeedLines
          color={shot.speedLines.color}
          opacity={shot.speedLines.opacity}
          density={shot.speedLines.density}
          startFrameOffset={shot.speedLines.startFrameOffset}
          durationInFrames={shot.speedLines.durationInFrames}
          shotDuration={shot.durationInFrames}
        />
      ) : null}

      {/* Impact or transition white flash */}
      {tIn === 'flash-white' ? (
        <FlashFrame startFrameOffset={0} durationInFrames={Math.max(4, Math.min(8, transitionFrames))} color="#FFFFFF" peakOpacity={0.9} />
      ) : null}
      {shot.flash?.enabled ? (
        <FlashFrame
          startFrameOffset={shot.flash.startFrameOffset}
          durationInFrames={shot.flash.durationInFrames}
          color={shot.flash.color}
          peakOpacity={shot.flash.peakOpacity}
        />
      ) : null}

      {/* Optional widescreen cinema bars for dramatic reveals & action peaks */}
      {barPct > 0.1 ? (
        <>
          <div
            style={{
              position: 'absolute',
              top: 0,
              left: 0,
              right: 0,
              height: `${barPct}%`,
              backgroundColor: '#0A0812',
              pointerEvents: 'none',
            }}
          />
          <div
            style={{
              position: 'absolute',
              bottom: 0,
              left: 0,
              right: 0,
              height: `${barPct}%`,
              backgroundColor: '#0A0812',
              pointerEvents: 'none',
            }}
          />
        </>
      ) : null}
    </AbsoluteFill>
  );
};
