'use client';

import { FormEvent, useEffect, useState } from 'react';
import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Sidebar from '@/components/ui/Sidebar';
import api from '@/lib/api';
import { getUser } from '@/lib/auth';
import { User } from '@/types';

function UsuariosContent() {
  const [usuarios, setUsuarios] = useState<User[]>([]);
  const [form, setForm] = useState({ nombre: '', email: '', password: '', rol: 'Analista' });
  const [message, setMessage] = useState('');

  const load = async () => {
    const { data } = await api.get('/usuarios');
    setUsuarios(data);
  };

  useEffect(() => {
    if (getUser()?.rol === 'Administrador') load();
  }, []);

  const crear = async (e: FormEvent) => {
    e.preventDefault();
    try {
      await api.post('/auth/register', form);
      setMessage('Usuario creado');
      setForm({ nombre: '', email: '', password: '', rol: 'Analista' });
      load();
    } catch {
      setMessage('Error al crear usuario');
    }
  };

  if (getUser()?.rol !== 'Administrador') {
    return <div className="p-8">Acceso denegado</div>;
  }

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-6">Administración de Usuarios</h1>

      <form onSubmit={crear} className="bg-white rounded-xl p-6 shadow-sm border mb-6 space-y-3">
        <h2 className="font-semibold">Crear usuario</h2>
        <div className="grid grid-cols-2 gap-3">
          <input
            placeholder="Nombre"
            value={form.nombre}
            onChange={(e) => setForm({ ...form, nombre: e.target.value })}
            className="border rounded-lg px-3 py-2"
            required
          />
          <input
            placeholder="Email"
            type="email"
            value={form.email}
            onChange={(e) => setForm({ ...form, email: e.target.value })}
            className="border rounded-lg px-3 py-2"
            required
          />
          <input
            placeholder="Contraseña"
            type="password"
            value={form.password}
            onChange={(e) => setForm({ ...form, password: e.target.value })}
            className="border rounded-lg px-3 py-2"
            required
          />
          <select
            value={form.rol}
            onChange={(e) => setForm({ ...form, rol: e.target.value })}
            className="border rounded-lg px-3 py-2"
          >
            <option>Analista</option>
            <option>Director</option>
            <option>Administrador</option>
          </select>
        </div>
        <button type="submit" className="bg-primary text-white px-4 py-2 rounded-lg">
          Crear
        </button>
        {message && <p className="text-sm text-green-600">{message}</p>}
      </form>

      <div className="bg-white rounded-xl shadow-sm border overflow-hidden">
        <table className="w-full text-sm">
          <thead className="bg-gray-50">
            <tr>
              <th className="text-left p-3">Nombre</th>
              <th className="text-left p-3">Email</th>
              <th className="text-left p-3">Rol</th>
              <th className="text-left p-3">Estado</th>
            </tr>
          </thead>
          <tbody>
            {usuarios.map((u) => (
              <tr key={u.id} className="border-t">
                <td className="p-3">{u.nombre}</td>
                <td className="p-3">{u.email}</td>
                <td className="p-3">{u.rol}</td>
                <td className="p-3">{u.activo ? 'Activo' : 'Inactivo'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default function UsuariosPage() {
  return (
    <ProtectedRoute>
      <div className="flex">
        <Sidebar />
        <main className="flex-1 bg-gray-50">
          <UsuariosContent />
        </main>
      </div>
    </ProtectedRoute>
  );
}
