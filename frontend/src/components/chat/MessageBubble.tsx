'use client';

import ReactMarkdown from 'react-markdown';

interface Props {
  content: string;
  role: 'usuario' | 'asistente';
}

export default function MessageBubble({ content, role }: Props) {
  const isUser = role === 'usuario';
  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-4`}>
      <div
        className={`max-w-[80%] rounded-2xl px-4 py-3 ${
          isUser ? 'bg-primary text-white' : 'bg-white border shadow-sm'
        }`}
      >
        {isUser ? (
          <p className="text-sm whitespace-pre-wrap">{content}</p>
        ) : (
          <div className="prose prose-sm max-w-none">
            <ReactMarkdown>{content}</ReactMarkdown>
          </div>
        )}
      </div>
    </div>
  );
}
