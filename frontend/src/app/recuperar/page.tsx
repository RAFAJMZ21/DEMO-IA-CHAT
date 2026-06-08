'use client';

import { FormEvent, useState } from 'react';
import Link from 'next/link';
import api from '@/lib/api';

export default function RecuperarPage() {
  const [email, setEmail] = useState('');
  const [token, setToken] = useState('');
  const [password, setPassword] = useState('');
  const [step, setStep] = useState<'request' | 'reset'>('request');
  const [message, setMessage] = useState('');

  const solicitar = async (e: FormEvent) => {
    e.preventDefault();
    await api.post('/auth/recuperar', { email });
    setMessage('Si el email existe, recibirá instrucciones. En dev, revise la consola del backend.');
  };

  const resetear = async (e: FormEvent) => {
    e.preventDefault();
    await api.post('/auth/reset', { token, new_password: password });
    setMessage('Contraseña actualizada. Puede iniciar sesión.');
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <div className="bg-white rounded-xl shadow p-8 w-full max-w-md">
        <h1 className="text-xl font-bold mb-4">Recuperar contraseña</h1>
        {step === 'request' ? (
          <form onSubmit={solicitar} className="space-y-4">
            <input
              type="email"
              placeholder="Email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full border rounded-lg px-3 py-2"
              required
            />
            <button type="submit" className="w-full bg-primary text-white py-2 rounded-lg">
              Solicitar recuperación
            </button>
            <button type="button" onClick={() => setStep('reset')} className="text-sm text-primary">
              Ya tengo token
            </button>
          </form>
        ) : (
          <form onSubmit={resetear} className="space-y-4">
            <input
              placeholder="Token"
              value={token}
              onChange={(e) => setToken(e.target.value)}
              className="w-full border rounded-lg px-3 py-2"
              required
            />
            <input
              type="password"
              placeholder="Nueva contraseña"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full border rounded-lg px-3 py-2"
              required
            />
            <button type="submit" className="w-full bg-primary text-white py-2 rounded-lg">
              Restablecer
            </button>
          </form>
        )}
        {message && <p className="text-sm text-green-600 mt-4">{message}</p>}
        <Link href="/login" className="block text-center text-sm text-primary mt-4">
          Volver al login
        </Link>
      </div>
    </div>
  );
}
