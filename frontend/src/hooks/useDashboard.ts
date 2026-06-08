'use client';

import { useQuery } from '@tanstack/react-query';
import api from '@/lib/api';
import { DashboardResumen } from '@/types';

export function useDashboard() {
  const resumen = useQuery({
    queryKey: ['dashboard-resumen'],
    queryFn: async () => {
      const { data } = await api.get<DashboardResumen>('/dashboard/resumen');
      return data;
    },
  });

  const graficas = useQuery({
    queryKey: ['dashboard-graficas'],
    queryFn: async () => {
      const { data } = await api.get('/dashboard/graficas');
      return data;
    },
  });

  return { resumen, graficas };
}
