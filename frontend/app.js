// --- DOM Element References ---
const lexicalBtn = document.querySelector('a[data-tab="lexical"]');
const syntaxBtn = document.querySelector('a[data-tab="syntax"]');
const semanticBtn = document.querySelector('a[data-tab="semantic"]');

const codeEditor = document.querySelector(".code-input");
const lineNumbers = document.querySelector(".line-numbers");

// The element with id "highlight" for syntax highlighting was not in your HTML.
// All functionality related to 'highlightEl' has been commented out.
// const highlightEl = document.getElementById("highlight");

const tokenTableBody = document.querySelector(".panel-right table tbody");

const themeToggle = document.querySelector(".switch input[type='checkbox']");
const body = document.body;

const fileBtn = document.getElementById("file-btn");
const fileInput = document.getElementById("file-input");
const fileTab = document.querySelector(".panel-left .panel-header");

const logsTabBtn = document.querySelector('.footer-nav a[data-tab="logs"]');
const errorsTabBtn = document.querySelector('.footer-nav a[data-tab="errors"]');

const logsContent = document.getElementById("logs");
const errorsContent = document.getElementById("errors");

// --- Event Listeners ---
codeEditor.addEventListener("input", updateLineNumbers);

/*
// Event listener for syntax highlighting (requires 'highlightEl' to exist in HTML)
codeEditor.addEventListener("input", () => {
  updateLineNumbers();
  updateHighlight();
});

// Sync scroll (requires 'highlightEl' to exist in HTML)
codeEditor.addEventListener('scroll', () => {
  if (highlightEl) {
    highlightEl.scrollTop = codeEditor.scrollTop;
    highlightEl.scrollLeft = codeEditor.scrollLeft;
  }
});
*/

lexicalBtn.addEventListener("click", handleLexicalAnalysis);

logsTabBtn.addEventListener("click", () => switchTab("logs"));
errorsTabBtn.addEventListener("click", () => switchTab("errors"));

fileBtn.addEventListener("click", () => {
  if (fileInput) fileInput.click();
});

if (fileInput) {
  fileInput.addEventListener("change", handleFileSelection);
}

if (saveBtn) {
  saveBtn.addEventListener("click", () => {
    handleSave();
  });
}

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

/**
 * Handle file input selection. Only allows .sea files.
 * Loads the file content into the editor and updates UI.
 */
function handleFileSelection(event) {
  const files = event.target.files;
  if (!files || files.length === 0) return;

  const file = files[0];
  if (!file.name.toLowerCase().endsWith('.sea')) {
    handleError('Invalid file type. Please select a .sea file.');
    fileInput.value = ''; // Clear the selection
    return;
  }

  const reader = new FileReader();
  reader.onload = () => {
    const content = reader.result;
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
 * This function is currently disabled as the 'highlight' element is missing from the HTML.
 */
/*
function updateHighlight() {
  if (!highlightEl) return;
  const src = codeEditor.value || '';

  const dataTypes = new Set(['int','float','double','char','string','bool','void','long','short']);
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
      out += tok.replace(/ /g, '&nbsp;').replace(/\t/g, '&nbsp;&nbsp;&nbsp;&nbsp;');
    } else {
      out += escapeHTML(tok);
    }
  }

  highlightEl.innerHTML = out || '';
  highlightEl.scrollTop = codeEditor.scrollTop;
  highlightEl.scrollLeft = codeEditor.scrollLeft;
}
*/

/**
 * Prompt the user to save the current editor content as a .sea file.
 */
async function handleSave() {
  const content = codeEditor.value;
  let suggested = (fileTab && fileTab.textContent) ? fileTab.textContent.trim() : 'file.sea';
  if (!suggested.toLowerCase().endsWith('.sea')) suggested += '.sea';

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
      const handle = await window.showSaveFileFilePicker(opts);
      let fileNameToShow = handle.name || suggested;
      if (!fileNameToShow.toLowerCase().endsWith('.sea')) fileNameToShow += '.sea';

      const writable = await handle.createWritable();
      await writable.write(content);
      await writable.close();

      if (fileTab) fileTab.textContent = fileNameToShow;
      log(`Saved file: ${fileNameToShow}`);
    } catch (err) {
      if (err && err.name === 'AbortError') {
        log('Save cancelled.');
      } else {
        handleError('Save failed: ' + (err && err.message ? err.message : String(err)));
      }
    }
  } else {
    // Fallback for browsers that don't support showSaveFilePicker
    try {
      const blob = new Blob([content], { type: 'text/plain;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = suggested;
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

// Function to initialize and handle the theme
function initializeDarkMode() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        body.classList.add('dark-mode');
        themeToggle.checked = true;
    }

    themeToggle.addEventListener('change', () => {
        if (themeToggle.checked) {
            body.classList.add('dark-mode');
            localStorage.setItem('theme', 'dark');
        } else {
            body.classList.remove('dark-mode');
            localStorage.setItem('theme', 'light');
        }
    });
}

document.addEventListener('DOMContentLoaded', initializeDarkMode);

/**
 * Handles the click event for the 'Lexical' button.
 */
async function handleLexicalAnalysis() {
  const code = codeEditor.value;

  clearResults();
  log("Starting lexical analysis...");

  try {
    // Call the Python function exposed by Eel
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
  } catch (error) {
    console.error("Error during Eel call:", error);
    handleError("An error occurred while communicating with the Python backend. Check the console.");
  }
}

/**
 * Populates the token table with data from the lexer.
 * @param {Array<Object>} tokens - An array of token objects.
 */
function populateTokenTable(tokens) {
  tokenTableBody.innerHTML = ""; // Clear the table body

  if (!tokens || tokens.length === 0) {
    const row = document.createElement("tr"); // Use <tr>
    const cell = document.createElement("td"); // Use <td>
    cell.colSpan = 2; // Span across both columns
    cell.textContent = "No tokens generated";
    cell.style.textAlign = "center";
    cell.style.color = "#888";
    row.appendChild(cell);
    tokenTableBody.appendChild(row);
  } else {
    tokens.forEach((token) => {
      const row = document.createElement("tr"); // Use <tr>

      const lexemeCell = document.createElement("td"); // Use <td>
      lexemeCell.innerHTML = `<pre>${escapeHTML(token.lexeme)}</pre>`;
      
      const tokenCell = document.createElement("td"); // Use <td>
      tokenCell.textContent = token.token;

      row.appendChild(lexemeCell);
      row.appendChild(tokenCell);
      tokenTableBody.appendChild(row); // Append the row to the tbody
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
  logsContent.scrollTop = logsContent.scrollHeight; // Scroll to bottom
}

/**
 * Adds an error message to the compiler errors tab and switches to it.
 * @param {string} error - The error message.
 */
function handleError(error) {
  errorsContent.textContent += `[${new Date().toLocaleTimeString()}] ${error}\n`;
  switchTab("errors");
  errorsContent.scrollTop = errorsContent.scrollHeight; // Scroll to bottom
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