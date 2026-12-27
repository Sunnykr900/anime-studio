import React from 'react';
import { Composition } from 'remotion';
import defaultCues from './data/sample-cues.json';
import type { CueSheet } from './lib/types';
import { AnimeEpisode, type AnimeEpisodeProps } from './scenes/AnimeEpisode';

const baseCues = defaultCues as CueSheet;

const verticalCues: CueSheet = {
  ...baseCues,
  meta: {
    ...baseCues.meta,
    aspect: '9:16',
    width: 1080,
    height: 1920,
  },
};

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="AnimeEpisode-16x9"
        component={AnimeEpisode}
        durationInFrames={baseCues.meta.durationInFrames}
        fps={baseCues.meta.fps}
        width={baseCues.meta.width}
        height={baseCues.meta.height}
        defaultProps={{ cues: baseCues }}
        calculateMetadata={({ props }) => ({
          durationInFrames: (props as AnimeEpisodeProps).cues.meta.durationInFrames,
          fps: (props as AnimeEpisodeProps).cues.meta.fps,
          width: (props as AnimeEpisodeProps).cues.meta.width,
          height: (props as AnimeEpisodeProps).cues.meta.height,
        })}
      />
      <Composition
        id="AnimeEpisode-9x16"
        component={AnimeEpisode}
        durationInFrames={verticalCues.meta.durationInFrames}
        fps={verticalCues.meta.fps}
        width={verticalCues.meta.width}
        height={verticalCues.meta.height}
        defaultProps={{ cues: verticalCues }}
        calculateMetadata={({ props }) => ({
          durationInFrames: (props as AnimeEpisodeProps).cues.meta.durationInFrames,
          fps: (props as AnimeEpisodeProps).cues.meta.fps,
          width: 1080,
          height: 1920,
        })}
      />
    </>
  );
};
