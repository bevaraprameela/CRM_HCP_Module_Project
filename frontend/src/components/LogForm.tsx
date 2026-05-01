import React, { useState } from 'react';
import { Interaction } from '../store/interactionsSlice';

interface LogFormProps {
  onSubmit: (data: Partial<Interaction>) => void;
  loading?: boolean;
}

export const LogForm: React.FC<LogFormProps> = ({ onSubmit, loading = false }) => {
  const [formData, setFormData] = useState({
    hcp_name: '',
    specialty: '',
    hospital_clinic: '',
    interaction_type: 'call',
    notes: '',
    follow_up_date: '',
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (formData.hcp_name.trim() && formData.notes.trim()) {
      onSubmit(formData);
      setFormData({
        hcp_name: '',
        specialty: '',
        hospital_clinic: '',
        interaction_type: 'call',
        notes: '',
        follow_up_date: '',
      });
    }
  };

  return (
    <form onSubmit={handleSubmit} className="card p-6 space-y-4">
      <div className="grid grid-cols-2 gap-4">
        <input
          type="text"
          name="hcp_name"
          placeholder="HCP Name *"
          value={formData.hcp_name}
          onChange={handleChange}
          required
          className="input-field"
        />
        <input
          type="text"
          name="specialty"
          placeholder="Specialty"
          value={formData.specialty}
          onChange={handleChange}
          className="input-field"
        />
      </div>

      <input
        type="text"
        name="hospital_clinic"
        placeholder="Hospital/Clinic"
        value={formData.hospital_clinic}
        onChange={handleChange}
        className="input-field"
      />

      <select
        name="interaction_type"
        value={formData.interaction_type}
        onChange={handleChange}
        className="input-field"
      >
        <option value="call">📞 Call</option>
        <option value="visit">🏥 Visit</option>
        <option value="email">📧 Email</option>
      </select>

      <textarea
        name="notes"
        placeholder="Interaction Notes *"
        value={formData.notes}
        onChange={handleChange}
        required
        rows={6}
        className="input-field"
      />

      <input
        type="datetime-local"
        name="follow_up_date"
        placeholder="Follow-up Date"
        value={formData.follow_up_date}
        onChange={handleChange}
        className="input-field"
      />

      <button
        type="submit"
        disabled={loading}
        className="btn-primary w-full"
      >
        {loading ? (
          <>
            <span className="loading-spinner mr-2"></span>
            Logging...
          </>
        ) : (
          'Log Interaction'
        )}
      </button>
    </form>
  );
};
