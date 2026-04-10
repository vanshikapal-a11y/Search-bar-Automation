const { app, BrowserWindow, screen } = require('electron');
const { exec } = require('child_process');

let backendStarted = false; // ✅ prevent multiple runs

function startBackend() {
  if (backendStarted) return; // stop repeat
  backendStarted = true;

  const projectPath = __dirname;

  // ✅ Run Python
  exec(`cd /d "${projectPath}" && python main.py`, (err) => {
    if (err) console.log("Python Error:", err);
  });

  // ❌ REMOVED npm start (causing infinite loop)

  // ✅ If you have backend server use this instead:
  // exec(`cd /d "${projectPath}" && node server.js`, (err) => {
  //   if (err) console.log("Node Error:", err);
  // });
}

function createWindow() {
  const { width: screenWidth } = screen.getPrimaryDisplay().workAreaSize;

  const winWidth = 350;
  const winHeight = 120;

  const win = new BrowserWindow({
    width: winWidth,
    height: winHeight,
    x: Math.floor((screenWidth - winWidth) / 2),
    y: 0,

    frame: false,
    transparent: true,
    alwaysOnTop: true,
    resizable: false,

    webPreferences: {
      nodeIntegration: true
    }
  });

  win.loadFile('index.html');

  // ✅ start backend only once
  startBackend();
}

app.whenReady().then(createWindow);