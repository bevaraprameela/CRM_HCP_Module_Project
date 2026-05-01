import React, { useEffect, useState } from 'react';
import toast from 'react-hot-toast';
import { interactionAPI } from '../api/client';
import { Interaction } from '../store/interactionsSlice';

export const Dashboard: React.FC = () => {
  const [stats, setStats] = useState({
    totalInteractions: 0,
    recentInteractions: [] as Interaction[],
    sentimentBreakdown: { positive: 0, neutral: 0, negative: 0 },
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      const [listRes, positiveRes, neutralRes, negativeRes] = await Promise.all([
        interactionAPI.listInteractions(0, 50),
        interactionAPI.getBysentiment('positive', 0, 100),
        interactionAPI.getBysentiment('neutral', 0, 100),
        interactionAPI.getBysentiment('negative', 0, 100),
      ]);

      setStats({
        totalInteractions: listRes.data.length,
        recentInteractions: listRes.data.slice(0, 5),
        sentimentBreakdown: {
          positive: positiveRes.data.length,
          neutral: neutralRes.data.length,
          negative: negativeRes.data.length,
        },
      });
    } catch (error) {
      toast.error('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold text-gray-900">📊 Dashboard</h1>
          <p className="text-gray-600">Overview of HCP interactions</p>
        </div>
      </header>

      {/* Content */}
      <main className="max-w-7xl mx-auto px-4 py-8">
        {/* Stats Cards */}
        <div className="grid grid-cols-4 gap-4 mb-8">
          <div className="card p-6">
            <p className="text-gray-600 text-sm uppercase font-semibold">Total Interactions</p>
            <p className="text-4xl font-bold text-blue-600 mt-2">{stats.totalInteractions}</p>
          </div>
          <div className="card p-6">
            <p className="text-gray-600 text-sm uppercase font-semibold">Positive</p>
            <p className="text-4xl font-bold text-green-600 mt-2">{stats.sentimentBreakdown.positive}</p>
          </div>
          <div className="card p-6">
            <p className="text-gray-600 text-sm uppercase font-semibold">Neutral</p>
            <p className="text-4xl font-bold text-gray-600 mt-2">{stats.sentimentBreakdown.neutral}</p>
          </div>
          <div className="card p-6">
            <p className="text-gray-600 text-sm uppercase font-semibold">Negative</p>
            <p className="text-4xl font-bold text-red-600 mt-2">{stats.sentimentBreakdown.negative}</p>
          </div>
        </div>

        {/* Recent Interactions */}
        <div className="card p-6">
          <h2 className="text-xl font-bold mb-4">Recent Interactions</h2>
          <div className="space-y-4">
            {stats.recentInteractions.map((interaction) => (
              <div key={interaction.id} className="border-b pb-4 last:border-b-0">
                <div className="flex justify-between items-start">
                  <div>
                    <h3 className="font-semibold text-lg">{interaction.hcp_name}</h3>
                    <p className="text-sm text-gray-600">{interaction.notes.substring(0, 100)}...</p>
                  </div>
                  <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                    interaction.sentiment === 'positive' ? 'sentiment-positive' :
                    interaction.sentiment === 'negative' ? 'sentiment-negative' :
                    'sentiment-neutral'
                  }`}>
                    {interaction.sentiment || 'unknown'}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </main>
    </div>
  );
};
