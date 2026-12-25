/* brc222.org home page: the naming game, the 1989 arrows, the relationship list. No tracking, no libraries. */
(function(){
"use strict";
try{
var EX=[
 {fam:"meaning",shape:"arch",rel:"isQualifiedBy",label:"is qualified by",pill:"qualified by",inv:"qualifies",
  a:{src:"Carl Benedikt Frey and Maike Osborne",when:"University of Oxford, 2013",q:"According to our estimates, about 47 percent of total US employment is at risk.",ctx:"One of the most repeated numbers about AI and work.",url:"https://www.oxfordmartin.ox.ac.uk/downloads/academic/future-of-employment.pdf",link:"The Future of Employment",short:"The 47 percent estimate",end:"estimate"},
  b:{src:"The same two authors",when:"13 April 2018",q:"Our study wasn\u2019t even a prediction.",ctx:"Explaining what the number does and does not say.",url:"https://www.oxfordmartin.ox.ac.uk/blog/automation-and-the-future-of-work-understanding-the-numbers",link:"Understanding the numbers",short:"its authors' later note",end:"authors' note"},
  why:"The estimate stands, but not as the forecast it is often taken for. It says which jobs technology could do, not how many will go or when.",
  opts:[["refuted by","Refuted means shown to be false, with evidence. The authors stand by the 47 percent. They limit what it means."],
        ["qualified by",null],
        ["contradicts","Close, but both can be true at once: jobs can be at risk without anyone saying when they go, or whether."],
        ["corroborated by","Corroboration needs an independent source reaching the same result. These are the same two people."]]},
 {fam:"meaning",shape:"susp",rel:"isSupportedBy",label:"is supported by",pill:"supported by",inv:"supports",
  a:{src:"Stephen Omohundro",when:"The Basic AI Drives, 2008",q:"Without special precautions, it will resist being turned off",ctx:"An argument about any machine built to chase a goal. \u201cIt\u201d is an imagined chess-playing robot.",url:"https://selfawaresystems.com/wp-content/uploads/2008/01/ai_drives_final.pdf",link:"The Basic AI Drives",short:"The 2008 argument",end:"argument"},
  b:{src:"Palisade Research",when:"5 July 2025",q:"these models sometimes actively circumvent shutdown mechanisms in their environment",ctx:"What some AI models did in a lab test when a shutdown would stop them finishing a task.",url:"https://palisaderesearch.org/research/shutdown-resistance",link:"Shutdown resistance in reasoning models",short:"the 2025 test",end:"lab test"},
  why:"Evidence in favour of an old argument, not proof of it. The testers say they cannot be certain why the models did it.",
  opts:[["confirmed by","Too strong. Confirmed means settled. The testers say they don\u2019t know why it happened, and others blame unclear instructions."],
        ["cites","A 2008 paper could not point at a test run in 2025."],
        ["supported by",null],
        ["corroborated by","Corroborated needs the same result found twice, independently. The first passage is an argument, not a result."]]},
 {fam:"meaning",shape:"twin",rel:"isCorroboratedBy",label:"is corroborated by",pill:"corroborated by",inv:"corroborates",
  a:{src:"Sam Altman, OpenAI",when:"10 June 2025",q:"the average query uses about 0.34 watt-hours",ctx:"The energy behind one question to ChatGPT, given without the working.",url:"https://blog.samaltman.com/the-gentle-singularity",link:"The Gentle Singularity",short:"The company\u2019s figure",end:"company"},
  b:{src:"Epoch AI",when:"7 February 2025",q:"typical ChatGPT queries using GPT-4o likely consume roughly 0.3 watt-hours",ctx:"An outside researcher\u2019s estimate, worked out from chip data four months earlier.",url:"https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use",link:"How much energy does ChatGPT use?",short:"the outside estimate",end:"outsider"},
  why:"Two separate estimates that land in almost the same place. They cover one short question, not AI\u2019s whole power bill.",
  opts:[["corroborated by",null],
        ["confirmed by","Confirmed needs something decisive, like a meter reading. This is a second estimate."],
        ["contradicts","The two figures are almost the same."],
        ["qualified by","Qualified would limit the claim. This one backs it, from outside the company."]]},
 {fam:"meaning",shape:"draw",rel:"contradicts",label:"contradicts",pill:"contradicts",inv:null,
  a:{src:"Yann LeCun",when:"interview in TIME, 13 February 2024",q:"The first fallacy is that because a system is intelligent, it wants to take control.",ctx:"One of the founders of modern AI, on why the fear is misplaced.",url:"https://time.com/6694432/yann-lecun-meta-ai-interview/",link:"Meta\u2019s AI Chief Yann LeCun on AGI, Open-Source, and AI Risk",short:"The interview",end:"calm"},
  b:{src:"Geoffrey Hinton",when:"Nobel banquet speech, 10 December 2024",q:"We urgently need research on how to prevent these new beings from wanting to take control.",ctx:"Another founder of the same field, on why the fear is real.",url:"https://www.nobelprize.org/prizes/physics/2024/hinton/speech/",link:"Banquet speech",short:"the Nobel speech",end:"worried"},
  why:"Two founders of the same field, pulling in opposite directions. Contradicts does not say who is right. That takes evidence, and a different bridge.",
  opts:[["refuted by","Refuted needs evidence that the first passage is false. This is a warning, not a proof."],
        ["replies to","The speech does not answer the interview or its author."],
        ["qualified by","Qualified would leave the first claim standing in a narrower form. These two pull in different directions."],
        ["contradicts",null]]},
 {fam:"meaning",shape:"arch",rel:"isSupportedBy",label:"is supported by",pill:"supported by",inv:"supports",
  a:{src:"BrainGate researcher, Brown University news",when:"23 August 2023",q:"a big advance toward restoring rapid communication to people with paralysis who can\u2019t speak",ctx:"About a system that turns brain signals into words. It got about one word in four wrong.",url:"https://www.brown.edu/news/2023-08-23/decoding-speech",link:"Brain-computer interface guides intended words to computer screen",short:"The 2023 hope",end:"hope"},
  b:{src:"Brown University news",when:"14 August 2024",q:"a brain-computer interface that translates brain signals into speech with up to 97% accuracy",ctx:"The same research group, a year later.",url:"https://www.brown.edu/news/2024-08-14/bci-speak-again",link:"Brain-computer interface allows man with ALS to \u2018speak\u2019 again",short:"the 2024 result",end:"result"},
  why:"A year on, a much stronger result behind the hope. Each one comes from a single volunteer, so it is evidence and not the last word.",
  opts:[["corroborated by","Nearly. Corroborated needs an independent source, and both come from the same research group."],
        ["updates","An update takes the place of an earlier version. This is a new result, not a new edition."],
        ["supported by",null],
        ["translates","Nice try. Translates is for the same words in another language or form."]]},
 {fam:"mechanics",shape:"via",rel:"cites",label:"cites",pill:"cites",inv:"is cited by",
  a:{src:"Global Nobel Laureates Assembly",when:"16 July 2026",q:"Inspired by the words of Nobel Laureates Bertrand Russell and Albert Einstein",ctx:"The closing lines of a declaration on AI and nuclear weapons.",url:"https://theelders.org/news/humanity-threshold-declaration-artificial-intelligence-and-nuclear-weapons",link:"Humanity at the Threshold",short:"The AI declaration",end:"2026"},
  b:{src:"The Russell-Einstein Manifesto",when:"9 July 1955",q:"Remember your humanity, and forget the rest.",ctx:"The appeal Einstein signed shortly before he died.",url:"https://pugwash.org/1955/07/09/statement-manifesto/",link:"The Russell-Einstein Manifesto",short:"the 1955 appeal",end:"1955"},
  why:"The declaration quotes the appeal by name. Einstein was writing about the hydrogen bomb, not AI. It is the laureates who carry the words over.",
  opts:[["supports","It borrows the words. It gives no new evidence for them."],
        ["cites",null],
        ["continues","Continues is for the next part of the same work. This is a new text by other people."],
        ["replies to","Nobody here answers the authors of 1955. Their words are being passed on."]]}
];

/* The relationship list is generated from vocabulary.json into relationships.js (tools/build-vocabulary.py). */
var REL=window.BRC222_RELATIONSHIPS||{};

var $=function(id){return document.getElementById(id)};
var NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){var e=document.createElement(tag);if(attrs)for(var k in attrs)e.setAttribute(k,attrs[k]);if(text!=null)e.textContent=text;return e}
function sv(tag,attrs){var e=document.createElementNS(NS,tag);for(var k in attrs)e.setAttribute(k,attrs[k]);return e}

function shapePaths(shape){
  var p=[],x,t,y,i,d;
  var deck=["M100 110H700",7];
  if(shape==="arch"){
    p.push(deck,["M100 200Q400 20 700 200",5]);
    d="";for(x=160;x<=640;x+=60){t=(x-100)/600;y=200*(1-t)*(1-t)+40*t*(1-t)+200*t*t;if(y>118)d+="M"+x+" 110V"+Math.round(y)}
    p.push([d,3]);
  }else if(shape==="draw"){
    p.push(["M100 110L330 60",7],["M700 110L470 60",7],["M100 110H150",7],["M700 110H650",7],["M150 110V200M650 110V200",5]);
  }else if(shape==="susp"){
    p.push(deck,["M250 26V204M550 26V204",6],["M100 108Q180 96 250 30Q400 170 550 30Q620 96 700 108",3.5]);
    d="";for(x=290;x<=510;x+=44){t=(x-250)/300;y=30*(1-t)*(1-t)+340*t*(1-t)+30*t*t;d+="M"+x+" "+Math.round(y)+"V110"}
    p.push([d,2]);
  }else if(shape==="twin"){
    p.push(["M100 92H700",5],["M100 122H700",5]);
    d="";for(x=140;x<=660;x+=40)d+="M"+x+" 92V122";
    p.push([d,2],["M300 122V204M500 122V204",6]);
  }else{
    p.push(deck);
    for(i=0;i<5;i++){x=100+120*i;p.push(["M"+(x+10)+" 204V172A50 50 0 0 1 "+(x+110)+" 172V204",4])}
  }
  return p;
}
function drawBridge(ex,named,left,right){
  var holder=$("drawing");holder.className="fam-"+ex.fam+(named?" draw":"");
  var s=sv("svg",{viewBox:"0 0 800 220",role:"img"});
  s.setAttribute("aria-label",named?"A bridge drawn between the two passages":"A plain dashed link between the two passages");
  s.appendChild(sv("path",{"class":"b-water",d:"M100 204H700"}));
  s.appendChild(sv("path",{"class":"b-pier",d:"M0 110H100V220H0Z"}));
  s.appendChild(sv("path",{"class":"b-pier",d:"M700 110H800V220H700Z"}));
  if(named){
    shapePaths(ex.shape).forEach(function(pp,i){
      var e=sv("path",{"class":"b-line",d:pp[0],"stroke-width":pp[1],pathLength:"1"});
      e.style.animationDelay=(i*0.16)+"s";s.appendChild(e);
    });
  }else{
    s.appendChild(sv("path",{"class":"b-plain",d:"M108 110H676"}));
    s.appendChild(sv("path",{"class":"b-plainhead",d:"M676 100L696 110L676 120Z"}));
  }
  holder.textContent="";holder.appendChild(s);
  var lab=$("endlabels");lab.textContent="";lab.appendChild(el("span",null,left));lab.appendChild(el("span",null,right));
}
function endCard(e){
  var a=el("article",{"class":"end"});
  var top=el("div");top.appendChild(el("span",{"class":"src"},e.src));top.appendChild(document.createTextNode(" "));top.appendChild(el("span",{"class":"when"},e.when));
  var bq=el("blockquote");bq.appendChild(el("mark",null,e.q));
  a.appendChild(top);a.appendChild(bq);a.appendChild(el("p",{"class":"ctx"},e.ctx));
  a.appendChild(el("a",{href:e.url},"Open the page: "+e.link));
  return a;
}
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
function low(s){return s.indexOf("The ")===0?"the "+s.slice(4):s}

var st={i:0,named:true,flipped:false};
function record(ex){
  var o={"@context":"https://brc222.org/schema","@type":"OrdinalBridge",
    from:{"@type":"WebPage","@id":ex.a.url,content:{"@type":"TextQuoteSelector",exact:ex.a.q}},
    to:{"@type":"WebPage","@id":ex.b.url,content:{"@type":"TextQuoteSelector",exact:ex.b.q}},
    relationship:ex.rel,explanation:ex.why.split(". ")[0].replace(/\.$/,"")+"."};
  return JSON.stringify(o,null,2);
}
function render(msg,bad){
  var ex=EX[st.i],flip=st.named&&st.flipped;
  var L=flip?ex.b:ex.a,R=flip?ex.a:ex.b;
  var pk=$("picker").querySelectorAll("button");
  for(var k=0;k<pk.length;k++)pk[k].setAttribute("aria-pressed",String(k===st.i));
  drawBridge(ex,st.named,L.end,R.end);
  var pill=$("pill");
  if(st.named){pill.className="rel-pill fam-"+ex.fam;pill.textContent=flip&&ex.inv?ex.inv.replace(/^is /,""):ex.pill}
  else{pill.className="rel-pill plain";pill.textContent="a plain link: go there"}
  var ends=$("ends");ends.textContent="";ends.appendChild(endCard(L));ends.appendChild(endCard(R));
  $("ask").hidden=st.named;$("named").hidden=!st.named;$("after").hidden=!st.named;
  var fb=$("feedback");fb.className="feedback"+(bad?" bad":"");fb.textContent=msg||"";
  if(st.named){
    var sen=$("sentence");sen.textContent="";
    var verb=flip?(ex.inv||ex.label):ex.label;
    sen.appendChild(document.createTextNode(cap(L.short)+" "));
    sen.appendChild(el("b",{"class":"fam-"+ex.fam},verb));
    sen.appendChild(document.createTextNode(" "+low(R.short)+"."));
    $("whyline").textContent=flip?(ex.inv?"Same bridge, same record, read from the other passage. A reader who starts here can cross too.":"This one reads the same from either end. Neither passage is the claim and neither is the answer."):ex.why;
    $("flip").textContent=flip?"Read it from the first end again":"Read it from the other end";
    $("record").textContent=record(ex);
  }else{
    $("ask-q").textContent="How does "+low(ex.a.short)+" relate to "+low(ex.b.short)+"? Pick the name a strict checker would accept.";
    var c=$("choices");c.textContent="";
    ex.opts.forEach(function(o){
      var b=el("button",{type:"button"},o[0]);
      b.addEventListener("click",function(){
        if(o[1]===null){st.named=true;st.flipped=false;render("Accepted. A strict checker would let that through.");var f=$("flip");if(f)f.focus()}
        else{b.className="sent-back";b.setAttribute("aria-disabled","true");var f2=$("feedback");f2.className="feedback bad";f2.textContent="Sent back: \u201c"+o[0]+"\u201d. "+o[1]}
      });
      c.appendChild(b);
    });
  }
}
$("picker").addEventListener("click",function(e){
  var b=e.target.closest?e.target.closest("button"):null;if(!b)return;
  st.i=+b.getAttribute("data-i");st.named=false;st.flipped=false;render();
});
$("flip").addEventListener("click",function(){
  st.flipped=!st.flipped;render();
  var bench=$("bench");bench.classList.remove("swap");void bench.offsetWidth;bench.classList.add("swap");
});
$("reset").addEventListener("click",function(){st.named=false;st.flipped=false;render();var first=$("choices").querySelector("button");if(first)first.focus()});
render();

/* 1989 toggle */
var on=$("t-on"),off=$("t-off"),al=$("arrowlist");
function setLab(show){al.classList.toggle("unlabelled",!show);on.setAttribute("aria-pressed",String(show));off.setAttribute("aria-pressed",String(!show))}
on.addEventListener("click",function(){setLab(true)});off.addEventListener("click",function(){setLab(false)});

/* relationship browser */
var defbox=$("defbox"),chips=[];
Object.keys(REL).forEach(function(fam){
  var ul=document.querySelector('.chips[data-fam="'+fam+'"]');if(!ul)return;
  REL[fam].forEach(function(r){
    var li=el("li"),b=el("button",{type:"button","class":"chip","aria-pressed":"false"});
    b.appendChild(el("span",{style:"color:var(--ink)"},r[0]));
    b.addEventListener("click",function(){
      chips.forEach(function(c){c.setAttribute("aria-pressed","false");c.firstChild.style.color="var(--ink)"});
      b.setAttribute("aria-pressed","true");b.firstChild.style.color="";
      defbox.textContent="";defbox.style.borderLeftColor="var(--"+fam+")";
      defbox.appendChild(el("div",{"class":"dn"},r[0]));
      defbox.appendChild(el("p",null,r[2]));
      defbox.appendChild(el("p",{"class":"small"},r[1]?"From the other end it reads: "+r[1]+".":"It reads the same from either end."));
    });
    chips.push(b);li.appendChild(b);ul.appendChild(li);
  });
});

/* live registry numbers: the typed ones are true on their date, and are replaced only when the registry answers */
function live(q,name){
  return fetch("https://registry.brc222.org/api/v1/bridges?limit=1"+q).then(function(r){return r.ok?r.json():null}).then(function(d){
    if(!d||typeof d.matching!=="number")return false;
    document.querySelectorAll('[data-live="'+name+'"]').forEach(function(e){e.textContent=d.matching.toLocaleString("en-US")});
    return true;
  }).catch(function(){return false});
}
if(window.fetch){
  live("","open").then(function(ok){var w=document.querySelector("[data-live-when]");if(ok&&w)w.textContent="right now"});
  live("&overweb=verified","verified");
}
}catch(err){if(window.console)console.error(err)}
})();
