'use client';

import { useCallback, useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import api from '@/lib/api';
import { clearTokens, getTokens, getUser, setTokens, setUser } from '@/lib/auth';
import { TokenResponse, User } from '@/types';

export function useAuth() {
  const router = useRouter();
  const [user, setUserState] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const tokens = getTokens();
    const stored = getUser();
    if (tokens && stored) {
      setUserState(stored);
    }
    setLoading(false);
  }, []);

  const login = useCallback(async (email: string, password: string) => {
    const { data } = await api.post<TokenResponse & { user?: User }>('/auth/login', { email, password });
    setTokens(data.access_token, data.refresh_token);
    const userData: User = data.user || {
      id: 0,
      nombre: email.split('@')[0],
      email,
      rol: 'Analista',
      activo: true,
    };
    setUser(userData);
    setUserState(userData);
    router.push('/dashboard');
  }, [router]);

  const logout = useCallback(async () => {
    const tokens = getTokens();
    try {
      if (tokens?.refresh) {
        await api.post('/auth/logout', { refresh_token: tokens.refresh });
      }
    } catch {
      /* ignore */
    }
    clearTokens();
    setUserState(null);
    router.push('/login');
  }, [router]);

  return { user, loading, login, logout, isAuthenticated: !!getTokens() };
}
