import React from 'react';

interface ModeToggleProps {
  mode: 'form' | 'chat';
  onChange: (mode: 'form' | 'chat') => void;
}

export const ModeToggle: React.FC<ModeToggleProps> = ({ mode, onChange }) => {
  return (
    <div className="flex gap-2 mb-6">
      <button
        onClick={() => onChange('form')}
        className={`px-4 py-2 rounded-lg font-medium transition-colors ${
          mode === 'form'
            ? 'bg-blue-600 text-white'
            : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
        }`}
      >
        📝 Structured Form
      </button>
      <button
        onClick={() => onChange('chat')}
        className={`px-4 py-2 rounded-lg font-medium transition-colors ${
          mode === 'chat'
            ? 'bg-blue-600 text-white'
            : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
        }`}
      >
        💬 Chat Mode
      </button>
    </div>
  );
};
