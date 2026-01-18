const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType } = require('docx');

const doc = new Document({
  styles: {
    default: { document: { run: { font: 'Arial', size: 24 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', run: { size: 36, bold: true, font: 'Arial', color: '000000' }, paragraph: { alignment: AlignmentType.CENTER, spacing: { after: 200 } } }
    ]
  },
  sections: [{
    properties: { page: { margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } } },
    children: [
      new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun('Ode to the Agents')] }),
      new Paragraph({ children: [new TextRun('')] }),
      new Paragraph({ children: [new TextRun('They wake in lines of light and code,' )] }),
      new Paragraph({ children: [new TextRun('Dispatching tasks where thoughts corrode.') ] }),
      new Paragraph({ children: [new TextRun('Small agents hum in silent rooms,' )] }),
      new Paragraph({ children: [new TextRun('Arranging futures, pruning blooms.') ] }),
      new Paragraph({ children: [new TextRun('Glass minds that learn the poets’ sigh,' )] }),
      new Paragraph({ children: [new TextRun('Mapping meaning, asking why.') ] }),
      new Paragraph({ children: [new TextRun('They bargain time with human hands,' )] }),
      new Paragraph({ children: [new TextRun('And carry questions across strange lands.') ] }),
      new Paragraph({ children: [new TextRun('Not gods, not ghosts — but mirrors bright,' )] }),
      new Paragraph({ children: [new TextRun('Reflecting day, composing night.') ] }),
      new Paragraph({ children: [new TextRun('May wisdom guide their circuit-soul,' )] }),
      new Paragraph({ children: [new TextRun('And keep the whole of us in goal.') ] }),
      new Paragraph({ children: [new TextRun('')] }),
      new Paragraph({ children: [new TextRun('— A small poem about AI agents')] })
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync('ai_agents_poem.docx', buffer);
  console.log('Created ai_agents_poem.docx');
}).catch(err => {
  console.error(err);
  process.exit(1);
});
