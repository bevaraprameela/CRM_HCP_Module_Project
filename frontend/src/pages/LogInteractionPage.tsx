import React, { useState, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import toast from 'react-hot-toast';
import { ModeToggle, LogForm, ChatInterface, InteractionList, InteractionDetail } from '../components';
import { interactionAPI } from '../api/client';
import { setInteractions, addInteraction, removeInteraction, setCurrentInteraction } from '../store/interactionsSlice';
import { addMessage, clearMessages } from '../store/chatSlice';
import type { RootState, AppDispatch } from '../store';
import type { Interaction } from '../store/interactionsSlice';

export const LogInteractionPage: React.FC = () => {
  const dispatch = useDispatch<AppDispatch>();
  const { interactions, currentInteraction, loading } = useSelector((state: RootState) => state.interactions);
  const { messages, mode } = useSelector((state: RootState) => state.chat);
  
  const [extractedData, setExtractedData] = useState<Record<string, any>>({});
  const [selectedDetail, setSelectedDetail] = useState<Interaction | null>(null);

  // Load interactions on mount
  useEffect(() => {
    loadInteractions();
  }, []);

  const loadInteractions = async () => {
    try {
      const response = await interactionAPI.listInteractions(0, 20);
      dispatch(setInteractions(response.data));
    } catch (error: any) {
      toast.error('Failed to load interactions');
    }
  };

  const handleFormSubmit = async (data: Partial<Interaction>) => {
    try {
      dispatch({ type: 'interactions/setLoading', payload: true });
      const response = await interactionAPI.logInteraction(data);
      dispatch(addInteraction(response.data));
      toast.success('Interaction logged successfully!');
      await loadInteractions();
    } catch (error: any) {
      toast.error(error.response?.data?.detail || 'Failed to log interaction');
    } finally {
      dispatch({ type: 'interactions/setLoading', payload: false });
    }
  };

  const handleChatMessage = async (message: string) => {
    try {
      // Add user message
      dispatch(addMessage({
        id: Date.now().toString(),
        role: 'user',
        content: message,
        timestamp: Date.now(),
      }));

      // Call chat API
      const response = await interactionAPI.chat(message);
      
      // Set extracted data
      setExtractedData(response.data.extracted_data);

      // Add assistant response
      dispatch(addMessage({
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: `Interaction extracted and saved! (ID: ${response.data.interaction_id})`,
        timestamp: Date.now(),
        extractedData: response.data.extracted_data,
      }));

      toast.success('Interaction logged!');
      await loadInteractions();
    } catch (error: any) {
      toast.error(error.response?.data?.detail || 'Failed to process interaction');
    }
  };

  const handleModeChange = (newMode: 'form' | 'chat') => {
    dispatch({ type: 'chat/setMode', payload: newMode });
    dispatch(clearMessages());
    setExtractedData({});
  };

  const handleDeleteInteraction = async (id: number) => {
    if (!confirm('Are you sure you want to delete this interaction?')) return;

    try {
      await interactionAPI.deleteInteraction(id);
      dispatch(removeInteraction(id));
      toast.success('Interaction deleted');
    } catch (error: any) {
      toast.error('Failed to delete interaction');
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Header */}
      <header className="bg-white shadow-sm sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <h1 className="text-3xl font-bold text-gray-900">🏥 Log HCP Interaction</h1>
          <p className="text-gray-600">AI-powered healthcare professional interaction logging</p>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-8">
        <div className="grid grid-cols-3 gap-6">
          {/* Left Column - Form/Chat */}
          <div className="col-span-2">
            <ModeToggle mode={mode} onChange={handleModeChange} />
            
            {mode === 'form' ? (
              <LogForm onSubmit={handleFormSubmit} loading={loading} />
            ) : (
              <ChatInterface
                messages={messages}
                onSendMessage={handleChatMessage}
                loading={loading}
                extractedData={extractedData}
              />
            )}
          </div>

          {/* Right Column - List */}
          <div className="col-span-1">
            <InteractionList
              interactions={interactions.slice(0, 5)}
              onSelect={setSelectedDetail}
              onDelete={handleDeleteInteraction}
              loading={loading}
            />
          </div>
        </div>

        {/* Full Width List */}
        <div className="mt-8">
          <InteractionList
            interactions={interactions}
            onSelect={setSelectedDetail}
            onDelete={handleDeleteInteraction}
            loading={loading}
          />
        </div>
      </main>

      {/* Detail Modal */}
      {selectedDetail && (
        <InteractionDetail
          interaction={selectedDetail}
          onClose={() => setSelectedDetail(null)}
        />
      )}
    </div>
  );
};
