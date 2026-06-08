'use client';

import { FormEvent, useEffect, useRef, useState } from 'react';
import MessageBubble from './MessageBubble';
import { useChat } from '@/hooks/useChat';

export default function ChatWindow() {
  const [sesionId, setSesionId] = useState<string | undefined>();
  const [input, setInput] = useState('');
  const bottomRef = useRef<HTMLDivElement>(null);
  const { historyQuery, sendMutation } = useChat(sesionId);

  const mensajes = historyQuery.data?.mensajes || [];
  const sesiones = historyQuery.data?.sesiones || [];

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [mensajes, sendMutation.isPending]);

  const handleSend = async (e: FormEvent) => {
    e.preventDefault();
    if (!input.trim() || sendMutation.isPending) return;
    const msg = input.trim();
    setInput('');
    const result = await sendMutation.mutateAsync(msg);
    if (result.sesion_id) setSesionId(result.sesion_id);
  };

  return (
    <div className="flex h-[calc(100vh-120px)]">
      <aside className="w-64 bg-white border-r p-4 hidden md:block">
        <h3 className="font-semibold mb-3">Historial</h3>
        <button
          onClick={() => setSesionId(undefined)}
          className="w-full text-left px-3 py-2 rounded-lg bg-primary text-white text-sm mb-2"
        >
          + Nueva conversación
        </button>
        {sesiones.map((s) => (
          <button
            key={s}
            onClick={() => setSesionId(s)}
            className={`w-full text-left px-3 py-2 rounded-lg text-sm truncate mb-1 ${
              sesionId === s ? 'bg-blue-50 text-primary' : 'hover:bg-gray-50'
            }`}
          >
            {s.slice(0, 8)}...
          </button>
        ))}
      </aside>

      <div className="flex-1 flex flex-col">
        <div className="flex-1 overflow-y-auto p-4 bg-gray-50">
          {mensajes.length === 0 && (
            <div className="text-center text-gray-400 mt-20">
              <p className="text-lg">Chat Inteligente de Reportes</p>
              <p className="text-sm mt-2">Pregunta sobre ventas, sucursales o reportes</p>
            </div>
          )}
          {mensajes.map((m) => (
            <MessageBubble
              key={m.id}
              content={m.contenido}
              role={m.rol_mensaje as 'usuario' | 'asistente'}
            />
          ))}
          {sendMutation.isPending && (
            <div className="flex items-center gap-2 text-gray-400 ml-4">
              <div className="animate-spin h-4 w-4 border-2 border-primary border-t-transparent rounded-full" />
              Analizando datos...
            </div>
          )}
          <div ref={bottomRef} />
        </div>

        <form onSubmit={handleSend} className="p-4 bg-white border-t flex gap-2">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Escribe tu consulta..."
            className="flex-1 border rounded-xl px-4 py-3 focus:ring-2 focus:ring-primary"
          />
          <button
            type="submit"
            disabled={sendMutation.isPending}
            className="bg-primary text-white px-6 py-3 rounded-xl hover:bg-primary-dark disabled:opacity-50"
          >
            Enviar
          </button>
        </form>
      </div>
    </div>
  );
}
