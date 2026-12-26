// When something goes wrong before a page has started. If the browser can't draw in 3D, the page says so in plain words, shows a still picture and points to the film; the story becomes a page to read.
// If a file never arrives, it says that. Loaded before everything else, in all four pages. Where all is well it does nothing.
addEventListener('error',e => {
  const $ = s => document.querySelector(s), line = $('#load,#msg'), stage = $('#stage'), story = !!$('#load'); if (!line || $('#flat')) return;
  if (!/WebGL/.test(e.message || '')) { if (story || /^(Loading|Bringing)/.test(line.textContent)) line.textContent = e.message ? 'Something went wrong: '+e.message : 'A file did not arrive. Reload the page to try again.'; return; }
  const note = document.createElement('div'), pic = new Image(), css = document.createElement('style'); note.id = 'flat'; note.setAttribute('role','status');
  note.innerHTML = `<p><b>This browser can’t show 3D graphics right now.</b> Try another browser, or switch on hardware acceleration in this one’s settings.</p>${story ? '<p>You can still read the story here, and <a href="https://youtu.be/dzcNkyfSFrs">the film</a> shows the engine at work.</p>' : '<p>The film shows the engine at work.</p><p><a href="https://youtu.be/dzcNkyfSFrs">Watch the film</a></p><p><a href="making.html">How the engine was made and checked</a></p>'}`;
  pic.src = story ? 'img/a163.jpg' : 'img/card.jpg'; pic.alt = story ? 'Babbage’s own drawing of the engine from the front' : 'The finished model of the engine, from the front: a picture, not in 3D';
  css.textContent = '#stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}#flat{max-width:34rem}#flat a{display:inline-block;padding:.35rem 0}' + (story ? `
    #stage{position:absolute;inset:0 0 auto;height:100vh}#stage img{left:auto;right:3vw;width:56vw;filter:invert(1);mix-blend-mode:multiply}#stage canvas,#veil,#bar,main button:not(#film),.reads,#how,#verdict{display:none!important}
    section{min-height:0!important}section>div{position:static!important;min-height:0!important;padding:0 0 5rem!important}section>div::before{content:none!important}#s01-paper>div{min-height:100vh!important;padding-top:12vh!important}footer p{background:none!important;box-shadow:none!important}
    @media(max-width:820px) and (max-aspect-ratio:13/10){#stage{height:52vh}#stage img{right:0;width:100%}#s01-paper>div{padding-top:52vh!important}}
    @media(max-height:500px) and (min-aspect-ratio:13/10){#stage img{width:44vw}}#flat a{display:inline;padding:0}` : '');
  document.head.append(css); stage.append(pic); if (story) {
    line.remove(); $('h1').after(note);      // at the top, so that a phone shows it at once
    // the story speaks of things that turn; here they don't, so these sentences go, or say it differently
    for (const [id,old,now = ''] of [['s01-paper',/ Scroll, and [^.]*\./],['s02-metal',/ <span class="mouse">[^]*/],['s02-metal',/^What you see in metal[^]*/],['s04-pass',/^Scrolling turns the crank\. /],['s07-proof','happens now: your computer','happens in the browser: the computer'],
      ['s07-proof',/So file the nibs off[^]*/,'So file the nibs off, and 199 plus 1 comes to 190.'],['s10-scale',/ <span class="mouse">[^]*/],['s13-turn',/^Choose your own numbers[^]*/,'In a browser that shows 3D you can choose your own numbers, take out a lever or file something off. See if you can catch it out.']])
      for (const p of document.querySelectorAll(`#${id} p`)) { const t = p.innerHTML.replace(old,now); if (!t.trim()) p.remove(); else if (t !== p.innerHTML) p.innerHTML = t; }
    $('#sq tbody').innerHTML = [[1,3,2],[4,5,2],[9,7,2],[16,9,2],[25,11,2]].map(r => `<tr><td>${r.join('</td><td>')}</td></tr>`).join(''); $('#dots').innerHTML = '<i class="on"></i>'.repeat(248); return;
  }
  const box = $('aside,#panel'); for (const x of [...box.children]) if (x !== box.querySelector('a') && x.tagName !== 'H1') x.remove(); box.append(note);
},true);
