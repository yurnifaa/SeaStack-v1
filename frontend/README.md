### Overview
This module manages the user interface and user experience (UI/UX) of the SeaStack compiler. It provides the visual environment for code editing, compilation control, and displaying the output (Lexeme tables and logs). The frontend is built using HTML, CSS, and JavaScript, integrated with the backend via Eel.

## Core Components
# 1. Structure & Layout (main.html)
The HTML serves as the skeleton of the application, organizing the workspace into distinct panels for coding and output.
- Core Skeleton: Implements the foundational layout for the IDE, separating the editor, terminal, and symbol tables.
- Branding:
    - Integrated the SeaStack logo adjacent to the main header.
    - Added a custom application icon for the taskbar/window launch.
    - Layout Optimization: Fixed and standardized the proportions of the Lexeme Table to ensure consistent alignment and readability regardless of data size.

# 2. Styling & Design System (style.css)
Handles the visual aesthetics, implementing a consistent design language derived from Figma prototypes.
- Theming Engine: Full implementation of the design system with support for both Light and Dark modes.
- Visual Feedback:
    - Error Highlighting: Specific CSS rules (preferable Red) to highlight Lexical Errors in the Compiler Logs for immediate visibility.
    - TODO: Syntax Highlighting: Implemented distinct color coding for identifiers, data types, and comments to improve code readability and structure.

# 3. UI Logic & Interaction (app.js / General)
Manages the dynamic behavior of the interface and user interactions.
- Theme Toggling: Functional toggle switch allowing users to instantly switch the compiler environment between Light and Dark modes.
- Project Management: Fixed and finalized the "Rename" feature in the header, allowing users to update their project or file names dynamically.
- Editor Enhancements: Logic to support the syntax highlighting rendering within the code block area.