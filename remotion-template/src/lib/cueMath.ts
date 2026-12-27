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
  baseTiltDeg = 0,
): TransformState {
  const s = Math.max(0.1, Math.min(1, strength));
  const t = clampProgress(localFrame, durationInFrames);

  let state: TransformState;
  switch (move) {
    case 'push-in': {
      const eased = Easing.inOut(Easing.cubic)(t);
      state = {
        scale: 1 + eased * (0.14 * s + 0.04),
        translateX: 0,
        translateY: -eased * 1.2 * s,
        rotateDeg: 0,
      };
      break;
    }
    case 'pull-out': {
      const eased = Easing.inOut(Easing.cubic)(t);
      state = {
        scale: 1 + (1 - eased) * (0.14 * s + 0.04),
        translateX: 0,
        translateY: (1 - eased) * -1.0 * s,
        rotateDeg: 0,
      };
      break;
    }
    case 'punch-in': {
      const punchEnd = Math.min(8, Math.max(4, Math.floor(durationInFrames * 0.2)));
      const p = interpolate(localFrame, [0, punchEnd, durationInFrames], [0, 1, 1.15], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
        easing: Easing.out(Easing.exp),
      });
      state = {
        scale: 1 + p * (0.2 * s + 0.04),
        translateX: 0,
        translateY: -p * 1.0 * s,
        rotateDeg: 0,
      };
      break;
    }
    case 'zoom-to-focal': {
      const eased = Easing.inOut(Easing.quad)(t);
      state = {
        scale: 1.02 + eased * (0.24 * s + 0.08),
        translateX: 0,
        translateY: 0,
        rotateDeg: 0,
      };
      break;
    }
    case 'dutch-push': {
      const eased = Easing.inOut(Easing.cubic)(t);
      const tiltTarget = baseTiltDeg !== 0 ? baseTiltDeg : 3.5 * s + 1.5;
      state = {
        // Extra overscan scale prevents corner gaps when rotating
        scale: 1.14 + eased * (0.16 * s + 0.06),
        translateX: 0,
        translateY: -eased * 0.8 * s,
        rotateDeg: eased * tiltTarget,
      };
      break;
    }
    case 'crane-up': {
      const eased = Easing.inOut(Easing.cubic)(t);
      state = {
        scale: 1.14 + (1 - eased) * 0.06 * s,
        translateX: 0,
        translateY: (0.5 - eased) * -(7 * s + 2),
        rotateDeg: 0,
      };
      break;
    }
    case 'crane-down': {
      const eased = Easing.inOut(Easing.cubic)(t);
      state = {
        scale: 1.14 + eased * 0.06 * s,
        translateX: 0,
        translateY: (eased - 0.5) * -(7 * s + 2),
        rotateDeg: 0,
      };
      break;
    }
    case 'whip-pan-left':
    case 'whip-pan-right': {
      const dir = move === 'whip-pan-left' ? -1 : 1;
      const whipFrames = Math.min(12, Math.max(6, Math.floor(durationInFrames * 0.25)));
      const p = interpolate(localFrame, [0, whipFrames, durationInFrames], [0, 0.92, 1], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
        easing: Easing.out(Easing.exp),
      });
      state = {
        scale: 1.18 + 0.06 * s,
        translateX: dir * (p - 0.5) * (10 * s + 3),
        translateY: 0,
        rotateDeg: 0,
      };
      break;
    }
    case 'pan-left': {
      const pan = (t - 0.5) * -(8 * s + 2);
      state = {
        scale: 1.12 + 0.06 * s,
        translateX: pan,
        translateY: 0,
        rotateDeg: 0,
      };
      break;
    }
    case 'pan-right': {
      const pan = (t - 0.5) * (8 * s + 2);
      state = {
        scale: 1.12 + 0.06 * s,
        translateX: pan,
        translateY: 0,
        rotateDeg: 0,
      };
      break;
    }
    case 'pan-up': {
      const pan = (t - 0.5) * -(6 * s + 2);
      state = {
        scale: 1.12 + 0.06 * s,
        translateX: 0,
        translateY: pan,
        rotateDeg: 0,
      };
      break;
    }
    case 'pan-down': {
      const pan = (t - 0.5) * (6 * s + 2);
      state = {
        scale: 1.12 + 0.06 * s,
        translateX: 0,
        translateY: pan,
        rotateDeg: 0,
      };
      break;
    }
    case 'drift': {
      const waveX = Math.sin(t * Math.PI * 2) * (1.8 * s);
      const waveY = Math.cos(t * Math.PI) * (1.2 * s);
      state = {
        scale: 1.06 + t * 0.04 * s,
        translateX: waveX,
        translateY: waveY,
        rotateDeg: Math.sin(t * Math.PI) * (0.35 * s),
      };
      break;
    }
    case 'static':
    default:
      state = { scale: 1, translateX: 0, translateY: 0, rotateDeg: 0 };
      break;
  }

  // Apply explicit base cameraTiltDeg for non-dutch-push moves with overscan guard
  if (move !== 'dutch-push' && baseTiltDeg !== 0) {
    state.rotateDeg += baseTiltDeg;
    state.scale = Math.max(state.scale, 1 + Math.min(0.28, Math.abs(baseTiltDeg) * 0.032));
  }
  return state;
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
