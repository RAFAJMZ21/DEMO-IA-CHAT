'use client';

import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Sidebar from '@/components/ui/Sidebar';
import ReporteForm from '@/components/reportes/ReporteForm';

export default function ReportesPage() {
  return (
    <ProtectedRoute>
      <div className="flex">
        <Sidebar />
        <main className="flex-1 p-8 bg-gray-50">
          <h1 className="text-2xl font-bold mb-6">Reportes PDF</h1>
          <ReporteForm />
        </main>
      </div>
    </ProtectedRoute>
  );
}
