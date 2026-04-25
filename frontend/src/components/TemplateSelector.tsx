import React, { useEffect, useState } from 'react';
import { api } from '../api/client';

type Template = { template_id: string; name: string };

export const TemplateSelector = ({ onSelect }: { onSelect: (t: any) => void }) => {
  const [templates, setTemplates] = useState<Template[]>([]);
  const [selected, setSelected] = useState('');

  useEffect(() => {
    api.listTemplates().then(setTemplates);
  }, []);

  const handleChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const id = e.target.value;
    setSelected(id);
    const tmpl = templates.find((t) => t.template_id === id);
    if (tmpl) onSelect(tmpl);
  };

  return (
    <div className="template-selector" style={{ marginBottom: '1rem' }}>
      <label>
        Template:&nbsp;
        <select value={selected} onChange={handleChange}>
          <option value="" disabled>
            — select —
          </option>
          {templates.map((t) => (
            <option key={t.template_id} value={t.template_id}>
              {t.name}
            </option>
          ))}
        </select>
      </label>
    </div>
  );
};
