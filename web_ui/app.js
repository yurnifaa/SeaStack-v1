// For JavaScript frontend eme

// --- DOM Element References ---
const lexicalBtn = document.getElementById("lexical-btn");
const syntaxBtn = document.getElementById("syntax-btn");
const semanticBtn = document.getElementById("semantic-btn");

const codeEditor = document.getElementById("code-editor");
const lineNumbers = document.querySelector(".line-numbers");

const tokenTableBody = document.getElementById("token-table-body");

const logsTab = document.getElementById("logs-tab");
const errorsTab = document.getElementById("errors-tab");
const logsContent = document.getElementById("logs-content");
const errorsContent = document.getElementById("errors-content");

// --- Event Listeners ---
// Listen for code input to update line numbers
codeEditor.addEventListener("input", updateLineNumbers);

// Listen for the 'Lexical' button to be clicked,,, this will trigger the analysis
lexicalBtn.addEventListener("click", handleLexicalAnalysis);

// Tab switching for the output panel
logsTab.addEventListener("click", () => switchTab("logs"));
errorsTab.addEventListener("click", () => switchTab("errors"));

// --- Functions ---

// Updates the line number gutter based on the content of the text area.
function updateLineNumbers() {
  const lineCount = codeEditor.value.split("\n").length;
  lineNumbers.innerHTML = "";
  for (let i = 1; i <= lineCount; i++) {
    const span = document.createElement("span");
    span.textContent = i;
    lineNumbers.appendChild(span);
  }
}

// Handles the click event for the 'Lexical' button. Gets code, calls Python, and displays the results.
async function handleLexicalAnalysis() {
  const code = codeEditor.value;

  // Clear previous results
  clearResults();
  log("Starting lexical analysis...");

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
    logsTab.classList.add("active");
    logsContent.classList.add("active");
    errorsTab.classList.remove("active");
    errorsContent.classList.remove("active");
  } else if (tabName === "errors") {
    logsTab.classList.remove("active");
    logsContent.classList.remove("active");
    errorsTab.classList.add("active");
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