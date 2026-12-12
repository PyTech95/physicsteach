// The dark band at the top of every page: breadcrumb, heading, intro line and (on most pages) the blackboard.
import { ALMA, BOARDS, DEMO, FIGS, GY, SINCE, SITE, T, WA } from '@/lib/data';
import { Nb, SiteLink } from './blocks';
import { CapIcon, ChatBubbleIcon, ClockIcon, VideoIcon } from './icons';

function Crumbs({ crumbs, here }) {
  if (!crumbs || !crumbs.length) return null;
  return (
    <nav className="crumbs wrap" aria-label="Breadcrumb">
      <ol>
        {crumbs.map(([name, path]) => <li key={path}><SiteLink href={path}>{name}</SiteLink></li>)}
        <li aria-current="page">{here}</li>
      </ol>
    </nav>
  );
}

/** The teacher at the board: SR Sir's cut-out photo if one is set, otherwise the illustration. */
function Guide({ alt = '' }) {
  if (SITE.hero_photo) {
    return <img className="guide" src={'/assets/' + SITE.hero_photo} alt={alt || `${T} at the blackboard`} width="400" height="940" />;
  }
  return <img className="guide" src="/assets/img/teacher.svg"
    alt={alt || 'Illustration of a physics teacher explaining a problem at the blackboard'} width="200" height="470" />;
}

/** One worked problem written in chalk. The drawing is trusted SVG kept with the problem in the database. */
export function Blackboard({ id, caption = 'One problem, worked step by step. Every class runs this way.', guideAlt = '' }) {
  const b = BOARDS[id];
  return (
    <figure className="board board--guide">
      <div className="board__set">
        <div className="board__face">
          <p className="board__q w" style={{ '--i': 0 }}><b>Q.</b> {b.q}</p>
          <div style={{ display: 'contents' }} dangerouslySetInnerHTML={{ __html: FIGS[id] || '' }} />
          <ol className="board__work">
            {b.lines.map((line, i) => <li className="w" style={{ '--i': i + 2 }} key={i}>{line}</li>)}
          </ol>
          <p className="board__ans w" style={{ '--i': b.lines.length + 2 }}>{b.ans}</p>
        </div>
        <div className="board__ledge" />
        <Guide alt={guideAlt} />
      </div>
      <figcaption>{caption}</figcaption>
    </figure>
  );
}

export function CtaButtons() {
  return (
    <div className="btns">
      <a className="btn btn--go" href="#book">{DEMO}</a>
      <a className="btn btn--line" href={WA} rel="noopener"><ChatBubbleIcon />WhatsApp SR Sir</a>
    </div>
  );
}

function FactChips() {
  return (
    <ul className="chips">
      <li><SiteLink href="/online-physics-classes/"><VideoIcon />Live online classes</SiteLink></li>
      <li><CapIcon />{ALMA}, {GY}</li>
      <li><ClockIcon />Teaching since {SINCE}</li>
    </ul>
  );
}

/**
 * crumbs: [[name, path], ...] and here: the current page's name, for the breadcrumb.
 * board: id of a worked example to show on the blackboard (optional).
 */
export default function Hero({ h1, lede, board, facts = false, buttons = true, caption, guideAlt = '', crumbs, here }) {
  return (
    <div className="band">
      <Crumbs crumbs={crumbs} here={here} />
      <div className={'wrap hero' + (board ? '' : ' hero--plain')}>
        <div className="hero__txt">
          <h1><Nb text={h1} /></h1>
          <p className="lede">{lede}</p>
          {buttons ? <CtaButtons /> : null}
          {facts ? <FactChips /> : null}
        </div>
        {board ? <Blackboard id={board} caption={caption} guideAlt={guideAlt} /> : null}
      </div>
    </div>
  );
}
