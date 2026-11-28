// Server-side only (uses Node's crypto). A stable choice: the same seed always returns the same option,
// so a page keeps its wording from one build to the next while neighbouring pages get different wording.
import { createHash } from 'node:crypto';

export function pick(seed, options) {
  const hex = createHash('md5').update(seed, 'utf8').digest('hex');
  return options[Number(BigInt('0x' + hex) % BigInt(options.length))];
}
