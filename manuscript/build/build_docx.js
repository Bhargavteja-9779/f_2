const fs=require('fs'); const d=require('docx');
const {Document,Packer,Paragraph,TextRun,HeadingLevel,Table,TableRow,TableCell,WidthType,AlignmentType,BorderStyle,ShadingType,ImageRun}=d;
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
function csvTable(path,title,cols){
  let rows=fs.readFileSync(R+path,"utf8").trim().split("\n").map(r=>{const out=[];let cur="",q=false;for(const c of r){if(c==='"')q=!q;else if(c===","&&!q){out.push(cur);cur="";}else cur+=c;}out.push(cur);return out;});
  if(cols){const idx=cols.map(c=>rows[0].indexOf(c)); rows=rows.map(r=>idx.map(i=>r[i]));}
  const ncol=rows[0].length; const tw=12960;
  const L=rows[0].map((_,j)=>Math.min(34,Math.max(9,...rows.map((r,ri)=>String(r[j]||'').length*(ri===0?0.8:1)))));
  const tot=L.reduce((a,b)=>a+b,0); const W=L.map(l=>Math.floor(tw*l/tot));
  const fmt=c=>/^-?\d+\.\d{4,}$/.test(c.trim())?(+c).toFixed(3):c;
  const trs=rows.map((cells,ri)=>{
    const tcs=cells.map((c0,ci)=>{
      const c=(ri===0?c0:fmt(c0)).replace(/\*\*/g,"");
      return new TableCell({width:{size:W[ci],type:WidthType.DXA},shading:ri===0?{type:ShadingType.CLEAR,fill:"E7EFF9"}:undefined,children:[new Paragraph({children:[new TextRun({text:c,bold:ri===0,size:15})]})]});
    });
    return new TableRow({tableHeader:ri===0,children:tcs});
  });
  return [new Paragraph({spacing:{before:200,after:60},children:[new TextRun({text:title,bold:true,size:16})]}),
          new Table({columnWidths:W,width:{size:tw,type:WidthType.DXA},rows:trs})];
}
// ---- assemble ----
const children=[];
const TITLE=md.split("\n")[0].replace(/^#\s*/,"").trim();
children.push(new Paragraph({heading:HeadingLevel.TITLE,children:[new TextRun(TITLE)]}));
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
const tabs=[new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun("Tables")]})];
const TABLES=JSON.parse(fs.readFileSync(R+"manuscript/build/tables.json"));
TABLES.main.forEach(([p,t,c])=>csvTable(p,t,c).forEach(x=>tabs.push(x)));
// figure legends
children.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:true,children:[new TextRun("Figure Legends")]}));
for(const [k,v] of Object.entries(matter.captions)) if(!k.startsWith("Figure S")) children.push(new Paragraph({spacing:{after:120},alignment:AlignmentType.JUSTIFIED,children:[new TextRun(v)]}));
// figures embedded for review (one per page, 6.5 in wide); originals are supplied as separate TIFF files
const figfiles=fs.readdirSync(R+"figures").filter(f=>/^Figure\d_.*\.png$/.test(f)).sort();
for(const f of figfiles){ const buf=fs.readFileSync(R+"figures/"+f); const w=buf.readUInt32BE(16), h=buf.readUInt32BE(20); let W=624, H=Math.round(W*h/w); if(H>820){W=Math.round(W*820/H);H=820;}
  children.push(new Paragraph({pageBreakBefore:true,children:[new TextRun({text:f.replace(/_.*$/,"").replace("Figure","Figure "),bold:true})]}));
  children.push(new Paragraph({children:[new ImageRun({type:"png",data:buf,transformation:{width:W,height:H}})]})); }

const doc=new Document({creator:"P N Bhargav Teja; Ragavan K",title:TITLE,
  styles:{default:{
    document:{run:{font:"Times New Roman",size:22}},
    title:{run:{font:"Arial",size:34,bold:true},paragraph:{spacing:{after:200}}},
    heading1:{run:{font:"Arial",size:26,bold:true},paragraph:{spacing:{before:240,after:120},keepNext:true}},
    heading2:{run:{font:"Arial",size:23,bold:true},paragraph:{spacing:{before:180,after:100},keepNext:true}},
    heading3:{run:{font:"Arial",size:21,bold:true,italics:true},paragraph:{spacing:{before:140,after:80},keepNext:true}},
  }},
  sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:1440,bottom:1440,left:1440,right:1440}}},children},
            {properties:{page:{size:{width:12240,height:15840,orientation:"landscape"},margin:{top:1080,bottom:1080,left:1440,right:1440}}},children:tabs}]});
Packer.toBuffer(doc).then(b=>{fs.writeFileSync(R+"manuscript/Final_Manuscript.docx",b);console.log("wrote",b.length,"bytes");});
// ---- Supplementary Material (tables S1-S8, Figure S1 legend, Supplementary Methods = registered protocol with amendments) ----
const sup=[new Paragraph({heading:HeadingLevel.TITLE,children:[new TextRun("Supplementary Material")]}), new Paragraph({children:[new TextRun({text:TITLE,italics:true})]})];
sup.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun("Supplementary Tables")]}));
TABLES.supp.forEach(([p,t,c])=>csvTable(p,t,c).forEach(x=>sup.push(x)));
sup.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:true,children:[new TextRun("Supplementary Figure Legends")]}));
for(const [k,v] of Object.entries(matter.captions)) if(k.startsWith("Figure S")) sup.push(new Paragraph({alignment:AlignmentType.JUSTIFIED,children:[new TextRun(v)]}));
// Supplementary Methods and Results (study history, access log, amendment experiments, detailed results), rendered from manuscript/source/supplementary.md
fs.readFileSync(R+"manuscript/rendered/supplementary.md","utf8").split("\n").forEach((ln,i)=>{ if(!ln.trim())return;
  if(/^#\s/.test(ln)) sup.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:true,children:runs(ln.replace(/^#+\s*/,""))}));
  else if(/^##\s/.test(ln)) sup.push(new Paragraph({heading:HeadingLevel.HEADING_2,children:runs(ln.replace(/^#+\s*/,""))}));
  else if(/^###\s/.test(ln)) sup.push(new Paragraph({heading:HeadingLevel.HEADING_3,children:runs(ln.replace(/^#+\s*/,""))}));
  else sup.push(new Paragraph({spacing:{after:100},alignment:AlignmentType.JUSTIFIED,children:runs(ln)})); });
sup.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:true,children:[new TextRun("Supplementary Methods (continued): registered protocol, deviations D1–D18 and amendments A1–A11")]}));
sup.push(new Paragraph({children:[new TextRun({text:"Verbatim copy of experiments/PREREGISTRATION.md (Git history of the repository gives the registration timestamps).",italics:true,size:18})]}));
fs.readFileSync(R+"experiments/PREREGISTRATION.md","utf8").split("\n").forEach(ln=>{ if(!ln.trim())return;
  if(/^#{1,4}\s/.test(ln)) sup.push(new Paragraph({heading:HeadingLevel.HEADING_2,children:runs(ln.replace(/^#+\s*/,""))}));
  else sup.push(new Paragraph({spacing:{after:80},children:runs(ln.replace(/^[-*]\s+/,"• ").replace(/`/g,""))})); });
const sdoc=new Document({creator:"P N Bhargav Teja; Ragavan K",title:"Supplementary Material",styles:doc.styles||undefined,
  sections:[{properties:{page:{size:{width:12240,height:15840,orientation:"landscape"},margin:{top:1080,bottom:1080,left:1080,right:1080}}},children:sup}]});
Packer.toBuffer(sdoc).then(b=>{fs.writeFileSync(R+"manuscript/Supplementary_Material.docx",b);console.log("wrote supplementary",b.length,"bytes");});
