// --- DOM Element References ---
const lexicalBtn = document.getElementById("lexical-btn");
const syntaxBtn = document.getElementById("syntax-btn");
const semanticBtn = document.getElementById("semantic-btn");

const codeEditor = document.getElementById("code-editor");
const lineNumbers = document.querySelector(".line-numbers");

const tokenTableBody = document.getElementById("token-table-body");

const themeToggle = document.getElementById("theme-toggle");
const body = document.body;

// The IDs in main.html are 'logs-tab-btn' and 'errors-tab-btn'
const logsTabBtn = document.getElementById("logs-tab-btn");
const errorsTabBtn = document.getElementById("errors-tab-btn");

const logsContent = document.getElementById("logs-content");
const errorsContent = document.getElementById("errors-content");

// --- Event Listeners ---
// Listen for code input to update line numbers
codeEditor.addEventListener("input", updateLineNumbers);

// Listen for the 'Lexical' button to be clicked
// This will trigger the analysis
lexicalBtn.addEventListener("click", handleLexicalAnalysis);

// Tab switching for the output panel
logsTabBtn.addEventListener("click", () => switchTab("logs"));
errorsTabBtn.addEventListener("click", () => switchTab("errors"));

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