import React from 'react';
import { AbsoluteFill, Audio, Sequence, staticFile } from 'remotion';
import { AnimeShot } from '../components/AnimeShot';
import { KineticText } from '../components/KineticText';
import { Subtitles } from '../components/Subtitles';
import { TitleCard } from '../components/TitleCard';
import type { CueSheet } from '../lib/types';

export type AnimeEpisodeProps = {
  cues: CueSheet;
};

export const AnimeEpisode: React.FC<AnimeEpisodeProps> = ({ cues }) => {
  const { meta, titleCard, shots, subtitles, kineticTexts, audio } = cues;

  return (
    <AbsoluteFill style={{ backgroundColor: meta.palette.ink || '#12101A' }}>
      {/* Visual shot timeline driven strictly by cues.json.
          Keep outgoing shot alive underneath incoming crossfade/wipe-left so cuts never flash black. */}
      {shots.map((shot, idx) => {
        const nextShot = shots[idx + 1];
        const nextTrans = nextShot?.transitionIn;
        const tailOverlap =
          nextShot && (nextTrans === 'crossfade' || nextTrans === 'wipe-left')
            ? Math.max(0, nextShot.transitionInFrames ?? 8)
            : 0;
        const safeDuration = Math.min(
          meta.durationInFrames - shot.startFrame,
          shot.durationInFrames + tailOverlap,
        );
        return (
          <Sequence
            key={shot.id}
            name={`${shot.beat}: ${shot.id}`}
            from={shot.startFrame}
            durationInFrames={safeDuration}
          >
            <AnimeShot shot={shot} palette={meta.palette} />
          </Sequence>
        );
      })}

      {/* Kinetic shout/impact typography */}
      <KineticText cues={kineticTexts} />

      {/* Title card overlay */}
      <TitleCard cue={titleCard} palette={meta.palette} />

      {/* Word-timed subtitles */}
      <Subtitles cues={subtitles} aspect={meta.aspect} palette={meta.palette} />

      {/* Optional master mix produced by scripts/mix.py (or separate tracks) */}
      {audio?.masterMix ? <Audio src={staticFile(audio.masterMix)} /> : null}
      {!audio?.masterMix && audio?.voice ? <Audio src={staticFile(audio.voice)} volume={1} /> : null}
      {!audio?.masterMix && audio?.music ? <Audio src={staticFile(audio.music)} volume={0.18} /> : null}
      {!audio?.masterMix && audio?.sfx ? <Audio src={staticFile(audio.sfx)} volume={0.22} /> : null}
    </AbsoluteFill>
  );
};
