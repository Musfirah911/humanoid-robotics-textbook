import React, { useState, useEffect } from 'react';
import './styles.css';

const Chatbot = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');

  const welcomeMessage = {
    sender: 'bot',
    text: 'Ask any question about Physical AI & Humanoid Robotics. Answers come directly from this book.',
  };

  useEffect(() => {
    if (isOpen && messages.length === 0) {
      setMessages([welcomeMessage]);
    }
  }, [isOpen]);

  const togglePanel = () => {
    setIsOpen(!isOpen);
  };

  const handleSendMessage = async () => {
    if (input.trim()) {
      const userMessage = { sender: 'user', text: input.trim() };
      setMessages((prevMessages) => [...prevMessages, userMessage]);
      setInput('');

      try {
        const response = await fetch('http://localhost:8000/chat', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ question: userMessage.text }),
        });

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        const botResponse = { sender: 'bot', text: data.response || 'Error: No response from bot.' };
        setMessages((prevMessages) => [...prevMessages, botResponse]);
      } catch (error) {
        console.error('Error sending message to backend:', error);
        const errorMessage = { sender: 'bot', text: 'Error: Could not connect to the backend.' };
        setMessages((prevMessages) => [...prevMessages, errorMessage]);
      }
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleSendMessage();
    }
  };

  return (
    <>
      <div className="chatbotButton" onClick={togglePanel}>
        🤖
      </div>
      <div className={`chatbotPanel ${!isOpen ? 'hidden' : ''}`}>
        <div className="chatMessages">
          {messages.map((msg, index) => (
            <div key={index} className={`chatBubble ${msg.sender}`}>
              {msg.text}
            </div>
          ))}
        </div>
        <div className="chatInputContainer">
          <input
            type="text"
            className="chatInput"
            placeholder="Ask me anything..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={handleKeyPress}
          />
          <button className="sendButton" onClick={handleSendMessage}>
            Send
          </button>
        </div>
      </div>
    </>
  );
};

export default Chatbot;
