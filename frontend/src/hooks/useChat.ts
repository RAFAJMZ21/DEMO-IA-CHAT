'use client';

import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import api from '@/lib/api';
import { ChatMessage } from '@/types';

export function useChat(sesionId?: string) {
  const queryClient = useQueryClient();

  const historyQuery = useQuery({
    queryKey: ['chat-history', sesionId],
    queryFn: async () => {
      const params = sesionId ? { sesion_id: sesionId } : {};
      const { data } = await api.get('/chat/history', { params });
      return data as { mensajes: ChatMessage[]; sesiones: string[] };
    },
  });

  const sendMutation = useMutation({
    mutationFn: async (mensaje: string) => {
      const { data } = await api.post('/chat/send', {
        mensaje,
        sesion_id: sesionId,
      });
      return data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['chat-history'] });
    },
  });

  return { historyQuery, sendMutation };
}
