// Questions and answers that appear on many pages. Each is a [question, answer] pair.
// Where an answer has more than one wording, k chooses between them so neighbouring pages do not read the same.
import { ALMA, BASE_CITY, PHONE, SINCE, T } from './data';
import { tx } from './text';

export const FEES_FAQ = ['What are the fees?', tx('fees_answer')];

export function demoFaq(where = '') {
  const q = where ? `How do students in ${where} book a demo class?` : 'How do I book a demo class?';
  return [q, `Call or WhatsApp ${PHONE}, or fill in the short form on this page. Mention the student's class and target exam so the demo is pitched at the right level.`];
}

export function homeTuitionFaq(place, k = 0) {
  return [`Does ${T} take home tuition in ${place}?`, [
    `No. ${T} teaches from ${BASE_CITY} and every class is live online, so there is no home visit and no centre in ${place}. Students join from home on a phone, tablet or laptop and ask doubts during the class.`,
    `No home visits. ${T} is based in ${BASE_CITY} and teaches every class live online, so students in ${place} join from their own room on a phone, tablet or laptop and ask doubts as the class goes on.`,
  ][k % 2]];
}

export function bestFaq(place, kw = '', k = 0) {
  return [`Who is the best ${kw ? kw + ' ' : ''}physics teacher in ${place}?`, [
    `There is no honest single answer, because it depends on how the student learns. What you can check is a teacher's own grounding in physics, how long they have taught, and whether your child follows the explanation. ${T} studied at ${ALMA} and has taught physics since ${SINCE}. Book a demo class and judge the teaching yourself.`,
    `'Best' depends on the student, so no website can settle it for you. Look at three things: how well the teacher knows physics, how many years they have taught it, and whether your child can follow them. ${T} is an ${ALMA} graduate who has taught since ${SINCE}. A demo class will tell you the rest.`,
    `Be careful with anyone who simply claims the title. A fair test is to sit through one class and see whether the explanation makes sense to your child. ${T} studied at ${ALMA}, has taught physics since ${SINCE}, and offers a demo class so you can check for yourself.`,
  ][k % 3]];
}

export function cetFaqs(city) {
  const n = city.cet.name;
  if (city.cet.kind === 'board') {
    return [
      ['Can I prepare for the Tamil Nadu board exam and JEE or NEET together?',
        'Yes. The +1 and +2 syllabus covers the same physics. Board preparation adds textbook-exact written answers; entrance preparation adds harder problems and speed.'],
      ['Why does board physics matter so much in Tamil Nadu?',
        'Because TNEA engineering cut-offs are calculated from +2 marks, and physics is one of the three subjects counted.'],
    ];
  }
  return [
    [`Can I prepare for ${n} and JEE Main together?`,
      `Yes. ${n} physics sits inside the syllabus that JEE Main covers. JEE Main asks harder questions; ${n} asks more direct ones against the clock. Students who prepare for JEE and then add timed ${n} practice are well covered.`],
    [`Is ${n} physics easier than JEE Main physics?`,
      'The questions are more direct, but there is less time for each and the competition for good colleges is strong. Easier questions make accuracy matter more, not less.'],
  ];
}

export const ONLINE_POINTS = [
  ['video', 'Live, every class', `${T} teaches each class in real time and writes every step on the board as you watch.`],
  ['chat', 'Doubts on the spot', 'Ask the moment something is unclear, the way you would in a classroom.'],
  ['home', 'From any city', 'No travel. The same class reaches Bangalore, Pune, Mumbai, Delhi and everywhere else.'],
  ['list', 'Practice after class', 'A set of problems follows each topic, from textbook level to exam level.'],
  ['chart', 'Tests and reports', 'Regular tests show what has stuck, and parents get a progress report.'],
  ['clock', 'Time saved', 'The hour spent travelling to coaching goes back into study, or sleep.'],
];

export const ONLINE_FAQS = [
  ['Are the classes live or recorded?',
    `Live. ${T} teaches each class in real time and takes doubts during it. His YouTube channel has free recorded lessons that you can watch separately.`],
  ['What does a student need to join an online class?',
    'A phone, tablet or laptop with a steady internet connection, plus a notebook and a pen. Earphones help if the house is noisy.'],
  ['Can physics really be learnt properly online?',
    `Yes, if the class is live and the student solves along. Physics is learnt by writing, so students work the numericals with ${T} instead of only watching.`],
  ['How are doubts handled in an online class?',
    'During the class, as they come up. A doubt cleared in the same minute saves an evening of being stuck.'],
  ['How do parents know what is happening?', 'Students take regular tests and parents receive a progress report.'],
];

export const ORDER_LINE = "Every class follows the same order: the concept, worked examples, the student's own attempt, a practice set, then a test.";
export const PLAN_TAIL = 'Regular tests, with a progress report shared with parents';
