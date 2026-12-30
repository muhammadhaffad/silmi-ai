'use strict';

const fs = require('node:fs');
const path = require('node:path');
const { spawn } = require('node:child_process');

const ROOT = path.resolve(__dirname, '..');
const PORTS = Object.freeze({
  'marketing-sales': 9004,
  'production-control': 9005,
  ppic: 9006,
});
const profiles = Object.keys(PORTS);
const requested = process.argv[2] || 'all';

function fail(message) {
  console.error(message);
  process.exitCode = 1;
}

function main() {
  if (Number(process.versions.node.split('.')[0]) < 22) {
    return fail('Gunakan Node.js versi 22 atau lebih baru.');
  }

  if (process.argv.length > 3 || (requested !== 'all' && !profiles.includes(requested))) {
    return fail('Penggunaan: node scripts/start.js [all|marketing-sales|production-control|ppic]');
  }

  const selected = requested === 'all' ? profiles : [requested];
  // Panggil entry point Node dari package secara langsung, bukan .cmd atau shell.
  // Lokasi dan nama bin berasal dari package.json dependency yang terinstal.
  const packageDir = path.join(ROOT, 'node_modules', '@mcp-z', 'mcp-sheets');
  let executable;
  try {
    const manifest = JSON.parse(fs.readFileSync(path.join(packageDir, 'package.json'), 'utf8'));
    const bin = typeof manifest.bin === 'string' ? manifest.bin : manifest.bin?.['mcp-sheets'];
    if (typeof bin !== 'string') throw new Error('Entry point mcp-sheets tidak ditemukan');
    executable = path.resolve(packageDir, bin);
    if (!fs.statSync(executable).isFile()) throw new Error('Entry point bukan file');
  } catch (error) {
    return fail('MCP Sheets belum siap. Jalankan npm ci. Detail: ' + error.message);
  }

  // Periksa semua credential sebelum menjalankan proses apa pun.
  const configs = [];
  for (const profile of selected) {
    const credential = path.join(ROOT, 'credentials', profile + '.json');
    try {
      if (!fs.statSync(credential).isFile()) throw new Error('Bukan file');
      JSON.parse(fs.readFileSync(credential, 'utf8'));
    } catch (error) {
      return fail('Credential hilang atau JSON tidak valid: ' + credential);
    }
    configs.push({ profile, port: PORTS[profile], credential });
  }

  const children = new Set();
  let stopping = false;
  let killTimer;
  function stopAll(code) {
    if (stopping) return;
    stopping = true;
    process.exitCode = code;
    for (const child of children) {
      if (child.exitCode === null && child.signalCode === null) {
        try { child.kill('SIGTERM'); } catch {}
      }
    }
    if (children.size > 0) {
      killTimer = setTimeout(() => {
        for (const child of children) {
          try { child.kill('SIGKILL'); } catch {}
        }
      }, 5000);
      killTimer.unref();
    }
  }
  process.on('SIGINT', () => stopAll(130));
  process.on('SIGTERM', () => stopAll(143));

  for (const { profile, port, credential } of configs) {
    console.log(`[MCP Sheets] ${profile} | http://127.0.0.1:${port}/mcp`);
    let child;
    try {
      child = spawn(process.execPath, [executable, '--auth=service-account', `--port=${port}`], {
        cwd: ROOT,
        env: {
          ...process.env,
          AUTH_MODE: 'service-account',
          GOOGLE_SERVICE_ACCOUNT_KEY_FILE: credential,
          GOOGLE_CLIENT_ID: 'unused-service-account',
          PORT: String(port),
          HOST: '127.0.0.1',
          LOG_LEVEL: process.env.LOG_LEVEL || 'info',
        },
        stdio: 'inherit',
        shell: false,
      });
    } catch (error) {
      console.error(`[${profile}] Tidak dapat memulai: ${error.message}`);
      stopAll(1);
      break;
    }
    children.add(child);

    child.once('error', error => {
      console.error(`[${profile}] Gagal menjalankan MCP: ${error.message}`);
      children.delete(child);
      stopAll(1);
      if (children.size === 0) clearTimeout(killTimer);
    });

    child.once('close', (code, signal) => {
      children.delete(child);
      if (!stopping) {
        console.error(`[${profile}] MCP berhenti (code=${code}, signal=${signal || '-'}).`);
        // Pada mode all, hentikan juga profil lain agar kegagalan tidak tersembunyi.
        stopAll(code || 1);
      }
      if (children.size === 0) clearTimeout(killTimer);
    });
  }
}

main();
