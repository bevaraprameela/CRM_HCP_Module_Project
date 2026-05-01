import React from 'react';
import { Interaction } from '../store/interactionsSlice';

interface InteractionListProps {
  interactions: Interaction[];
  onSelect: (interaction: Interaction) => void;
  onDelete: (id: number) => void;
  loading?: boolean;
}

const getSentimentColor = (sentiment?: string) => {
  switch (sentiment) {
    case 'positive':
      return 'sentiment-positive';
    case 'negative':
      return 'sentiment-negative';
    default:
      return 'sentiment-neutral';
  }
};

export const InteractionList: React.FC<InteractionListProps> = ({
  interactions,
  onSelect,
  onDelete,
  loading = false,
}) => {
  return (
    <div className="card p-6">
      <h2 className="text-xl font-bold mb-4">Recent Interactions</h2>
      
      <div className="overflow-x-auto">
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b">
              <th className="text-left py-2 px-2 font-semibold">HCP Name</th>
              <th className="text-left py-2 px-2 font-semibold">Type</th>
              <th className="text-left py-2 px-2 font-semibold">Sentiment</th>
              <th className="text-left py-2 px-2 font-semibold">Date</th>
              <th className="text-left py-2 px-2 font-semibold">Actions</th>
            </tr>
          </thead>
          <tbody>
            {interactions.length === 0 ? (
              <tr>
                <td colSpan={5} className="text-center py-8 text-gray-400">
                  No interactions yet
                </td>
              </tr>
            ) : (
              interactions.map((interaction) => (
                <tr key={interaction.id} className="border-b hover:bg-gray-50 cursor-pointer">
                  <td className="py-3 px-2">{interaction.hcp_name}</td>
                  <td className="py-3 px-2">
                    <span className="text-xs bg-blue-100 text-blue-800 px-2 py-1 rounded">
                      {interaction.interaction_type}
                    </span>
                  </td>
                  <td className="py-3 px-2">
                    {interaction.sentiment && (
                      <span className={getSentimentColor(interaction.sentiment)}>
                        {interaction.sentiment}
                      </span>
                    )}
                  </td>
                  <td className="py-3 px-2 text-gray-600">
                    {interaction.created_at
                      ? new Date(interaction.created_at).toLocaleDateString()
                      : '-'}
                  </td>
                  <td className="py-3 px-2 flex gap-2">
                    <button
                      onClick={() => onSelect(interaction)}
                      className="text-blue-600 hover:underline text-xs"
                    >
                      View
                    </button>
                    <button
                      onClick={() => onDelete(interaction.id)}
                      disabled={loading}
                      className="text-red-600 hover:underline text-xs"
                    >
                      Delete
                    </button>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
};
