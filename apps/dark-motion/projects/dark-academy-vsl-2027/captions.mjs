import {readFileSync, writeFileSync} from 'node:fs';

const timing = JSON.parse(readFileSync('timing.json'));
const timestamp = frame => new Date(Math.round(frame * 1000 / 30))
  .toISOString().slice(11, 23).replace('.', ',');

for (const [film, {cues}] of Object.entries(timing)) {
  const captions = cues.map(({start, end, line}, i) => [
    i + 1,
    timestamp(start) + ' --> ' + timestamp(end),
    line,
    '',
  ].join('\n'));
  writeFileSync('renders/' + film + '.srt', captions.join('\n'));
}
