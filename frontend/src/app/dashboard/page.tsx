'use client';

import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Sidebar from '@/components/ui/Sidebar';
import KPICard from '@/components/dashboard/KPICard';
import BarChart from '@/components/dashboard/BarChart';
import LineChart from '@/components/dashboard/LineChart';
import PieChart from '@/components/dashboard/PieChart';
import { useDashboard } from '@/hooks/useDashboard';

function DashboardContent() {
  const { resumen, graficas } = useDashboard();

  if (resumen.isLoading) {
    return <div className="p-8">Cargando dashboard...</div>;
  }

  const data = resumen.data;
  const charts = graficas.data;

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-6">Dashboard Ejecutivo</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        <KPICard
          title="Ventas Totales"
          value={`$${(data?.ventas_totales || 0).toLocaleString('es-MX', { minimumFractionDigits: 2 })}`}
        />
        <KPICard
          title="Ventas del Mes"
          value={`$${(data?.ventas_mes || 0).toLocaleString('es-MX', { minimumFractionDigits: 2 })}`}
        />
        <KPICard
          title="Ticket Promedio"
          value={`$${(data?.ticket_promedio || 0).toLocaleString('es-MX', { minimumFractionDigits: 2 })}`}
        />
        <KPICard title="Sucursales Activas" value={data?.num_sucursales || 0} />
      </div>

      {data?.productos_mas_vendidos && data.productos_mas_vendidos.length > 0 && (
        <div className="bg-white rounded-xl p-4 shadow-sm border mb-8">
          <h3 className="font-semibold mb-3">Productos Más Vendidos</h3>
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b">
                <th className="text-left py-2">Producto</th>
                <th className="text-right">Cantidad</th>
                <th className="text-right">Total</th>
              </tr>
            </thead>
            <tbody>
              {data.productos_mas_vendidos.map((p) => (
                <tr key={p.producto} className="border-b">
                  <td className="py-2">{p.producto}</td>
                  <td className="text-right">{p.cantidad}</td>
                  <td className="text-right">${p.total.toLocaleString('es-MX')}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {charts && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <BarChart
            title="Ventas por Sucursal"
            labels={charts.ventas_por_sucursal?.map((s: { sucursal: string }) => s.sucursal) || []}
            values={charts.ventas_por_sucursal?.map((s: { total_ventas: number }) => s.total_ventas) || []}
          />
          <PieChart
            title="Métodos de Pago"
            labels={charts.ventas_por_metodo_pago?.map((m: { metodo_pago: string }) => m.metodo_pago) || []}
            values={charts.ventas_por_metodo_pago?.map((m: { total: number }) => m.total) || []}
          />
          <div className="lg:col-span-2">
            <LineChart
              title="Ventas Diarias del Mes"
              labels={charts.ventas_diarias?.map((d: { fecha: string }) => d.fecha) || []}
              values={charts.ventas_diarias?.map((d: { total: number }) => d.total) || []}
            />
          </div>
        </div>
      )}
    </div>
  );
}

export default function DashboardPage() {
  return (
    <ProtectedRoute>
      <div className="flex">
        <Sidebar />
        <main className="flex-1 min-h-screen bg-gray-50">
          <DashboardContent />
        </main>
      </div>
    </ProtectedRoute>
  );
}
