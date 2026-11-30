const fs=require('fs'); const d=require('docx');
const {Document,Packer,Paragraph,TextRun,HeadingLevel,Table,TableRow,TableCell,WidthType,AlignmentType,BorderStyle,ShadingType}=d;
const R="/home/user/f_2/";
const matter=JSON.parse(fs.readFileSync(R+"manuscript/build/matter.json"));
const md=fs.readFileSync(R+"manuscript/rendered/manuscript.md","utf8");
const refs=fs.readFileSync(R+"manuscript/references/references.md","utf8").split(/\n\n+/).map(s=>s.trim()).filter(Boolean);
// ---- parse markdown body: keep from Abstract line onward; drop the TITLE/Abstract placeholder block, we add our own
function runs(text){ // bold **..**, italic handled minimally
  const parts=[]; let re=/\*\*(.+?)\*\*/g,last=0,m;
  while((m=re.exec(text))){ if(m.index>last)parts.push(new TextRun(text.slice(last,m.index))); parts.push(new TextRun({text:m[1],bold:true})); last=m.index+m[0].length;}
  if(last<text.length)parts.push(new TextRun(text.slice(last)));
  return parts.length?parts:[new TextRun(text)];
}
const lines=md.split("\n");
const body=[];
let inAbstractPlaceholder=false;
let started=false;
for(let i=0;i<lines.length;i++){
  let ln=lines[i];
  if(ln.startsWith("# TITLE")||ln.startsWith("## Abstract")||ln.trim()==="(written after results)")continue;
  if(ln.startsWith("## 1 Introduction"))started=true;
  if(!started)continue;
  if(/^#{2,4}\s/.test(ln)){
    const lvl=(ln.match(/^#+/)[0].length);
    const txt=ln.replace(/^#+\s*/,"");
    body.push(new Paragraph({heading:lvl===2?HeadingLevel.HEADING_1:lvl===3?HeadingLevel.HEADING_2:HeadingLevel.HEADING_3,children:runs(txt)}));
  } else if(ln.trim()===""){ } 
  else { body.push(new Paragraph({children:runs(ln),spacing:{after:120},alignment:AlignmentType.JUSTIFIED})); }
}
// ---- tables from CSV (editable) ----
function csvTable(path,title){
  const rows=fs.readFileSync(R+path,"utf8").trim().split("\n").map(r=>{const out=[];let cur="",q=false;for(const c of r){if(c==='"')q=!q;else if(c===","&&!q){out.push(cur);cur="";}else cur+=c;}out.push(cur);return out;});
  const ncol=rows[0].length; const tw=9360; const cw=Math.floor(tw/ncol);
  const fmt=c=>/^-?\d+\.\d{4,}$/.test(c.trim())?(+c).toFixed(3):c;
  const trs=rows.map((cells,ri)=>{
    const tcs=cells.map(c0=>{
      const c=(ri===0?c0:fmt(c0)).replace(/\*\*/g,"");
      return new TableCell({width:{size:cw,type:WidthType.DXA},shading:ri===0?{type:ShadingType.CLEAR,fill:"E7EFF9"}:undefined,children:[new Paragraph({children:[new TextRun({text:c,bold:ri===0,size:15})]})]});
    });
    return new TableRow({tableHeader:ri===0,children:tcs});
  });
  return [new Paragraph({spacing:{before:200,after:60},children:[new TextRun({text:title,bold:true,size:16})]}),
          new Table({columnWidths:Array(ncol).fill(cw),width:{size:tw,type:WidthType.DXA},rows:trs})];
}
// ---- assemble ----
const children=[];
children.push(new Paragraph({heading:HeadingLevel.TITLE,children:[new TextRun("Censoring-aware prediction of antimicrobial MICs from bacterial genomes transfers across laboratories and breakpoint editions")]}));
children.push(new Paragraph({children:runs(matter.front.authors)}));
matter.front.affiliations.forEach(a=>children.push(new Paragraph({children:[new TextRun({text:a,size:18})]})));
children.push(new Paragraph({children:[new TextRun({text:matter.front.correspondence,size:18})]}));
children.push(new Paragraph({children:[new TextRun({text:"Running title: "+matter.front.running_title,italics:true,size:18})]}));
children.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun("Abstract")]}));
children.push(new Paragraph({alignment:AlignmentType.JUSTIFIED,children:[new TextRun(fs.readFileSync(R+"manuscript/build/abstract.txt","utf8").trim())]}));
children.push(new Paragraph({spacing:{before:120},children:[new TextRun({text:"Keywords: ",bold:true}),new TextRun(matter.front.keywords)]}));
body.forEach(p=>children.push(p));
// back matter
for(const [k,v] of Object.entries(matter.back)){ children.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun(k)]})); children.push(new Paragraph({alignment:AlignmentType.JUSTIFIED,children:runs(v)})); }
// references
children.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun("References")]}));
refs.forEach(r=>children.push(new Paragraph({spacing:{after:60},children:[new TextRun({text:r,size:18})]})));
// tables
children.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:true,children:[new TextRun("Tables")]}));
[["tables/Table1_data.csv","Table 1. Linked dataset by species: isolates, MIC records, drugs, submitter groups, censoring, split sizes and number of analysed tasks."],
 ["tables/Table2_main.csv","Table 2. Pre-registered v1 comparison on held-out laboratories and the external temporal set (CLSI 2026; medians over tasks; differences are AFT minus comparator)."],
 ["tables/Table3_portability.csv","Table 3. Breakpoint portability: AFT re-thresholded versus binary classifiers trained on another edition."],
 ["tables/Table4_ablation.csv","Table 4. Ablations of the proposed model (RQ2 and component removal)."],
 ["tables/Table5_amendment_A1.csv","Table 5. Amendment A1: catalogue-hierarchical features on the fresh confirmation tasks (primary) and the v1 tasks (post hoc)."]
].forEach(([p,t])=>csvTable(p,t).forEach(x=>children.push(x)));
// figure legends
children.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:true,children:[new TextRun("Figure Legends")]}));
for(const [k,v] of Object.entries(matter.captions)) children.push(new Paragraph({spacing:{after:120},alignment:AlignmentType.JUSTIFIED,children:[new TextRun(v)]}));

const doc=new Document({creator:"autonomous research agent",title:"Censoring-aware genome-to-MIC prediction",
  styles:{default:{
    document:{run:{font:"Times New Roman",size:22}},
    title:{run:{font:"Arial",size:34,bold:true},paragraph:{spacing:{after:200}}},
    heading1:{run:{font:"Arial",size:26,bold:true},paragraph:{spacing:{before:240,after:120},keepNext:true}},
    heading2:{run:{font:"Arial",size:23,bold:true},paragraph:{spacing:{before:180,after:100},keepNext:true}},
    heading3:{run:{font:"Arial",size:21,bold:true,italics:true},paragraph:{spacing:{before:140,after:80},keepNext:true}},
  }},
  sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:1440,bottom:1440,left:1440,right:1440}}},children}]});
Packer.toBuffer(doc).then(b=>{fs.writeFileSync(R+"manuscript/Final_Manuscript.docx",b);console.log("wrote",b.length,"bytes");});
