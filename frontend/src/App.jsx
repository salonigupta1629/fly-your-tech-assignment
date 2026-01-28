import React from 'react';
import ChatInterface from './components/ChatInterface';
import './App.css';

function App() {
  return (
    <div className="app-container">
      <h1>Fly Your Tech - AI Chatbot</h1>
      <p>Ask about our services, pricing, or check leads</p>
      <ChatInterface />
    </div>
  );
}

export default App;
