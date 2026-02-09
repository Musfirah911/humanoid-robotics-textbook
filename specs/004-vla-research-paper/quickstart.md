# Quickstart Guide: Vision-Language-Action (VLA) Book Project

This quickstart guide provides an overview of how to get started with the VLA book content, particularly for those looking to contribute or set up a local development environment for the Docusaurus site.

## 1. Setting up the Docusaurus Environment

To preview or contribute to the VLA book, you'll need to set up the Docusaurus project locally.

### Prerequisites

*   Node.js (LTS version recommended)
*   npm or Yarn

### Steps

1.  **Clone the Repository**:
    ```bash
    git clone [repository-url]
    cd humanoid-robotics-textbook/docu-saurus
    ```

2.  **Install Dependencies**:
    ```bash
    npm install
    # or yarn install
    ```

3.  **Start Local Development Server**:
    ```bash
    npm start
    # or yarn start
    ```
    This will open a new browser window to `http://localhost:3000` with the live preview of the book. Any changes you make to the Markdown files will be reflected automatically.

## 2. Navigating the VLA Book Content

The VLA book content is organized within the `docu-saurus/docs/vla-book/` directory.

*   Each chapter is a Markdown file (`.md`).
*   The `_category_.json` file defines the sidebar label and position for the VLA book section.

## 3. Contributing to the Content

*   **Writing Chapters**: Create or edit Markdown files within `docu-saurus/docs/vla-book/`. Follow standard Markdown syntax.
*   **Citations**: Use APA style citations.
*   **Images/Assets**: Place images in `docu-saurus/static/img/` and reference them relatively in your Markdown files.

## 4. Building for Deployment

To build a static version of the site for deployment (e.g., to GitHub Pages):

```bash
cd docu-saurus
npm run build
# or yarn build
```
The generated static files will be located in the `build` directory.
