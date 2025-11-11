// --- DOM Element References ---
const lexicalBtn = document.getElementById("lexical-btn");
const syntaxBtn = document.getElementById("syntax-btn");
const semanticBtn = document.getElementById("semantic-btn");

const codeEditor = document.getElementById("code-editor");
const lineNumbers = document.querySelector(".line-numbers");
<<<<<<< HEAD
=======
const highlightEl = document.getElementById("highlight");
>>>>>>> 9a845cfc8d81ceb8b6e92713c709dc97439dc0dd

const tokenTableBody = document.getElementById("token-table-body");

const themeToggle = document.getElementById("theme-toggle");
const body = document.body;

<<<<<<< HEAD
=======
// File input and tab
const fileBtn = document.getElementById("file-btn");
const fileInput = document.getElementById("file-input");
const fileTab = document.getElementById("file-tab");
const saveBtn = document.getElementById("save-btn");

>>>>>>> 9a845cfc8d81ceb8b6e92713c709dc97439dc0dd
// The IDs in main.html are 'logs-tab-btn' and 'errors-tab-btn'
const logsTabBtn = document.getElementById("logs-tab-btn");
const errorsTabBtn = document.getElementById("errors-tab-btn");

const logsContent = document.getElementById("logs-content");
const errorsContent = document.getElementById("errors-content");

// --- Event Listeners ---
<<<<<<< HEAD
// Listen for code input to update line numbers
codeEditor.addEventListener("input", updateLineNumbers);
=======
// Listen for code input to update line numbers and highlighting
codeEditor.addEventListener("input", () => {
  updateLineNumbers();
  updateHighlight();
});

// Sync scroll between textarea and highlight layer (but NOT line numbers to prevent scroll effect)
codeEditor.addEventListener('scroll', () => {
  if (highlightEl) {
    highlightEl.scrollTop = codeEditor.scrollTop;
    highlightEl.scrollLeft = codeEditor.scrollLeft;
  }
});
>>>>>>> 9a845cfc8d81ceb8b6e92713c709dc97439dc0dd

// Listen for the 'Lexical' button to be clicked
// This will trigger the analysis
lexicalBtn.addEventListener("click", handleLexicalAnalysis);

// Tab switching for the output panel
logsTabBtn.addEventListener("click", () => switchTab("logs"));
errorsTabBtn.addEventListener("click", () => switchTab("errors"));

<<<<<<< HEAD
=======
// File button opens a file picker restricted by the `accept` attribute in HTML
fileBtn.addEventListener("click", () => {
  if (fileInput) fileInput.click();
});

// Handle when the user selects a file
if (fileInput) {
  fileInput.addEventListener("change", handleFileSelection);
}

// Wire Save button to open a save dialog and write the editor content to a .sea file
if (saveBtn) {
  saveBtn.addEventListener("click", () => {
    handleSave();
  });
}

>>>>>>> 9a845cfc8d81ceb8b6e92713c709dc97439dc0dd
// --- Functions ---

function updateLineNumbers() {
  const lineCount = codeEditor.value.split("\n").length;
  lineNumbers.innerHTML = ""; // Clear existing numbers
  for (let i = 1; i <= lineCount; i++) {
    const span = document.createElement("span");
    span.textContent = i;
    lineNumbers.appendChild(span);
  }
}

<<<<<<< HEAD
=======
/**
 * Handle file input selection. Only allows .sea files.
 * Loads the file content into the editor and updates UI.
 */
function handleFileSelection(event) {
  const files = event.target.files;
  if (!files || files.length === 0) return;

  const file = files[0];
  // Validate extension as a defensive check in addition to the input accept attribute
  if (!file.name.toLowerCase().endsWith('.sea')) {
    handleError('Invalid file type. Please select a .sea file.');
    // Clear the selection so the user can reselect the same file if needed
    fileInput.value = '';
    return;
  }

  const reader = new FileReader();
  reader.onload = () => {
    const content = reader.result;
    // Place file content into the editor
    codeEditor.value = content;
    updateLineNumbers();
    if (fileTab) fileTab.textContent = file.name;
    clearResults();
    log(`Loaded file: ${file.name}`);
  };
  reader.onerror = () => {
    handleError('Failed to read file.');
  };

  reader.readAsText(file);
}

/**
 * Produce HTML for the highlight layer from the textarea content.
 * Highlights comments, data types and identifiers using spans.
 */
function updateHighlight() {
  if (!highlightEl) return;
  const src = codeEditor.value || '';

  // Data types to highlight (add more as needed)
  const dataTypes = new Set(['int','float','double','char','string','bool','void','long','short']);

  // Tokenize: comments (/* */ and //), words, whitespace/newlines, and other chars
  const re = /(\/\*[\s\S]*?\*\/|\/\/.*?$|\b[A-Za-z_][A-Za-z0-9_]*\b|\n|\s+|[^\sA-Za-z0-9_])/gm;

  const parts = src.matchAll(re);
  let out = '';
  for (const m of parts) {
    const tok = m[0];
    if (tok.startsWith('/*') || tok.startsWith('//')) {
      out += `<span class="token-comment">${escapeHTML(tok).replace(/\n/g, '<br>')}</span>`;
    } else if (/^\b[A-Za-z_][A-Za-z0-9_]*\b$/.test(tok)) {
      const lower = tok.toLowerCase();
      if (dataTypes.has(lower)) {
        out += `<span class="token-dtype">${escapeHTML(tok)}</span>`;
      } else {
        out += `<span class="token-ident">${escapeHTML(tok)}</span>`;
      }
    } else if (tok === '\n') {
      out += '<br>';
    } else if (/^\s+$/.test(tok)) {
      // preserve spaces and tabs
      out += tok.replace(/ /g, '&nbsp;').replace(/\t/g, '&nbsp;&nbsp;&nbsp;&nbsp;');
    } else {
      out += escapeHTML(tok);
    }
  }

  // Ensure the highlight element's HTML ends with an extra space so caret near EOL is visible
  highlightEl.innerHTML = out || '';
  // Keep highlight scrolled to same position
  highlightEl.scrollTop = codeEditor.scrollTop;
  highlightEl.scrollLeft = codeEditor.scrollLeft;
}

/**
 * Prompt the user to save the current editor content as a .sea file.
 * Uses the File System Access API when available; falls back to download otherwise.
 */
async function handleSave() {
  const content = codeEditor.value;
  let suggested = (fileTab && fileTab.textContent) ? fileTab.textContent.trim() : 'file.sea';
  if (!suggested.toLowerCase().endsWith('.sea')) suggested += '.sea';

  // If browser supports showSaveFilePicker (Chrome/Edge), use it to get a writable file handle
  if (window.showSaveFilePicker) {
    try {
      const opts = {
        suggestedName: suggested,
        types: [
          {
            description: 'Sea source file',
            accept: { 'text/plain': ['.sea'] }
          }
        ]
      };
      const handle = await window.showSaveFilePicker(opts);
      // Defensive: ensure filename ends with .sea when user provided a name without extension
      let fileNameToShow = handle.name || suggested;
      if (!fileNameToShow.toLowerCase().endsWith('.sea')) fileNameToShow += '.sea';

      const writable = await handle.createWritable();
      await writable.write(content);
      await writable.close();

      if (fileTab) fileTab.textContent = fileNameToShow;
      log(`Saved file: ${fileNameToShow}`);
    } catch (err) {
      // Most common: user cancelled the save dialog. Surface a friendly message.
      if (err && err.name === 'AbortError') {
        log('Save cancelled.');
      } else {
        handleError('Save failed: ' + (err && err.message ? err.message : String(err)));
      }
    }
  } else {
    // Fallback: create a download with suggested filename. This will prompt the save-as dialog in most browsers.
    try {
      const blob = new Blob([content], { type: 'text/plain;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = suggested;
      // Append to DOM to make click() work in Firefox
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      log(`Downloaded file: ${suggested}`);
    } catch (err) {
      handleError('Download save failed: ' + (err && err.message ? err.message : String(err)));
    }
  }
}

>>>>>>> 9a845cfc8d81ceb8b6e92713c709dc97439dc0dd
// Function to initialize and handle the theme
function initializeDarkMode() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        body.classList.add('dark-mode');
        themeToggle.checked = true;
    }

    themeToggle.addEventListener('change', () => {
        if (themeToggle.checked) {
            // Switch to Dark Mode
            body.classList.add('dark-mode');
            localStorage.setItem('theme', 'dark');
        } else {
            // Switch to Light Mode
            body.classList.remove('dark-mode');
            localStorage.setItem('theme', 'light');
        }
    });
}

document.addEventListener('DOMContentLoaded', initializeDarkMode);

/**
 * Handles the click event for the 'Lexical' button.
 * Gets code, calls Python, and displays the results.
 */
async function handleLexicalAnalysis() {
  const code = codeEditor.value;

  // Clear previous results
  clearResults();
  log("Starting lexical analysis...");

  // Call the Python function exposed by Eel
  // The '()' at the end is necessary
  const result = await eel.run_lexical_analysis(code)();

  if (result.success) {
    log(result.log);
    populateTokenTable(result.tokens);
    if (result.tokens.length === 0) {
      log("No tokens found. The code may be empty or only contain whitespace.");
    }
  } else {
    log(result.log);
    handleError(result.error);
  }
}

/**
 * Populates the token table with data from the lexer.
 * @param {Array<Object>} tokens - An array of token objects.
 */
function populateTokenTable(tokens) {
  tokenTableBody.innerHTML = ""; // Clear the table

  if (tokens.length === 0) {
    const row = document.createElement("div");
    row.className = "table-row";
    row.innerHTML = `
      <div class="table-cell" style="text-align: center; color: #888;">
        No tokens generated
      </div>
    `;
    tokenTableBody.appendChild(row);
  } else {
    tokens.forEach((token) => {
      const row = document.createElement("div");
      row.className = "table-row";
      
      const lexemeCell = document.createElement("div");
      lexemeCell.className = "table-cell";
      // Use <pre> for whitespace-sensitive values like strings
      lexemeCell.innerHTML = `<pre>${escapeHTML(token.lexeme)}</pre>`;
      
      const tokenCell = document.createElement("div");
      tokenCell.className = "table-cell";
      tokenCell.textContent = token.token;

      row.appendChild(lexemeCell);
      row.appendChild(tokenCell);
      tokenTableBody.appendChild(row);
    });
  }
}

function clearResults() {
  tokenTableBody.innerHTML = "";
  logsContent.textContent = "";
  errorsContent.textContent = "";
}

/**
 * Adds a message to the compiler logs tab.
 * @param {string} message - The message to log.
 */
function log(message) {
  logsContent.textContent += `[${new Date().toLocaleTimeString()}] ${message}\n`;
  // Scroll to the bottom
  logsContent.scrollTop = logsContent.scrollHeight;
}

/**
 * Adds an error message to the compiler errors tab and switches to it.
 * @param {string} error - The error message.
 */
function handleError(error) {
  errorsContent.textContent += `[${new Date().toLocaleTimeString()}] ${error}\n`;
  switchTab("errors");
  // Scroll to the bottom
  errorsContent.scrollTop = errorsContent.scrollHeight;
}

/**
 * Switches the active tab in the output panel.
 * @param {'logs' | 'errors'} tabName - The name of the tab to switch to.
 */
function switchTab(tabName) {
  if (tabName === "logs") {
    logsTabBtn.classList.add("active");
    logsContent.classList.add("active");
    errorsTabBtn.classList.remove("active");
    errorsContent.classList.remove("active");
  } else if (tabName === "errors") {
    logsTabBtn.classList.remove("active");
    logsContent.classList.remove("active");
    errorsTabBtn.classList.add("active");
    errorsContent.classList.add("active");
  }
}

/**
 * Utility function to escape HTML characters to prevent XSS.
 * @param {string} str - The string to escape.
 */
function escapeHTML(str) {
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

// --- Initial Setup ---
updateLineNumbers();
log("SeaStack UI Initialized. Ready for analysis.");