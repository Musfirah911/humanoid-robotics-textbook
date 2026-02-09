
import React from 'react';
import BrowserOnly from '@docusaurus/BrowserOnly';
import ChatKitPanel from './ChatkitPanel';

/**
 * This is the public-facing component.
 * It uses Docusaurus's <BrowserOnly> component to ensure that the
 * ChatKit component, which relies on browser APIs, is only rendered
 * on the client.
 *
 * How it works:
 * 1. SSR Pass: During Server-Side Rendering (executed by Node.js), the
 *    <BrowserOnly> component renders its `fallback` prop. The children
 *    function containing the `require()` call is never executed. This
 *    prevents "window is not defined" errors during the build process.
 * 2. Client-Side Pass: After the static HTML is loaded in the browser,
 *    React hydrates the page. The <BrowserOnly> component then executes
 *    its children function. The `require('./ChatKit').default` statement
 *    is dynamically evaluated, loading the ChatKit component and rendering it.
 *
 * This pattern is the Docusaurus equivalent of Next.js's `use client`
 * directive or dynamic imports with `ssr: false`.
 */
const ChatbotBrowserOnly: React.FC = () => {
  return (
    <BrowserOnly fallback={<div style={{ padding: '1em', border: '1px dashed #ccc' }}>Loading ChatKit component...</div>}>
      {() => {
        const ChatKit = require('./ChatKit').default;
        return <ChatKit />;
      }}
    </BrowserOnly>
  );
};

export default ChatbotBrowserOnly;
