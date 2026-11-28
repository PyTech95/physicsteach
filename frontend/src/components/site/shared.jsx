// Sections that several pages reuse as they are.
import { SITE, T, TF } from '@/lib/data';
import { ONLINE_POINTS } from '@/lib/faqs';
import { ICONS } from './icons';
import YouTubeFrame from './YouTube';

/** SR Sir's portrait if one is set in the site settings, otherwise the illustration. */
export function TeacherPic() {
  if (SITE.photo) {
    return <img className="photo" src={'/assets/' + SITE.photo} alt={`${T} (${TF}), physics teacher`} width="416" height="520" loading="lazy" />;
  }
  return (
    <div className="portrait">
      <img src="/assets/img/teacher.svg" alt="Illustration of a physics teacher" width="200" height="470" loading="lazy" />
    </div>
  );
}

export function YouTubeBlock() {
  const list = 'UU' + SITE.yt_channel_id.slice(2);          // the channel's "uploads" playlist
  return (
    <div className="yt">
      <YouTubeFrame list={list} />
      <div className="prose">
        <p>{T} posts physics lessons on his YouTube channel. Watch a few to see whether his way of explaining suits you. The player loads YouTube only when you press play.</p>
        <p><a className="btn btn--line" href={SITE.youtube} rel="noopener">Open the YouTube channel</a></p>
      </div>
    </div>
  );
}

/** What an online class gives a student. n = how many of the six points to show. */
export function OnlineFeats({ n = 6 }) {
  return (
    <ul className="feat">
      {ONLINE_POINTS.slice(0, n).map(([icon, title, text]) => {
        const Icon = ICONS[icon];
        return <li key={title}><i><Icon /></i><b>{title}</b><span>{text}</span></li>;
      })}
    </ul>
  );
}
