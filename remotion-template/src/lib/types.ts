export type AspectShape = '16:9' | '9:16';

export type CameraAngleType =
  | 'eye-level'
  | 'low-angle'
  | 'high-angle'
  | 'worms-eye'
  | 'birds-eye'
  | 'dutch-tilt'
  | 'over-the-shoulder'
  | 'pov'
  | 'extreme-close-up'
  | 'two-shot'
  | 'tracking-side'
  | 'silhouette-backlight';

export type CameraMoveType =
  | 'static'
  | 'push-in'
  | 'pull-out'
  | 'punch-in'
  | 'zoom-to-focal'
  | 'pan-left'
  | 'pan-right'
  | 'pan-up'
  | 'pan-down'
  | 'crane-up'
  | 'crane-down'
  | 'whip-pan-left'
  | 'whip-pan-right'
  | 'dutch-push'
  | 'drift';

export interface FocalPoint {
  x: number; // 0..100 percentage across frame width
  y: number; // 0..100 percentage across frame height
}

export type TransitionType =
  | 'cut'
  | 'crossfade'
  | 'flash-white'
  | 'dip-black'
  | 'wipe-left';

export interface PaletteConfig {
  primary: string;
  secondary: string;
  accent: string;
  ink: string;
  subtitleBg: string;
}

export interface CueMeta {
  title: string;
  episodeLabel?: string;
  language: 'hi' | 'hinglish' | 'en' | string;
  fps: number;
  width: number;
  height: number;
  aspect: AspectShape;
  durationInFrames: number;
  palette: PaletteConfig;
}

export interface TitleCardCue {
  enabled: boolean;
  startFrame: number;
  durationInFrames: number;
  title: string;
  subtitle?: string;
  episodeLabel?: string;
}

export interface ParallaxLayerSpec {
  src: string;
  depth: number; // 0 = far sky (slow), 1 = foreground (fast)
  opacity?: number;
  objectFit?: 'cover' | 'contain';
}

export interface SpeedLinesSpec {
  enabled: boolean;
  startFrameOffset?: number;
  durationInFrames?: number;
  color?: string;
  opacity?: number;
  density?: number;
}

export interface ShakeSpec {
  enabled: boolean;
  startFrameOffset?: number;
  durationInFrames?: number;
  intensityPx?: number;
}

export interface FlashSpec {
  enabled: boolean;
  startFrameOffset?: number;
  durationInFrames?: number;
  color?: string;
  peakOpacity?: number;
}

export interface ShotCue {
  id: string;
  beat: 'hook' | 'setup' | 'turn' | 'climax' | 'payoff' | string;
  startFrame: number;
  durationInFrames: number;
  mediaType: 'still' | 'video';
  src: string; // relative to public/
  layers?: ParallaxLayerSpec[]; // optional multi-layer parallax assets
  cameraAngle?: CameraAngleType;
  focalPoint?: FocalPoint; // target anchor for transformOrigin zooms/pushes
  cameraTiltDeg?: number; // base or peak Dutch tilt angle in degrees
  cameraMove: CameraMoveType;
  cameraStrength?: number; // 0..1 default 0.5
  cinemaBars?: boolean; // subtle widescreen letterbox bars for dramatic beats
  rackFocus?: boolean; // subtle soft focus transition into sharp focus at shot start
  transitionIn?: TransitionType;
  transitionInFrames?: number;
  speedLines?: SpeedLinesSpec;
  shake?: ShakeSpec;
  flash?: FlashSpec;
  atmosphere?: 'none' | 'dust' | 'rain' | 'embers';
  tint?: string;
  notes?: string;
}

export interface WordTimestamp {
  word: string;
  startFrame: number;
  endFrame: number;
}

export interface SubtitleCue {
  id: string;
  speaker?: string;
  text: string;
  startFrame: number;
  endFrame: number;
  words?: WordTimestamp[];
}

export interface KineticTextCue {
  id: string;
  text: string;
  startFrame: number;
  durationInFrames: number;
  positionX: number; // 0..100 percentage
  positionY: number; // 0..100 percentage
  color?: string;
  strokeColor?: string;
  sizePx?: number;
  angleDeg?: number;
  shake?: boolean;
}

export interface AudioTrackCue {
  masterMix?: string; // relative to public/, recommended output of scripts/mix.py
  voice?: string;
  music?: string;
  sfx?: string;
}

export interface CueSheet {
  meta: CueMeta;
  titleCard?: TitleCardCue;
  shots: ShotCue[];
  subtitles: SubtitleCue[];
  kineticTexts: KineticTextCue[];
  audio?: AudioTrackCue;
}
