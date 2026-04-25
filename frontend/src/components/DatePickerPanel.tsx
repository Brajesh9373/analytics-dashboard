import React from 'react';

type Props = {
  start: string;
  end: string;
  onStartChange: (v: string) => void;
  onEndChange: (v: string) => void;
};

export const DatePickerPanel: React.FC<Props> = ({ start, end, onStartChange, onEndChange }) => (
  <div className="date-panel" style={{ marginBottom: '1rem' }}>
    <label style={{ marginRight: '1rem' }}>
      Start Date: <input type="date" value={start} onChange={(e) => onStartChange(e.target.value)} />
    </label>
    <label>
      End Date: <input type="date" value={end} onChange={(e) => onEndChange(e.target.value)} />
    </label>
  </div>
);
