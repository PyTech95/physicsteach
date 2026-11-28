'use client';
// The latest classes from the YouTube channel. The player is loaded only when the visitor presses play,
// so pages stay fast and YouTube sets nothing until then.
import { useState } from 'react';

export default function YouTubeFrame({ list }) {
  const [playing, setPlaying] = useState(false);
  return (
    <div className="yt__frame">
      {playing ? (
        <iframe src={`https://www.youtube-nocookie.com/embed/videoseries?list=${list}&autoplay=1`}
          title="Latest physics classes by SR Sir on YouTube"
          allow="accelerometer; autoplay; encrypted-media; picture-in-picture" allowFullScreen />
      ) : (
        <button className="yt__play" type="button" onClick={() => setPlaying(true)}><span />Play the latest classes</button>
      )}
    </div>
  );
}
