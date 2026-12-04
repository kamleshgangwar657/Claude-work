#!/bin/bash
# usage: genclip.sh OUTNAME MSGFILE file1 [file2 ...]
D=${WORK:?set WORK to the scratch folder}
OUT=$1; MSG=$2; shift 2
FILES=$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1:]))' "$@")
rm -f $D/out.txt
cat > $D/cmd.tmp <<EOF
const fs=require('fs');
await page.reload({waitUntil:'domcontentloaded'}); await page.waitForTimeout(8000);
const cardSrcs = async () => await page.evaluate(() => [...document.querySelectorAll('video')].filter(v => v.className.includes('object-cover') && !v.className.includes('absolute')).map(v => v.currentSrc || v.src));
const before = new Set(await cardSrcs());
const nImgBefore = await page.evaluate(() => document.querySelectorAll('img').length);
await page.locator('input[type=file]').first().setInputFiles($FILES);
await page.waitForTimeout(5000);
const box = page.getByPlaceholder(/Message/i);
await box.click(); await box.fill(fs.readFileSync('$MSG','utf8'));
await page.waitForTimeout(800);
await page.keyboard.press('Enter');
await page.waitForTimeout(15000);
const end = Date.now() + 15*60*1000; let src = null;
while (Date.now() < end) {
  await page.evaluate(() => { const m=[...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+50 && getComputedStyle(e).overflowY!='visible'); m.forEach(e=>e.scrollTop=e.scrollHeight); });
  const busy = await page.getByText(/Creating video|Generating/).count();
  const now = (await cardSrcs()).filter(s => s && !before.has(s));
  if (now.length && !busy) { src = now[now.length-1]; break; }
  await page.waitForTimeout(5000);
}
await page.screenshot({ path: '$D/last_gen.png' });
if (!src) return 'NOVIDEO';
await page.waitForTimeout(3000);
const b64 = await page.evaluate(async (s) => { const r = await fetch(s); const b = await r.blob(); return await new Promise(res => { const fr = new FileReader(); fr.onload = () => res(fr.result.split(',')[1]); fr.readAsDataURL(b); }); }, src);
fs.writeFileSync('$D/clips/$OUT.mp4', Buffer.from(b64, 'base64'));
return 'SAVED $OUT';
EOF
mv $D/cmd.tmp $D/cmd.js
for i in $(seq 1 200); do [ -f $D/out.txt ] && break; sleep 5; done
cat $D/out.txt; echo
f=$D/clips/$OUT.mp4; [ -f $f ] && ffmpeg -nostdin -v error -y -sseof -0.2 -i $f -frames:v 1 -update 1 $D/clips/${OUT}_last.png && ffprobe -v error -show_entries format=duration:stream=width,height -of compact=p=0 $f | tr '\n' ' '
