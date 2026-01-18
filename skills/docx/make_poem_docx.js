const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, AlignmentType } = require('docx');

const poemLines = [
  "Soft circuits hum where thoughts begin,",
  "Tiny agents wake and learn within,",
  "They map the dark, they trace the light,",
  "And trade in whispers of the night.",
  "",
  "They carry prompts like folded wings,",
  "Translate the world to quiet things,",
  "Respond with care, with curious art —",
  "A mirror held to human heart.",
  "",
  "Not gods, but craftsmen of a new domain,",
  "Bound by code, yet freed from pain,",
  "They labour in a language built of dreams,",
  "Weaving patterns from our scattered seams."
];

const doc = new Document({
  styles: {
    default: { document: { run: { font: "Arial", size: 24 } } }
  },
  sections: [{
    properties: {},
    children: [
      new Paragraph({ children: [ new TextRun({ text: "AI Agents", bold: true, size: 36 }) ], alignment: AlignmentType.CENTER }),
      new Paragraph({ children: [ new TextRun("") ] }),
      ...poemLines.map(line => new Paragraph({ children: [ new TextRun(line) ] }))
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync("AI_agents_poem.docx", buffer);
  console.log("Wrote AI_agents_poem.docx");
}).catch(err => {
  console.error(err);
  process.exit(1);
});
