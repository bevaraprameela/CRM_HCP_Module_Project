import React, { useState, useRef, useEffect } from 'react';
import { Message } from '../store/chatSlice';

interface ChatInterfaceProps {
  messages: Message[];
  onSendMessage: (message: string) => void;
  loading?: boolean;
  extractedData?: Record<string, any>;
  onConfirm?: () => void;
}

export const ChatInterface: React.FC<ChatInterfaceProps> = ({
  messages,
  onSendMessage,
  loading = false,
  extractedData,
  onConfirm,
}) => {
  const [input, setInput] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = () => {
    if (input.trim()) {
      onSendMessage(input);
      setInput('');
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="card flex flex-col h-[600px]">
      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4 bg-gray-50">
        {messages.length === 0 ? (
          <div className="h-full flex items-center justify-center text-gray-400">
            <div className="text-center">
              <p className="text-lg mb-2">💬 Start typing to log an interaction</p>
              <p className="text-sm">The AI will extract key information automatically</p>
            </div>
          </div>
        ) : (
          messages.map((msg) => (
            <div key={msg.id} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div
                className={`max-w-xs px-4 py-2 rounded-lg ${
                  msg.role === 'user'
                    ? 'bg-blue-600 text-white rounded-br-none'
                    : 'bg-gray-200 text-gray-800 rounded-bl-none'
                }`}
              >
                <p className="text-sm">{msg.content}</p>
              </div>
            </div>
          ))
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Extracted Data Preview */}
      {extractedData && Object.keys(extractedData).length > 0 && (
        <div className="border-t p-4 bg-blue-50">
          <p className="text-sm font-semibold mb-2">📊 Extracted Data</p>
          <div className="grid grid-cols-2 gap-2 text-xs">
            {Object.entries(extractedData).map(([key, value]) => (
              <div key={key}>
                <span className="font-medium text-gray-700">{key}:</span>
                <p className="text-gray-600">{String(value)}</p>
              </div>
            ))}
          </div>
          {onConfirm && (
            <button onClick={onConfirm} className="btn-primary mt-3 w-full text-sm">
              ✓ Confirm & Save
            </button>
          )}
        </div>
      )}

      {/* Input */}
      <div className="border-t p-4 bg-white">
        <div className="flex gap-2">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Type your interaction notes..."
            rows={2}
            className="flex-1 input-field resize-none"
          />
          <button
            onClick={handleSend}
            disabled={loading || !input.trim()}
            className="btn-primary h-fit"
          >
            {loading ? '⏳' : '➤'}
          </button>
        </div>
      </div>
    </div>
  );
};
