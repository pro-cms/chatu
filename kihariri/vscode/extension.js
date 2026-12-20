// Kiendelezi cha Chatu cha VS Code: maelezo, ukamilishaji, kuendesha na kukagua makosa.
const vscode = require("vscode");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { execFile } = require("child_process");

const LUGHA = "chatu";
const NENO = /[\p{L}_][\p{L}\p{N}_]*/u;
let data = { maneno: {}, vijengwa: {}, makosa: {}, maalum: {}, moduli: {}, njia: {} };

function amriYaChatu() {
  const iliyowekwa = vscode.workspace.getConfiguration("chatu").get("amri");
  if (iliyowekwa) return iliyowekwa;
  const nyumbani = os.homedir();
  const mahali = process.platform === "win32"
    ? [path.join(nyumbani, ".chatu", "Scripts", "chatu.exe")]
    : [path.join(nyumbani, ".chatu", "bin", "chatu"), path.join(nyumbani, ".local", "bin", "chatu")];
  for (const njia of mahali) if (fs.existsSync(njia)) return njia;
  return "chatu";
}

function nukuu(maandishi) {
  return /[\s"'&()]/.test(maandishi) ? `"${maandishi.replace(/"/g, '\\"')}"` : maandishi;
}

function kifungu(kichwa, elezo) {
  const md = new vscode.MarkdownString();
  md.appendMarkdown(`**${kichwa}**\n\n${elezo.maelezo || elezo}\n`);
  if (elezo.mfano) md.appendCodeblock(elezo.mfano, LUGHA);
  return md;
}

// Majina ya moduli yaliyoletwa kwenye hati: jina linalotumika -> moduli ya Chatu.
function moduliZilizoletwa(hati) {
  const matokeo = {};
  const maandishi = hati.getText();
  for (const m of maandishi.matchAll(/^\s*leta\s+(.+)$/gmu)) {
    for (const sehemu of m[1].split("#")[0].split(",")) {
      const [jina, , lakabu] = sehemu.trim().split(/\s+/);
      if (jina) matokeo[lakabu || jina.split(".")[0]] = jina;
    }
  }
  for (const m of maandishi.matchAll(/^\s*kutoka\s+([\p{L}\p{N}_.]+)\s+leta\s+(.+)$/gmu)) {
    for (const sehemu of m[2].split("#")[0].replace(/[()]/g, "").split(",")) {
      const [jina, , lakabu] = sehemu.trim().split(/\s+/);
      if (jina && data.moduli[`${m[1]}.${jina}`]) matokeo[lakabu || jina] = `${m[1]}.${jina}`;
      else if (jina && data.moduli[m[1]]) matokeo[`\u0000${lakabu || jina}`] = `${m[1]}\u0000${jina}`;
    }
  }
  return matokeo;
}

function elezaMahali(hati, mahali) {
  const masafa = hati.getWordRangeAtPosition(mahali, NENO);
  if (!masafa) return null;
  const neno = hati.getText(masafa);
  const mstari = hati.lineAt(mahali.line).text;
  const kabla = mstari.slice(0, masafa.start.character);
  const vifungu = [];
  const baadaYaNukta = /([\p{L}_][\p{L}\p{N}_]*)\s*\.\s*$/u.exec(kabla);
  const zilizoletwa = moduliZilizoletwa(hati);
  if (/\.\s*$/.test(kabla)) {
    const moduli = baadaYaNukta && data.moduli[zilizoletwa[baadaYaNukta[1]]];
    if (moduli && moduli.majina[neno]) {
      vifungu.push(kifungu(`${baadaYaNukta[1]}.${neno}`, moduli.majina[neno]));
    } else if (data.njia[neno]) {
      for (const [aina, elezo] of Object.entries(data.njia[neno])) {
        vifungu.push(kifungu(`${aina}.${neno}`, elezo));
      }
    }
  } else {
    const imeletwa = zilizoletwa[`\u0000${neno}`];
    if (imeletwa) {
      const [moduli, jina] = imeletwa.split("\u0000");
      const elezo = data.moduli[moduli].majina[jina];
      if (elezo) vifungu.push(kifungu(`${moduli}.${jina}`, elezo));
    }
    if (data.maneno[neno]) vifungu.push(kifungu(`${neno} (neno la lugha)`, data.maneno[neno]));
    if (!vifungu.length && data.vijengwa[neno]) vifungu.push(kifungu(`${neno} (kijengwa)`, data.vijengwa[neno]));
    if (data.makosa[neno]) vifungu.push(kifungu(`${neno} (kosa)`, data.makosa[neno]));
    if (data.maalum[neno]) vifungu.push(kifungu(`${neno} (jina maalum)`, data.maalum[neno]));
    const moduli = data.moduli[zilizoletwa[neno] || neno];
    if (moduli && moduli.maelezo && (zilizoletwa[neno] || /^\s*(leta|kutoka)\b/.test(mstari))) {
      vifungu.push(kifungu(`${zilizoletwa[neno] || neno} (moduli)`, moduli.maelezo));
    }
  }
  return vifungu.length ? { vifungu, masafa } : null;
}

function kipengele(jina, aina, maelezo, undani) {
  const k = new vscode.CompletionItem(jina, aina);
  k.detail = undani;
  const elezo = maelezo && (maelezo.maelezo || maelezo);
  if (elezo) {
    k.documentation = new vscode.MarkdownString(elezo);
    if (maelezo.mfano) k.documentation.appendCodeblock(maelezo.mfano, LUGHA);
  }
  return k;
}

function kamilisha(hati, mahali) {
  const kabla = hati.lineAt(mahali.line).text.slice(0, mahali.character);
  const K = vscode.CompletionItemKind;
  const zilizoletwa = moduliZilizoletwa(hati);
  const nukta = /([\p{L}_][\p{L}\p{N}_]*)\s*\.\s*[\p{L}\p{N}_]*$/u.exec(kabla);
  if (/^\s*(leta|kutoka)\s+[\p{L}\p{N}_.]*$/u.test(kabla)) {
    return Object.entries(data.moduli).map(([jina, m]) => kipengele(jina, K.Module, m.maelezo, "moduli"));
  }
  const kutoka = /^\s*kutoka\s+([\p{L}\p{N}_.]+)\s+leta\s+.*$/u.exec(kabla);
  if (kutoka && data.moduli[kutoka[1]]) {
    return Object.entries(data.moduli[kutoka[1]].majina).map(
      ([jina, elezo]) => kipengele(jina, K.Function, elezo, kutoka[1]));
  }
  if (nukta) {
    const moduli = data.moduli[zilizoletwa[nukta[1]]];
    if (moduli) {
      return Object.entries(moduli.majina).map(([jina, elezo]) => kipengele(
        jina, /^[A-Z]/.test(jina) ? K.Class : K.Function, elezo, zilizoletwa[nukta[1]]));
    }
    return Object.entries(data.njia).map(([jina, aina]) => {
      const majina = Object.keys(aina);
      return kipengele(jina, K.Method, Object.values(aina)[0], majina.slice(0, 4).join(", "));
    });
  }
  if (/\.\s*[\p{L}\p{N}_]*$/u.test(kabla)) return [];
  const vipengele = [];
  for (const [jina, elezo] of Object.entries(data.maneno)) vipengele.push(kipengele(jina, K.Keyword, elezo, "neno la lugha"));
  for (const [jina, elezo] of Object.entries(data.vijengwa)) vipengele.push(kipengele(jina, K.Function, elezo, "kijengwa"));
  for (const [jina, elezo] of Object.entries(data.makosa)) vipengele.push(kipengele(jina, K.Class, elezo, "kosa"));
  if (/__[\p{L}_]*$/u.test(kabla)) {
    for (const [jina, elezo] of Object.entries(data.maalum)) vipengele.push(kipengele(jina, K.Method, elezo, "jina maalum"));
  }
  vipengele.push(kipengele("binafsi", K.Variable, "Kitu chenyewe ndani ya njia ya darasa.", "kigeu maalum"));
  return vipengele;
}

function alama(hati) {
  const matokeo = [];
  const rundo = [];
  for (let i = 0; i < hati.lineCount; i++) {
    const mstari = hati.lineAt(i);
    const m = /^(\s*)(?:sambamba\s+)?(fafanua|darasa)\s+([\p{L}_][\p{L}\p{N}_]*)/u.exec(mstari.text);
    if (!m) continue;
    const kina = m[1].length;
    const a = new vscode.DocumentSymbol(
      m[3], m[2] === "darasa" ? "darasa" : "kazi",
      m[2] === "darasa" ? vscode.SymbolKind.Class
        : (rundo.length && rundo[rundo.length - 1].aina === "darasa" ? vscode.SymbolKind.Method : vscode.SymbolKind.Function),
      mstari.range, mstari.range);
    while (rundo.length && rundo[rundo.length - 1].kina >= kina) rundo.pop();
    if (rundo.length) rundo[rundo.length - 1].alama.children.push(a);
    else matokeo.push(a);
    rundo.push({ kina, alama: a, aina: m[2] });
  }
  return matokeo;
}

function kagua(hati, mkusanyiko) {
  if (hati.languageId !== LUGHA || hati.uri.scheme !== "file") return;
  if (!vscode.workspace.getConfiguration("chatu").get("kaguaUnapohifadhi")) return;
  execFile(amriYaChatu(), ["kagua", hati.uri.fsPath, "--mashine"], { timeout: 15000 }, (kosa, matokeo) => {
    let makosa = [];
    try { makosa = JSON.parse(matokeo || "[]"); } catch (_) { mkusanyiko.delete(hati.uri); return; }
    mkusanyiko.set(hati.uri, makosa.map((k) => {
      const mwanzo = new vscode.Position(Math.max(k.mstari - 1, 0), Math.max(k.nafasi - 1, 0));
      const mwisho = new vscode.Position(
        Math.max((k.mstari_wa_mwisho || k.mstari) - 1, 0),
        Math.max((k.nafasi_ya_mwisho || k.nafasi + 1) - 1, mwanzo.character + 1));
      const d = new vscode.Diagnostic(new vscode.Range(mwanzo, mwisho), k.ujumbe, vscode.DiagnosticSeverity.Error);
      d.source = "Chatu";
      return d;
    }));
  });
}

function dirishaLaAmri() {
  const lililopo = vscode.window.terminals.find((t) => t.name === "Chatu");
  const dirisha = lililopo || vscode.window.createTerminal("Chatu");
  dirisha.show(true);
  return dirisha;
}

function activate(muktadha) {
  try {
    data = JSON.parse(fs.readFileSync(path.join(__dirname, "data", "maelezo.json"), "utf8"));
  } catch (kosa) {
    console.error("Chatu: maelezo hayakusomeka", kosa);
  }
  const mkusanyiko = vscode.languages.createDiagnosticCollection("chatu");
  muktadha.subscriptions.push(
    mkusanyiko,
    vscode.languages.registerHoverProvider(LUGHA, {
      provideHover(hati, mahali) {
        const jibu = elezaMahali(hati, mahali);
        return jibu ? new vscode.Hover(jibu.vifungu, jibu.masafa) : null;
      },
    }),
    vscode.languages.registerCompletionItemProvider(LUGHA, { provideCompletionItems: kamilisha }, ".", "_"),
    vscode.languages.registerDocumentSymbolProvider(LUGHA, { provideDocumentSymbols: alama }),
    vscode.workspace.onDidSaveTextDocument((hati) => kagua(hati, mkusanyiko)),
    vscode.workspace.onDidOpenTextDocument((hati) => kagua(hati, mkusanyiko)),
    vscode.workspace.onDidCloseTextDocument((hati) => mkusanyiko.delete(hati.uri)),
    vscode.commands.registerCommand("chatu.endesha", async () => {
      const kihariri = vscode.window.activeTextEditor;
      if (!kihariri || kihariri.document.languageId !== LUGHA) {
        vscode.window.showInformationMessage("Fungua faili la Chatu (.sw) kwanza.");
        return;
      }
      if (kihariri.document.isUntitled) {
        vscode.window.showInformationMessage("Hifadhi faili kwanza, kwa jina linaloishia na .sw.");
        return;
      }
      await kihariri.document.save();
      dirishaLaAmri().sendText(`${nukuu(amriYaChatu())} endesha ${nukuu(kihariri.document.uri.fsPath)}`);
    }),
    vscode.commands.registerCommand("chatu.dirisha", () => dirishaLaAmri().sendText(nukuu(amriYaChatu()))),
    vscode.commands.registerCommand("chatu.eleza", () => {
      const kihariri = vscode.window.activeTextEditor;
      if (!kihariri) return;
      const masafa = kihariri.document.getWordRangeAtPosition(kihariri.selection.active, NENO);
      if (!masafa) return;
      dirishaLaAmri().sendText(`${nukuu(amriYaChatu())} eleza ${nukuu(kihariri.document.getText(masafa))}`);
    }),
  );
  vscode.workspace.textDocuments.forEach((hati) => kagua(hati, mkusanyiko));
}

function deactivate() {}

module.exports = { activate, deactivate, elezaMahali, kamilisha, moduliZilizoletwa };
