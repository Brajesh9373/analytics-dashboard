import React, { useState } from 'react';
import { TemplateSelector } from './components/TemplateSelector';
import { DatePickerPanel } from './components/DatePickerPanel';
import { AiPromptBox } from './components/AiPromptBox';
import { ActionButtons } from './components/ActionButtons';
import { ResultViewer } from './components/ResultViewer';
import { api } from './api/client';

function App() {
  const [template, setTemplate] = useState<any>(null);
  const [start, setStart] = useState('');
  const [end, setEnd] = useState('');
  const [aiPrompt, setAiPrompt] = useState('');
  const [resultId, setResultId] = useState<string>('');
  const [preview, setPreview] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const run = async (useAi: boolean) => {
    if (!template || !start || !end) return;
    setLoading(true);
    const payload = {
      template_id: template.template_id,
      start_date: start,
      end_date: end,
      ai_prompt: useAi ? aiPrompt : undefined,
    } as any;
    const resp = await api.runQuery(payload);
    setResultId(resp.result_id);
    setPreview(resp.rows_preview);
    setLoading(false);
  };

  return (
    <div className="dashboard" style={{ padding: '1rem', fontFamily: 'sans-serif' }}>
      <h1>AI‑Powered Portfolio Dashboard</h1>
      <TemplateSelector onSelect={setTemplate} />
      <DatePickerPanel start={start} end={end} onStartChange={setStart} onEndChange={setEnd} />
      <AiPromptBox onApply={setAiPrompt} />
      <ActionButtons
        onRun={() => run(false)}
        onRunAi={() => run(true)}
        onDownloadCsv={() => resultId && window.open(api.download(resultId, 'csv'))}
        onDownloadExcel={() => resultId && window.open(api.download(resultId, 'excel'))}
        disabled={loading || !template || !start || !end}
      />
      {loading && <p>Running query…</p>}
      {preview.length > 0 && <ResultViewer rows={preview} />}
    </div>
  );
}

export default App;
