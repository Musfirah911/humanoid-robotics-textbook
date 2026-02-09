
import React, { useEffect, useState } from 'react';

const ChatKit: React.FC = () => {
  const [browserInfo, setBrowserInfo] = useState('');

  useEffect(() => {
    // Safely access browser-specific APIs like 'window' and 'document'
    const userAgent = window.navigator.userAgent;
    const host = window.location.host;
    setBrowserInfo(`You are running on: ${userAgent} on host: ${host}`);
  }, []);

  return (
    <div style={{ border: '1px solid #ccc', padding: '1em', borderRadius: '8px', backgroundColor: '#f9f9f9' }}>
      <h3 style={{ borderBottom: '1px solid #eee', paddingBottom: '0.5em' }}>ChatKit Component (Browser-Only)</h3>
      <p>This component demonstrates safe access to browser APIs. It is rendered exclusively on the client, avoiding SSR errors.</p>
      <p>
        <strong>Detected Browser Info:</strong>
        <br />
        <code>{browserInfo}</code>
      </p>
      <div style={{ marginTop: '1em' }}>
        <input
          type="text"
          placeholder="Type your message..."
          style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #ddd' }}
        />
        <button style={{ marginTop: '0.5em', padding: '8px 12px', borderRadius: '4px', border: 'none', backgroundColor: '#3578e5', color: 'white' }}>
          Send
        </button>
      </div>
    </div>
  );
};

export default ChatKit;
