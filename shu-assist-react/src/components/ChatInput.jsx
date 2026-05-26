import React, { useState } from 'react';
import './ChatInput.css';

const ChatInput = ({ onSendMessage, isLoading }) => {
  const [input, setInput] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (input.trim() && !isLoading) {
      onSendMessage(input);
      setInput('');
    }
  };

  return (
    <form className="chat-input-form" onSubmit={handleSubmit}>
      <div className="input-container">
        <input
          type="text"
          className="chat-input"
          placeholder="Type your question here..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={isLoading}
        />
        <button 
          type="submit" 
          className={`send-button ${isLoading ? 'disabled' : ''}`}
          disabled={isLoading}
        >
          {isLoading ? '⏳' : '📤'}
        </button>
      </div>
      <div className="input-suggestions">
        <button type="button" onClick={() => onSendMessage("What are CS admission requirements?")}>
          Admissions
        </button>
        <button type="button" onClick={() => onSendMessage("How much is the semester fee?")}>
          Fee
        </button>
        <button type="button" onClick={() => onSendMessage("Who teaches AI?")}>
          Faculty
        </button>
        <button type="button" onClick={() => onSendMessage("Attendance policy?")}>
          Policy
        </button>
      </div>
    </form>
  );
};

export default ChatInput;