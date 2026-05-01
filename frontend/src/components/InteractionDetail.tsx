import React from 'react';
import { Interaction } from '../store/interactionsSlice';

interface InteractionDetailProps {
  interaction: Interaction;
  onClose: () => void;
  onEdit?: () => void;
}

const getSentimentColor = (sentiment?: string) => {
  switch (sentiment) {
    case 'positive':
      return 'bg-green-100 text-green-800';
    case 'negative':
      return 'bg-red-100 text-red-800';
    default:
      return 'bg-gray-100 text-gray-800';
  }
};

export const InteractionDetail: React.FC<InteractionDetailProps> = ({
  interaction,
  onClose,
  onEdit,
}) => {
  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
      <div className="card max-w-2xl w-full max-h-96 overflow-y-auto">
        <div className="p-6">
          {/* Header */}
          <div className="flex justify-between items-start mb-6">
            <div>
              <h2 className="text-2xl font-bold">{interaction.hcp_name}</h2>
              <p className="text-gray-600">{interaction.specialty || 'N/A'}</p>
            </div>
            <button
              onClick={onClose}
              className="text-gray-500 hover:text-gray-700 text-2xl"
            >
              ✕
            </button>
          </div>

          {/* Details Grid */}
          <div className="grid grid-cols-2 gap-4 mb-6">
            <div>
              <p className="text-xs text-gray-600 uppercase font-semibold">Type</p>
              <p className="text-lg font-medium">{interaction.interaction_type}</p>
            </div>
            <div>
              <p className="text-xs text-gray-600 uppercase font-semibold">Sentiment</p>
              {interaction.sentiment && (
                <span className={`inline-block px-3 py-1 rounded-full text-sm font-medium ${getSentimentColor(interaction.sentiment)}`}>
                  {interaction.sentiment}
                </span>
              )}
            </div>
            <div>
              <p className="text-xs text-gray-600 uppercase font-semibold">Hospital/Clinic</p>
              <p className="text-lg font-medium">{interaction.hospital_clinic || 'N/A'}</p>
            </div>
            <div>
              <p className="text-xs text-gray-600 uppercase font-semibold">Date</p>
              <p className="text-lg font-medium">
                {interaction.created_at
                  ? new Date(interaction.created_at).toLocaleDateString()
                  : 'N/A'}
              </p>
            </div>
          </div>

          {/* Notes */}
          <div className="mb-6">
            <p className="text-xs text-gray-600 uppercase font-semibold mb-2">Notes</p>
            <p className="text-gray-700 bg-gray-50 p-3 rounded line-clamp-4">{interaction.notes}</p>
          </div>

          {/* Summary */}
          {interaction.summary && (
            <div className="mb-6">
              <p className="text-xs text-gray-600 uppercase font-semibold mb-2">AI Summary</p>
              <p className="text-gray-700 bg-blue-50 p-3 rounded">{interaction.summary}</p>
            </div>
          )}

          {/* Follow-up */}
          {interaction.follow_up && (
            <div className="mb-6">
              <p className="text-xs text-gray-600 uppercase font-semibold mb-2">Follow-up</p>
              <p className="text-gray-700 bg-yellow-50 p-3 rounded">{interaction.follow_up}</p>
            </div>
          )}

          {/* Actions */}
          <div className="flex gap-2">
            {onEdit && (
              <button onClick={onEdit} className="btn-primary flex-1">
                Edit
              </button>
            )}
            <button onClick={onClose} className="btn-secondary flex-1">
              Close
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
