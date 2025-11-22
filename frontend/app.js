'use-strict';

// --- Global State ---
/**
 * @typedef {Object} FileData
 * @property {string} path - The file name/path (e.g., "file.sea").
 * @property {string} content - The text content of the file.
 */

/** @type {Array<FileData>} */
let openFiles = [
  { path: 'file.sea', content: '' }
];
/** @type {string} */
let activeFilePath = 'file.sea';
let newFileCounter = 1;
/** @type {CodeMirror.Editor} */
let myEditor = null; // Global reference to the CodeMirror instance


// --- Define SeaStack Syntax Rules (CodeMirror Mode) ---
if (typeof CodeMirror !== 'undefined') {
    CodeMirror.defineSimpleMode("seastack", {
      start: [
        // A. Comments (Light Grey) - Matches ~ followed by anything
        {regex: /~.*/, token: "comment"},

        // B. Scroll & Parch Literals (Orange) - Strings
        {regex: /"(?:[^\\]|\\.)*?(?:"|$)/, token: "string"}, 
        {regex: /'(?:[^\\]|\\.)*?(?:'|$)/, token: "string"},

        // C. Reserved Words (Red)
        {regex: /\b(ABYSS|ADRIFT|AHOY|ASK|AYE|BACK|BOOL|CHART|COIN|COURSE|DIME|DROP|DROPLOOK|ECHO|HAUL|HEAVE|HOIST|LAND|LOCKE|LOOK|MAST|NAY|PARCH|SAIL|SCROLL)\b/, token: "keyword"},

        // D. Digit Literals (Orange) - Hex or Decimals
        {regex: /0x[a-f\d]+|[-+]?(?:\.\d+|\d+\.?\d*)(?:e[-+]?\d+)?/i, token: "number"},

        // E. Symbols (Blue) - Operators and Delimiters
        {regex: /[-+\/*=<>!]+/, token: "operator"},
        {regex: /[\{\[\(]/, indent: true, token: "operator"}, 
        {regex: /[\}\]\)]/, dedent: true, token: "operator"},

        // F. Identifiers (Green) - Variables
        {regex: /[a-z$][\w$]*/, token: "variable"},
      ],
      meta: {
        lineComment: "~"
      }
    });
}

// --- DOM Element References ---
const lexicalBtn = document.querySelector('a[data-tab="lexical"]');
const syntaxBtn = document.querySelector('a[data-tab="syntax"]');
const semanticBtn = document.querySelector('a[data-tab="semantic"]');

const tokenTableBody = document.querySelector(".panel-right table tbody");

const themeToggle = document.querySelector(".switch input[type='checkbox']");
const body = document.body;

const fileBtn = document.getElementById("file-btn");
const saveBtn = document.getElementById("save-btn");
const fileInput = document.getElementById("file-input");

const fileTabsContainer = document.getElementById("file-tabs-container"); 

const logsTabBtn = document.querySelector('.footer-nav a[data-tab="logs"]');
const errorsTabBtn = document.querySelector('.footer-nav a[data-tab="errors"]');

const logsContent = document.getElementById("logs");
const errorsContent = document.getElementById("errors");


// --- Event Listeners ---

lexicalBtn.addEventListener("click", handleLexicalAnalysis);

logsTabBtn.addEventListener("click", () => switchTab("logs"));
errorsTabBtn.addEventListener("click", () => switchTab("errors"));

fileBtn.addEventListener("click", () => {
  if (fileInput) fileInput.click();
});

fileInput.addEventListener("change", handleFileSelection);

saveBtn.addEventListener("click", handleSave);


// --- Functions ---

/**
 * Initializes CodeMirror on the textarea.
 */
function initEditor() {
    const textArea = document.querySelector(".code-input");
    
    myEditor = CodeMirror.fromTextArea(textArea, {
        mode: "seastack",       // Use the custom mode defined at the top
        theme: "seastack",      // Use the CSS theme class
        lineNumbers: true,      // Built-in line numbers
        indentUnit: 4,
        tabSize: 4,
        lineWrapping: false,
        matchBrackets: true,    // Highlight matching brackets
        autoCloseBrackets: true, // Auto-close brackets (optional)
        placeholder: "Enter your code here..."
    });

    myEditor.on("change", () => {
        const file = openFiles.find(f => f.path === activeFilePath);
        if (file) {
            file.content = myEditor.getValue();
        }
    });
}

/**
 * Updates the file tabs in the UI based on the openFiles array.
 */
function renderTabs() {
    fileTabsContainer.innerHTML = ''; // Clear existing tabs

    openFiles.forEach(file => {
        const tab = document.createElement('div');
        tab.className = 'tab';
        if (file.path === activeFilePath) {
            tab.classList.add('active');
        }
        tab.dataset.filepath = file.path;

        const fileNameSpan = document.createElement('span');
        fileNameSpan.textContent = file.path;

        const closeBtn = document.createElement('button');
        closeBtn.textContent = '×';
        closeBtn.className = 'close-tab';
        
        // Click on tab name to switch
        fileNameSpan.addEventListener('click', () => {
            switchToFile(file.path);
        });

        // Double-click to rename
        fileNameSpan.addEventListener('dblclick', () => {
            handleRename(tab, fileNameSpan);
        });

        // Click on 'x' to close
        closeBtn.addEventListener('click', (e) => {
            e.stopPropagation(); // Prevent switchToFile from firing
            closeFile(file.path);
        });

        tab.appendChild(fileNameSpan);
        tab.appendChild(closeBtn);
        fileTabsContainer.appendChild(tab);
    });

    // If no files are open, create a new one
    if (openFiles.length === 0) {
        activeFilePath = `new_file_${newFileCounter++}.sea`;
        openFiles.push({ path: activeFilePath, content: '' });
        renderTabs(); // Re-render
        // Ensure editor is updated for the new file
        if(myEditor) myEditor.setValue(""); 
    }
    
    // Ensure the active tab is visible
    const activeTabEl = document.querySelector(`.tab[data-filepath="${activeFilePath}"]`);
    if (activeTabEl) {
        activeTabEl.scrollIntoView({ behavior: 'smooth', block: 'nearest', inline: 'nearest' });
    }
}

/**
 * Handles the logic for renaming a tab.
 */
function handleRename(tab, fileNameSpan) {
    fileNameSpan.classList.add('hidden');
    const oldPath = fileNameSpan.textContent;
    
    const renameInput = document.createElement('input');
    renameInput.type = 'text';
    renameInput.className = 'rename-input';
    renameInput.value = oldPath;
    
    tab.insertBefore(renameInput, fileNameSpan.nextSibling);
    renameInput.focus();
    renameInput.select();

    const commitChange = () => {
        const newPathRaw = renameInput.value.trim();
        
        if (newPathRaw === "") { revert(); return; }

        const newPath = newPathRaw.toLowerCase().endsWith('.sea') ? newPathRaw : `${newPathRaw}.sea`;
        
        if (newPath === oldPath) { revert(); return; }

        const alreadyExists = openFiles.some(f => f.path === newPath);
        if (alreadyExists) {
            handleError(`A file named ${newPath} is already open.`);
            renameInput.focus();
            return;
        }

        const file = openFiles.find(f => f.path === oldPath);
        if (file) {
            file.path = newPath;
        }

        if (activeFilePath === oldPath) {
            activeFilePath = newPath;
        }

        fileNameSpan.textContent = newPath;
        tab.dataset.filepath = newPath;
        revert();
        log(`Renamed ${oldPath} to ${newPath}`);
    };

    const revert = () => {
        if (document.body.contains(renameInput)) {
            tab.removeChild(renameInput);
        }
        fileNameSpan.classList.remove('hidden');
    };

    renameInput.addEventListener('blur', commitChange);
    renameInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            e.preventDefault();
            commitChange();
        } else if (e.key === 'Escape') {
            e.preventDefault();
            revert();
        }
    });
}


/**
 * Switches the editor view to the specified file.
 */
function switchToFile(filePath) {
    const file = openFiles.find(f => f.path === filePath);
    if (file) {
        activeFilePath = filePath;
        
        // UPDATE: Set content into CodeMirror
        if (myEditor) {
            myEditor.setValue(file.content);
            // Reset history so you can't "undo" into the previous file's content
            myEditor.clearHistory(); 
        }
        
        clearResults();
        renderTabs();
        log(`Switched to ${filePath}`);
    }
}

/**
 * Closes a file tab.
 */
function closeFile(filePath) {
    const fileIndex = openFiles.findIndex(f => f.path === filePath);
    if (fileIndex === -1) return;

    openFiles.splice(fileIndex, 1);

    if (activeFilePath === filePath) {
        if (openFiles.length > 0) {
            const newIndex = Math.max(0, fileIndex - 1);
            switchToFile(openFiles[newIndex].path);
        } else {
            activeFilePath = `new_file_${newFileCounter++}.sea`;
            openFiles.push({ path: activeFilePath, content: '' });
            switchToFile(activeFilePath);
        }
    } else {
      renderTabs();
    }
}

/**
 * Handle file input selection.
 */
function handleFileSelection(event) {
  const files = event.target.files;
  if (!files || files.length === 0) return;

  const file = files[0];
  if (!file.name.toLowerCase().endsWith('.sea')) {
    handleError('Invalid file type. Please select a .sea file.');
    fileInput.value = '';
    return;
  }

  const existingFile = openFiles.find(f => f.path === file.name);
  if (existingFile) {
      switchToFile(file.name);
      fileInput.value = '';
      return;
  }

  const reader = new FileReader();
  reader.onload = () => {
    const content = reader.result;
    const newFile = { path: file.name, content: content };
    openFiles.push(newFile);
    switchToFile(newFile.path);
    log(`Loaded file: ${file.name}`);
  };
  reader.onerror = () => {
    handleError('Failed to read file.');
  };

  reader.readAsText(file);
  fileInput.value = '';
}

/**
 * Prompt the user to save the *active* file.
 */
async function handleSave() {
  const fileToSave = openFiles.find(f => f.path === activeFilePath);
  if (!fileToSave) {
      handleError("No active file to save.");
      return;
  }
  
  // Logic: fileToSave.content is already updated via the 'change' listener
  const content = fileToSave.content; 
  let suggested = fileToSave.path;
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
      const handle = await window.showSaveFilePicker(opts);
      
      let newName = handle.name;
      if (!newName.toLowerCase().endsWith('.sea')) {
           newName += '.sea';
      }

      const writable = await handle.createWritable();
      await writable.write(content);
      await writable.close();
      
      fileToSave.path = newName;
      activeFilePath = newName;
      renderTabs();

      log(`Saved file: ${newName}`);

    } catch (err) {
      if (err && err.name === 'AbortError') {
        log('Save cancelled.');
      } else {
        handleError('Save failed: ' + (err && err.message ? err.message : String(err)));
      }
    }
  } else {
    // Fallback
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
 * Gets code from the *CodeMirror Editor*, calls Python, and displays the results.
 */
async function handleLexicalAnalysis() {
  if (!myEditor) {
      handleError("Editor not initialized.");
      return;
  }

  // UPDATE: Get value from CodeMirror instance
  const code = myEditor.getValue(); 

  clearResults();
  log(`Starting lexical analysis for ${activeFilePath}...`);

  try {
    // UPDATE: Called 'get_tokens_from_code' based on your ide_interface.py file
    const result = await eel.get_tokens_from_code(code)();

    if (result.log) {
        log(result.log);
    }

    if (result.tokens && result.tokens.length > 0) {
      populateTokenTable(result.tokens);
    } else {
      if (result.success) {
        log("No tokens found. The code may be empty or only contain whitespace.");
      }
    }

    if (!result.success) {
      if (result.error) {
        handleError(result.error);
      } else {
        handleError("An unknown error occurred during lexical analysis.");
      }
    } else {
      logSuccess("No errors found");
    }

  } catch (error) {
    console.error("Error during Eel call:", error);
    handleError(`JavaScript Error: ${error.message}. Check the Python terminal for more details.`);
  }
}

/**
 * Populates the token table with data from the lexer.
 */
function populateTokenTable(tokens) {
  tokenTableBody.innerHTML = ""; 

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
      lexemeCell.textContent = token.lexeme;
      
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

function log(message) {
  logsContent.textContent += `[${new Date().toLocaleTimeString()}] ${message}\n`;
  logsContent.scrollTop = logsContent.scrollHeight; 
}

function logSuccess(message) {
  const timestampSpan = document.createElement('span');
  timestampSpan.textContent = `[${new Date().toLocaleTimeString()}] `;
  
  const messageSpan = document.createElement('span');
  messageSpan.textContent = message + '\n';
  messageSpan.style.color = '#28a745'; 
  messageSpan.style.fontWeight = 'bold';
  
  errorsContent.appendChild(timestampSpan);
  errorsContent.appendChild(messageSpan);
  switchTab("errors");
  errorsContent.scrollTop = errorsContent.scrollHeight; 
}

function handleError(error) {
  errorsContent.textContent += `[${new Date().toLocaleTimeString()}] ${error}\n`;
  switchTab("errors");
  errorsContent.scrollTop = errorsContent.scrollHeight; 
}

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

// --- Initial Setup ---
document.addEventListener('DOMContentLoaded', () => {
    initializeDarkMode();
    
    // 1. Initialize CodeMirror first
    initEditor();
    
    // 2. Then load the file data
    switchToFile(activeFilePath); 
    
    log("SeaStack UI Initialized. Ready for analysis.");
});