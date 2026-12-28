// Imprime une fiche HTML en PDF 1080 x 1350 avec Chromium : node tools/imprimer_pdf.mjs <fiche.html> <sortie.pdf>
// Dépendances (hors dépôt) : npm install @sparticuz/chromium puppeteer-core
import chromium from '@sparticuz/chromium';
import puppeteer from 'puppeteer-core';
const [file, out] = process.argv.slice(2);
const b = await puppeteer.launch({ args: chromium.args, executablePath: await chromium.executablePath(), headless: true });
const p = await b.newPage();
await p.goto('file://' + file, { waitUntil: 'load' });
await p.evaluateHandle('document.fonts.ready');
await p.pdf({ path: out, width: '1080px', height: '1350px', printBackground: true, preferCSSPageSize: true });
await b.close(); console.log(out);
