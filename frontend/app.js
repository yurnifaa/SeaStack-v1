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

// This is the new container for our file tabs
const fileTabsContainer = document.getElementById("file-tabs-container"); 

const logsTabBtn = document.querySelector('.footer-nav a[data-tab="logs"]');
const errorsTabBtn = document.querySelector('.footer-nav a[data-tab="errors"]');

const logsContent = document.getElementById("logs");
const errorsContent = document.getElementById("errors");


// --- Event Listeners ---
codeEditor.addEventListener('scroll', () => {
  lineNumbers.scrollTop = codeEditor.scrollTop;
});

codeEditor.addEventListener("input", () => {
    updateLineNumbers();
    // Update the content of the active file in our state
    const file = openFiles.find(f => f.path === activeFilePath);
    if (file) {
        file.content = codeEditor.value;
    }
});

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

        // *** NEW: Double-click to rename ***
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
    }
    
    // Ensure the active tab is visible
    const activeTabEl = document.querySelector(`.tab[data-filepath="${activeFilePath}"]`);
    if (activeTabEl) {
        activeTabEl.scrollIntoView({ behavior: 'smooth', block: 'nearest', inline: 'nearest' });
    }
}

/**
 * NEW: Handles the logic for renaming a tab.
 * @param {HTMLElement} tab - The tab element.
 * @param {HTMLElement} fileNameSpan - The span element containing the name.
 */
function handleRename(tab, fileNameSpan) {
    // Hide the span and create an input
    fileNameSpan.classList.add('hidden');
    const oldPath = fileNameSpan.textContent;
    
    const renameInput = document.createElement('input');
    renameInput.type = 'text';
    renameInput.className = 'rename-input';
    renameInput.value = oldPath;
    
    // Insert the input before the close button
    tab.insertBefore(renameInput, fileNameSpan.nextSibling);
    renameInput.focus();
    renameInput.select();

    // Create a function to commit the change
    const commitChange = () => {
        const newPathRaw = renameInput.value.trim();
        
        // --- Validation ---
        // 1. Check for empty string
        if (newPathRaw === "") {
            revert();
            return;
        }

        // 2. Ensure it ends with .sea
        const newPath = newPathRaw.toLowerCase().endsWith('.sea') ? newPathRaw : `${newPathRaw}.sea`;
        
        // 3. Check if it's the same as the old path
        if (newPath === oldPath) {
            revert();
            return;
        }

        // 4. Check if a file with that name already exists
        const alreadyExists = openFiles.some(f => f.path === newPath);
        if (alreadyExists) {
            handleError(`A file named ${newPath} is already open.`);
            renameInput.focus(); // Let the user try again
            return;
        }

        // --- All checks passed, apply the change ---
        
        // Update the file in the global state
        const file = openFiles.find(f => f.path === oldPath);
        if (file) {
            file.path = newPath;
        }

        // Update the active file path if it was the one renamed
        if (activeFilePath === oldPath) {
            activeFilePath = newPath;
        }

        // Update the UI
        fileNameSpan.textContent = newPath;
        tab.dataset.filepath = newPath;
        revert();
        log(`Renamed ${oldPath} to ${newPath}`);
    };

    // Create a function to revert (cancel)
    const revert = () => {
        if (document.body.contains(renameInput)) {
            tab.removeChild(renameInput);
        }
        fileNameSpan.classList.remove('hidden');
    };

    // Add event listeners to the input
    renameInput.addEventListener('blur', commitChange);
    renameInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            e.preventDefault(); // Stop form submission or line breaks
            commitChange();
        } else if (e.key === 'Escape') {
            e.preventDefault();
            revert();
        }
    });
}


/**
 * Switches the editor view to the specified file.
 * @param {string} filePath - The path of the file to switch to.
 */
function switchToFile(filePath) {
    const file = openFiles.find(f => f.path === filePath);
    if (file) {
        activeFilePath = filePath;
        codeEditor.value = file.content;
        updateLineNumbers();
        clearResults();
        renderTabs(); // Update active tab highlighting
        log(`Switched to ${filePath}`);
    }
}

/**
 * Closes a file tab.
 * @param {string} filePath - The path of the file to close.
 */
function closeFile(filePath) {
    const fileIndex = openFiles.findIndex(f => f.path === filePath);
    if (fileIndex === -1) return;

    // Remove the file
    openFiles.splice(fileIndex, 1);

    // If we closed the active file, switch to another one
    if (activeFilePath === filePath) {
        if (openFiles.length > 0) {
            // Switch to the previous tab, or the first one if it was the first
            const newIndex = Math.max(0, fileIndex - 1);
            switchToFile(openFiles[newIndex].path);
        } else {
            // No files left, create a new blank one
            activeFilePath = `new_file_${newFileCounter++}.sea`;
            openFiles.push({ path: activeFilePath, content: '' });
            switchToFile(activeFilePath);
        }
    } else {
      // Just re-render to remove the closed tab
      renderTabs();
    }
}

/**
 * Updates the line number gutter to match the text area.
 */
function updateLineNumbers() {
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
 * Handle file input selection.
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

  // Check if file is already open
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
    switchToFile(newFile.path); // This will also call renderTabs and updateLineNumbers
    log(`Loaded file: ${file.name}`);
  };
  reader.onerror = () => {
    handleError('Failed to read file.');
  };

  reader.readAsText(file);
  fileInput.value = ''; // Clear selection to allow re-opening same file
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
  
  const content = fileToSave.content; // Get content from our state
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
      
      // Update the file's path in our state and re-render tabs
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
 * Gets code from the *active tab*, calls Python, and displays the results.
 */
async function handleLexicalAnalysis() {
  const code = codeEditor.value; // This is already the content of the active file

  clearResults();
  log(`Starting lexical analysis for ${activeFilePath}...`);

  try {
    const result = await eel.run_lexical_analysis(code)();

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

/**
 * Adds a message to the compiler logs tab.
 * @param {string} message - The message to log.
 */
function log(message) {
  logsContent.textContent += `[${new Date().toLocaleTimeString()}] ${message}\n`;
  logsContent.scrollTop = logsContent.scrollHeight; // Scroll to bottom
}

/**
 * Adds a success message to the compiler errors tab with green color.
 * @param {string} message - The success message.
 */
function logSuccess(message) {
  const timestampSpan = document.createElement('span');
  timestampSpan.textContent = `[${new Date().toLocaleTimeString()}] `;
  
  const messageSpan = document.createElement('span');
  messageSpan.textContent = message + '\n';
  messageSpan.style.color = '#28a745'; // Green color
  messageSpan.style.fontWeight = 'bold';
  
  errorsContent.appendChild(timestampSpan);
  errorsContent.appendChild(messageSpan);
  switchTab("errors");
  errorsContent.scrollTop = errorsContent.scrollHeight; // Scroll to bottom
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
    switchToFile(activeFilePath); // Load the initial file into the editor
    log("SeaStack UI Initialized. Ready for analysis.");
});