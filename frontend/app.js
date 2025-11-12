'use strict';

// --- DOM Element References ---
const lexicalBtn = document.querySelector('a[data-tab="lexical"]');
const syntaxBtn = document.querySelector('a[data-tab="syntax"]');
const semanticBtn = document.querySelector('a[data-tab="semantic"]');

const codeEditor = document.querySelector(".code-input");
const lineNumbers = document.querySelector(".line-numbers");

const tokenTableBody = document.querySelector(".panel-right table tbody");

const themeToggle = document.querySelector(".switch input[type='checkbox']");
const body = document.body;

const fileBtn = document.getElementById("file-btn");
const saveBtn = document.getElementById("save-btn");
const fileInput = document.getElementById("file-input");
const fileTab = document.querySelector(".panel-left .panel-header");

const logsTabBtn = document.querySelector('.footer-nav a[data-tab="logs"]');
const errorsTabBtn = document.querySelector('.footer-nav a[data-tab="errors"]');

const logsContent = document.getElementById("logs");
const errorsContent = document.getElementById("errors");

// --- Event Listeners ---

// Syncs the line numbers scroll with the code editor scroll
codeEditor.addEventListener('scroll', () => {
    lineNumbers.scrollTop = codeEditor.scrollTop;
});

// Update line numbers on input
codeEditor.addEventListener("input", updateLineNumbers);

// Run analysis on button click
lexicalBtn.addEventListener("click", handleLexicalAnalysis);

// Handle footer tab switching
logsTabBtn.addEventListener("click", () => switchTab("logs"));
errorsTabBtn.addEventListener("click", () => switchTab("errors"));

// Handle file open button
fileBtn.addEventListener("click", () => {
  if (fileInput) fileInput.click();
});

// Handle file selection
if (fileInput) {
  fileInput.addEventListener("change", handleFileSelection);
}

// Handle file save button
if (saveBtn) {
  saveBtn.addEventListener("click", () => {
    handleSave();
  });
}

// --- Functions ---

/**
 * Updates the line number gutter to match the text area.
 */
function updateLineNumbers() {
  // Calculate number of lines in the editor. Don't add an extra phantom line;
  // show at least one line so an empty editor displays "1" only.
  const lineCount = Math.max(1, codeEditor.value.split("\n").length);
  lineNumbers.innerHTML = ""; // Clear existing numbers
  
  const fragment = document.createDocumentFragment();
  for (let i = 1; i <= lineCount; i++) {
    const span = document.createElement("span");
    span.textContent = i;
    fragment.appendChild(span);
  }
  lineNumbers.appendChild(fragment);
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
 * Prompt the user to save the current editor content as a .sea file.
 */
async function handleSave() {
  const content = codeEditor.value;
  let suggested = (fileTab && fileTab.textContent) ? fileTab.textContent.trim() : 'file.sea';
  if (!suggested.toLowerCase().endsWith('.sea')) suggested += '.sea';

  // Check if the browser supports the File System Access API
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
      // This line opens the save dialog
      const handle = await window.showSaveFilePicker(opts); // Corrected function name
      
      let fileNameToShow = handle.name || suggested;
      if (!fileNameToShow.toLowerCase().endsWith('.sea')) {
           fileNameToShow += '.sea';
      }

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

/**
 * Initializes dark mode based on localStorage and adds toggle listener.
 */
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

/**
 * Handles the click event for the 'Lexical' button.
 * Gets code, calls Python, and displays the results.
 */
async function handleLexicalAnalysis() {
  const code = codeEditor.value;

  // 1. Clear previous results from all panes
  clearResults();
  log("Starting lexical analysis...");

  try {
    // 2. Call the Python function exposed by Eel
    const result = await eel.run_lexical_analysis(code)();

    // 3. Always log any messages from the Python side
    if (result.log) {
        log(result.log);
    }

    // 4. Always populate the table with any tokens that were found
    if (result.tokens && result.tokens.length > 0) {
      populateTokenTable(result.tokens);
    } else {
      // Only log "no tokens" if the process was successful and found nothing.
      if (result.success) {
        log("No tokens found. The code may be empty or only contain whitespace.");
      }
    }

    // 5. If the process was NOT successful, display the error
    if (!result.success) {
      if (result.error) {
        handleError(result.error);
      } else {
        handleError("An unknown error occurred during lexical analysis.");
      }
    }

  } catch (error) {
    // This catches errors in the JavaScript-to-Python communication itself
    console.error("Error during Eel call:", error);
    handleError(`JavaScript Error: ${error.message}. Check the Python terminal for more details.`);
  }
}

/**
 * Populates the token table with data from the lexer.
 * @param {Array<Object>} tokens - An array of token objects.
 */
function populateTokenTable(tokens) {
  tokenTableBody.innerHTML = ""; // Clear the table body

  if (!tokens || tokens.length === 0) {
    const row = document.createElement("tr");
    const cell = document.createElement("td"); 
    cell.colSpan = 2;
    cell.textContent = "No tokens generated";
    cell.style.textAlign = "center";
    cell.style.color = "#888";
    row.appendChild(cell);
    tokenTableBody.appendChild(row);
  } else {
    tokens.forEach((token) => {
      const row = document.createElement("tr");

      const lexemeCell = document.createElement("td");
      lexemeCell.textContent = token.lexeme; // Changed from innerHTML
      
      const tokenCell = document.createElement("td"); 
      tokenCell.textContent = token.token;

      row.appendChild(lexemeCell);
      row.appendChild(tokenCell);
      tokenTableBody.appendChild(row);
    });
  }
}

/**
 * Clears all output areas.
 */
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
// Run functions on page load
document.addEventListener('DOMContentLoaded', () => {
    initializeDarkMode();
    updateLineNumbers();
    log("SeaStack UI Initialized. Ready for analysis.");
});