---
id: 001
title: Transform Docusaurus Site to Textbook Layout
stage: green
date: 2025-12-18
surface: agent
model: gemini-1.5-flash
feature: none
branch: main
user: user
command: Transform this site from the default tutorial/blog layout into a textbook-style website titled "Physical AI & Humanoid Robotics".
labels: ["docusaurus", "branding", "homepage", "navigation"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - docu-saurus/docusaurus.config.ts
  - docu-saurus/docs/preface.md
  - docu-saurus/sidebars.ts
  - docu-saurus/src/pages/index.module.css
  - docu-saurus/src/pages/index.tsx
  - docu-saurus/docs/module-4-vision-language-action/5-capstone-autonomous-humanoid.md
tests:
  - npm run build (successful)
---

## Prompt

Transform this site from the default tutorial/blog layout into a textbook-style website titled "Physical AI & Humanoid Robotics".

Tasks to execute:

1. Update global site branding:
   - Set site title to "Physical AI & Humanoid Robotics".
   - Set tagline to reflect teaching Physical AI, Vision-Language-Action, and Humanoid Robotics.
   - Ensure navbar and footer reflect a book, not a tutorial platform.

2. Homepage transformation:
   - Replace the default homepage content with a textbook-style landing page.
   - Include:
     - Book title as the main heading.
     - A concise academic description of the book’s purpose.
     - Intended audience (students, researchers, engineers).
     - A clear “Start Reading” call-to-action linking to the first chapter.
   - Remove marketing-style placeholders.

3. Sidebar and navigation restructuring:
   - Rename any default "Tutorials" or similar labels to "Physical AI & Humanoid Robotics".
   - Ensure all modules and chapters appear under the book title.
   - Preserve existing chapter order and content.

4. Blog handling:
   - Disable the blog entirely OR rename it to an academic section such as "Research Notes".
   - Ensure no default blog content remains visible.

5. About page replacement:
   - Remove or hide the default About page.
   - Create a new book-appropriate page titled "Preface" or "About This Book".
   - Explain:
     - Motivation behind the book.
     - Scope of Physical AI & Humanoid Robotics.
     - How readers should approach the material.

6. Docusaurus compliance:
   - Do not delete existing module content.
   - Ensure all changes are compatible with Docusaurus conventions.
   - Validate that the site builds and renders correctly after changes.

Final outcome:
The website should read and navigate like a technical textbook, not a tutorial or blog site, with consistent academic branding throughout.

## Response snapshot

The Docusaurus site has been successfully transformed into a textbook-style website titled "Physical AI & Humanoid Robotics". Global branding, homepage content, navigation, and specific pages have been updated to reflect an academic format. The site builds successfully with no critical errors.

## Outcome

- ✅ Impact: The Docusaurus site has been transformed into a textbook-style website with academic branding and content.
- 🧪 Tests: The site successfully builds after all changes.
- 📁 Files: Modified docusaurus config, homepage, sidebar, and added a preface page. Fixed a front matter error.
- 🔁 Next prompts: User can now review the changes locally by running `npm run serve` in the `docu-saurus` directory.
- 🧠 Reflection: The YAML front matter error highlights the importance of precise syntax in markdown files, especially when using special characters in titles, and the value of iterative testing (build command) during development.

## Evaluation notes (flywheel)

- Failure modes observed: Initial build failure due to YAML front matter parsing error in a markdown file, resolved by quoting the title.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
