'use client';

import { FormEvent, useState } from 'react';
import api from '@/lib/api';
import { Reporte } from '@/types';

export default function ReporteForm() {
  const [tipo, setTipo] = useState<'semanal' | 'mensual'>('semanal');
  const [fechaInicio, setFechaInicio] = useState('2026-05-01');
  const [fechaFin, setFechaFin] = useState('2026-05-07');
  const [reportes, setReportes] = useState<Reporte[]>([]);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');

  const generar = async (e: FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setMessage('');
    try {
      const endpoint = tipo === 'semanal' ? '/reportes/semanal' : '/reportes/mensual';
      const { data } = await api.post(endpoint, {
        fecha_inicio: fechaInicio,
        fecha_fin: fechaFin,
      });
      setReportes((prev) => [data, ...prev]);
      setMessage('Reporte en proceso. Actualice para ver el estado.');
      pollStatus(data.id);
    } catch {
      setMessage('Error al generar reporte');
    } finally {
      setLoading(false);
    }
  };

  const pollStatus = (id: number) => {
    const interval = setInterval(async () => {
      try {
        const { data } = await api.get('/reportes/list');
        setReportes(data);
        const r = data.find((x: Reporte) => x.id === id);
        if (r && (r.estado === 'completado' || r.estado === 'error')) {
          clearInterval(interval);
        }
      } catch {
        clearInterval(interval);
      }
    }, 3000);
  };

  const descargar = async (id: number) => {
    const { data } = await api.get(`/reportes/pdf/${id}`, { responseType: 'blob' });
    const url = window.URL.createObjectURL(new Blob([data]));
    const a = document.createElement('a');
    a.href = url;
    a.download = `reporte_${id}.pdf`;
    a.click();
    window.URL.revokeObjectURL(url);
  };

  return (
    <div className="space-y-6">
      <form onSubmit={generar} className="bg-white rounded-xl p-6 shadow-sm border space-y-4">
        <h2 className="text-lg font-semibold">Generar Reporte PDF</h2>
        <div className="flex gap-4">
          <label className="flex items-center gap-2">
            <input type="radio" checked={tipo === 'semanal'} onChange={() => setTipo('semanal')} />
            Semanal
          </label>
          <label className="flex items-center gap-2">
            <input type="radio" checked={tipo === 'mensual'} onChange={() => setTipo('mensual')} />
            Mensual
          </label>
        </div>
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="text-sm">Fecha inicio</label>
            <input
              type="date"
              value={fechaInicio}
              onChange={(e) => setFechaInicio(e.target.value)}
              className="w-full border rounded-lg px-3 py-2 mt-1"
            />
          </div>
          <div>
            <label className="text-sm">Fecha fin</label>
            <input
              type="date"
              value={fechaFin}
              onChange={(e) => setFechaFin(e.target.value)}
              className="w-full border rounded-lg px-3 py-2 mt-1"
            />
          </div>
        </div>
        <button
          type="submit"
          disabled={loading}
          className="bg-primary text-white px-6 py-2 rounded-lg hover:bg-primary-dark disabled:opacity-50"
        >
          {loading ? 'Generando...' : 'Generar PDF'}
        </button>
        {message && <p className="text-sm text-gray-600">{message}</p>}
      </form>

      <div className="bg-white rounded-xl p-6 shadow-sm border">
        <h3 className="font-semibold mb-4">Reportes generados</h3>
        {reportes.length === 0 ? (
          <p className="text-gray-400 text-sm">No hay reportes aún</p>
        ) : (
          <ul className="space-y-2">
            {reportes.map((r) => (
              <li key={r.id} className="flex justify-between items-center border-b py-2">
                <span>
                  {r.tipo} — {r.fecha_inicio} al {r.fecha_fin}
                  <span
                    className={`ml-2 text-xs px-2 py-0.5 rounded ${
                      r.estado === 'completado'
                        ? 'bg-green-100 text-green-700'
                        : r.estado === 'error'
                        ? 'bg-red-100 text-red-700'
                        : 'bg-yellow-100 text-yellow-700'
                    }`}
                  >
                    {r.estado}
                  </span>
                </span>
                {r.estado === 'completado' && (
                  <button
                    onClick={() => descargar(r.id)}
                    className="text-primary text-sm hover:underline"
                  >
                    Descargar PDF
                  </button>
                )}
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
