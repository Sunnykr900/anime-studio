import { Easing, interpolate } from 'remotion';
import type { CameraMoveType } from './types';

export interface TransformState {
  scale: number;
  translateX: number; // percentage
  translateY: number; // percentage
  rotateDeg: number;
}

export function clampProgress(frame: number, totalFrames: number): number {
  if (totalFrames <= 1) return 0;
  return Math.max(0, Math.min(1, frame / (totalFrames - 1)));
}

export function computeCameraTransform(
  move: CameraMoveType,
  localFrame: number,
  durationInFrames: number,
  strength = 0.5,
): TransformState {
  const s = Math.max(0.1, Math.min(1, strength));
  const t = clampProgress(localFrame, durationInFrames);

  switch (move) {
    case 'push-in': {
      const eased = Easing.inOut(Easing.cubic)(t);
      return {
        scale: 1 + eased * (0.14 * s + 0.04),
        translateX: 0,
        translateY: -eased * 1.2 * s,
        rotateDeg: 0,
      };
    }
    case 'pull-out': {
      const eased = Easing.inOut(Easing.cubic)(t);
      return {
        scale: 1 + (1 - eased) * (0.14 * s + 0.04),
        translateX: 0,
        translateY: (1 - eased) * -1.0 * s,
        rotateDeg: 0,
      };
    }
    case 'punch-in': {
      const punchEnd = Math.min(8, Math.max(4, Math.floor(durationInFrames * 0.2)));
      const p = interpolate(localFrame, [0, punchEnd, durationInFrames], [0, 1, 1.15], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
        easing: Easing.out(Easing.exp),
      });
      return {
        scale: 1 + p * (0.2 * s + 0.04),
        translateX: 0,
        translateY: -p * 1.0 * s,
        rotateDeg: 0,
      };
    }
    case 'pan-left': {
      const pan = (t - 0.5) * -(8 * s + 2);
      return {
        scale: 1.12 + 0.06 * s,
        translateX: pan,
        translateY: 0,
        rotateDeg: 0,
      };
    }
    case 'pan-right': {
      const pan = (t - 0.5) * (8 * s + 2);
      return {
        scale: 1.12 + 0.06 * s,
        translateX: pan,
        translateY: 0,
        rotateDeg: 0,
      };
    }
    case 'pan-up': {
      const pan = (t - 0.5) * -(6 * s + 2);
      return {
        scale: 1.12 + 0.06 * s,
        translateX: 0,
        translateY: pan,
        rotateDeg: 0,
      };
    }
    case 'pan-down': {
      const pan = (t - 0.5) * (6 * s + 2);
      return {
        scale: 1.12 + 0.06 * s,
        translateX: 0,
        translateY: pan,
        rotateDeg: 0,
      };
    }
    case 'drift': {
      const waveX = Math.sin(t * Math.PI * 2) * (1.8 * s);
      const waveY = Math.cos(t * Math.PI) * (1.2 * s);
      return {
        scale: 1.06 + t * 0.04 * s,
        translateX: waveX,
        translateY: waveY,
        rotateDeg: Math.sin(t * Math.PI) * (0.35 * s),
      };
    }
    case 'static':
    default:
      return { scale: 1, translateX: 0, translateY: 0, rotateDeg: 0 };
  }
}

/** Deterministic pseudo-random shake offset (no Math.random flicker across renders). */
export function computeShakeOffset(
  localFrame: number,
  startOffset: number,
  durationFrames: number,
  intensityPx: number,
): { x: number; y: number } {
  const f = localFrame - startOffset;
  if (f < 0 || f >= durationFrames) {
    return { x: 0, y: 0 };
  }
  const decay = 1 - f / Math.max(1, durationFrames);
  const amp = intensityPx * decay * decay;
  const x = Math.sin(f * 2.9 + 0.7) * amp;
  const y = Math.cos(f * 3.7 + 1.3) * amp;
  return { x, y };
}
